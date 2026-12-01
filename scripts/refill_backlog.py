#!/usr/bin/env python3
"""Ask the model for new skill ideas when the backlog runs dry."""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import CONFIG_DIR, ROOT, SKILLS_DIR, read_json, slugify, write_json  # noqa: E402
from generate_skill import DEFAULT_MODEL, call_model  # noqa: E402

PROMPT = """You maintain a catalog of Agent Skills for AI coding agents.

Existing skills ({count} total). Sample of names:
{names}

Category counts:
{cats}

Propose {n} new skill ideas that are clearly missing. Each idea must:
- solve a concrete, recurring engineering or operations task
- be usable without proprietary accounts
- not duplicate an existing skill name or topic

Return a JSON array only, no prose. Each item:
{{"name": "kebab-case-name", "title": "Human title", "category": "one-of:{slugs}",
  "summary": "one sentence describing the job", "bullets": ["3-6 concrete things it must cover"]}}
"""


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--count", type=int, default=12)
    ap.add_argument("--model", default=os.environ.get("SKILLMESH_MODEL", DEFAULT_MODEL))
    args = ap.parse_args()

    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("TOKEN")
    if not token:
        print("GITHUB_TOKEN is required", file=sys.stderr)
        return 2

    backlog_path = ROOT / "backlog" / "ideas.json"
    backlog = read_json(backlog_path, {"version": 1, "ideas": []}) or {"version": 1, "ideas": []}
    ideas = backlog.setdefault("ideas", [])
    known = {i["name"] for i in ideas} | {p.name for p in SKILLS_DIR.iterdir() if p.is_dir()}

    cfg = read_json(CONFIG_DIR / "categories.json")
    slugs = [c["slug"] for c in cfg["categories"]]
    counts: dict[str, int] = {}
    for path in SKILLS_DIR.glob("*/SOURCE.json"):
        pass
    index = read_json(ROOT / "index.json", {}) or {}
    for skill in index.get("skills", []):
        counts[skill["category"]] = counts.get(skill["category"], 0) + 1
    names = sorted(known)
    step = max(1, len(names) // 120)
    sample = ", ".join(names[::step][:120])

    prompt = PROMPT.format(
        count=len(names),
        names=sample,
        cats="\n".join(f"- {k}: {v}" for k, v in sorted(counts.items())),
        n=args.count,
        slugs=", ".join(slugs),
    )
    try:
        raw = call_model(token, args.model, [
            {"role": "system", "content": "You output strict JSON."},
            {"role": "user", "content": prompt},
        ], temperature=0.9)
    except Exception as exc:  # noqa: BLE001
        print(f"model call failed: {exc}", file=sys.stderr)
        return 3

    match = re.search(r"\[.*\]", raw, re.S)
    if not match:
        print("model did not return a JSON array", file=sys.stderr)
        return 4
    try:
        proposed = json.loads(match.group(0))
    except json.JSONDecodeError as exc:
        print(f"invalid JSON: {exc}", file=sys.stderr)
        return 4

    added = 0
    for item in proposed:
        if not isinstance(item, dict):
            continue
        name = slugify(str(item.get("name", "")))
        summary = " ".join(str(item.get("summary", "")).split())
        category = str(item.get("category", "")).strip()
        bullets = [str(b).strip() for b in item.get("bullets", []) if str(b).strip()]
        if not name or name in known or len(summary) < 20 or category not in slugs:
            continue
        ideas.append({
            "id": name,
            "name": name,
            "title": str(item.get("title") or name.replace("-", " ").title()),
            "category": category,
            "summary": summary,
            "bullets": bullets[:6],
            "status": "open",
            "proposed_by": args.model,
        })
        known.add(name)
        added += 1

    write_json(backlog_path, backlog)
    print(json.dumps({"added": added, "open": sum(1 for i in ideas if i.get("status") == "open")}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

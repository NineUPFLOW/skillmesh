#!/usr/bin/env python3
"""Find new skill repositories on GitHub and add them as sync sources."""
from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import CONFIG_DIR, GitHub, read_json, write_json  # noqa: E402

TOPICS = ["agent-skills", "claude-skills", "ai-skills", "skills-md", "agentskills", "agent-skill"]
ALLOWED = {"mit", "apache-2.0", "bsd-2-clause", "bsd-3-clause", "isc", "cc0-1.0", "unlicense"}
MIN_STARS = 150
MIN_SKILLS = 10


def infer_include(paths: list[str]) -> str | None:
    dirs = Counter()
    for path in paths:
        parts = path.split("/")
        if len(parts) < 2:
            continue
        dirs[parts[-2]] += 1
    if not dirs:
        return None
    top = dirs.most_common(1)[0][0]
    return rf"^(?:.*/)?{re.escape(top)}/[^/]+/SKILL\.md$"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int, default=3, help="max new sources to add")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    gh = GitHub()
    cfg = read_json(CONFIG_DIR / "sources.json")
    known = {s["repo"].lower() for s in cfg["sources"]}
    candidates: dict[str, dict] = {}

    for topic in TOPICS:
        try:
            result = gh.get(f"/search/repositories?q=topic:{topic}+stars:>={MIN_STARS}&sort=stars&order=desc&per_page=30")
        except Exception as exc:  # noqa: BLE001
            print(f"search {topic} failed: {exc}", file=sys.stderr)
            continue
        for repo in result.get("items", []):
            full = repo["full_name"]
            if full.lower() in known or repo.get("fork") or repo.get("archived"):
                continue
            license_id = ((repo.get("license") or {}).get("spdx_id") or "").lower()
            if license_id not in ALLOWED:
                continue
            candidates[full] = {
                "stars": repo["stargazers_count"],
                "license": (repo.get("license") or {}).get("spdx_id"),
                "description": (repo.get("description") or "")[:160],
            }

    added = []
    for full, info in sorted(candidates.items(), key=lambda kv: -kv[1]["stars"]):
        if len(added) >= args.limit:
            break
        try:
            branch = gh.get(f"/repos/{full}")["default_branch"]
            tree = gh.get(f"/repos/{full}/git/trees/{branch}?recursive=1")
            paths = [n["path"] for n in tree.get("tree", [])
                     if n.get("type") == "blob" and n["path"].endswith("SKILL.md")]
        except Exception as exc:  # noqa: BLE001
            print(f"{full}: {exc}", file=sys.stderr)
            continue
        if len(paths) < MIN_SKILLS:
            continue
        include = infer_include(paths)
        if not include:
            continue
        source = {
            "id": re.sub(r"[^a-z0-9]+", "-", full.lower()).strip("-")[:48],
            "repo": full,
            "ref": branch,
            "tier": "auto",
            "license": info["license"],
            "attribution": full.split("/")[0],
            "homepage": f"https://github.com/{full}",
            "include": include,
            "discovered_at": __import__("time").strftime("%Y-%m-%d"),
        }
        cfg["sources"].append(source)
        added.append({"id": source["id"], "repo": full, "skills": len(paths), "stars": info["stars"]})

    if added and not args.dry_run:
        write_json(CONFIG_DIR / "sources.json", cfg)
    print(json.dumps({"added": added, "candidates": len(candidates)}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

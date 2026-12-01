#!/usr/bin/env python3
"""Write an original skill from a backlog idea using GitHub Models."""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import (  # noqa: E402
    NAME_RE,
    ROOT,
    SKILLS_DIR,
    now_iso,
    read_json,
    slugify,
    write_json,
    write_text,
)
from skillmd import FrontmatterError, parse_yaml, render_skill, split_frontmatter  # noqa: E402
from validate import validate_skill  # noqa: E402

ENDPOINTS = (
    "https://models.github.ai/inference/chat/completions",
    "https://models.inference.ai.azure.com/chat/completions",
)
API = ENDPOINTS[0]
DEFAULT_MODEL = "openai/gpt-4.1"

SYSTEM = """You write Agent Skills: folders that teach an AI coding agent one job.

Return exactly one file, skills/<name>/SKILL.md, and nothing else.

Format rules (hard):
- The file starts with a YAML frontmatter block delimited by --- lines.
- Frontmatter keys: name, description, license: MIT, metadata (map of strings with author: skillmesh, version: "1.0").
- name: lowercase letters, digits and single hyphens, max 64 chars, equal to the folder name.
- description: 40-600 characters, says what the skill does AND when to use it.
- Body: 120-450 lines of markdown. Start with one H1, then short sections.
- Include: "## When to use", "## Process" with numbered steps, "## Examples" with at least one
  realistic input/output pair, "## Checks" describing how to verify the result, "## Failure modes".
- Be specific and operational. No filler, no marketing, no placeholders like TBD, no invented URLs,
  no claims about tools you cannot verify.
- If a shell command is needed, keep it portable and explain the expected output.
"""


FALLBACK_MODELS = ("openai/gpt-4.1", "openai/gpt-4o", "openai/gpt-4o-mini")


def _post(token: str, url: str, model: str, messages: list[dict], temperature: float) -> str:
    body = json.dumps({
        "model": model,
        "messages": messages,
        "temperature": temperature,
        "max_tokens": 6000,
    }).encode("utf-8")
    req = urllib.request.Request(url, data=body, method="POST", headers={
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json",
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
        "User-Agent": "skillmesh-grow/1.0",
    })
    try:
        with urllib.request.urlopen(req, timeout=240) as resp:
            raw = resp.read().decode("utf-8", "replace")
            status = resp.status
            ctype = resp.headers.get("Content-Type", "")
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", "replace")[:400]
        raise RuntimeError(f"{url} {model}: HTTP {exc.code} {detail}") from exc
    except OSError as exc:
        raise RuntimeError(f"{url} {model}: connection failed: {exc}") from exc
    if not raw.strip():
        raise RuntimeError(f"{url} {model}: empty response (HTTP {status}, {ctype})")
    try:
        payload = json.loads(raw)
    except json.JSONDecodeError:
        raise RuntimeError(f"{url} {model}: non-JSON response (HTTP {status}, {ctype}): {raw[:200]}")
    choices = payload.get("choices") or []
    if not choices:
        raise RuntimeError(f"{url} {model}: no choices in response: {raw[:200]}")
    return choices[0]["message"]["content"]


def call_model(token: str, model: str, messages: list[dict], temperature: float = 0.4) -> str:
    models = [model] + [m for m in FALLBACK_MODELS if m != model]
    errors = []
    for url in ENDPOINTS:
        for candidate in models:
            try:
                return _post(token, url, candidate, messages, temperature)
            except RuntimeError as exc:
                errors.append(str(exc))
                print(f"model call failed: {exc}", file=sys.stderr)
    raise RuntimeError("no model endpoint answered: " + " | ".join(errors))


def strip_fences(text: str) -> str:
    text = text.strip()
    match = re.match(r"^```(?:markdown|md)?\s*\n(.*)\n```$", text, re.S)
    if match:
        text = match.group(1)
    start = text.find("---")
    return text[start:] if start > 0 else text


def build_prompt(idea: dict) -> str:
    bullets = "\n".join(f"- {b}" for b in idea.get("bullets", []))
    return (
        f"Write the skill `{idea['name']}`.\n\n"
        f"Title: {idea.get('title', idea['name'])}\n"
        f"Category: {idea.get('category', 'general')}\n"
        f"Summary: {idea['summary']}\n\n"
        f"It must cover:\n{bullets}\n\n"
        "Write it for an agent that will follow the instructions literally, with no other context."
    )


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--idea", required=True, help="idea id from backlog/ideas.json")
    ap.add_argument("--model", default=os.environ.get("SKILLMESH_MODEL", DEFAULT_MODEL))
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("TOKEN")
    if not token:
        print("GITHUB_TOKEN is required", file=sys.stderr)
        return 2

    backlog_path = ROOT / "backlog" / "ideas.json"
    backlog = read_json(backlog_path, {}) or {}
    ideas = backlog.get("ideas", [])
    idea = next((i for i in ideas if i.get("id") == args.idea), None)
    if not idea:
        print(f"unknown idea: {args.idea}", file=sys.stderr)
        return 2

    name = slugify(idea["name"])
    if not NAME_RE.match(name):
        print(f"invalid skill name: {name}", file=sys.stderr)
        return 2
    dest = SKILLS_DIR / name
    if dest.exists():
        print(f"skills/{name} already exists", file=sys.stderr)
        return 2

    messages = [
        {"role": "system", "content": SYSTEM},
        {"role": "user", "content": build_prompt(idea)},
    ]
    errors: list[str] = []
    content = ""
    for attempt in range(2):
        try:
            content = strip_fences(call_model(token, args.model, messages))
        except Exception as exc:  # noqa: BLE001
            print(f"model call failed: {exc}", file=sys.stderr)
            return 3
        try:
            fm, body = split_frontmatter(content)
            meta = parse_yaml(fm)
        except FrontmatterError as exc:
            errors = [f"frontmatter does not parse: {exc}"]
        else:
            meta["name"] = name
            meta["license"] = meta.get("license") or "MIT"
            meta["metadata"] = {
                "origin": "skillmesh",
                "author": "skillmesh",
                "version": str(meta.get("metadata", {}).get("version", "1.0")) if isinstance(meta.get("metadata"), dict) else "1.0",
                "tier": "core",
                "generated_by": args.model,
                "idea": idea["id"],
                "synced_at": now_iso(),
            }
            content = render_skill(meta, body)
            if args.dry_run:
                print(content)
                return 0
            dest.mkdir(parents=True, exist_ok=True)
            write_text(dest / "SKILL.md", content)
            errors, _warnings = validate_skill(dest)
            if not errors:
                break
        if dest.exists():
            for child in dest.iterdir():
                child.unlink()
            dest.rmdir()
        messages.append({"role": "assistant", "content": content})
        messages.append({"role": "user", "content":
                         "The file failed validation:\n- " + "\n- ".join(errors) +
                         "\nRewrite the whole file and fix these problems. Output only the file."})
        content = ""

    if errors:
        print("generated skill did not validate:\n- " + "\n- ".join(errors), file=sys.stderr)
        return 4

    write_json(dest / "SOURCE.json", {
        "id": name,
        "origin": "skillmesh",
        "source": "NineUPFLOW/skillmesh",
        "license": "MIT",
        "tier": "core",
        "generated_by": args.model,
        "idea": idea["id"],
        "synced_at": now_iso(),
    })

    for item in ideas:
        if item.get("id") == idea["id"]:
            item["status"] = "shipped"
            item["shipped_at"] = now_iso()[:10]
            item["skill"] = name
            item["model"] = args.model
    write_json(backlog_path, backlog)
    print(json.dumps({"skill": name, "idea": idea["id"], "model": args.model}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

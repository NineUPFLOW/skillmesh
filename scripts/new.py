#!/usr/bin/env python3
"""Scaffold a new original skill."""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import NAME_RE, SKILLS_DIR, now_iso, slugify, write_json, write_text  # noqa: E402
from skillmd import render_skill  # noqa: E402

TEMPLATE = """# {title}

## When to use this skill

{when}

## Process

1. Inspect the input and confirm the goal.
2. Do the work in small, verifiable steps.
3. Report what changed and how it was checked.

## Output

- What the result looks like.
- What to do when the task does not fit.
"""


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("name")
    ap.add_argument("--description", required=True)
    ap.add_argument("--title", default="")
    ap.add_argument("--when", default="Use this skill when the task matches the description above.")
    ap.add_argument("--force", action="store_true")
    args = ap.parse_args()

    name = slugify(args.name)
    if not NAME_RE.match(name):
        print(f"invalid name: {name}", file=sys.stderr)
        return 1
    dest = SKILLS_DIR / name
    if dest.exists() and not args.force:
        print(f"{dest} already exists (use --force to overwrite)", file=sys.stderr)
        return 1
    description = " ".join(args.description.split())
    if not 20 <= len(description) <= 1024:
        print("description must be 20-1024 characters", file=sys.stderr)
        return 1

    dest.mkdir(parents=True, exist_ok=True)
    meta = {
        "name": name,
        "description": description,
        "license": "MIT",
        "metadata": {"origin": "skillmesh", "author": "skillmesh", "tier": "core", "synced_at": now_iso()},
    }
    write_text(dest / "SKILL.md", render_skill(meta, TEMPLATE.format(
        title=args.title or name.replace("-", " ").title(),
        when=args.when,
    )))
    write_json(dest / "SOURCE.json", {
        "id": name,
        "origin": "skillmesh",
        "source": "NineUPFLOW/skillmesh",
        "license": "MIT",
        "tier": "core",
        "synced_at": now_iso(),
    })
    print(f"created skills/{name}/SKILL.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

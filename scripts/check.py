#!/usr/bin/env python3
"""Cross-check generated artifacts against the skills on disk."""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import ROOT, SKILLS_DIR, read_json  # noqa: E402


def main() -> int:
    errors: list[str] = []
    index = read_json(ROOT / "index.json", {}) or {}
    skills = index.get("skills", [])
    on_disk = {p.name for p in SKILLS_DIR.iterdir() if p.is_dir() and (p / "SKILL.md").exists()}
    listed = {s["name"] for s in skills}

    if index.get("count") != len(skills):
        errors.append(f"index count {index.get('count')} != {len(skills)} entries")
    if len(listed) != len(skills):
        errors.append("duplicate skill names in index.json")
    missing = on_disk - listed
    extra = listed - on_disk
    if missing:
        errors.append(f"{len(missing)} skills on disk are missing from index.json: {sorted(missing)[:5]}")
    if extra:
        errors.append(f"{len(extra)} index entries have no skill directory: {sorted(extra)[:5]}")

    for skill in skills:
        for key in ("name", "description", "category", "raw_url", "path", "license"):
            if not skill.get(key):
                errors.append(f"{skill.get('name', '?')}: index entry missing '{key}'")
        if skill.get("path") and not (ROOT / skill["path"]).exists():
            errors.append(f"{skill['name']}: {skill['path']} does not exist")
        if len(skill.get("description") or "") > 1024:
            errors.append(f"{skill['name']}: description too long")

    jsonl = (ROOT / "skills.jsonl").read_text(encoding="utf-8").strip().splitlines()
    if len(jsonl) != len(skills):
        errors.append(f"skills.jsonl has {len(jsonl)} lines, index has {len(skills)}")
    for line in jsonl[:1]:
        json.loads(line)

    market = read_json(ROOT / ".claude-plugin" / "marketplace.json", {}) or {}
    if not market.get("plugins"):
        errors.append("marketplace.json has no plugins")

    stats = read_json(ROOT / "stats.json", {}) or {}
    if stats.get("skills") != len(skills):
        errors.append(f"stats.skills {stats.get('skills')} != {len(skills)}")

    for error in errors:
        print(f"error: {error}", file=sys.stderr)
    print(f"checked {len(skills)} index entries: {len(errors)} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())

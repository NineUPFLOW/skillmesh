#!/usr/bin/env python3
"""Refresh repository-level stats used by the README badges."""
from __future__ import annotations

import json
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import GitHub, ROOT, now_iso, read_json, write_json  # noqa: E402

REPO = os.environ.get("GITHUB_REPOSITORY", "NineUPFLOW/skillmesh")


def main() -> int:
    gh = GitHub()
    try:
        data = gh.get(f"/repos/{REPO}")
    except Exception as exc:  # noqa: BLE001
        print(f"could not read repository stats: {exc}", file=sys.stderr)
        return 1
    stats = read_json(ROOT / "stats.json", {}) or {}
    stats["github"] = {
        "repo": REPO,
        "stars": data.get("stargazers_count"),
        "forks": data.get("forks_count"),
        "watchers": data.get("subscribers_count"),
        "open_issues": data.get("open_issues_count"),
        "size_kb": data.get("size"),
        "created_at": data.get("created_at"),
        "pushed_at": data.get("pushed_at"),
        "checked_at": now_iso(),
    }
    write_json(ROOT / "stats.json", stats)
    print(json.dumps(stats["github"]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Bundle the catalog for a release and write a checksum next to it."""
from __future__ import annotations

import argparse
import hashlib
import pathlib
import zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
TOP_LEVEL = (
    "index.json",
    "skills.jsonl",
    "llms.txt",
    "stats.json",
    "feed.xml",
    "README.md",
    "README.ru.md",
    "LICENSE",
    "THIRD_PARTY_NOTICES.md",
)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--tag", required=True, help="release tag, used in the file name")
    parser.add_argument("--out-dir", default=".", help="where to write the archive")
    args = parser.parse_args()

    out = pathlib.Path(args.out_dir) / f"skillmesh-{args.tag}.zip"
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for path in sorted((ROOT / "skills").rglob("*"), key=lambda p: p.parts):
            if path.is_file():
                archive.write(path, path.relative_to(ROOT).as_posix())
        for name in TOP_LEVEL:
            candidate = ROOT / name
            if candidate.exists():
                archive.write(candidate, name)

    digest = hashlib.sha256(out.read_bytes()).hexdigest()
    (pathlib.Path(args.out_dir) / "SHA256SUMS").write_text(f"{digest}  {out.name}\n", encoding="utf-8")
    print(f"{out.name}: {out.stat().st_size} bytes, sha256 {digest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Keep a Russian translation of every skill description in i18n/ru.json.

Only descriptions whose English text changed are sent out again, so a nightly
run costs a handful of requests. Nothing here is allowed to fail the build: an
unreachable provider leaves the previous text in place and the site falls back
to English for that skill.

    python3 scripts/translate.py            # fill gaps, bounded by --limit
    python3 scripts/translate.py --limit 0  # everything, no cap
    python3 scripts/translate.py --check    # report coverage, translate nothing
"""
from __future__ import annotations

import argparse
import concurrent.futures as futures
import hashlib
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from build import load_skills  # noqa: E402
from common import ROOT, read_json, write_text  # noqa: E402

CACHE = ROOT / "i18n" / "ru.json"
LANG = "ru"
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/131.0 Safari/537.36")
BATCH = 24
WORKERS = 4
CYRILLIC = re.compile(r"[а-яА-ЯёЁ]")


def digest(text: str) -> str:
    return hashlib.sha1(text.encode("utf-8")).hexdigest()[:16]


def already_russian(text: str) -> bool:
    letters = [c for c in text if c.isalpha()]
    return bool(letters) and len(CYRILLIC.findall(text)) / len(letters) > 0.4


def get(url: str, timeout: float = 25.0) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "*/*"})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read()


def google_batch(texts: list[str]) -> list[str]:
    """sl=auto so a description written in Spanish is not mangled as English."""
    query = [("client", "dict-chrome-ex"), ("sl", "auto"), ("tl", LANG)]
    query += [("q", t) for t in texts]
    url = "https://clients5.google.com/translate_a/t?" + urllib.parse.urlencode(query)
    data = json.loads(get(url).decode("utf-8"))
    if isinstance(data, dict):  # single input comes back as {"sentences": [...]}
        data = ["".join(s.get("trans", "") for s in data.get("sentences", []))]
    if isinstance(data, str):
        data = [data]
    if len(data) != len(texts):
        raise ValueError(f"got {len(data)} translations for {len(texts)} inputs")
    out = []
    for item in data:
        if isinstance(item, str):
            out.append(item)
        elif isinstance(item, list):  # [translated, detected language]
            out.append(str(item[0]) if item else "")
        else:
            out.append(str(item.get("trans", "")))
    return out


def mymemory(text: str) -> str:
    url = ("https://api.mymemory.translated.net/get?"
           + urllib.parse.urlencode({"q": text, "langpair": f"en|{LANG}"}))
    data = json.loads(get(url, timeout=20).decode("utf-8"))
    return str((data.get("responseData") or {}).get("translatedText") or "")


def translate_batch(texts: list[str]) -> list[str]:
    """Google first, MyMemory per line if that batch is refused."""
    for attempt in range(3):
        try:
            return google_batch(texts)
        except Exception:  # noqa: BLE001 - provider problems are routine
            time.sleep(1.5 * (attempt + 1))
    out = []
    for text in texts:
        try:
            out.append(mymemory(text))
        except Exception:  # noqa: BLE001
            out.append("")
    return out


def load_cache() -> dict:
    data = read_json(CACHE, {}) or {}
    entries = data.get("entries")
    return entries if isinstance(entries, dict) else {}


def write_cache(entries: dict) -> None:
    lines = []
    for slug in sorted(entries):
        row = entries[slug]
        lines.append(f"    {json.dumps(slug, ensure_ascii=False)}: "
                     f"{json.dumps(row, ensure_ascii=False, sort_keys=True)}")
    body = (f'{{\n  "lang": "{LANG}",\n  "note": "machine translation, rebuilt when the English text changes",\n'
            f'  "entries": {{\n' + ",\n".join(lines) + "\n  }\n}\n")
    if CACHE.exists() and CACHE.read_text(encoding="utf-8") == body:
        return
    write_text(CACHE, body)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--limit", type=int, default=400, help="max new translations per run (0 = all)")
    ap.add_argument("--check", action="store_true", help="report coverage and exit")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    skills = load_skills()
    entries = load_cache()
    todo: list[tuple[str, str]] = []
    fresh = 0
    for skill in skills:
        slug, text = skill["name"], skill["description"]
        if not text:
            continue
        row = entries.get(slug)
        if row and row.get("src") == digest(text) and row.get("text"):
            fresh += 1
            continue
        todo.append((slug, text))

    total = sum(1 for s in skills if s["description"])
    print(f"{fresh}/{total} descriptions translated, {len(todo)} to do")
    if args.check or args.dry_run or not todo:
        return 0

    if args.limit:
        todo = todo[: args.limit]

    passthrough, work = [], []
    for slug, text in todo:
        if already_russian(text):
            passthrough.append(slug)
        else:
            work.append((slug, text))

    for slug in passthrough:
        text = next(t for s, t in todo if s == slug)
        entries[slug] = {"src": digest(text), "text": text}

    batches = [work[i:i + BATCH] for i in range(0, len(work), BATCH)]
    done = 0
    with futures.ThreadPoolExecutor(max_workers=WORKERS) as pool:
        jobs = {pool.submit(translate_batch, [t for _, t in batch]): batch for batch in batches}
        for job in futures.as_completed(jobs):
            batch = jobs[job]
            try:
                results = job.result()
            except Exception as exc:  # noqa: BLE001
                print(f"batch failed: {exc}", file=sys.stderr)
                continue
            for (slug, text), out in zip(batch, results):
                out = " ".join(out.split())
                if not out or out.lower() == text.lower() or not CYRILLIC.search(out):
                    continue
                entries[slug] = {"src": digest(text), "text": out}
                done += 1

    write_cache(entries)
    print(f"translated {done} ({len(passthrough)} already Russian), {len(entries)} cached")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

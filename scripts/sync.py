#!/usr/bin/env python3
"""Sync skills from upstream repositories into skills/.

Design notes:
* Sources are processed in priority order; the first source to claim a skill
  slug wins and later ones are recorded as duplicates.
* Only sources with an explicit, permissive license are allowed. Skills from a
  source that requires per-skill license files are skipped when the file is
  missing.
* Unchanged skills (same upstream commit + same path) are not re-downloaded.
* Skills that disappear upstream are removed; locally authored skills
  (origin == "skillmesh") are never touched.
"""
from __future__ import annotations

import argparse
import concurrent.futures as futures
import hashlib
import json
import posixpath
import re
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import (  # noqa: E402
    CONFIG_DIR,
    GitHub,
    NAME_RE,
    ROOT,
    SKILLS_DIR,
    SOURCES_DIR,
    fetch_raw,
    log,
    now_iso,
    read_json,
    slugify,
    truncate,
    write_json,
    write_text,
)
from skillmd import FrontmatterError, parse_yaml, render_skill, split_frontmatter  # noqa: E402
from validate import scan_secrets  # noqa: E402

SUPPORT_EXTS = {
    ".md", ".txt", ".py", ".sh", ".js", ".mjs", ".ts", ".json", ".yaml", ".yml",
    ".csv", ".html", ".css", ".toml", ".ini", ".cfg", ".sql", ".rb", ".go",
    ".java", ".rs", ".tsx", ".jsx", ".xml", ".svg", ".png", ".jpg", ".jpeg",
    ".gif", ".webp", ".proto", ".graphql", ".tf", ".dockerfile",
}
MAX_SUPPORT_FILE = 256 * 1024
# Large enough for the biggest upstream skill (claude-api: ~120 files, ~2.7 MB).
MAX_SUPPORT_TOTAL = 4 * 1024 * 1024
MAX_SUPPORT_FILES = 160

PRESERVED_KEYS = ("compatibility", "allowed-tools", "triggers", "tools", "risk",
                  "author", "version", "date_added")
MAX_WORKERS = 24


def load_config() -> dict:
    cfg = read_json(CONFIG_DIR / "sources.json")
    if not cfg or "sources" not in cfg:
        raise SystemExit("config/sources.json is missing or invalid")
    return cfg


def source_commit(gh: GitHub, repo: str, ref: str) -> str:
    return gh.get(f"/repos/{repo}/commits/{ref}")["sha"]


def source_tree(gh: GitHub, repo: str, sha: str) -> list[dict]:
    data = gh.get(f"/repos/{repo}/git/trees/{sha}?recursive=1")
    if not data.get("truncated"):
        return data["tree"]
    # GitHub cuts the recursive listing for very large repositories. Walk the
    # subtrees instead, so a big upstream never silently loses files.
    log(f"tree for {repo} is truncated; walking subtrees")
    tree: list[dict] = []
    queue = [sha]
    while queue:
        node = queue.pop()
        sub = gh.get(f"/repos/{repo}/git/trees/{node}?recursive=1")
        if sub.get("truncated"):
            for item in sub["tree"]:
                if item["type"] == "tree":
                    queue.append(item["sha"])
                else:
                    tree.append(item)
        else:
            tree.extend(sub["tree"])
    return tree


def first_paragraph(body: str) -> str:
    for block in re.split(r"\n\s*\n", body):
        text = " ".join(line.strip() for line in block.strip().splitlines())
        text = re.sub(r"^#+\s*", "", text)
        if len(text) > 40 and not text.startswith(("```", "|", "---")):
            return text
    return ""


def clean_description(value: str) -> str:
    text = " ".join(str(value).split())
    text = text.strip(" \"'")
    return truncate(text, 1024)


PLACEHOLDER_LICENSES = {
    "",
    "complete terms in license.txt",
    "see license",
    "see license.txt",
    "license",
}

ALLOWED_LICENSES = {
    "mit", "mit-0", "apache-2.0", "bsd-2-clause", "bsd-3-clause", "isc",
    "cc0-1.0", "cc-by-4.0", "cc-by-sa-4.0", "unlicense", "0bsd",
}


def license_allowed(name: str, fallback: str) -> tuple[bool, str]:
    """Resolve a skill license and say whether it can be redistributed."""
    text = (name or "").strip().lower()
    if text in PLACEHOLDER_LICENSES:
        text = (fallback or "").strip().lower()
    if text in PLACEHOLDER_LICENSES:
        return False, "unknown license"
    parts = [p.strip() for p in text.replace("/", " or ").split(" or ")]
    if parts and all(p in ALLOWED_LICENSES for p in parts):
        return True, ""
    return False, f"license not allowed: {name or fallback}"


MD_LINK_RE = re.compile(r"(!?\[[^\]]*\]\()([^)\s]+)(\))")


def absolutize_links(body: str, source: dict, path: str, sha: str) -> str:
    """Turn links that leave the skill folder into upstream URLs.

    Only files inside a skill folder are copied, so a relative link to a sibling
    folder would arrive broken. The upstream file at the same commit still says
    what the author meant.
    """
    folder = path.rsplit("/", 1)[0]

    def fix(match: re.Match) -> str:
        target = match.group(2)
        if target.startswith(("http://", "https://", "mailto:", "#", "//")):
            return match.group(0)
        anchor = target.split("#", 1)[1] if "#" in target else ""
        rel = posixpath.normpath(posixpath.join(folder, target.split("#", 1)[0]))
        if rel.startswith("..") or posixpath.dirname(rel) == folder:
            return match.group(0)
        url = f"https://github.com/{source['repo']}/blob/{sha}/{rel}"
        if anchor:
            url += "#" + anchor
        return f"{match.group(1)}{url}{match.group(3)}"

    return MD_LINK_RE.sub(fix, body)


def build_skill(source: dict, path: str, raw: str, sha: str, license_ok: bool):
    """Return (skill_dict, None) or (None, reason)."""
    if len(raw) > 128 * 1024:
        return None, "file too large"
    for label in scan_secrets(raw):
        return None, f"possible {label}"
    try:
        fm, body = split_frontmatter(raw)
        meta = parse_yaml(fm) if fm.strip() else {}
    except FrontmatterError as exc:
        return None, f"frontmatter: {exc}"

    upstream_name = str(meta.get("name") or "").strip()
    dir_name = path.rstrip("/").split("/")[-2]
    slug = slugify(upstream_name or dir_name)
    if not NAME_RE.match(slug):
        return None, f"invalid name {slug!r}"

    description = clean_description(meta.get("description") or "")
    if len(description) < 20:
        description = clean_description(first_paragraph(body))
    if len(description) < 20:
        return None, "missing description"

    body = body.strip("\n")
    if len(body) < 120:
        return None, "body too short"
    body = absolutize_links(body, source, path, sha)

    license_name = str(meta.get("license") or source["license"]).strip()
    if not license_ok:
        return None, "no per-skill license file"
    allowed, why = license_allowed(license_name, source["license"])
    if not allowed:
        return None, why
    if license_name.strip().lower() in PLACEHOLDER_LICENSES:
        license_name = source["license"]

    out_meta: dict = {"name": slug, "description": description, "license": license_name}
    for key in PRESERVED_KEYS:
        if key in meta and meta[key] not in (None, "", []):
            out_meta[key] = meta[key]

    tags = meta.get("tags") or meta.get("triggers") or []
    if isinstance(tags, str):
        tags = [t.strip() for t in re.split(r"[,;]", tags) if t.strip()]
    out_meta["metadata"] = {
        "origin": "upstream",
        "source": source["repo"],
        "source_path": path,
        "source_commit": sha,
        "source_url": f"https://github.com/{source['repo']}/tree/{sha}/{path.rsplit('/', 1)[0]}",
        "upstream_name": upstream_name or dir_name,
        "upstream_license": license_name,
        "attribution": source.get("attribution") or source["repo"].split("/")[0],
        "tier": source["tier"],
        "synced_at": now_iso(),
    }
    if isinstance(meta.get("category"), str) and meta["category"].strip():
        out_meta["metadata"]["upstream_category"] = meta["category"].strip()
    if isinstance(tags, list) and tags:
        out_meta["metadata"]["upstream_tags"] = ", ".join(str(t) for t in tags[:12])

    text = render_skill(out_meta, body)
    return {
        "slug": slug,
        "path": path,
        "source": source,
        "sha": sha,
        "text": text,
        "upstream_name": upstream_name or dir_name,
        "license": license_name,
        "tier": source["tier"],
        "digest": hashlib.sha256(text.encode("utf-8")).hexdigest(),
    }, None


def list_support_files(tree: list[dict], skill_path: str, source: dict) -> list[dict]:
    if not source.get("support_files"):
        return []
    prefix = skill_path.rsplit("/", 1)[0] + "/"
    picked, total = [], 0
    for node in sorted(tree, key=lambda n: n["path"]):
        p = node["path"]
        if node.get("type") != "blob" or not p.startswith(prefix) or p == skill_path:
            continue
        rel = p[len(prefix):]
        if rel.count("/") > 2:
            continue
        if Path(rel).suffix.lower() not in SUPPORT_EXTS:
            continue
        size = int(node.get("size") or 0)
        if size == 0 or size > MAX_SUPPORT_FILE:
            continue
        if len(picked) >= MAX_SUPPORT_FILES or total + size > MAX_SUPPORT_TOTAL:
            log(f"warning: {source['repo']}:{skill_path}: support files capped at {len(picked)}")
            break
        picked.append({"path": p, "rel": rel, "size": size})
        total += size
    return picked


def download_support(pool: futures.ThreadPoolExecutor, skill: dict, dest: Path) -> list[str]:
    """Fetch a skill's support files concurrently. Failures are warnings, not errors."""
    repo, sha = skill["source"]["repo"], skill["sha"]
    jobs = {}
    for item in skill["support"]:
        url = f"https://raw.githubusercontent.com/{repo}/{sha}/{item['path']}"
        jobs[pool.submit(fetch_raw, url)] = item
    written = []
    for job in futures.as_completed(jobs):
        item = jobs[job]
        try:
            payload = job.result()
        except Exception as exc:  # noqa: BLE001 - a single missing asset must not fail the run
            log(f"warning: {item['path']}: {exc}")
            continue
        target = dest / item["rel"]
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(payload)
        written.append(item["rel"])
    return sorted(written)


def prune_support(dest: Path, keep: set[str]) -> None:
    """Delete files an earlier sync wrote that the skill no longer ships."""
    for path in sorted(dest.rglob("*"), key=lambda p: len(p.parts), reverse=True):
        rel = path.relative_to(dest).as_posix()
        if path.is_file() and rel not in keep and rel not in ("SKILL.md", "SOURCE.json"):
            path.unlink()
        elif path.is_dir() and not any(path.iterdir()):
            path.rmdir()


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", action="append", default=[], help="sync only these source ids")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--refresh", action="store_true", help="re-download unchanged skills")
    ap.add_argument("--max-per-source", type=int, default=0)
    args = ap.parse_args()

    cfg = load_config()
    gh = GitHub()
    sources = [s for s in cfg["sources"] if not args.only or s["id"] in args.only]
    SKILLS_DIR.mkdir(parents=True, exist_ok=True)
    SOURCES_DIR.mkdir(parents=True, exist_ok=True)

    existing: dict[str, dict] = {}
    for src in SKILLS_DIR.glob("*/SOURCE.json"):
        data = read_json(src)
        if data:
            existing[src.parent.name] = data

    claimed: dict[str, dict] = {}
    imported: dict[str, str] = {slug: meta.get("source_id", "?") for slug, meta in existing.items()}
    priority = {s["id"]: i for i, s in enumerate(cfg["sources"])}
    keep: set[str] = set()
    duplicates: list[dict] = []
    health: list[dict] = []
    cached_total = 0
    errors = 0
    previous_lock = read_json(SOURCES_DIR / "lock.json", {}) or {}
    previous_health = {
        e["id"]: e for e in (read_json(SOURCES_DIR / "health.json", {}) or {}).get("sources", [])
    }
    previous_duplicates = (read_json(SOURCES_DIR / "duplicates.json", {}) or {}).get("duplicates", [])
    dup_by_repo: dict[str, list[dict]] = {}
    for dup in previous_duplicates:
        repo = str(dup.get("dropped", "")).split(":", 1)[0]
        dup_by_repo.setdefault(repo, []).append(dup)

    for source in sources:
        sid = source["id"]
        entry = {"id": sid, "repo": source["repo"], "status": "ok", "skills": 0,
                 "skipped": 0, "fetched": 0, "error": None, "checked_at": now_iso()}
        try:
            sha = source_commit(gh, source["repo"], source.get("ref", "HEAD"))
            tree = source_tree(gh, source["repo"], sha)
            include = re.compile(source["include"])
            exclude = re.compile(source["exclude"]) if source.get("exclude") else None
            paths = sorted(
                n["path"] for n in tree
                if n.get("type") == "blob" and include.match(n["path"])
                and not (exclude and exclude.search(n["path"]))
            )
            if args.max_per_source:
                paths = paths[: args.max_per_source]
            license_paths = {n["path"].rsplit("/", 1)[0] for n in tree
                             if re.search(r"/(LICENSE|LICENSE\.txt|LICENSE\.md)$", n["path"], re.I)}
            entry["commit"] = sha
            entry["candidates"] = len(paths)
            locked = previous_lock.get(sid) or {}
            cached = {slug for slug, meta in existing.items() if meta.get("source_id") == sid}
            expected = locked.get("skills")
            if not args.refresh and locked.get("commit") == sha and (
                    expected is None or len(cached) == expected):
                keep |= cached
                previous = previous_health.get(sid, {})
                duplicates.extend(dup_by_repo.get(source["repo"], []))
                cached_total += len(cached)
                entry.update(
                    status="cached",
                    skills=len(cached),
                    skipped=previous.get("skipped", 0),
                    candidates=previous.get("candidates", 0),
                )
                health.append(entry)
                log(f"{sid}: unchanged at {sha[:8]}, keeping {len(cached)} skills")
                continue
            if not args.refresh and locked.get("commit") == sha:
                log(f"{sid}: lock lists {expected} skills, {len(cached)} on disk - refetching")
        except Exception as exc:  # noqa: BLE001
            log(f"error: source {sid}: {exc}")
            entry.update(status="error", error=str(exc))
            # A source that could not be read has not deleted anything. Without
            # this the removal pass below treats every one of its skills as gone.
            keep |= {slug for slug, meta in existing.items() if meta.get("source_id") == sid}
            health.append(entry)
            errors += 1
            continue

        work = []
        for path in paths:
            folder = path.rsplit("/", 1)[0]
            license_ok = True
            if source.get("require_skill_license_file") and folder not in license_paths:
                license_ok = False
            work.append((path, license_ok))

        results = []
        with futures.ThreadPoolExecutor(max_workers=MAX_WORKERS) as pool:
            jobs = {}
            for path, license_ok in work:
                if not license_ok:
                    results.append((path, None, "no per-skill license file"))
                    continue
                url = f"https://raw.githubusercontent.com/{source['repo']}/{sha}/{path}"
                jobs[pool.submit(fetch_raw, url)] = path
            for job in futures.as_completed(jobs):
                path = jobs[job]
                try:
                    raw = job.result().decode("utf-8", errors="replace")
                except Exception as exc:  # noqa: BLE001
                    results.append((path, None, f"fetch: {exc}"))
                    continue
                results.append((path, raw, None))

        results.sort(key=lambda r: r[0])
        for path, raw, reason in results:
            if raw is None:
                entry["skipped"] += 1
                log(f"skip {sid}:{path}: {reason}")
                continue
            skill, reason = build_skill(source, path, raw, sha, True)
            if not skill:
                entry["skipped"] += 1
                log(f"skip {sid}:{path}: {reason}")
                continue
            slug = skill["slug"]
            if (existing.get(slug) or {}).get("origin") == "skillmesh":
                duplicates.append({
                    "slug": slug,
                    "kept": f"local:{slug}",
                    "dropped": f"{source['repo']}:{path}",
                    "same_content": False,
                })
                entry["skipped"] += 1
                continue
            owner = imported.get(slug)
            if slug in keep or (owner and priority.get(owner, len(priority)) < priority.get(sid, len(priority))):
                # a higher-priority source owns this slug; never take it over
                duplicates.append({
                    "slug": slug,
                    "kept": f"{owner or 'cached'}:{slug}",
                    "dropped": f"{source['repo']}:{path}",
                    "same_content": False,
                })
                entry["skipped"] += 1
                continue
            if slug in claimed:
                duplicates.append({
                    "slug": slug,
                    "kept": f"{claimed[slug]['source']['repo']}:{claimed[slug]['path']}",
                    "dropped": f"{source['repo']}:{path}",
                    "same_content": claimed[slug]["digest"] == skill["digest"],
                })
                entry["skipped"] += 1
                continue
            skill["support"] = list_support_files(tree, path, source)
            claimed[slug] = skill
            entry["skills"] += 1

        health.append(entry)

    # ---- write skills -------------------------------------------------
    added = updated = unchanged = 0
    support_pool = futures.ThreadPoolExecutor(max_workers=MAX_WORKERS)
    for slug in sorted(claimed):
        skill = claimed[slug]
        dest = SKILLS_DIR / slug
        prev = existing.get(slug)
        unchanged_skill = (
            not args.refresh
            and prev
            and prev.get("source") == skill["source"]["repo"]
            and prev.get("source_path") == skill["path"]
            and prev.get("source_commit") == skill["sha"]
            and (dest / "SKILL.md").exists()
        )
        if unchanged_skill:
            unchanged += 1
            continue
        same_text = (dest / "SKILL.md").exists() and (dest / "SKILL.md").read_text(encoding="utf-8") == skill["text"]
        if args.dry_run:
            log(f"would write {slug}")
            continue
        dest.mkdir(parents=True, exist_ok=True)
        if not same_text:
            write_text(dest / "SKILL.md", skill["text"])
        prune_support(dest, {item["rel"] for item in skill["support"]})
        download_support(support_pool, skill, dest)
        # A failed download keeps the copy from the previous sync, so list what is on disk.
        support_written = sorted(i["rel"] for i in skill["support"] if (dest / i["rel"]).is_file())
        write_json(dest / "SOURCE.json", {
            "id": slug,
            "origin": "upstream",
            "source_id": skill["source"]["id"],
            "source": skill["source"]["repo"],
            "source_path": skill["path"],
            "source_commit": skill["sha"],
            "source_url": f"https://github.com/{skill['source']['repo']}/tree/{skill['sha']}/{skill['path'].rsplit('/', 1)[0]}",
            "license": skill["license"],
            "attribution": skill["source"].get("attribution") or skill["source"]["repo"].split("/")[0],
            "tier": skill["tier"],
            "upstream_name": skill["upstream_name"],
            "digest": skill["digest"],
            "support_files": support_written,
            "synced_at": now_iso(),
        })
        if prev:
            updated += 1
        else:
            added += 1
    support_pool.shutdown(wait=True)

    # ---- remove skills that vanished upstream -------------------------
    removed = 0
    for slug, prev in existing.items():
        if slug in claimed or slug in keep:
            continue
        if prev.get("origin") != "upstream":
            continue
        if args.only and prev.get("source_id") not in {s["id"] for s in sources}:
            continue
        if args.dry_run:
            log(f"would remove {slug}")
            continue
        shutil.rmtree(SKILLS_DIR / slug, ignore_errors=True)
        removed += 1

    lock = read_json(SOURCES_DIR / "lock.json", {}) or {}
    for entry in health:
        if entry["status"] in ("ok", "cached"):
            lock[entry["id"]] = {
                "repo": entry["repo"],
                "commit": entry.get("commit"),
                "skills": entry["skills"],
                "synced_at": entry["checked_at"],
            }
    if not args.dry_run:
        write_json(SOURCES_DIR / "lock.json", dict(sorted(lock.items())))
        write_json(SOURCES_DIR / "health.json", {
            "checked_at": now_iso(),
            "sources": sorted(health, key=lambda e: e["id"]),
        })
        write_json(SOURCES_DIR / "duplicates.json", {
            "generated_at": now_iso(),
            "duplicates": sorted(duplicates, key=lambda d: d["slug"]),
        })

    report = {
        "added": added,
        "updated": updated,
        "unchanged": unchanged + cached_total,
        "removed": removed,
        "duplicates": len(duplicates),
        "total": len(set(claimed) | keep),
        "errors": errors,
        "source_errors": [e["id"] for e in health if e["status"] not in ("ok", "cached")],
    }
    if not args.dry_run:
        write_json(ROOT / "sync-report.json", report)
    print(json.dumps(report))
    if errors and errors == len(sources):
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

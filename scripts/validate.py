#!/usr/bin/env python3
"""Validate every skill against the Agent Skills specification plus repo rules."""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import CONFIG_DIR, NAME_RE, SKILLS_DIR, log, read_json  # noqa: E402
from skillmd import FrontmatterError, parse_yaml, split_frontmatter  # noqa: E402

SECRET_PATTERNS = [
    (re.compile(r"gh[pousr]_[A-Za-z0-9]{30,}"), "GitHub token"),
    (re.compile(r"sk-[A-Za-z0-9]{32,}"), "OpenAI-style key"),
    (re.compile(r"AKIA[0-9A-Z]{16}"), "AWS access key"),
    (re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----"), "private key"),
    (re.compile(r"xox[baprs]-[0-9A-Za-z-]{10,}"), "Slack token"),
    (re.compile(r"AIza[0-9A-Za-z_-]{35}"), "Google API key"),
]
PLACEHOLDER_RE = re.compile(r"(xxxx|example|placeholder|redacted|dummy|sample|\.\.\.|your)", re.I)
LEAD_RE = re.compile(r"(your|example|placeholder|dummy|sample)\W*$", re.I)


def _looks_like_real_key(text: str, start: int) -> bool:
    """A PEM header is only a leak if a long base64 body follows it."""
    window = text[start: start + 4000]
    body = re.sub(r"\s+", "", window.split("-----", 2)[-1])
    return bool(re.search(r"[A-Za-z0-9+/=]{120,}", body))


def _is_placeholder(text: str, start: int, end: int) -> bool:
    """Only the value itself (or the word right before it) can mark a fake key.

    Judging by the 120 characters that follow the match hid real keys written in
    the usual ``KEY=<secret>  # replace with your own token`` shape.
    """
    if PLACEHOLDER_RE.search(text[start:end]):
        return True
    return bool(LEAD_RE.search(text[max(0, start - 24): start]))


def scan_secrets(text: str) -> list[str]:
    """Return the labels of secret patterns that look real, not documentation examples."""
    found = []
    for pattern, label in SECRET_PATTERNS:
        for match in pattern.finditer(text):
            if _is_placeholder(text, match.start(), match.end()):
                continue
            if label == "private key" and not _looks_like_real_key(text, match.start()):
                continue
            found.append(label)
            break
    return found
LOCAL_PATH_RE = re.compile(r"(/Users/[A-Za-z0-9._-]+|/home/[A-Za-z0-9._-]+|[A-Za-z]:\\\\?Users\\\\?[A-Za-z0-9._-]+)")
LINK_RE = re.compile(r"\[[^\]]*\]\((?!https?://|mailto:|#)([^)\s]+)\)")
MAX_BYTES = 128 * 1024
MAX_LINES = 500
TRIGGER_RE = re.compile(r"\b(use when|use this|use for|when the user|when a user|when you|when working|"
                        r"when asked|when implementing|when building|when debugging|when reviewing|"
                        r"trigger|reach for this)\b", re.I)


def validate_skill(skill_dir: Path) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    md = skill_dir / "SKILL.md"
    if not md.exists():
        return [f"{skill_dir.name}: SKILL.md missing"], warnings
    raw = md.read_text(encoding="utf-8")
    try:
        fm, body = split_frontmatter(raw)
        meta = parse_yaml(fm) if fm.strip() else {}
    except FrontmatterError as exc:
        return [f"{skill_dir.name}: {exc}"], warnings

    name = meta.get("name")
    if not isinstance(name, str) or not name:
        errors.append(f"{skill_dir.name}: frontmatter 'name' is required")
    else:
        if not NAME_RE.match(name):
            errors.append(f"{skill_dir.name}: name {name!r} must be lowercase letters, digits and single hyphens")
        if len(name) > 64:
            errors.append(f"{skill_dir.name}: name longer than 64 characters")
        if name != skill_dir.name:
            errors.append(f"{skill_dir.name}: name {name!r} must match directory name")

    desc = meta.get("description")
    if not isinstance(desc, str) or len(desc.strip()) < 20:
        errors.append(f"{skill_dir.name}: description is required and must be at least 20 characters")
    elif len(desc) > 1024:
        errors.append(f"{skill_dir.name}: description is {len(desc)} chars (max 1024)")

    if not meta.get("license"):
        warnings.append(f"{skill_dir.name}: no license field")
    if isinstance(desc, str) and not TRIGGER_RE.search(desc):
        warnings.append(f"trigger: {skill_dir.name}: description has no trigger cue (\"Use when …\" / \"When the user …\")")

    body_text = body.strip()
    if len(body_text) < 120:
        errors.append(f"{skill_dir.name}: body is too short ({len(body_text)} chars)")
    if not re.search(r"^#{1,3}\s+\S", body_text, re.M):
        warnings.append(f"{skill_dir.name}: body has no markdown heading")

    size = md.stat().st_size
    if size > MAX_BYTES:
        errors.append(f"{skill_dir.name}: SKILL.md is {size} bytes (max {MAX_BYTES})")
    lines = raw.count("\n") + 1
    if lines > MAX_LINES:
        warnings.append(f"lines: {skill_dir.name}: SKILL.md has {lines} lines (spec recommends < {MAX_LINES})")

    for label in scan_secrets(raw):
        errors.append(f"{skill_dir.name}: possible {label} committed")

    if LOCAL_PATH_RE.search(raw):
        warnings.append(f"{skill_dir.name}: contains an absolute local path")

    source = {}
    source_file = skill_dir / "SOURCE.json"
    if source_file.exists():
        try:
            source = json.loads(source_file.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            source = {}
    has_support = bool(source.get("support_files")) or source.get("origin") == "skillmesh"
    for target in (LINK_RE.findall(body_text) if has_support else []):
        target = target.split("#", 1)[0].strip()
        if not target or target.startswith(("http", "mailto:", "//")):
            continue
        candidate = (skill_dir / target).resolve()
        try:
            candidate.relative_to(skill_dir.resolve())
        except ValueError:
            warnings.append(f"{skill_dir.name}: link escapes skill directory: {target}")
            continue
        if not candidate.exists():
            warnings.append(f"{skill_dir.name}: broken relative link: {target}")

    return errors, warnings


def validate_sources() -> list[str]:
    errors = []
    cfg = read_json(CONFIG_DIR / "sources.json", {})
    allowed = {x.lower() for x in cfg.get("policy", {}).get("allowed_licenses", [])}
    seen = set()
    for src in cfg.get("sources", []):
        for key in ("id", "repo", "license", "include", "tier"):
            if not src.get(key):
                errors.append(f"source {src.get('id', '?')}: missing '{key}'")
        if src.get("id") in seen:
            errors.append(f"source {src['id']}: duplicate id")
        seen.add(src.get("id"))
        if allowed and str(src.get("license", "")).lower() not in allowed:
            errors.append(f"source {src.get('id')}: license {src.get('license')!r} is not in the allowlist")
        if src.get("tier") not in ("core", "community", "bulk", "auto"):
            errors.append(f"source {src.get('id')}: unknown tier {src.get('tier')!r}")
    return errors


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--quiet", action="store_true")
    ap.add_argument("--json", action="store_true", help="emit a machine-readable report")
    ap.add_argument("--verbose", action="store_true", help="also list every trigger-cue warning")
    ap.add_argument("--strict", action="store_true", help="fail when a description has no trigger cue")
    args = ap.parse_args()

    all_errors = validate_sources()
    all_warnings: list[str] = []

    present = {p.name for p in SKILLS_DIR.iterdir() if p.is_dir()}
    for pin in (read_json(CONFIG_DIR / "featured.json", {}) or {}).get("skills", []):
        if pin not in present:
            all_warnings.append(f"featured: {pin}: pinned skill does not exist")
    dirs = sorted((p for p in SKILLS_DIR.iterdir() if p.is_dir() and not p.name.startswith(".")), key=lambda p: p.name)
    for d in dirs:
        errors, warnings = validate_skill(d)
        all_errors.extend(errors)
        all_warnings.extend(warnings)

    trigger = [w for w in all_warnings if w.startswith("trigger: ")]
    long_body = [w for w in all_warnings if w.startswith("lines: ")]
    listed = [w for w in all_warnings if not w.startswith(("trigger: ", "lines: "))]

    if args.json:
        print(json.dumps({"skills": len(dirs), "errors": all_errors,
                          "warnings": all_warnings, "trigger_warnings": trigger}, ensure_ascii=False))
    else:
        if args.verbose:
            for warning in trigger + long_body:
                log(f"warning: {warning.split(': ', 1)[1]}")
        for warning in listed:
            log(f"warning: {warning}")
        for error in all_errors:
            log(f"error: {error}")
        print(f"validated {len(dirs)} skills: {len(all_errors)} errors, {len(listed)} warnings"
              f" ({len(trigger)} descriptions without a trigger cue, "
              f"{len(long_body)} bodies over {MAX_LINES} lines; see --verbose)")
    if trigger and args.strict:
        return 1
    return 1 if all_errors else 0


if __name__ == "__main__":
    raise SystemExit(main())

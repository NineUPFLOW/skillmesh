#!/usr/bin/env python3
"""Generate every derived artifact: index, catalogs, README, llms.txt, site data."""
from __future__ import annotations

import argparse
import datetime as dt
import json
import math
import re
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from classify import classify, extract_tags, quality_score  # noqa: E402
from common import (  # noqa: E402
    CATALOG_DIR,
    CONFIG_DIR,
    ROOT,
    SITE_DIR,
    SKILLS_DIR,
    read_json,
    write_text,
)
from skillmd import parse_yaml, split_frontmatter  # noqa: E402

REPO = "NineUPFLOW/skillmesh"
RAW = f"https://raw.githubusercontent.com/{REPO}/main"
BLOB = f"https://github.com/{REPO}/blob/main"
TREE = f"https://github.com/{REPO}/tree/main"
DEFAULT_PAGES = "https://nineupflow.github.io/skillmesh"


def pages_url() -> str:
    """Custom domain from config/domain.txt wins; the GitHub Pages URL is the default."""
    custom = CONFIG_DIR / "domain.txt"
    if custom.exists():
        lines = custom.read_text(encoding="utf-8").splitlines()
        host = lines[0].strip() if lines else ""
        if host:
            return f"https://{host}"
    return DEFAULT_PAGES


PAGES = pages_url()


GEN = "1970-01-01T00:00:00Z"
RU_CACHE = CONFIG_DIR.parent / "i18n" / "ru.json"


def load_translations(lang: str = "ru") -> dict[str, str]:
    data = read_json(RU_CACHE, {}) or {}
    entries = data.get("entries") or {}
    return {slug: row.get("text", "") for slug, row in entries.items() if isinstance(row, dict)}


def clip(text: str, limit: int) -> str:
    text = " ".join(text.split())
    if len(text) <= limit:
        return md_escape(text)
    return md_escape(text[: limit - 1].rsplit(" ", 1)[0]) + "…"


def md_escape(text: str) -> str:
    return text.replace("|", "\\|").replace("\n", " ").strip()


def load_skills() -> list[dict]:
    cfg = read_json(CONFIG_DIR / "categories.json")
    cat_titles = {c["slug"]: c for c in cfg["categories"]}
    skills = []
    for skill_dir in sorted((p for p in SKILLS_DIR.iterdir() if p.is_dir() and not p.name.startswith(".")), key=lambda p: p.name):
        md = skill_dir / "SKILL.md"
        if not md.exists():
            continue
        fm, body = split_frontmatter(md.read_text(encoding="utf-8"))
        meta = parse_yaml(fm)
        source = read_json(skill_dir / "SOURCE.json", {}) or {}
        name = str(meta.get("name") or skill_dir.name)
        description = " ".join(str(meta.get("description") or "").split())
        license_name = str(meta.get("license") or source.get("license") or "").strip()
        upstream_tags = []
        raw_tags = meta.get("metadata", {}).get("upstream_tags") if isinstance(meta.get("metadata"), dict) else None
        if raw_tags:
            upstream_tags = [t.strip() for t in str(raw_tags).split(",") if t.strip()]
        if not upstream_tags:
            for key in ("tags", "triggers"):
                value = meta.get(key)
                if isinstance(value, list):
                    upstream_tags.extend(str(v) for v in value)
                elif isinstance(value, str):
                    upstream_tags.extend(v.strip() for v in value.split(","))
        upstream_category = None
        meta_block = meta.get("metadata") if isinstance(meta.get("metadata"), dict) else {}
        upstream_category = meta_block.get("upstream_category") or meta.get("category")
        # Sort by parts (case-sensitive), as PosixPath does on CI; WindowsPath ignores case.
        files = ["SKILL.md"] + [
            "/".join(parts)
            for parts in sorted(p.relative_to(skill_dir).parts for p in skill_dir.rglob("*") if p.is_file())
            if parts[-1] not in ("SKILL.md", "SOURCE.json")
        ]
        tier = source.get("tier") or meta_block.get("tier") or "community"
        skill = {
            "name": name,
            "description": description,
            "body": body,
            "license": license_name,
            "tier": tier,
            "origin": source.get("origin", "upstream"),
            "source": source.get("source", ""),
            "source_url": source.get("source_url", ""),
            "source_path": source.get("source_path", ""),
            "source_commit": source.get("source_commit", ""),
            "attribution": source.get("attribution", ""),
            "files": files,
            "updated": (source.get("synced_at") or "")[:10],
            "risk": str(meta.get("risk") or "unknown"),
        }
        skill["category"] = classify(name, description, upstream_tags, upstream_category)
        skill["tags"] = extract_tags(name, description, upstream_tags)
        skill["quality"] = quality_score(skill)
        if skill["category"] not in cat_titles:
            skill["category"] = cfg.get("default", "productivity")
        skills.append(skill)
    return skills


STOPWORDS = {
    "the", "and", "for", "with", "when", "use", "using", "this", "that", "you", "your",
    "from", "into", "their", "they", "them", "are", "was", "were", "will", "can", "not",
    "any", "all", "but", "has", "have", "its", "our", "out", "how", "who", "why", "via",
    "than", "then", "there", "these", "those", "which", "while", "also", "such", "each",
    "should", "would", "could", "must", "may", "might", "does", "did", "doing", "been",
}


def _tokens(text: str) -> set[str]:
    return {w for w in re.findall(r"[a-z0-9]+", text.lower())
            if len(w) >= 3 and w not in STOPWORDS}


def compute_related(skills: list[dict], limit: int = 3) -> dict[str, list[str]]:
    """Neighbours by shared tags, same category and description overlap.

    Tag weight falls with how common the tag is, so `python` counts for less than
    `pgvector`. Candidates come from quality-capped buckets to stay fast.
    """
    generic = {"skill", "skills", "user", "users", "implement", "implementing", "encounter",
               "encountering", "use", "using", "used", "help", "based", "ensure", "add"}
    ranked = sorted(skills, key=lambda s: (-s["quality"], s["name"]))
    by_tag: dict[str, list[str]] = {}
    for skill in ranked:
        for tag in skill["tags"]:
            bucket = by_tag.setdefault(tag, [])
            if len(bucket) < 60:
                bucket.append(skill["name"])
    by_cat: dict[str, list[str]] = {}
    for skill in ranked:
        bucket = by_cat.setdefault(skill["category"], [])
        if len(bucket) < 80:
            bucket.append(skill["name"])

    weight = {tag: max(0.6, 3.0 - 0.75 * math.log10(max(1, len(names))))
              for tag, names in by_tag.items()}
    tokens = {s["name"]: _tokens(s["description"]) for s in skills}
    quality = {s["name"]: s["quality"] for s in skills}
    related: dict[str, list[str]] = {}

    for skill in skills:
        name = skill["name"]
        score: dict[str, float] = {}
        for tag in skill["tags"]:
            if tag in generic:
                continue
            for other in by_tag.get(tag, []):
                if other != name:
                    score[other] = score.get(other, 0) + weight[tag]
        for other in by_cat.get(skill["category"], []):
            if other != name:
                score[other] = score.get(other, 0) + 1.5
        mine = tokens[name]
        if mine:
            for other in list(score):
                theirs = tokens.get(other) or set()
                if theirs:
                    score[other] += 6 * len(mine & theirs) / len(mine | theirs)
        best = sorted(score.items(), key=lambda kv: (-kv[1], -quality.get(kv[0], 0), kv[0]))
        related[name] = [n for n, value in best[:limit] if value >= 3.0]

    return related


def _xml(text: str) -> str:
    return (text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))


def _category_graph(skills: list[dict], related: dict[str, list[str]]) -> tuple[list[str], list[tuple[str, str, float]], dict[str, int]]:
    cats = sorted({s["category"] for s in skills})
    category = {s["name"]: s["category"] for s in skills}
    weight: dict[tuple[str, str], float] = {}
    for name, neighbours in related.items():
        source = category[name]
        for other in neighbours:
            target = category[other]
            if source == target:
                continue
            key = tuple(sorted((source, target)))
            weight[key] = weight.get(key, 0) + 1
    counts = {c: sum(1 for s in skills if s["category"] == c) for c in cats}
    edges = [(a, b, w) for (a, b), w in sorted(weight.items(), key=lambda kv: -kv[1])][:70]
    return cats, edges, counts


def render_figures(name: str, stats: dict) -> str:
    tpl = (CONFIG_DIR / f"{name}.svg.template").read_text(encoding="utf-8")
    return (tpl.replace("{{TOTAL}}", f"{stats['skills']:,}")
               .replace("{{CATS}}", str(stats["categories"]))
               .replace("{{SOURCES}}", str(stats["sources"]))
               .replace("{{DATE}}", stats["generated_at"][:10]))


def render_graph(skills: list[dict], cfg: dict, related: dict[str, list[str]], hubs: int = 12) -> str:
    """Radial map of the most connected categories, sized by skill count."""
    nodes, edges, counts = _category_graph(skills, related)
    degree: dict[str, float] = {c: 0.0 for c in nodes}
    for a, b, w in edges:
        degree[a] += w
        degree[b] += w
    top = sorted(nodes, key=lambda c: (-degree[c], c))[:hubs]
    keep = set(top)
    links = [(a, b, w) for a, b, w in edges if a in keep and b in keep][:30]

    width, height = 1200, 640
    cx, cy, radius = width / 2, 322, 215
    titles = {c["slug"]: c["title"] for c in cfg["categories"]}
    heaviest = max((w for _, _, w in links), default=1)
    biggest = max(counts[c] for c in top)

    spots = {}
    for i, name in enumerate(top):
        angle = -math.pi / 2 + i * 2 * math.pi / len(top)
        spots[name] = (cx + radius * math.cos(angle), cy + radius * math.sin(angle), math.cos(angle))

    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" '
        f'role="img" aria-label="Map of the {len(top)} most connected categories, sized by skill count">',
        f'  <rect width="{width}" height="{height}" rx="4" fill="#0d0f0c"/>',
        '  <text x="28" y="34" font-family="ui-monospace, Menlo, monospace" font-size="11" fill="#6f766a" '
        f'letter-spacing="2">CATEGORY MAP · THE {len(top)} BEST-CONNECTED CATEGORIES</text>',
        '  <text x="28" y="54" font-family="ui-monospace, Menlo, monospace" font-size="10" fill="#4d5348">'
        'EDGES ARE COMPUTED NEIGHBOUR LINKS · NODE AREA IS SKILL COUNT</text>',
        '  <g stroke="#c6f24e" stroke-linecap="round" fill="none">',
    ]
    for a, b, w in links:
        (x1, y1, _), (x2, y2, _) = spots[a], spots[b]
        bend = 0.18
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        qx, qy = mx + (cy - my) * bend * 0.9, my + (cx - mx) * bend * 0.9
        share = w / heaviest
        parts.append(f'    <path d="M{x1:.1f} {y1:.1f} Q{qx:.1f} {qy:.1f} {x2:.1f} {y2:.1f}" '
                     f'stroke-opacity="{0.10 + 0.40 * share:.2f}" stroke-width="{0.6 + 1.8 * share:.2f}"/>')
    parts.append('  </g>')

    for name in top:
        x, y, _ = spots[name]
        r = 8 + 20 * math.sqrt(counts[name] / biggest)
        parts.append(f'  <circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="#12160f" stroke="#c6f24e" '
                     f'stroke-opacity="0.85" stroke-width="1.5"/>')
        parts.append(f'  <circle cx="{x:.1f}" cy="{y:.1f}" r="{max(2.0, r - 7):.1f}" fill="#c6f24e" '
                     f'fill-opacity="0.10"/>')
        label = titles.get(name, name)
        if len(label) > 24:
            label = label[:23].rstrip() + "…"
        anchor = "start" if spots[name][2] >= 0 else "end"
        dx = (r + 14) if anchor == "start" else -(r + 14)
        parts.append(f'  <text x="{x + dx:.1f}" y="{y + 4:.1f}" text-anchor="{anchor}" '
                     f'font-family="ui-monospace, Menlo, monospace" font-size="11" fill="#a4ab98">'
                     f'{_xml(label)}<tspan fill="#5f665a" dx="6">{counts[name]}</tspan></text>')

    parts.append('</svg>')
    return "\n".join(parts) + "\n"


def catalog_version(cfg: dict, skills: list[dict]) -> str:
    return f"1.{len(cfg['categories'])}.{len(skills)}"


def render_plugin(cfg: dict, version: str, codex: bool) -> str:
    payload = {
        "name": "skillmesh",
        "description": "Open, auto-synced catalog of AI agent skills with per-skill provenance",
        "version": version,
        "author": {"name": "NineUPFLOW"},
        "homepage": PAGES,
        "repository": f"https://github.com/{REPO}",
        "license": "MIT",
        "skills": "./skills/" if codex else "./skills",
    }
    return json.dumps(payload, ensure_ascii=False, indent=2) + "\n"


def entry(skill: dict, related: dict[str, list[str]] | None = None) -> dict:
    name = skill["name"]
    return {
        "name": name,
        "description": skill["description"],
        "category": skill["category"],
        "tags": skill["tags"],
        "tier": skill["tier"],
        "quality": skill["quality"],
        "license": skill["license"],
        "risk": skill["risk"],
        "origin": skill["origin"],
        "source": skill["source"],
        "source_url": skill["source_url"],
        "path": f"skills/{name}/SKILL.md",
        "raw_url": f"{RAW}/skills/{name}/SKILL.md",
        "repo_url": f"{TREE}/skills/{name}",
        "files": skill["files"],
        "updated": skill["updated"],
        "related": (related or {}).get(name, []),
    }


def license_cell(counts: dict[str, int], keep: int = 2) -> str:
    ranked = sorted(counts.items(), key=lambda kv: -kv[1])
    shown = ", ".join(name for name, _ in ranked[:keep])
    rest = len(ranked) - keep
    return f"{shown} +{rest}" if rest > 0 else shown


def bar(value: int, peak: int, width: int = 14) -> str:
    filled = max(1, round(value / peak * width)) if peak else 0
    return "█" * filled + "░" * (width - filled)


def render_readme(skills: list[dict], stats: dict, cfg: dict, featured: list[dict], lang: str = "en") -> str:
    name = "README.template.md" if lang == "en" else f"README.{lang}.template.md"
    tpl = (CONFIG_DIR / name).read_text(encoding="utf-8")
    cats = {c["slug"]: c for c in cfg["categories"]}

    def tr(cat: dict, field: str) -> str:
        if lang == "en":
            return cat[field]
        return cat.get(f"{field}_{lang}") or cat[field]
    counts: dict[str, int] = {}
    for s in skills:
        counts[s["category"]] = counts.get(s["category"], 0) + 1

    translated = load_translations(lang) if lang != "en" else {}

    def desc(skill: dict) -> str:
        return translated.get(skill["name"]) or skill["description"]

    peak = max(counts.values()) if counts else 0
    cat_rows = []
    for slug, cat in sorted(cats.items(), key=lambda kv: -counts.get(kv[0], 0)):
        if not counts.get(slug):
            continue
        cat_rows.append(
            f"| {cat['emoji']} [{tr(cat, 'title')}](catalog/{slug}.md) | `{bar(counts[slug], peak)}` {counts[slug]} "
            f"| {tr(cat, 'blurb')} |"
        )

    feat_rows = []
    for s in featured:
        feat_rows.append(
            f"| [`{s['name']}`](skills/{s['name']}/SKILL.md) | {clip(desc(s), 120)} | "
            f"{cats[s['category']]['emoji']} {tr(cats[s['category']], 'title')} |"
        )

    recent = sorted(skills, key=lambda s: (s["updated"], s["quality"]), reverse=True)[:12]
    new_rows = [
        f"| [`{s['name']}`](skills/{s['name']}/SKILL.md) | {clip(desc(s), 110)} | {s['updated'] or '—'} |"
        for s in recent
    ]

    sources: dict[str, dict] = {}
    for s in skills:
        if not s["source"]:
            continue
        row = sources.setdefault(s["source"], {"count": 0, "license": {}, "tier": s["tier"]})
        row["count"] += 1
        name = s["license"] or "—"
        row["license"][name] = row["license"].get(name, 0) + 1
    src_peak = max((r["count"] for r in sources.values()), default=0)
    src_rows = []
    for repo, row in sorted(sources.items(), key=lambda kv: -kv[1]["count"]):
        src_rows.append(
            f"| [{repo}](https://github.com/{repo}) | `{bar(row['count'], src_peak, 10)}` {row['count']} "
            f"| {license_cell(row['license'])} |"
        )

    values = {
        "STATS": stats,
        "CATEGORY_TABLE": "\n".join(cat_rows),
        "FEATURED_TABLE": "\n".join(feat_rows),
        "NEW_TABLE": "\n".join(new_rows),
        "SOURCE_TABLE": "\n".join(src_rows),
        "TOTAL": f"{len(skills):,}",
        "SOURCES": str(len(sources)),
        "CATEGORIES": str(len(counts)),
        "UPDATED": GEN[:10],
        "REPO": REPO,
        "PAGES": PAGES,
        "VERSION": catalog_version(cfg, skills),
    }
    for key, value in values.items():
        tpl = tpl.replace("{{" + key + "}}", str(value))
    return tpl


def render_catalog(slug: str, cat: dict, skills: list[dict]) -> str:
    lines = [
        f"# {cat['emoji']} {cat['title']}",
        "",
        f"> {cat['blurb']}",
        "",
        f"[Back to the catalog](../README.md) · {len(skills)} skills",
        "",
        "| Skill | What it does | Tier | Quality | License |",
        "| --- | --- | --- | --- | --- |",
    ]
    for s in sorted(skills, key=lambda x: (-x["quality"], x["name"])):
        lines.append(
            f"| [`{s['name']}`](../skills/{s['name']}/SKILL.md) | {md_escape(s['description'][:180])} "
            f"| {s['tier']} | {s['quality']} | {s['license'] or '—'} |"
        )
    lines += [
        "",
        "```bash",
        f"curl -sL {RAW}/skills/<name>/SKILL.md",
        "```",
        "",
    ]
    return "\n".join(lines)


def render_llms(skills: list[dict], cfg: dict) -> str:
    counts: dict[str, int] = {}
    for s in skills:
        counts[s["category"]] = counts.get(s["category"], 0) + 1
    lines = [
        "# skillmesh",
        "",
        "> An open, machine-first catalog of AI agent skills (SKILL.md). Every skill is a",
        "> folder with YAML frontmatter and instructions, ready to be dropped into any agent",
        "> that supports the Agent Skills format. Auto-synced from permissively licensed",
        "> upstream repositories and validated on every commit.",
        "",
        "Machine entry points:",
        f"- Full index (JSON): {RAW}/index.json",
        f"- Streaming index (JSONL): {RAW}/skills.jsonl",
        f"- Repository: https://github.com/{REPO}",
        f"- Web search: {PAGES}",
        "",
        "## How to use",
        "",
        "1. Read `index.json` and filter by `category`, `tags`, `tier` or `quality`.",
        "2. Fetch `raw_url` for the skill you need and follow its instructions.",
        "3. Copy the folder into `.agents/skills/`, `.claude/skills/` or your agent's skill directory.",
        "",
        "## Categories",
        "",
    ]
    for cat in cfg["categories"]:
        if counts.get(cat["slug"]):
            lines.append(f"- [{cat['title']}]({RAW}/catalog/{cat['slug']}.md): {counts[cat['slug']]} skills — {cat['blurb']}")
    lines += ["", "## Featured skills", ""]
    for s in sorted(skills, key=lambda x: -x["quality"])[:60]:
        lines.append(f"- [{s['name']}]({RAW}/skills/{s['name']}/SKILL.md): {s['description']}")
    return "\n".join(lines) + "\n"


def render_site_data(skills: list[dict], cfg: dict, stats: dict,
                     related: dict[str, list[str]]) -> str:
    cats = [
        {
            "slug": c["slug"],
            "title": c["title"],
            "title_ru": c.get("title_ru", c["title"]),
            "emoji": c["emoji"],
            "blurb": c["blurb"],
            "blurb_ru": c.get("blurb_ru", c["blurb"]),
        }
        for c in cfg["categories"]
    ]
    payload = {
        "generated_at": GEN,
        "repo": REPO,
        "count": len(skills),
        "stats": stats,
        "categories": cats,
        "skills": [
            {
                "n": s["name"],
                "d": s["description"],
                "c": s["category"],
                "t": s["tags"],
                "q": s["quality"],
                "l": s["license"],
                "ti": s["tier"],
                "u": s["updated"],
                "r": related.get(s["name"], []),
            }
            for s in sorted(skills, key=lambda x: (-x["quality"], x["name"]))
        ],
    }
    return json.dumps(payload, ensure_ascii=False, separators=(",", ":"))


def render_feed(skills: list[dict]) -> str:
    now = dt.datetime.strptime(GEN, "%Y-%m-%dT%H:%M:%SZ").strftime("%a, %d %b %Y %H:%M:%S +0000")
    recent = sorted(skills, key=lambda s: (s["updated"], s["quality"]), reverse=True)[:30]
    items = []
    for s in recent:
        url = f"{TREE}/skills/{s['name']}"
        items.append(
            "    <item>\n"
            f"      <title>{s['name']}</title>\n"
            f"      <link>{url}</link>\n"
            f"      <guid>{url}</guid>\n"
            f"      <description>{s['description'].replace('&', '&amp;').replace('<', '&lt;')}</description>\n"
            "    </item>"
        )
    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<rss version="2.0">\n  <channel>\n'
        "    <title>skillmesh — new agent skills</title>\n"
        f"    <link>https://github.com/{REPO}</link>\n"
        "    <description>Freshly synced skills from the skillmesh catalog.</description>\n"
        f"    <lastBuildDate>{now}</lastBuildDate>\n"
        + "\n".join(items)
        + "\n  </channel>\n</rss>\n"
    )


def render_notices(skills: list[dict]) -> str:
    groups: dict[str, dict] = {}
    for s in skills:
        if s["origin"] == "skillmesh" or not s["source"]:
            continue
        row = groups.setdefault(s["source"], {"count": 0, "licenses": set(), "attribution": set()})
        row["count"] += 1
        row["licenses"].add(s["license"] or "unknown")
        if s["attribution"]:
            row["attribution"].add(s["attribution"])
    lines = [
        "# Third-party notices",
        "",
        "skillmesh redistributes skills from the repositories below. Each skill keeps its",
        "original license in `skills/<name>/SOURCE.json` and in its upstream folder. The",
        "catalog tooling, the site and the skills marked `origin: skillmesh` are MIT licensed.",
        "",
        "| Upstream repository | Skills | License | Attribution |",
        "| --- | ---: | --- | --- |",
    ]
    for repo, row in sorted(groups.items(), key=lambda kv: -kv[1]["count"]):
        lines.append(
            f"| [{repo}](https://github.com/{repo}) | {row['count']} | "
            f"{', '.join(sorted(row['licenses']))} | {', '.join(sorted(row['attribution']))} |"
        )
    lines += [
        "",
        "## Removing content",
        "",
        "If you own a repository listed above and want a skill removed, open an issue with",
        "the repository and skill name. Removals are applied by deleting the source from",
        "`config/sources.json`, which the next sync respects.",
        "",
    ]
    return "\n".join(lines)


def render_marketplace(skills: list[dict], cfg: dict, version: str) -> str:
    payload = {
        "name": "skillmesh",
        "owner": {"name": "NineUPFLOW", "url": f"https://github.com/{REPO}"},
        "metadata": {
            "description": "Open, auto-synced catalog of AI agent skills",
            "version": version,
            "repository": f"https://github.com/{REPO}",
        },
        "plugins": [{
            "name": "skillmesh",
            "description": (f"{len(skills):,} skills across {len(cfg['categories'])} categories: "
                            "engineering, security, data, marketing, design, operations and more. "
                            "Synced nightly from public repositories with per-skill provenance."),
            "source": "./",
            "strict": False,
        }],
    }
    return json.dumps(payload, ensure_ascii=False, indent=2) + "\n"


def compute_stats(skills: list[dict], previous: dict) -> dict:
    def count(key):
        out: dict[str, int] = {}
        for s in skills:
            value = s.get(key) or "unknown"
            out[value] = out.get(value, 0) + 1
        return dict(sorted(out.items(), key=lambda kv: -kv[1]))

    stats = {
        "generated_at": GEN,
        "skills": len(skills),
        "categories": len({s["category"] for s in skills}),
        "sources": len({s["source"] for s in skills if s["source"]}),
        "by_tier": count("tier"),
        "by_category": count("category"),
        "by_license": count("license"),
        "by_source": count("source"),
        "total_skill_bytes": sum(len(s["body"]) for s in skills),
    }
    if previous.get("github"):
        stats["github"] = previous["github"]
    return stats


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true", help="fail if generated files are stale")
    args = ap.parse_args()

    global GEN
    cfg = read_json(CONFIG_DIR / "categories.json")
    skills = load_skills()
    dates = sorted(s["updated"] for s in skills if s["updated"])
    GEN = (dates[-1] + "T00:00:00Z") if dates else "1970-01-01T00:00:00Z"
    if not skills:
        print("no skills found", file=sys.stderr)
        return 1
    cats = {c["slug"]: c for c in cfg["categories"]}

    previous_stats = read_json(ROOT / "stats.json", {}) or {}
    stats = compute_stats(skills, previous_stats)

    pinned = read_json(CONFIG_DIR / "featured.json", {}) or {}
    by_name = {s["name"]: s for s in skills}
    featured = [by_name[n] for n in pinned.get("skills", []) if n in by_name]
    if len(featured) < 12:
        chosen = {s["name"] for s in featured}
        extra = [s for s in sorted(skills, key=lambda x: (-x["quality"], x["name"]))
                 if s["tier"] == "core" and s["name"] not in chosen]
        featured += extra[: 12 - len(featured)]

    related = compute_related(skills)
    version = catalog_version(cfg, skills)
    stats["version"] = version
    outputs: dict[Path, str] = {}
    entries = [entry(s, related) for s in skills]
    outputs[ROOT / "index.json"] = json.dumps({
        "generated_at": stats["generated_at"],
        "repo": f"https://github.com/{REPO}",
        "count": len(entries),
        "categories": [{"slug": c["slug"], "title": c["title"], "emoji": c["emoji"], "blurb": c["blurb"]} for c in cfg["categories"]],
        "skills": entries,
    }, ensure_ascii=False, indent=2) + "\n"
    outputs[ROOT / "skills.jsonl"] = "".join(json.dumps(e, ensure_ascii=False) + "\n" for e in entries)
    outputs[ROOT / "README.md"] = render_readme(skills, stats, cfg, featured, "en")
    outputs[ROOT / "README.ru.md"] = render_readme(skills, stats, cfg, featured, "ru")
    outputs[ROOT / "llms.txt"] = render_llms(skills, cfg)
    outputs[ROOT / "feed.xml"] = render_feed(skills)
    outputs[ROOT / "THIRD_PARTY_NOTICES.md"] = render_notices(skills)
    outputs[ROOT / "stats.json"] = json.dumps(stats, ensure_ascii=False, indent=2) + "\n"
    outputs[ROOT / "assets" / "graph.svg"] = render_graph(skills, cfg, related)
    outputs[ROOT / "assets" / "banner.svg"] = render_figures("banner", stats)
    outputs[ROOT / "assets" / "preview.svg"] = render_figures("preview", stats)
    outputs[ROOT / ".claude-plugin" / "marketplace.json"] = render_marketplace(skills, cfg, version)
    outputs[ROOT / ".claude-plugin" / "plugin.json"] = render_plugin(cfg, version, codex=False)
    outputs[ROOT / ".codex-plugin" / "plugin.json"] = render_plugin(cfg, version, codex=True)
    outputs[SITE_DIR / "data.json"] = render_site_data(skills, cfg, stats, related)
    ru = load_translations("ru")
    outputs[SITE_DIR / "data.ru.json"] = json.dumps({
        "generated_at": GEN,
        "count": len(ru),
        "skills": {s["name"]: ru[s["name"]] for s in skills if ru.get(s["name"])},
    }, ensure_ascii=False, separators=(",", ":")) + "\n"
    outputs[SITE_DIR / "sitemap.xml"] = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        f"  <url><loc>{PAGES}/</loc></url>\n"
        "</urlset>\n"
    )
    outputs[SITE_DIR / "robots.txt"] = f"User-agent: *\nAllow: /\nSitemap: {PAGES}/sitemap.xml\n"
    cname = SITE_DIR / "CNAME"
    if PAGES != DEFAULT_PAGES:
        outputs[cname] = PAGES.removeprefix("https://") + "\n"
    outputs[SITE_DIR / "logo.svg"] = (ROOT / "assets" / "logo.svg").read_text(encoding="utf-8")

    by_cat: dict[str, list[dict]] = {}
    for s in skills:
        by_cat.setdefault(s["category"], []).append(s)
    for slug, cat in cats.items():
        if by_cat.get(slug):
            outputs[CATALOG_DIR / f"{slug}.md"] = render_catalog(slug, cat, by_cat[slug])

    stale: list[str] = []
    for path in sorted(CATALOG_DIR.glob("*.md")):
        if path in outputs:
            continue
        if args.check:
            stale.append(str(path.relative_to(ROOT)))
        else:
            path.unlink()

    social = SITE_DIR / "social.png"
    if args.check:
        if not social.exists() or social.read_bytes() != (ROOT / "assets" / "social.png").read_bytes():
            stale.append(str(social.relative_to(ROOT)))
    else:
        shutil.copyfile(ROOT / "assets" / "social.png", social)
    if PAGES == DEFAULT_PAGES and cname.exists():
        if args.check:
            stale.append(str(cname.relative_to(ROOT)))
        else:
            cname.unlink()

    for path, content in outputs.items():
        if args.check:
            current = path.read_text(encoding="utf-8") if path.exists() else None
            if current != content:
                stale.append(str(path.relative_to(ROOT)))
        else:
            write_text(path, content)

    if args.check:
        if stale:
            print("stale generated files:\n  " + "\n  ".join(stale), file=sys.stderr)
            return 1
        print(f"generated files are up to date ({len(outputs)} files)")
        return 0

    print(json.dumps({"skills": len(skills), "categories": len(by_cat), "files": len(outputs)}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

"""Category, tag and quality scoring for skills."""
from __future__ import annotations

import re
from functools import lru_cache

from common import CONFIG_DIR, read_json

STOPWORDS = {
    "the", "and", "for", "with", "that", "this", "from", "your", "you", "use",
    "when", "into", "any", "all", "not", "are", "was", "will", "can", "has",
    "have", "its", "their", "them", "they", "than", "then", "also", "such",
    "skill", "skills", "agent", "agents", "task", "tasks", "work", "working",
    "project", "projects", "code", "file", "files", "using", "used", "make",
    "makes", "need", "needs", "help", "helps", "should", "must", "may", "more",
    "most", "other", "some", "what", "which", "how", "who", "why", "where",
    "about", "over", "under", "between", "within", "without", "through",
    "run", "runs", "set", "get", "new", "one", "two", "way", "well", "like",
    "master", "building", "build", "builds", "applications", "application",
    "comprehensive", "production", "including", "includes", "ensure", "ensures",
    "provides", "provide", "based", "various", "across", "every", "each",
    "both", "only", "just", "very", "simple", "easily", "quickly", "correctly",
    "properly", "proper", "common", "multiple", "specific", "different",
    "whenever", "wants", "want", "anything", "something", "everything",
    "before", "after", "adding", "instead", "within", "around",
}


@lru_cache(maxsize=1)
def _cfg() -> dict:
    return read_json(CONFIG_DIR / "categories.json")


@lru_cache(maxsize=1)
def _alias_map(cfg_key: int) -> dict[str, str]:
    cfg = _cfg()
    out = {}
    for cat in cfg["categories"]:
        out[cat["slug"]] = cat["slug"]
        for alias in cat.get("aliases", []):
            out[alias.lower()] = cat["slug"]
    return out


@lru_cache(maxsize=None)
def _kw_pattern(keyword: str) -> re.Pattern:
    escaped = "[ -]?".join(re.escape(part) for part in keyword.split("-"))
    return re.compile(rf"(?<![a-z0-9]){escaped}(?![a-z0-9])", re.I)


def classify(name: str, description: str, tags: list[str], upstream_category: str | None = None) -> str:
    cfg = _cfg()
    aliases = _alias_map(id(cfg))
    if upstream_category:
        key = upstream_category.strip().lower().replace("_", "-").replace(" ", "-")
        if key in aliases:
            return aliases[key]
    haystacks = [
        (name.replace("-", " "), 6.0),
        (" ".join(tags).replace("-", " "), 3.0),
        (description, 1.5),
    ]
    best, best_score = cfg.get("default", "productivity"), 0.0
    for cat in cfg["categories"]:
        score = 0.0
        for keyword in cat["keywords"]:
            pattern = _kw_pattern(keyword)
            for text, weight in haystacks:
                hits = len(pattern.findall(text))
                if hits:
                    score += weight * min(hits, 3)
        if score > best_score:
            best, best_score = cat["slug"], score
    return best if best_score >= 1.4 else cfg.get("default", "productivity")


def extract_tags(name: str, description: str, extra: list[str] | None = None) -> list[str]:
    cfg = _cfg()
    text = f"{name.replace('-', ' ')} {description}"
    found: list[str] = []
    seen: set[str] = set()
    for token in (extra or []):
        token = str(token).strip().lower()
        if token and token not in seen and len(token) <= 32:
            seen.add(token)
            found.append(token)
    for cat in cfg["categories"]:
        for keyword in cat["keywords"]:
            if keyword in seen or len(found) >= 10:
                continue
            if _kw_pattern(keyword).search(text):
                seen.add(keyword)
                found.append(keyword)
    for word in re.findall(r"[a-z][a-z0-9+.#-]{2,}", text.lower()):
        word = word.strip("-.")
        if len(found) >= 10:
            break
        if word in STOPWORDS or word in seen or len(word) > 24:
            continue
        seen.add(word)
        found.append(word)
    return found[:10]


def quality_score(skill: dict) -> int:
    desc = skill["description"]
    body = skill["body"]
    score = 0
    if 20 <= len(desc) <= 1024:
        score += 15
    elif desc:
        score += 5
    if re.search(r"\b(use (this|when|for)|when to use|trigger|use it when)\b", desc, re.I):
        score += 10
    n = len(body)
    if 400 <= n <= 30000:
        score += 15
    elif n >= 200:
        score += 8
    headings = len(re.findall(r"^#{2,4}\s+\S", body, re.M))
    score += min(headings, 6)
    fences = len(re.findall(r"^```", body, re.M)) // 2
    score += min(fences, 4) * 2
    if re.search(r"^#{2,3}\s+(example|examples|usage|quick ?start)", body, re.I | re.M):
        score += 5
    if skill.get("files") and len(skill["files"]) > 1:
        score += 8
    if skill.get("license"):
        score += 6
    score += {"core": 20, "community": 10, "bulk": 0}.get(skill.get("tier", "bulk"), 0)
    if 3 <= len(skill["name"]) <= 40:
        score += 5
    return max(0, min(100, score))

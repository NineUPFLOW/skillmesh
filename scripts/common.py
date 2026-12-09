"""Shared helpers for the skillmesh toolchain."""
from __future__ import annotations

import gzip
import hashlib
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS_DIR = ROOT / "skills"
CATALOG_DIR = ROOT / "catalog"
CONFIG_DIR = ROOT / "config"
SOURCES_DIR = ROOT / "sources"
SITE_DIR = ROOT / "site"

NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


def log(msg: str) -> None:
    print(msg, file=sys.stderr, flush=True)


def now_iso() -> str:
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())


def read_json(path: Path, default=None):
    if not path.exists():
        return default
    return json.loads(path.read_text(encoding="utf-8"))


def write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(text, encoding="utf-8", newline="\n")  # same bytes on every OS
    tmp.replace(path)


def write_json(path: Path, data) -> None:
    write_text(path, json.dumps(data, ensure_ascii=False, indent=2, sort_keys=False) + "\n")


def slugify(value: str, fallback: str = "skill") -> str:
    s = value.strip().lower()
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    s = re.sub(r"-{2,}", "-", s)
    if len(s) > 64:
        s = s[:64].rstrip("-")
    return s or fallback


def short_hash(text: str, length: int = 12) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:length]


class GitHub:
    """Tiny GitHub REST client with retries and rate-limit awareness."""

    def __init__(self, token: str | None = None):
        self.token = token or os.environ.get("GITHUB_TOKEN") or os.environ.get("TOKEN")
        self.base = "https://api.github.com"
        self._cache: dict[str, object] = {}

    def get(self, path: str, raw: bool = False, retries: int = 4):
        url = path if path.startswith("http") else self.base + path
        if url in self._cache:
            return self._cache[url]
        headers = {
            "User-Agent": "skillmesh-sync/1.0 (+https://github.com/NineUPFLOW/skillmesh)",
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28",
        }
        if self.token:
            headers["Authorization"] = f"Bearer {self.token}"
        last = None
        for attempt in range(retries):
            req = urllib.request.Request(url, headers=headers)
            try:
                with urllib.request.urlopen(req, timeout=45) as resp:
                    payload = resp.read()
                    if resp.headers.get("Content-Encoding") == "gzip":
                        payload = gzip.decompress(payload)
                    result = payload if raw else json.loads(payload.decode("utf-8"))
                    self._cache[url] = result
                    return result
            except urllib.error.HTTPError as exc:
                last = exc
                if exc.code in (403, 429):
                    reset = exc.headers.get("X-RateLimit-Reset")
                    wait = 30
                    if reset and reset.isdigit():
                        wait = max(1, min(120, int(reset) - int(time.time()) + 1))
                    log(f"rate limited on {url}, sleeping {wait}s")
                    time.sleep(wait)
                elif exc.code >= 500:
                    time.sleep(2 ** attempt)
                else:
                    raise
            except (urllib.error.URLError, TimeoutError) as exc:
                last = exc
                time.sleep(2 ** attempt)
        raise RuntimeError(f"GET failed: {url}: {last}")


def fetch_raw(url: str, retries: int = 4) -> bytes:
    headers = {"User-Agent": "skillmesh-sync/1.0"}
    last = None
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, headers=headers)
            with urllib.request.urlopen(req, timeout=45) as resp:
                return resp.read()
        except urllib.error.HTTPError as exc:
            last = exc
            if exc.code == 404:
                raise
            time.sleep(1.5 * (attempt + 1))
        except (urllib.error.URLError, TimeoutError) as exc:
            last = exc
            time.sleep(1.5 * (attempt + 1))
    raise RuntimeError(f"raw fetch failed: {url}: {last}")


def human_size(num: int) -> str:
    for unit in ("B", "KB", "MB", "GB"):
        if num < 1024 or unit == "GB":
            return f"{num:.0f} {unit}" if unit == "B" else f"{num:.1f} {unit}"
        num /= 1024
    return f"{num:.1f} GB"


def truncate(text: str, limit: int) -> str:
    text = " ".join(text.split())
    if len(text) <= limit:
        return text
    cut = text[: limit - 1]
    for sep in (". ", "! ", "? ", "; "):
        idx = cut.rfind(sep)
        if idx > limit * 0.6:
            return cut[: idx + 1].strip()
    return cut.rstrip(" ,;:") + "…"

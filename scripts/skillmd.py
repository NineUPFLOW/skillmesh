"""Minimal YAML frontmatter parser/emitter for SKILL.md files.

Only the subset used by Agent Skills is supported: flat maps, nested maps,
scalar lists, inline lists and literal/folded block scalars. No dependencies.
"""
from __future__ import annotations

import json
import re

_INDENT_RE = re.compile(r"^(\s*)(.*)$")


class FrontmatterError(ValueError):
    pass


def split_frontmatter(text: str) -> tuple[str | None, str]:
    """Return (frontmatter_source, body). Raises if delimiters are malformed."""
    if text.startswith("\ufeff"):
        text = text[1:]
    stripped = text.lstrip("\n")
    if not stripped.startswith("---"):
        raise FrontmatterError("file does not start with '---'")
    lines = stripped.split("\n")
    if lines[0].strip() != "---":
        raise FrontmatterError("first line must be exactly '---'")
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            return "\n".join(lines[1:i]), "\n".join(lines[i + 1:])
    raise FrontmatterError("missing closing '---' delimiter")


def _strip_comment(s: str) -> str:
    out = []
    quote = None
    prev = " "
    for ch in s:
        if quote:
            out.append(ch)
            if ch == quote and prev != "\\":
                quote = None
        else:
            if ch in "\"'" and (not out or out[-1] in " \t:[{,"):
                quote = ch
                out.append(ch)
            elif ch == "#" and prev in " \t":
                break
            else:
                out.append(ch)
        prev = ch
    return "".join(out).rstrip()


def _parse_scalar(raw: str):
    s = raw.strip()
    if s == "" or s in ("~", "null", "Null", "NULL"):
        return None
    if len(s) >= 2 and s[0] == s[-1] == '"':
        try:
            return json.loads(s)
        except json.JSONDecodeError:
            return s[1:-1]
    if len(s) >= 2 and s[0] == s[-1] == "'":
        return s[1:-1].replace("''", "'")
    if s.startswith("[") and s.endswith("]"):
        inner = s[1:-1].strip()
        if not inner:
            return []
        return [_parse_scalar(part) for part in _split_inline(inner)]
    if s.startswith("{") and s.endswith("}"):
        inner = s[1:-1].strip()
        out = {}
        if inner:
            for part in _split_inline(inner):
                if ":" in part:
                    k, v = part.split(":", 1)
                    out[k.strip().strip("\"'")] = _parse_scalar(v)
        return out
    if s in ("true", "True", "TRUE"):
        return True
    if s in ("false", "False", "FALSE"):
        return False
    if re.fullmatch(r"-?\d+", s):
        return int(s)
    if re.fullmatch(r"-?\d+\.\d+", s):
        return float(s)
    return s


def _split_inline(s: str) -> list[str]:
    parts, buf, quote, depth = [], [], None, 0
    for ch in s:
        if quote:
            buf.append(ch)
            if ch == quote:
                quote = None
        elif ch in "\"'":
            quote = ch
            buf.append(ch)
        elif ch in "[{":
            depth += 1
            buf.append(ch)
        elif ch in "]}":
            depth -= 1
            buf.append(ch)
        elif ch == "," and depth == 0:
            parts.append("".join(buf).strip())
            buf = []
        else:
            buf.append(ch)
    if buf:
        parts.append("".join(buf).strip())
    return parts


def _quote_closed(s: str, quote: str) -> bool:
    i = 0
    while i < len(s):
        if s[i] == quote:
            if quote == "'" and i + 1 < len(s) and s[i + 1] == "'":
                i += 2
                continue
            if quote == '"' and i > 0 and s[i - 1] == "\\":
                i += 1
                continue
            return True
        i += 1
    return False


def _logical_lines(src: str) -> list[tuple[int, str, int]]:
    """Return (indent, text, lineno); comments and blank lines dropped, block
    scalars kept verbatim by the caller."""
    out = []
    for no, raw in enumerate(src.split("\n")):
        if "\t" in raw[: len(raw) - len(raw.lstrip())]:
            raw = raw.replace("\t", "  ")
        m = _INDENT_RE.match(raw)
        indent, text = len(m.group(1)), m.group(2)
        out.append((indent, text, no))
    return out


def parse_yaml(src: str) -> dict:
    lines = _logical_lines(src)
    i = 0

    def skip_blank(j):
        while j < len(lines) and (not lines[j][1].strip() or lines[j][1].lstrip().startswith("#")):
            j += 1
        return j

    def parse_block(j, indent):
        j = skip_blank(j)
        if j >= len(lines):
            return None, j
        if lines[j][1].startswith("- "):
            return parse_list(j, indent)
        if not re.match(r"^[^:#]+:\s*($|\s)", lines[j][1]):
            return parse_plain_block(j, indent)
        return parse_map(j, indent)

    def parse_plain_block(j, indent):
        """A block that is not a mapping, e.g. an indented paragraph after `key:`."""
        parts, k = [], j
        while k < len(lines):
            ind, text, _ = lines[k]
            if text.strip() == "":
                k += 1
                continue
            if ind < indent:
                break
            parts.append(text.strip())
            k += 1
        return _parse_scalar(" ".join(parts)), k

    def read_inline_value(j, rest, indent):
        quote = rest[0] if rest[:1] in ("\"", "'") else None
        if quote:
            buf, k = [rest], j
            while not _quote_closed("".join(buf)[1:], quote) and k + 1 < len(lines):
                k += 1
                buf.append(lines[k][1].strip())
            return _parse_scalar(" ".join(part for part in buf if part)), k + 1
        buf, k = [rest], j + 1
        while k < len(lines):
            ind, text, _ = lines[k]
            if not text.strip():
                k += 1
                continue
            if ind <= indent or text.startswith("- ") or re.match(r"^[\w.-]+\s*:", text):
                break
            buf.append(text.strip())
            k += 1
        return _parse_scalar(" ".join(buf)), k

    def parse_map(j, indent):
        result = {}
        while True:
            j = skip_blank(j)
            if j >= len(lines):
                break
            ind, text, _ = lines[j]
            if ind < indent:
                break
            if ind > indent:
                raise FrontmatterError(f"unexpected indentation at line {j + 1}")
            if text.startswith("- "):
                break
            clean = _strip_comment(text)
            if not clean:
                j += 1
                continue
            if ":" not in clean:
                raise FrontmatterError(f"expected 'key: value' at line {j + 1}: {text!r}")
            key, _, rest = clean.partition(":")
            key = key.strip().strip("\"'")
            rest = rest.strip()
            if rest[:1] in ("|", ">"):
                value, j = read_block_scalar(j, rest, indent)
                result[key] = value
                continue
            if rest == "":
                nxt = skip_blank(j + 1)
                if nxt < len(lines) and lines[nxt][0] > indent:
                    value, j = parse_block(nxt, lines[nxt][0])
                elif nxt < len(lines) and lines[nxt][0] == indent and lines[nxt][1].startswith("- "):
                    value, j = parse_list(nxt, indent)
                else:
                    value, j = None, j + 1
                result[key] = value
                continue
            value, j = read_inline_value(j, rest, indent)
            result[key] = value
        return result, j

    def parse_list(j, indent):
        result = []
        while True:
            j = skip_blank(j)
            if j >= len(lines):
                break
            ind, text, _ = lines[j]
            if ind != indent or not text.startswith("-"):
                break
            item = text[1:].strip()
            if item == "":
                nxt = skip_blank(j + 1)
                if nxt < len(lines) and lines[nxt][0] > indent:
                    value, j = parse_block(nxt, lines[nxt][0])
                else:
                    value, j = None, j + 1
                result.append(value)
                continue
            if ":" in _strip_comment(item) and not item.startswith(("\"", "'", "[", "{")):
                # list item that starts a map: re-read as a map block at indent+2
                sub = [(indent + 2, item, lines[j][2])]
                k = skip_blank(j + 1)
                while k < len(lines) and lines[k][0] > indent:
                    sub.append(lines[k])
                    k += 1
                saved = lines[:]
                lines[:] = sub
                value, _ = parse_map(0, indent + 2)
                lines[:] = saved
                result.append(value)
                j = k
                continue
            result.append(_parse_scalar(_strip_comment(item)))
            j += 1
        return result, j

    def read_block_scalar(j, header, indent):
        style = header[0]
        chomp = "-" if "-" in header else ("+" if "+" in header else "")
        body = []
        k = j + 1
        block_indent = None
        while k < len(lines):
            ind, text, _ = lines[k]
            if text.strip() == "":
                body.append("")
                k += 1
                continue
            if ind <= indent:
                break
            if block_indent is None:
                block_indent = ind
            body.append((" " * (ind - block_indent)) + text if ind >= block_indent else text.lstrip())
            k += 1
        while body and body[-1] == "":
            body.pop()
        if style == "|":
            value = "\n".join(body)
        else:
            value = ""
            for line in body:
                if line == "":
                    value += "\n"
                elif value.endswith("\n") or value == "":
                    value += line
                else:
                    value += " " + line
        if chomp != "-":
            value += "\n"
        return value, k

    value, _ = parse_block(0, 0)
    if value is None:
        return {}
    if not isinstance(value, dict):
        raise FrontmatterError("frontmatter must be a mapping")
    return value


_SAFE_PLAIN = re.compile(r"^[A-Za-z0-9][A-Za-z0-9 _.,/()'&+@=<>%!?~-]*$")


def _dump_scalar(value) -> str:
    if value is None:
        return "null"
    if value is True:
        return "true"
    if value is False:
        return "false"
    if isinstance(value, (int, float)):
        return str(value)
    s = str(value)
    if (
        s
        and _SAFE_PLAIN.match(s)
        and not s.endswith(" ")
        and ": " not in s
        and " #" not in s
        and s.lower() not in ("true", "false", "null", "yes", "no", "on", "off")
        and not re.fullmatch(r"-?\d+(\.\d+)?", s)
    ):
        return s
    return json.dumps(s, ensure_ascii=False)


def dump_yaml(obj: dict, indent: int = 0) -> str:
    out = []
    pad = " " * indent
    for key, value in obj.items():
        if isinstance(value, dict):
            if not value:
                out.append(f"{pad}{key}: {{}}")
            else:
                out.append(f"{pad}{key}:")
                out.append(dump_yaml(value, indent + 2))
        elif isinstance(value, list):
            if not value:
                out.append(f"{pad}{key}: []")
            elif all(not isinstance(v, (dict, list)) for v in value) and len(
                ", ".join(_dump_scalar(v) for v in value)
            ) < 100:
                out.append(f"{pad}{key}: [{', '.join(_dump_scalar(v) for v in value)}]")
            else:
                out.append(f"{pad}{key}:")
                for v in value:
                    if isinstance(v, dict):
                        inner = dump_yaml(v, indent + 4)
                        first, *rest = inner.split("\n")
                        out.append(f"{pad}  - {first.strip()}")
                        out.extend(rest)
                    else:
                        out.append(f"{pad}  - {_dump_scalar(v)}")
        else:
            out.append(f"{pad}{key}: {_dump_scalar(value)}")
    return "\n".join(out)


def read_skill(path) -> tuple[dict, str]:
    text = path.read_text(encoding="utf-8")
    fm, body = split_frontmatter(text)
    meta = parse_yaml(fm) if fm and fm.strip() else {}
    return meta, body


def render_skill(meta: dict, body: str) -> str:
    body = body.lstrip("\n")
    return "---\n" + dump_yaml(meta) + "\n---\n\n" + body.rstrip("\n") + "\n"

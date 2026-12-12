---
name: wiki-changelog
description: "Generate structured changelogs from git history. Use when user asks \"what changed recently\", \"generate a changelog\", \"summarize commits\" or user wants to understand recent development activity."
license: MIT
risk: safe
date_added: 2026-02-27
metadata:
  origin: upstream
  source: sickn33/agentic-awesome-skills
  source_path: skills/wiki-changelog/SKILL.md
  source_commit: 9291f6b905c9a1743dbfed38af174dec1a8e722d
  source_url: "https://github.com/sickn33/agentic-awesome-skills/tree/9291f6b905c9a1743dbfed38af174dec1a8e722d/skills/wiki-changelog"
  upstream_name: wiki-changelog
  upstream_license: MIT
  attribution: sickn33 / AAS contributors
  tier: bulk
  synced_at: "2026-12-12T07:41:18Z"
---

# Wiki Changelog

Generate structured changelogs from git history.

## When to Use
- User asks "what changed recently", "generate a changelog", "summarize commits"
- User wants to understand recent development activity

## Procedure

1. Examine git log (commits, dates, authors, messages)
2. Group by time period: daily (last 7 days), weekly (older)
3. Classify each commit: Features (🆕), Fixes (🐛), Refactoring (🔄), Docs (📝), Config (🔧), Dependencies (📦), Breaking (⚠️)
4. For release notes, compare the base and final diff before summarizing. Collapse reverted pairs with no remaining user impact. Flag missing endpoint evidence and keep provisional history separate.
5. Generate concise user-facing descriptions using project terminology.

## Example

**User request:**

> Summarize a new filter (a111111), its full revert (b222222) and the rename of option size to limit (c333333). The final diff contains only the rename, without an alias.

**Unreleased — Breaking change**
Replace `size` with `limit` in your configuration before upgrading (c333333).

## Constraints

- Focus on user-facing changes
- Merge related commits into coherent descriptions
- Use project terminology from README
- Highlight breaking changes prominently with migration notes

### When to Use
Use for dated repository histories or release notes when the change range is known.

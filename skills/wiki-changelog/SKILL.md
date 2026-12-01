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
  source_commit: e4dcf3977b6d1e18a2539f630bd82c2433d283e2
  source_url: "https://github.com/sickn33/agentic-awesome-skills/tree/e4dcf3977b6d1e18a2539f630bd82c2433d283e2/skills/wiki-changelog"
  upstream_name: wiki-changelog
  upstream_license: MIT
  attribution: sickn33 / AAS contributors
  tier: bulk
  synced_at: "2026-12-01T15:20:18Z"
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
4. Generate concise user-facing descriptions using project terminology

## Example

**User request:**

> Generate a changelog from the recent git history, grouping user-visible changes and linking each claim to its commit.

## Constraints

- Focus on user-facing changes
- Merge related commits into coherent descriptions
- Use project terminology from README
- Highlight breaking changes prominently with migration notes

### When to Use
This skill is applicable to execute the workflow or actions described in the overview.

---
name: slides
description: Create strategic HTML presentations with Chart.js, design tokens, responsive layouts, copywriting formulas, and contextual slide strategies.
license: MIT
metadata:
  origin: upstream
  source: nextlevelbuilder/ui-ux-pro-max-skill
  source_path: ".claude/skills/slides/SKILL.md"
  source_commit: 9b553f6f9ae69c4fa6d9cbeccc97f96d4c229d87
  source_url: "https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/tree/9b553f6f9ae69c4fa6d9cbeccc97f96d4c229d87/.claude/skills/slides"
  upstream_name: slides
  upstream_license: MIT
  attribution: nextlevelbuilder
  tier: auto
  synced_at: "2026-12-06T11:43:07Z"
---

# Slides

Strategic HTML presentation design with data visualization.

## When to Use

- Marketing presentations and pitch decks
- Data-driven slides with Chart.js
- Strategic slide design with layout patterns
- Copywriting-optimized presentation content

## Subcommands

| Subcommand | Description | Reference |
|------------|-------------|-----------|
| `create` | Create strategic presentation slides | `references/create.md` |

## Script Paths

Script paths in this skill and its `references/` are relative to the directory that contains this SKILL.md, not to the project: `scripts/<file>` is this skill's own `scripts/` folder, and `../<skill>/scripts/<file>` is a sibling sub-skill installed alongside it. Build the full path from that directory (Claude Code reports it as the skill's base directory when the skill loads) and keep the working directory at the project root — the scripts read and write project files such as `docs/brand-guidelines.md`, `assets/design-tokens.json` or `src/` relative to it.

## References (Knowledge Base)

| Topic | File |
|-------|------|
| Layout Patterns | `references/layout-patterns.md` |
| HTML Template | `references/html-template.md` |
| Copywriting Formulas | `references/copywriting-formulas.md` |
| Slide Strategies | `references/slide-strategies.md` |

## Routing

1. Parse subcommand from `$ARGUMENTS` (first word)
2. Load corresponding `references/{subcommand}.md`
3. Execute with remaining arguments

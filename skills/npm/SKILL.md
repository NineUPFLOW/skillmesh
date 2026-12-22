---
name: npm
description: Handle npm package installation in non-interactive environments by piping confirmations. Use when installing Node.js packages that require user confirmation prompts.
license: MIT
triggers: [npm]
metadata:
  origin: upstream
  source: OpenHands/extensions
  source_path: skills/npm/SKILL.md
  source_commit: 249254e38baf8246f673b7191e6617a3be44ac94
  source_url: "https://github.com/OpenHands/extensions/tree/249254e38baf8246f673b7191e6617a3be44ac94/skills/npm"
  upstream_name: npm
  upstream_license: MIT
  attribution: OpenHands
  tier: core
  synced_at: "2026-12-22T12:05:02Z"
  upstream_tags: npm
---

When using npm to install packages, you will not be able to use an interactive shell, and it may be hard to confirm your actions.
As an alternative, you can pipe in the output of the unix "yes" command to confirm your actions.

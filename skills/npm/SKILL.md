---
name: npm
description: Handle npm package installation in non-interactive environments by piping confirmations. Use when installing Node.js packages that require user confirmation prompts.
license: MIT
triggers: [npm]
metadata:
  origin: upstream
  source: OpenHands/extensions
  source_path: skills/npm/SKILL.md
  source_commit: 8a97e9b908611c9f79ff150ff5ff7a3951602908
  source_url: "https://github.com/OpenHands/extensions/tree/8a97e9b908611c9f79ff150ff5ff7a3951602908/skills/npm"
  upstream_name: npm
  upstream_license: MIT
  attribution: OpenHands
  tier: core
  synced_at: "2026-12-01T11:24:51Z"
  upstream_tags: npm
---

When using npm to install packages, you will not be able to use an interactive shell, and it may be hard to confirm your actions.
As an alternative, you can pipe in the output of the unix "yes" command to confirm your actions.

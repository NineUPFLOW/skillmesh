---
name: npm
description: Handle npm package installation in non-interactive environments by piping confirmations. Use when installing Node.js packages that require user confirmation prompts.
license: MIT
triggers: [npm]
metadata:
  origin: upstream
  source: OpenHands/extensions
  source_path: skills/npm/SKILL.md
  source_commit: c40a36f7ee8e11f5ad6b3011356b895a2b1d25f8
  source_url: "https://github.com/OpenHands/extensions/tree/c40a36f7ee8e11f5ad6b3011356b895a2b1d25f8/skills/npm"
  upstream_name: npm
  upstream_license: MIT
  attribution: OpenHands
  tier: core
  synced_at: "2026-12-10T05:41:27Z"
  upstream_tags: npm
---

When using npm to install packages, you will not be able to use an interactive shell, and it may be hard to confirm your actions.
As an alternative, you can pipe in the output of the unix "yes" command to confirm your actions.

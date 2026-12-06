---
name: npm
description: Handle npm package installation in non-interactive environments by piping confirmations. Use when installing Node.js packages that require user confirmation prompts.
license: MIT
triggers: [npm]
metadata:
  origin: upstream
  source: OpenHands/extensions
  source_path: skills/npm/SKILL.md
  source_commit: 76c7aa6fdc45bbc6e8e4f93a38370886f44d690b
  source_url: "https://github.com/OpenHands/extensions/tree/76c7aa6fdc45bbc6e8e4f93a38370886f44d690b/skills/npm"
  upstream_name: npm
  upstream_license: MIT
  attribution: OpenHands
  tier: core
  synced_at: "2026-12-06T12:06:11Z"
  upstream_tags: npm
---

When using npm to install packages, you will not be able to use an interactive shell, and it may be hard to confirm your actions.
As an alternative, you can pipe in the output of the unix "yes" command to confirm your actions.

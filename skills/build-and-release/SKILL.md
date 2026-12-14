---
name: build-and-release
description: Fully automate building and releasing a coding task.
license: Apache-2.0
metadata:
  origin: upstream
  source: thedotmack/claude-mem
  source_path: plugin/skills/build-and-release/SKILL.md
  source_commit: 7248ecb52ddbb6db0a63e95894241ad112e1e557
  source_url: "https://github.com/thedotmack/claude-mem/tree/7248ecb52ddbb6db0a63e95894241ad112e1e557/plugin/skills/build-and-release"
  upstream_name: build-and-release
  upstream_license: Apache-2.0
  attribution: thedotmack
  tier: auto
  synced_at: "2026-12-14T06:40:19Z"
---

# Build and Release

Deploy a subagent to fully automate a coding session as if it were typing in it itself.

Use these claude-mem skills in order:

1. `build`
2. Merge the ready PR and continue from updated main.
3. `release`

Task: $ARGUMENTS

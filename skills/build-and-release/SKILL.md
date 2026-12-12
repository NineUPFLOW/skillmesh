---
name: build-and-release
description: Fully automate building and releasing a coding task.
license: Apache-2.0
metadata:
  origin: upstream
  source: thedotmack/claude-mem
  source_path: plugin/skills/build-and-release/SKILL.md
  source_commit: 862e5fbc288886bffa91efa26ccb77d8271274f1
  source_url: "https://github.com/thedotmack/claude-mem/tree/862e5fbc288886bffa91efa26ccb77d8271274f1/plugin/skills/build-and-release"
  upstream_name: build-and-release
  upstream_license: Apache-2.0
  attribution: thedotmack
  tier: auto
  synced_at: "2026-12-12T17:58:55Z"
---

# Build and Release

Deploy a subagent to fully automate a coding session as if it were typing in it itself.

Use these claude-mem skills in order:

1. `build`
2. Merge the ready PR and continue from updated main.
3. `release`

Task: $ARGUMENTS

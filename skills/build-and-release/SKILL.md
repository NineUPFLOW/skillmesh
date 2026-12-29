---
name: build-and-release
description: Fully automate building and releasing a coding task.
license: Apache-2.0
metadata:
  origin: upstream
  source: thedotmack/claude-mem
  source_path: plugin/skills/build-and-release/SKILL.md
  source_commit: 7160f726928d504562edf00f2debef4520504c4c
  source_url: "https://github.com/thedotmack/claude-mem/tree/7160f726928d504562edf00f2debef4520504c4c/plugin/skills/build-and-release"
  upstream_name: build-and-release
  upstream_license: Apache-2.0
  attribution: thedotmack
  tier: auto
  synced_at: "2026-12-29T01:17:29Z"
---

# Build and Release

Deploy a subagent to fully automate a coding session as if it were typing in it itself.

Use these claude-mem skills in order:

1. `build`
2. Merge the ready PR and continue from updated main.
3. `release`

Pass the task on word for word, with what the user has already said about it:

Task: $ARGUMENTS

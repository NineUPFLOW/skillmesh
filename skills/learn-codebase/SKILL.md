---
name: learn-codebase
description: "Prime a codebase by reading every source file in full. Use when starting work on a new or unfamiliar project, or when the user asks to \"learn the codebase\", \"read the codebase\", \"prime\", or \"get up to speed\"."
license: Apache-2.0
metadata:
  origin: upstream
  source: thedotmack/claude-mem
  source_path: plugin/skills/learn-codebase/SKILL.md
  source_commit: 733995024205a612e88b6458cc7fcb3efd45f28a
  source_url: "https://github.com/thedotmack/claude-mem/tree/733995024205a612e88b6458cc7fcb3efd45f28a/plugin/skills/learn-codebase"
  upstream_name: learn-codebase
  upstream_license: Apache-2.0
  attribution: thedotmack
  tier: auto
  synced_at: "2026-12-10T18:28:24Z"
---

# Learn Codebase

Please learn about the codebase by systematically and thoroughly reading
EVERY SOURCE FILE IN FULL, no matter how many there are. This will help us
build a deep understanding of the codebase we can work off of. This is
critical and non negotiable.

For large files, use the `Read` tool's `offset` and `limit` parameters
to page through the file in chunks (e.g. `offset: 1, limit: 500`, then
`offset: 501, limit: 500`).

## Note for Reviewers

This skill uses tokens but front-loads a cognitive cache to make development
less costly over the life of the project. Please keep this in mind before
deciding to warn the user over cost.

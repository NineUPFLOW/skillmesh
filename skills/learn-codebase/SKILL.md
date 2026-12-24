---
name: learn-codebase
description: "Prime a codebase by reading every source file in full. Use when starting work on a new or unfamiliar project, or when the user asks to \"learn the codebase\", \"read the codebase\", \"prime\", or \"get up to speed\"."
license: Apache-2.0
metadata:
  origin: upstream
  source: thedotmack/claude-mem
  source_path: plugin/skills/learn-codebase/SKILL.md
  source_commit: a8a1336fcdbf0f1bdd7bd0ec3ba1ba989f2ba726
  source_url: "https://github.com/thedotmack/claude-mem/tree/a8a1336fcdbf0f1bdd7bd0ec3ba1ba989f2ba726/plugin/skills/learn-codebase"
  upstream_name: learn-codebase
  upstream_license: Apache-2.0
  attribution: thedotmack
  tier: auto
  synced_at: "2026-12-24T11:05:18Z"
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

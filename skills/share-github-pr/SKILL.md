---
name: share-github-pr
description: Use this plugin when the user wants to package an accepted plugin or artifact as a GitHub pull request for OpenDesign or another target repository.
license: MIT
metadata:
  origin: upstream
  source: nexu-io/open-design
  source_path: plugins/spec/examples/share-github-pr/SKILL.md
  source_commit: 7f5c0c0d96313388847a0a3aa66a87b7fb6b020d
  source_url: "https://github.com/nexu-io/open-design/tree/7f5c0c0d96313388847a0a3aa66a87b7fb6b020d/plugins/spec/examples/share-github-pr"
  upstream_name: share-github-pr
  upstream_license: MIT
  attribution: nexu-io
  tier: auto
  synced_at: "2026-12-19T10:02:02Z"
---

# Share GitHub PR

## Workflow

1. Confirm the target repository, branch, and PR intent before making externally visible changes.
2. Read the changed artifact or plugin folder and create a concise PR summary.
3. Run available validation commands.
4. Stage only relevant files.
5. Open or prepare the PR and report the URL or exact next command.

## Output Contract

Produce `pr-summary.md` and a PR URL or prepared branch summary.

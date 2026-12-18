---
name: share-github-pr
description: Use this plugin when the user wants to package an accepted plugin or artifact as a GitHub pull request for OpenDesign or another target repository.
license: MIT
metadata:
  origin: upstream
  source: nexu-io/open-design
  source_path: plugins/spec/examples/share-github-pr/SKILL.md
  source_commit: cf58d3857424853f2307c92566c48cdd314c2c12
  source_url: "https://github.com/nexu-io/open-design/tree/cf58d3857424853f2307c92566c48cdd314c2c12/plugins/spec/examples/share-github-pr"
  upstream_name: share-github-pr
  upstream_license: MIT
  attribution: nexu-io
  tier: auto
  synced_at: "2026-12-18T10:24:36Z"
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

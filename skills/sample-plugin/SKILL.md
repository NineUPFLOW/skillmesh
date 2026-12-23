---
name: sample-plugin
description: Phase 1 sample plugin synthesizing a SKILL.md frontmatter for backwards-compat tests.
license: Apache-2.0
metadata:
  origin: upstream
  source: nexu-io/open-design
  source_path: apps/daemon/tests/fixtures/plugin-fixtures/sample-plugin/SKILL.md
  source_commit: 10d1412092580a9d57a48a20ef1bd57c1094a634
  source_url: "https://github.com/nexu-io/open-design/tree/10d1412092580a9d57a48a20ef1bd57c1094a634/apps/daemon/tests/fixtures/plugin-fixtures/sample-plugin"
  upstream_name: sample-plugin
  upstream_license: Apache-2.0
  attribution: nexu-io
  tier: auto
  synced_at: "2026-12-23T21:38:47Z"
---

# Sample Plugin

This is the SKILL.md half of the Phase 1 e2e fixture. The companion
`open-design.json` sidecar carries the canonical OpenDesign plugin
manifest fields; this file proves the SKILL-only adapter path stays
honest when an install lacks an explicit sidecar (just delete
`open-design.json` to test the legacy compat tier).

## Workflow

1. Acknowledge the user's brief via the discovery question form atom.
2. Use TodoWrite to plan the brief.
3. Emit the brief as a deck artifact.

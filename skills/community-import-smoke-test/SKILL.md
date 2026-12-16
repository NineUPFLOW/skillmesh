---
name: community-import-smoke-test
description: A portable community plugin for validating OpenDesign plugin import flows.
license: Apache-2.0
metadata:
  origin: upstream
  source: nexu-io/open-design
  source_path: plugins/community/import-smoke-test/SKILL.md
  source_commit: a23b2a34d55db8ffc1159d877993c630c1f55f5f
  source_url: "https://github.com/nexu-io/open-design/tree/a23b2a34d55db8ffc1159d877993c630c1f55f5f/plugins/community/import-smoke-test"
  upstream_name: community-import-smoke-test
  upstream_license: Apache-2.0
  attribution: nexu-io
  tier: auto
  synced_at: "2026-12-16T01:17:31Z"
---

# Community Import Smoke Test

Use this plugin when validating that OpenDesign can import community plugins
from a local folder, a zip archive, a GitHub subpath, or a marketplace entry.

When this plugin is applied:

1. Identify the import path the user is testing: folder, zip, GitHub, or marketplace.
2. Produce a compact import receipt that includes the plugin name, source kind,
   files detected, and any user note.
3. Keep the output intentionally small so install, apply, and provenance states
   are easy to inspect in the UI.

Do not require network access, shell commands, external connectors, or secrets.
This plugin exists to exercise install and apply plumbing, not to perform a
production workflow.

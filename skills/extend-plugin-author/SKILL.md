---
name: extend-plugin-author
description: Use this plugin when the user wants to create, improve, validate, publish, or submit an OpenDesign plugin using the plugin spec, examples, and PR workflow.
license: MIT
metadata:
  origin: upstream
  source: nexu-io/open-design
  source_path: plugins/spec/examples/extend-plugin-author/SKILL.md
  source_commit: 84b2d940fc30b01360c2adf65c799c6c674f4d32
  source_url: "https://github.com/nexu-io/open-design/tree/84b2d940fc30b01360c2adf65c799c6c674f4d32/plugins/spec/examples/extend-plugin-author"
  upstream_name: extend-plugin-author
  upstream_license: MIT
  attribution: nexu-io
  tier: auto
  synced_at: "2026-12-28T12:09:53Z"
---

# Extend Plugin Author

## Workflow

1. Read `plugins/spec/SPEC.md` and the closest example plugin.
2. Identify the target lane, mode, trigger description, required atoms, inputs, and capabilities.
3. Scaffold a plugin folder with `SKILL.md`, `open-design.json`, `README.md`, and evals when useful.
4. Validate JSON and run available repo checks.
5. Prepare publish or PR instructions.

## Output Contract

Produce a complete plugin folder and `authoring-summary.md`.

---
name: extend-plugin-author
description: Use this plugin when the user wants to create, improve, validate, publish, or submit an OpenDesign plugin using the plugin spec, examples, and PR workflow.
license: MIT
metadata:
  origin: upstream
  source: nexu-io/open-design
  source_path: plugins/spec/examples/extend-plugin-author/SKILL.md
  source_commit: 43b970b4769fb848cb8e551e2b03a8d587cf3cfb
  source_url: "https://github.com/nexu-io/open-design/tree/43b970b4769fb848cb8e551e2b03a8d587cf3cfb/plugins/spec/examples/extend-plugin-author"
  upstream_name: extend-plugin-author
  upstream_license: MIT
  attribution: nexu-io
  tier: auto
  synced_at: "2026-12-25T11:13:07Z"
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

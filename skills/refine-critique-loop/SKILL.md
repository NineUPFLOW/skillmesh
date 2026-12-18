---
name: refine-critique-loop
description: Use this plugin when the user has an existing OpenDesign artifact and wants targeted critique, patching, brand tightening, responsive fixes, or quality improvement without starting over.
license: MIT
metadata:
  origin: upstream
  source: nexu-io/open-design
  source_path: plugins/spec/examples/refine-critique-loop/SKILL.md
  source_commit: cf58d3857424853f2307c92566c48cdd314c2c12
  source_url: "https://github.com/nexu-io/open-design/tree/cf58d3857424853f2307c92566c48cdd314c2c12/plugins/spec/examples/refine-critique-loop"
  upstream_name: refine-critique-loop
  upstream_license: MIT
  attribution: nexu-io
  tier: auto
  synced_at: "2026-12-18T10:24:36Z"
---

# Refine Critique Loop

## Workflow

1. Read the existing artifact and identify the user's refinement goal.
2. Run a structured critique for hierarchy, fit, accessibility, responsiveness, and artifact-specific quality.
3. Apply the smallest useful patch.
4. Re-run critique and stop when quality converges or the iteration limit is reached.
5. Return a diff summary and what changed.

## Output Contract

Patch the existing artifact and produce `refine-summary.md`.

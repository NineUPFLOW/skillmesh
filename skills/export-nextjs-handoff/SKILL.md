---
name: export-nextjs-handoff
description: Use this plugin when the user wants an accepted OpenDesign artifact converted into a Next.js App Router handoff with clean components, styles, assets, and implementation notes.
license: MIT
metadata:
  origin: upstream
  source: nexu-io/open-design
  source_path: plugins/spec/examples/export-nextjs-handoff/SKILL.md
  source_commit: 5b92c17209ab9723ea0b76f2b1813debf5473c87
  source_url: "https://github.com/nexu-io/open-design/tree/5b92c17209ab9723ea0b76f2b1813debf5473c87/plugins/spec/examples/export-nextjs-handoff"
  upstream_name: export-nextjs-handoff
  upstream_license: MIT
  attribution: nexu-io
  tier: auto
  synced_at: "2026-12-29T11:44:01Z"
---

# Export Next.js Handoff

## Workflow

1. Read the accepted artifact and identify components, assets, layout tokens, and interactions.
2. Generate a Next.js App Router folder with page, component, and style boundaries.
3. Preserve visual fidelity while using maintainable component names and accessible markup.
4. Run available typecheck or build commands when a package is present.
5. Return a diff summary and handoff notes.

## Output Contract

Produce `nextjs-handoff/` and `handoff-summary.md`.

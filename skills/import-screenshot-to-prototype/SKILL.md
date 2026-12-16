---
name: import-screenshot-to-prototype
description: Use this plugin when the user provides a screenshot or image reference and wants it reconstructed as an editable OpenDesign prototype with sensible components, layout, and responsive behavior.
license: MIT
metadata:
  origin: upstream
  source: nexu-io/open-design
  source_path: plugins/spec/examples/import-screenshot-to-prototype/SKILL.md
  source_commit: a23b2a34d55db8ffc1159d877993c630c1f55f5f
  source_url: "https://github.com/nexu-io/open-design/tree/a23b2a34d55db8ffc1159d877993c630c1f55f5f/plugins/spec/examples/import-screenshot-to-prototype"
  upstream_name: import-screenshot-to-prototype
  upstream_license: MIT
  attribution: nexu-io
  tier: auto
  synced_at: "2026-12-16T01:17:31Z"
---

# Import Screenshot To Prototype

## Workflow

1. Inspect the screenshot and identify layout regions, controls, typography scale, color roles, and content hierarchy.
2. Ask for the target viewport only if it cannot be inferred.
3. Rebuild the screenshot as a clean `index.html` artifact with semantic sections and reusable CSS tokens.
4. Preserve the visual intent, but replace unreadable or unavailable text with realistic editable content.
5. Add responsive behavior for at least one mobile width.
6. Self-critique visual fidelity, text fit, and editability before final.

## Output Contract

Produce `index.html` and a short `import-notes.md` that lists inferred decisions.

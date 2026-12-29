---
name: create-slides-pitch
description: Create a concise HTML pitch deck for an early-stage product, with a strong narrative arc and finance-ready slide structure.
license: MIT
metadata:
  origin: upstream
  source: nexu-io/open-design
  source_path: plugins/spec/examples/create-slides-pitch/SKILL.md
  source_commit: aab2390249f4ec90277dee0da01fb5d39ab9d695
  source_url: "https://github.com/nexu-io/open-design/tree/aab2390249f4ec90277dee0da01fb5d39ab9d695/plugins/spec/examples/create-slides-pitch"
  upstream_name: create-slides-pitch
  upstream_license: MIT
  attribution: nexu-io
  tier: auto
  synced_at: "2026-12-29T22:17:42Z"
---

# Example Pitch Slides

Use this plugin when the user needs a seed or Series A pitch deck in HTML.

## Workflow

1. Ask only for missing company name, product promise, traction, and ask if they are absent.
2. Create 8 to 10 slides covering problem, insight, product, market, traction, model, team, and ask.
3. Keep every slide visually distinct but governed by one typography and color system.
4. Include speaker-friendly headlines, not paragraph-heavy pages.
5. Return `index.html` as the primary artifact.

## Quality Checks

- The deck can be read quickly in presentation mode.
- Numbers are formatted consistently and have labels.
- The ask slide names use of funds.
- Print/export styling does not hide slide content.

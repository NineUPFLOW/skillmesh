---
name: create-prototype-dashboard
description: Create a polished operations dashboard prototype with dense KPIs, status tables, and a focused command-center layout.
license: MIT
metadata:
  origin: upstream
  source: nexu-io/open-design
  source_path: plugins/spec/examples/create-prototype-dashboard/SKILL.md
  source_commit: 43b970b4769fb848cb8e551e2b03a8d587cf3cfb
  source_url: "https://github.com/nexu-io/open-design/tree/43b970b4769fb848cb8e551e2b03a8d587cf3cfb/plugins/spec/examples/create-prototype-dashboard"
  upstream_name: create-prototype-dashboard
  upstream_license: MIT
  attribution: nexu-io
  tier: auto
  synced_at: "2026-12-25T11:13:07Z"
---

# Example Ops Dashboard

Use this plugin when the user wants a realistic product, operations, or customer-success dashboard prototype.

## Workflow

1. Identify the operator role, the key decisions they need to make, and the time window.
2. Build a single-file HTML artifact with a persistent navigation rail, KPI row, primary chart area, and action table.
3. Use real-looking labels and numbers instead of placeholders.
4. Check that the layout works at laptop width and that tables remain readable.
5. Return `index.html` as the primary artifact.

## Quality Checks

- The dashboard is useful for scanning and repeated work.
- The main action table has status, owner, priority, and next step columns.
- Text stays inside compact controls and cards.
- No external network assets are required.

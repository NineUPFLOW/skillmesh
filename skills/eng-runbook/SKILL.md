---
name: eng-runbook
description: "An engineering runbook — service overview, alerts table, dashboards links, common procedures with copy-pasteable commands, on-call rotation, and an incident-response checklist. Use when the brief mentions \"runbook\", \"ops doc\", \"on-call guide\", \"SRE doc\", or \"运维手册\"."
license: Apache-2.0
triggers: [runbook, ops doc, on-call, sre doc, service runbook, "运维手册"]
metadata:
  origin: upstream
  source: nexu-io/open-design
  source_path: design-templates/eng-runbook/SKILL.md
  source_commit: 9b62052db1238c0566b7087552e494636193cb7a
  source_url: "https://github.com/nexu-io/open-design/tree/9b62052db1238c0566b7087552e494636193cb7a/design-templates/eng-runbook"
  upstream_name: eng-runbook
  upstream_license: Apache-2.0
  attribution: nexu-io
  tier: auto
  synced_at: "2026-12-24T11:05:23Z"
  upstream_tags: "runbook, ops doc, on-call, sre doc, service runbook, 运维手册"
---

# Engineering Runbook Skill

Produce a single-page engineering runbook.

## Workflow

1. Read DESIGN.md.
2. Identify the service from the brief.
3. Layout:
   - Header: service name, owner team, severity tier, version.
   - Service summary paragraph + dependency list.
   - Alerts table: alert name / severity / what it means / first response.
   - Dashboards & links list.
   - Common procedures block (3–4) with code blocks (deploy, rollback, rotate keys).
   - On-call rotation table (week / primary / secondary / backup).
   - Incident response checklist (5 numbered steps).
4. One inline `<style>`, semantic HTML, monospace for code blocks.

## Output contract

```
<artifact identifier="runbook-name" type="text/html" title="Service Runbook">
<!doctype html>...</artifact>
```

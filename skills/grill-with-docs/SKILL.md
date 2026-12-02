---
name: grill-with-docs
description: A relentless interview to sharpen a plan or design, which also creates docs (ADR's and glossary) as we go.
license: MIT
tools: [claude-code, codex-cli, cursor]
risk: safe
author: Matt Pocock
date_added: 2026-06-19
metadata:
  origin: upstream
  source: sickn33/agentic-awesome-skills
  source_path: skills/grill-with-docs/SKILL.md
  source_commit: 00a4cf931d73804619de50f776cf406a85a77844
  source_url: "https://github.com/sickn33/agentic-awesome-skills/tree/00a4cf931d73804619de50f776cf406a85a77844/skills/grill-with-docs"
  upstream_name: grill-with-docs
  upstream_license: MIT
  attribution: sickn33 / AAS contributors
  tier: bulk
  synced_at: "2026-12-02T21:18:06Z"
  upstream_category: productivity
  upstream_tags: productivity, workflow, coding-agents
---

## When to Use

Use when this workflow matches the user request: A relentless interview to sharpen a plan or design, which also creates docs (ADR's and glossary) as we go.


_Source: [mattpocock/skills](https://github.com/mattpocock/skills) (MIT)._

Use the installed `grilling` procedure to ask one meaningful question at a time. Inspect existing ADR/glossary conventions first. Record only confirmed answers in authorized project docs, mark open proposals as Proposed, preserve conflicting alternatives and review the resulting diff. Use `domain-modeling` only if installed and relevant; do not invent a slash-command dependency.

## Example

**User request:**

> Use @grill-with-docs for this task: A relentless interview to sharpen a plan or design, which also creates docs (ADR's and glossary) as we go.

## Limitations

- Requires the upstream tool, account, API key, or local setup when the workflow names one.
- Does not authorize destructive, production, paid, or external-message actions without explicit user approval.
- Validate generated artifacts or recommendations against the user's real sources before treating them as final.

---
name: grilling
description: Interview the user relentlessly about a plan or design. Use when the user wants to stress-test a plan before building, or uses any 'grill' trigger phrases.
license: MIT
tools: [claude-code, codex-cli, cursor]
risk: safe
author: Matt Pocock
date_added: 2026-06-19
metadata:
  origin: upstream
  source: sickn33/agentic-awesome-skills
  source_path: skills/grilling/SKILL.md
  source_commit: 595eabf38537b79382c29f56f585cfc69e9052c9
  source_url: "https://github.com/sickn33/agentic-awesome-skills/tree/595eabf38537b79382c29f56f585cfc69e9052c9/skills/grilling"
  upstream_name: grilling
  upstream_license: MIT
  attribution: sickn33 / AAS contributors
  tier: bulk
  synced_at: "2026-12-08T21:18:04Z"
  upstream_category: productivity
  upstream_tags: productivity, workflow, coding-agents
---

## When to Use

Use when this workflow matches the user request: Interview the user relentlessly about a plan or design. Use when the user wants to stress-test a plan before building, or uses any 'grill' trigger phrases.


_Source: [mattpocock/skills](https://github.com/mattpocock/skills) (MIT)._Interview the user about relevant uncertainties in the supplied plan until the stated decision criteria are resolved or the user ends the interview. Walk down each branch of the design tree, resolving dependencies between decisions one-by-one. For each question, provide your recommended answer.

Ask the questions one at a time, waiting for feedback on each question before continuing. Asking multiple questions at once is bewildering.

If a question can be answered by exploring the codebase, explore the codebase instead.

## Example

**User request:**

> Use @grilling for this task: Interview the user relentlessly about a plan or design.

## Limitations

- Requires the upstream tool, account, API key, or local setup when the workflow names one.
- Does not authorize destructive, production, paid, or external-message actions without explicit user approval.
- Validate generated artifacts or recommendations against the user's real sources before treating them as final.

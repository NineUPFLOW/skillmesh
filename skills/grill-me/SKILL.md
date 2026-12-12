---
name: grill-me
description: A relentless interview to sharpen a plan or design.
license: MIT
tools: [claude-code, codex-cli, cursor]
risk: safe
author: Matt Pocock
date_added: 2026-06-19
metadata:
  origin: upstream
  source: sickn33/agentic-awesome-skills
  source_path: skills/grill-me/SKILL.md
  source_commit: 9291f6b905c9a1743dbfed38af174dec1a8e722d
  source_url: "https://github.com/sickn33/agentic-awesome-skills/tree/9291f6b905c9a1743dbfed38af174dec1a8e722d/skills/grill-me"
  upstream_name: grill-me
  upstream_license: MIT
  attribution: sickn33 / AAS contributors
  tier: bulk
  synced_at: "2026-12-12T07:41:17Z"
  upstream_category: productivity
  upstream_tags: productivity, workflow, coding-agents
---

## When to Use

Use when this workflow matches the user request: A relentless interview to sharpen a plan or design.


_Source: [mattpocock/skills](https://github.com/mattpocock/skills) (MIT)._

Use the locally available `grilling` skill to interview the user about the plan. If the host does not expose slash commands, follow its question-by-question procedure directly. Establish the intended outcome, challenge assumptions and dependencies, and stop when the user-defined decision criteria are resolved or the user ends the interview. Do not claim `/grilling` executed merely because it was printed.

## Example

**User request:**

> Use @grill-me for this task: A relentless interview to sharpen a plan or design.

## Limitations

- Requires the upstream tool, account, API key, or local setup when the workflow names one.
- Does not authorize destructive, production, paid, or external-message actions without explicit user approval.
- Validate generated artifacts or recommendations against the user's real sources before treating them as final.

---
name: implement
description: Implement a piece of work based on a PRD or set of issues.
license: MIT
risk: critical
date_added: 2026-07-01
metadata:
  origin: upstream
  source: sickn33/agentic-awesome-skills
  source_path: skills/implement/SKILL.md
  source_commit: 286110ba21ec88c52ba7f59a69d5bbe4c0d18cc5
  source_url: "https://github.com/sickn33/agentic-awesome-skills/tree/286110ba21ec88c52ba7f59a69d5bbe4c0d18cc5/skills/implement"
  upstream_name: implement
  upstream_license: MIT
  attribution: sickn33 / AAS contributors
  tier: bulk
  synced_at: "2026-12-07T21:18:03Z"
---

## When to Use

Use this skill when you need to implement a piece of work based on a PRD or set of issues.

Implement the work described by the user in the PRD or issues.

Use the project's actual test workflow at pre-agreed seams; `/tdd` is an upstream command, not a promised available host tool. Preserve the attached plan and existing todos.

Run typechecking regularly, single test files regularly, and the full test suite once at the end.

Review the net diff and actual verification evidence. Use `/review` only when available; otherwise perform the review directly.

Commit only the authorized scope on a topic branch following repository policy; inspect staged files and preserve unrelated work. Do not commit to a protected default branch or publish merely because implementation was requested.

## Example

**User request:**

> Implement a piece of work based on a PRD or set of issues.

## Limitations

- Use this skill only when the task clearly matches its upstream source and local project context.
- Verify commands, generated code, dependencies, credentials, and external service behavior before applying changes.
- Do not treat examples as a substitute for environment-specific tests, security review, or user approval for destructive or costly actions.

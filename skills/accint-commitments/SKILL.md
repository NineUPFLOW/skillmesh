---
name: accint-commitments
description: "Triage acc's open promises and close them with honest real-world verdicts via acc_act(runtime=\"outcome\")."
license: Apache-2.0
risk: critical
date_added: 2026-07-01
metadata:
  origin: upstream
  source: sickn33/agentic-awesome-skills
  source_path: skills/accint-commitments/SKILL.md
  source_commit: 8305ffe578134ffe9630bf7c366bb100742c77cc
  source_url: "https://github.com/sickn33/agentic-awesome-skills/tree/8305ffe578134ffe9630bf7c366bb100742c77cc/skills/accint-commitments"
  upstream_name: accint-commitments
  upstream_license: Apache-2.0
  attribution: sickn33 / AAS contributors
  tier: bulk
  synced_at: "2026-12-13T05:57:08Z"
---

# commitments
## When to Use

Use this skill to triage acc's open promises and close them with honest real-world verdicts via acc_act(runtime="outcome").

<!-- AAS modified the usage guidance on 2026-12-12. -->


Routing sugar over the two MCP verbs — no logic lives here.

1. List open promises: `acc commitments` (CLI, read-only observation).
2. For each closeable one: `acc_act(runtime="outcome", input={"ref": "<id>", "good": true|false, "note": "..."})`.
3. Provenance discipline: the default `self_graded` is a WEAK prior (credits at 0.25×).
   Pass `owner` only when the owner validated, `external`/`runtime` only when reality did
   (a real reply, a passing test, a world result). Never tag your own grade as reality.
4. Leave genuinely-waiting commitments open — `waiting` is a first-class clean state.

## Example

**User request:**

> Triage acc's open promises and close them with honest real-world verdicts via acc_act(runtime="outcome").

## Limitations

- Use this skill only when the task clearly matches its upstream source and local project context.
- Verify commands, generated code, dependencies, credentials, and external service behavior before applying changes.
- Do not treat examples as a substitute for environment-specific tests, security review, or user approval for destructive or costly actions.

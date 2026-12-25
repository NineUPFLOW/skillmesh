---
name: todo-write
description: TodoWrite-driven plan that the agent commits to before generation.
license: Apache-2.0
metadata:
  origin: upstream
  source: nexu-io/open-design
  source_path: plugins/_official/atoms/todo-write/SKILL.md
  source_commit: 43b970b4769fb848cb8e551e2b03a8d587cf3cfb
  source_url: "https://github.com/nexu-io/open-design/tree/43b970b4769fb848cb8e551e2b03a8d587cf3cfb/plugins/_official/atoms/todo-write"
  upstream_name: todo-write
  upstream_license: Apache-2.0
  attribution: nexu-io
  tier: auto
  synced_at: "2026-12-25T11:13:07Z"
---

# Todo write

Before writing any artifact files, the agent commits to a numbered plan
via its plan tool. The plan is the audit trail; subsequent turns
either tick items off or rewrite the plan. The atom's prompt fragment
teaches the agent to:

1. Keep todos atomic (one verb per todo).
2. Reorder freely as the picture sharpens.
3. Mark a todo complete only after the matching artifact lands.
4. Surface blockers as todos — never silently skip.

The OpenDesign daemon does not enforce a particular tool name; use
whichever plan tool this session actually exposes. The host renders
every one of them as the same live Todos card.
The atom's job is to keep "make a plan first" in the system prompt so
non-trivial workflows don't skip the planning step.

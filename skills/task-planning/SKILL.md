---
name: task-planning
description: Write or revise a useful Paperclip plan with a clear outcome and verification. Use when a plan is requested or uncertainty needs resolving before execution.
license: MIT
metadata:
  origin: upstream
  source: paperclipai/paperclip
  source_path: packages/skills-catalog/catalog/bundled/paperclip-operations/task-planning/SKILL.md
  source_commit: f0579a6a74aa837a83dbf95fa4c664cd32260776
  source_url: "https://github.com/paperclipai/paperclip/tree/f0579a6a74aa837a83dbf95fa4c664cd32260776/packages/skills-catalog/catalog/bundled/paperclip-operations/task-planning"
  upstream_name: task-planning
  upstream_license: MIT
  attribution: paperclipai
  tier: auto
  synced_at: "2026-12-23T10:48:03Z"
  upstream_tags: paperclip, planning, issues, delegation
---

# Task planning

Plan only as much as the work needs. If execution is authorized and the next step
is small and clear, do it. A request for a plan alone does not require child tasks
or a new approval gate.

Describe the intended outcome, relevant constraints, chosen approach, and how to
verify success. Include uncertainties or decisions that affect execution. Use the
user's preferred format; keep implementation steps within one owner's task unless
another owner, useful parallel output, dependency, or independent review warrants
separate work.

Save a requested plan as the issue document with key `plan`. Update its current
revision instead of duplicating it, and link the saved document in your response.
Use the native document tools when available; legacy agents follow the `paperclip`
skill's document and planning API mechanics.

Respect planning mode and explicit approval requests. When approval is required,
request confirmation of the latest plan revision and wait for that decision.
After acceptance, execute cohesive work on the current ordinary task. Use
`paperclip-converting-plans-to-tasks` when delegation is justified.

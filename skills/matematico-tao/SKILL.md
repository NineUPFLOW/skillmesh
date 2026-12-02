---
name: matematico-tao
description: "Analyze code complexity, dependency graphs, concurrency and invariants using explicit mathematical assumptions. Use for algorithm or architecture reviews; bundled Kotlin scanners produce advisory estimates, not formal proofs."
license: MIT
tools: [claude-code, antigravity, cursor, gemini-cli, codex-cli]
risk: safe
author: renat
date_added: 2026-03-06
metadata:
  origin: upstream
  source: sickn33/agentic-awesome-skills
  source_path: skills/matematico-tao/SKILL.md
  source_commit: dd1f537edcd22aa870df8a650c74fc2598b9e4e7
  source_url: "https://github.com/sickn33/agentic-awesome-skills/tree/dd1f537edcd22aa870df8a650c74fc2598b9e4e7/skills/matematico-tao"
  upstream_name: matematico-tao
  upstream_license: MIT
  attribution: sickn33 / AAS contributors
  tier: bulk
  synced_at: "2026-12-02T08:53:48Z"
  upstream_tags: mathematics, code-analysis, algorithms, formal-methods
---

# Mathematical Code and Architecture Review

## Detailed Guide

Read [the detailed guide](https://github.com/sickn33/agentic-awesome-skills/blob/dd1f537edcd22aa870df8a650c74fc2598b9e4e7/skills/matematico-tao/references/detailed-guide.md) before executing this skill. It retains the complete procedure and reference material. Treat its safety, prerequisites, and validation requirements as mandatory. For focused work, load the relevant sections; for end-to-end work, read the guide completely.

## When to Use This Skill

- Analyze a concrete algorithm’s time/space complexity and boundary cases.
- Review dependency cycles, state transitions, concurrent access or stated invariants.
- Use mathematical models to test a specific code hypothesis with explicit assumptions.

## Do Not Use This Skill When

- The task is unrelated to matematico tao
- A simpler, more specific tool can handle the request
- The user needs general-purpose assistance without domain expertise

## Limitations
- Use this skill only when the task clearly matches the scope described above.
- Do not treat the output as a substitute for environment-specific validation, testing, or expert review.
- Stop and ask for clarification if required inputs, permissions, safety boundaries, or success criteria are missing.

## Example

Review a local Kotlin pipeline for cancellation leaks. Map the actual states and resource owners, build a synthetic failing schedule, and distinguish measured evidence from assumptions before proposing a fix.

## Tool and evidence boundary

The scripts read authorized local Kotlin files and optionally write reports inside the workspace; they never prove complete code coverage or execute target source. Use an isolated output path and preserve existing files. Regex scores and Auri-specific package mappings are advisory. Do not infer authorization to access the original author’s filesystem, publish reports, modify source or run network operations. No claim of endorsement, credentials or equivalence to any named mathematician is made.

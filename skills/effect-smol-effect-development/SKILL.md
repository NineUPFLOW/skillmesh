---
name: effect-smol-effect-development
description: Implement or review Effect integrations using targeted repository API guidance and version-matched runtime or type checks.
license: MIT
risk: critical
author: Effectful Technologies Inc
date_added: 2026-11-19
metadata:
  origin: upstream
  source: sickn33/agentic-awesome-skills
  source_path: skills/effect-smol-effect-development/SKILL.md
  source_commit: 9e05ce648f142a2231fa2f616bb0928f535e0fd7
  source_url: "https://github.com/sickn33/agentic-awesome-skills/tree/9e05ce648f142a2231fa2f616bb0928f535e0fd7/skills/effect-smol-effect-development"
  upstream_name: effect-smol-effect-development
  upstream_license: MIT
  attribution: sickn33 / AAS contributors
  tier: bulk
  synced_at: "2026-12-04T21:17:51Z"
  upstream_category: development
---

# Develop with Effect APIs

## When to Use

Implement or review Effect integrations using targeted repository API guidance and version-matched runtime or type checks.

## Workflow

Identify the Effect modules, required services and patterns involved. Search the installed version's LLMS.md and source docs for only those concepts. Trace nearby code and tests to validate local conventions. Apply the existing composition style and verify behavior including typed failures, interruption and resource cleanup where relevant. If an API or version is absent, record the gap and use existing local contracts as the evidence for any fallback.

## Example

Add a dependency to an Effect service and test acquisition, typed failure and release against the workspace version.

## Limitations

Requires the relevant Effect workspace and its versioned tools. Use local project policy and authorized fixtures. Results cover only the checked packages and environments.

## Source

Adapted from the [pinned skill tree](https://github.com/sybil-solutions/local-studio/tree/f65c8af78582f741b62546c93d7c66439f0cd5b1/.repos/effect-smol/.agents/skills/effect-development). See the [MIT license](LICENSE).

This snapshot of [Effect v4](https://github.com/Effect-TS/effect-smol) is vendored by Local Studio.

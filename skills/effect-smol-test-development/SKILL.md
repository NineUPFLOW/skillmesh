---
name: effect-smol-test-development
description: Add focused Vitest and Tstyche coverage for Effect runtime behavior and public type inference.
license: MIT
risk: critical
author: Effectful Technologies Inc
date_added: 2026-11-19
metadata:
  origin: upstream
  source: sickn33/agentic-awesome-skills
  source_path: skills/effect-smol-test-development/SKILL.md
  source_commit: 2bca02e09c507dde1d94a2b1393deecd528d1218
  source_url: "https://github.com/sickn33/agentic-awesome-skills/tree/2bca02e09c507dde1d94a2b1393deecd528d1218/skills/effect-smol-test-development"
  upstream_name: effect-smol-test-development
  upstream_license: MIT
  attribution: sickn33 / AAS contributors
  tier: bulk
  synced_at: "2026-12-09T21:17:54Z"
  upstream_category: development
---

# Test Effect Behavior and Type Contracts

## When to Use

Add focused Vitest and Tstyche coverage for Effect runtime behavior and public type inference.

## Workflow

Identify whether the bug or change affects runtime behavior, public types or both. Use local Vitest conventions for effects and resource cleanup. Use Tstyche to exercise assignability, inferred errors, environment requirements and displayed types. Confirm a regression test fails for the intended reason before accepting its fix. Run focused tests and applicable root checks. Report which branches ran and any platform limitation.

## Example

Test an overload with a runtime result check and explicit type expectations for accepted and rejected call shapes.

## Limitations

Requires the relevant Effect workspace and its versioned tools. Use local project policy and authorized fixtures. Results cover only the checked packages and environments.

## Bundled resources

Use the bundled local references for the applicable branch of the workflow: [displayed types](displayed-types.md), [runtime](runtime.md), [types](types.md). Run commands against the target Effect workspace.

## Source

Adapted from the [pinned skill tree](https://github.com/sybil-solutions/local-studio/tree/f65c8af78582f741b62546c93d7c66439f0cd5b1/.repos/effect-smol/.agents/skills/test-development). See the [MIT license](LICENSE).

This snapshot of [Effect v4](https://github.com/Effect-TS/effect-smol) is vendored by Local Studio.

---
name: effect-smol-ci-maintenance
description: Review or update Effect GitHub Actions with a job-by-job trigger, revision, permission and artifact trust inventory.
license: MIT
risk: critical
author: Effectful Technologies Inc
date_added: 2026-11-19
metadata:
  origin: upstream
  source: sickn33/agentic-awesome-skills
  source_path: skills/effect-smol-ci-maintenance/SKILL.md
  source_commit: 4a9613f816521cfe2c88beba041b7fba5866dade
  source_url: "https://github.com/sickn33/agentic-awesome-skills/tree/4a9613f816521cfe2c88beba041b7fba5866dade/skills/effect-smol-ci-maintenance"
  upstream_name: effect-smol-ci-maintenance
  upstream_license: MIT
  attribution: sickn33 / AAS contributors
  tier: bulk
  synced_at: "2026-12-02T09:33:46Z"
  upstream_category: development
---

# Maintain Effect GitHub Actions

## When to Use

Review or update Effect GitHub Actions with a job-by-job trigger, revision, permission and artifact trust inventory.

## Workflow

Identify affected workflows, composite actions and callers. For each job record trigger, actor, checked-out revision, token permissions, inputs and consumers of outputs and artifacts. Consult current official documentation for event and permission behavior. Use repository shared setup where applicable. Keep permissions minimal, pin actions to verified full SHAs, validate untrusted values as data, and align cancellation with job side effects. Run focused lint and report which checks need real GitHub execution.

## Example

Review a workflow that consumes a build artifact and confirm the producing run, head and trust boundary before proposing a change.

## Limitations

Requires the relevant Effect workspace and its versioned tools. Use local project policy and authorized fixtures. Results cover only the checked packages and environments.

## Bundled resources

Use the bundled local references for the applicable branch of the workflow: [privileged workflows](privileged-workflows.md). Run commands against the target Effect workspace.

## Source

Adapted from the [pinned skill tree](https://github.com/sybil-solutions/local-studio/tree/f65c8af78582f741b62546c93d7c66439f0cd5b1/.repos/effect-smol/.agents/skills/ci-maintenance). See the [MIT license](LICENSE).

This snapshot of [Effect v4](https://github.com/Effect-TS/effect-smol) is vendored by Local Studio.

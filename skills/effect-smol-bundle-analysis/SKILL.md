---
name: effect-smol-bundle-analysis
description: Compare Effect bundle fixtures across revisions and identify verified changes in bytes and composition.
license: MIT
risk: critical
author: Effectful Technologies Inc
date_added: 2026-11-19
metadata:
  origin: upstream
  source: sickn33/agentic-awesome-skills
  source_path: skills/effect-smol-bundle-analysis/SKILL.md
  source_commit: ce9700f6985d971ae9e0c96c56ddb89f13cb9945
  source_url: "https://github.com/sickn33/agentic-awesome-skills/tree/ce9700f6985d971ae9e0c96c56ddb89f13cb9945/skills/effect-smol-bundle-analysis"
  upstream_name: effect-smol-bundle-analysis
  upstream_license: MIT
  attribution: sickn33 / AAS contributors
  tier: bulk
  synced_at: "2026-12-01T11:31:19Z"
  upstream_category: development
---

# Analyse Effect Bundle Size

## When to Use

Compare Effect bundle fixtures across revisions and identify verified changes in bytes and composition.

## Workflow

Start from the current bundle-tool README. Choose an established fixture comparison, a user-named temporary fixture or a composition report according to the question. Build current packages before direct measurement. Keep resolver settings, revision and fixture constant across comparisons. Inspect raw module data before interpreting readable labels. Record before/after byte counts and explain meaningful deltas. Preserve unrelated comparison state and remove temporary fixtures only within the requested scope.

## Example

Measure the same import on base and head and verify whether a new dependency accounts for the compressed size delta.

## Limitations

Requires the relevant Effect workspace and its versioned tools. Use local project policy and authorized fixtures. Results cover only the checked packages and environments.

## Source

Adapted from the [pinned skill tree](https://github.com/sybil-solutions/local-studio/tree/f65c8af78582f741b62546c93d7c66439f0cd5b1/.repos/effect-smol/.agents/skills/bundle-analysis). See the [MIT license](LICENSE).

This snapshot of [Effect v4](https://github.com/Effect-TS/effect-smol) is vendored by Local Studio.

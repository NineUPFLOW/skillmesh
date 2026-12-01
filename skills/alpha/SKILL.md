---
name: alpha
description: Fixture dispatcher with a mode table and forced-read references.
license: MIT
triggers: a-key-the-upstream-router-DOES-read
metadata:
  origin: upstream
  source: garrytan/gstack
  source_path: test/fixtures/context-bill/tree-a/alpha/SKILL.md
  source_commit: 889eb5f8ea5639c947c35c2ead03906da516666e
  source_url: "https://github.com/garrytan/gstack/tree/889eb5f8ea5639c947c35c2ead03906da516666e/test/fixtures/context-bill/tree-a/alpha"
  upstream_name: alpha
  upstream_license: MIT
  attribution: garrytan
  tier: auto
  synced_at: "2026-12-01T11:21:43Z"
  upstream_tags: a-key-the-upstream-router-DOES-read
---

# Alpha

## Dispatch protocol

1. Infer the mode from the request.
2. Read `references/CORE.md` and `references/POLICY.md` for every invocation. Read `references/OPTIONAL.md` before public-web work.
3. When the target is a repository, read `references/CORE.md` once before specialist work; it is already billed eagerly.

## Top-level modes

| Mode | Infer when | Candidate internal specialists |
|---|---|---|
| `Discovery` | The idea is fluid. | `references/legacy/office.md` |
| `Full chain` | Everything at once. | `references/legacy/auto.md` |

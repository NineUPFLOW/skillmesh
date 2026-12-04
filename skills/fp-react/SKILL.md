---
name: fp-react
description: "Practical patterns for using fp-ts with React - hooks, state, forms, data fetching. Includes version-specific React examples; verify framework/client boundaries."
license: MIT
risk: critical
author: fp-ts-skills
version: 2.0.0
date_added: 2026-01-30
metadata:
  origin: upstream
  source: sickn33/agentic-awesome-skills
  source_path: skills/fp-react/SKILL.md
  source_commit: 9e05ce648f142a2231fa2f616bb0928f535e0fd7
  source_url: "https://github.com/sickn33/agentic-awesome-skills/tree/9e05ce648f142a2231fa2f616bb0928f535e0fd7/skills/fp-react"
  upstream_name: fp-react
  upstream_license: MIT
  attribution: sickn33 / AAS contributors
  tier: bulk
  synced_at: "2026-12-04T21:17:51Z"
  upstream_tags: fp-ts, react, typescript, hooks, state-management, forms, data-fetching, remote-data, react-19, next-js
---

# Functional Programming in React

Practical patterns for React apps. Untested integration sketches; decode external data and verify lifecycle behavior.

---

## Detailed Guide

Read [the detailed guide](https://github.com/sickn33/agentic-awesome-skills/blob/9e05ce648f142a2231fa2f616bb0928f535e0fd7/skills/fp-react/references/detailed-guide.md) before executing this skill. It retains the complete procedure and reference material. Treat its safety, prerequisites, and validation requirements as mandatory. For focused work, load the relevant sections; for end-to-end work, read the guide completely.

## When to Use What

| Situation | Use |
|-----------|-----|
| Value might not exist | `Option<T>` |
| Operation might fail (sync) | `Either<E, A>` |
| Async operation might fail | `TaskEither<E, A>` |
| Need loading/error/success UI | `RemoteData<E, A>` |
| Form with multiple validations | `Either` with validation applicative |
| Dependency injection | Context + `ReaderTaskEither` |
| Prevent re-renders with fp-ts | `useMemo` or `fp-ts-react-stable-hooks` |

---

## Limitations
- Use this skill only when the task clearly matches the scope described above.
- Do not treat the output as a substitute for environment-specific validation, testing, or expert review.
- Stop and ask for clarification if required inputs, permissions, safety boundaries, or success criteria are missing.

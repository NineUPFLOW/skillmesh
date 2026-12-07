---
name: fp-ts-react
description: Practical patterns for using fp-ts with React - hooks, state, forms, data fetching. Use when building React apps with functional programming patterns. Includes version-specific React patterns requiring project verification.
license: MIT
risk: safe
date_added: 2026-02-27
metadata:
  origin: upstream
  source: sickn33/agentic-awesome-skills
  source_path: skills/fp-ts-react/SKILL.md
  source_commit: 286110ba21ec88c52ba7f59a69d5bbe4c0d18cc5
  source_url: "https://github.com/sickn33/agentic-awesome-skills/tree/286110ba21ec88c52ba7f59a69d5bbe4c0d18cc5/skills/fp-ts-react"
  upstream_name: fp-ts-react
  upstream_license: MIT
  attribution: sickn33 / AAS contributors
  tier: bulk
  synced_at: "2026-12-07T21:18:03Z"
---

# Functional Programming in React

Practical patterns for React apps. Untested integration sketches; validate external JSON and request lifecycle behavior.

## Detailed Guide

Read [the detailed guide](https://github.com/sickn33/agentic-awesome-skills/blob/286110ba21ec88c52ba7f59a69d5bbe4c0d18cc5/skills/fp-ts-react/references/detailed-guide.md) before executing this skill. It retains the complete procedure and reference material. Treat its safety, prerequisites, and validation requirements as mandatory. For focused work, load the relevant sections; for end-to-end work, read the guide completely.

## When to Use This Skill

- When building React apps with fp-ts for type-safe state management
- When handling loading/error/success states in data fetching
- When implementing form validation with error accumulation
- When using React 18/19 or Next.js 14/15 with functional patterns

---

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

---
name: ddd-tactical-patterns
description: Apply DDD tactical patterns in code using entities, value objects, aggregates, repositories, and domain events with explicit invariants.
license: MIT
risk: safe
date_added: 2026-02-27
metadata:
  origin: upstream
  source: sickn33/agentic-awesome-skills
  source_path: skills/ddd-tactical-patterns/SKILL.md
  source_commit: ce9700f6985d971ae9e0c96c56ddb89f13cb9945
  source_url: "https://github.com/sickn33/agentic-awesome-skills/tree/ce9700f6985d971ae9e0c96c56ddb89f13cb9945/skills/ddd-tactical-patterns"
  upstream_name: ddd-tactical-patterns
  upstream_license: MIT
  attribution: sickn33 / AAS contributors
  tier: bulk
  synced_at: "2026-12-01T11:31:19Z"
  upstream_tags: "[ddd, tactical, aggregates, value-objects, domain-events]"
---

# DDD Tactical Patterns

## Use this skill when

- Translating domain rules into code structures.
- Designing aggregate boundaries and invariants.
- Refactoring an anemic model into behavior-rich domain objects.
- Defining repository contracts and domain event boundaries.

## Do not use this skill when

- You are still defining strategic boundaries.
- The task is only API documentation or UI layout.
- Full DDD complexity is not justified.

## Instructions

1. Identify invariants first and design aggregates around them.
2. Model immutable value objects for validated concepts.
3. Keep domain behavior in domain objects, not controllers.
4. Emit domain events for meaningful state transitions.
5. Keep repositories at aggregate root boundaries.

If detailed checklists are needed, open `references/tactical-checklist.md`.

## Example

```typescript
class Order {
  private status: "draft" | "submitted" = "draft";

  submit(itemsCount: number): void {
    if (!Number.isInteger(itemsCount) || itemsCount <= 0) throw new Error("Order cannot be submitted empty");
    if (this.status !== "draft") throw new Error("Order already submitted");
    this.status = "submitted";
  }
}
```

## Limitations

- This skill does not define deployment architecture.
- It does not choose databases or transport protocols.
- It should be paired with testing patterns for invariant coverage.

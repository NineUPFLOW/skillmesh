---
name: awt-e2e-testing
description: Specify and verify a browser scenario for a configured AI Watch Tester or Playwright runner.
license: MIT
risk: critical
date_added: 2026-03-16
metadata:
  origin: upstream
  source: sickn33/agentic-awesome-skills
  source_path: skills/awt-e2e-testing/SKILL.md
  source_commit: d09d0c647a932c5200b3dc71d1b94e0c33f08b51
  source_url: "https://github.com/sickn33/agentic-awesome-skills/tree/d09d0c647a932c5200b3dc71d1b94e0c33f08b51/skills/awt-e2e-testing"
  upstream_name: awt-e2e-testing
  upstream_license: MIT
  attribution: sickn33 / AAS contributors
  tier: bulk
  synced_at: "2026-12-17T21:51:27Z"
---

# Awt E2E Testing

## When to Use

Specify and verify a browser scenario for a configured AI Watch Tester or Playwright runner.

## Workflow

1. Define the starting URL, environment, test account or fixture, user action and observable expected result. Isolate checkout, mail and account mutations behind local or approved test fixtures.
2. If AWT is configured, inspect its installed scenario schema and runner help before translating the scenario. Otherwise keep a manual reproduction or use the project's Playwright harness with role and label locators.
3. Verify both the primary result and failure behavior. For a failed run, record the failing assertion, fixture state and available trace or screenshot. Distinguish application failures from missing fixtures and unavailable test environments.

## Example

With an unauthenticated fixture, submit a form with one invalid field. Verify that focus moves to the error and the form stays unsubmitted.

## Limitations

Provider-specific actions need the corresponding configured tool and authorization. Report any unavailable source or operation.

Upstream project: https://github.com/ksgisang/awt-skill

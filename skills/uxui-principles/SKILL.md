---
name: uxui-principles
description: Audit a concrete user flow for usability and accessibility with reproducible findings and targeted remediation.
license: MIT
tools: [claude, cursor, windsurf]
risk: safe
author: uxuiprinciples
date_added: 2026-04-03
metadata:
  origin: upstream
  source: sickn33/agentic-awesome-skills
  source_path: skills/uxui-principles/SKILL.md
  source_commit: c191c42cb7eb0fdfc07d6492baf7d40dc88f8526
  source_url: "https://github.com/sickn33/agentic-awesome-skills/tree/c191c42cb7eb0fdfc07d6492baf7d40dc88f8526/skills/uxui-principles"
  upstream_name: uxui-principles
  upstream_license: MIT
  attribution: sickn33 / AAS contributors
  tier: bulk
  synced_at: "2026-12-06T11:43:06Z"
  upstream_category: design
  upstream_tags: ux, ui, design, evaluation, principles, antipatterns, accessibility
---

# Uxui Principles

## When to Use

Audit a concrete user flow for usability and accessibility with reproducible findings and targeted remediation.

## Workflow

1. Choose one task and define entry state, success condition and target devices. Walk the happy path, a failed input, and recovery from that failure.
2. At each step inspect whether users see the available action, understand its effect and receive timely feedback. Check keyboard navigation, accessible labels and focus after validation errors.
3. For each issue record the step, observed symptom, user impact, remediation and a way to verify the fix. Prioritize task blockers over presentation differences.
4. When the user requests upstream-specific criteria, load only the relevant evaluator from the [upstream collection](https://github.com/uxuiprinciples/agent-skills) as reference and indicate which named criteria were applied.

## Example

Keyboard-submit an incomplete checkout form. Verify that focus reaches the first invalid field, the error is associated with that field and the valid entries are preserved.

## Limitations

Work within the available tools, evidence and user-authorized scope. Identify inputs or verification that are still missing.

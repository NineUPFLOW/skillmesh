---
name: anti-sycophancy
description: Eliminate sycophantic agreement patterns in AI responses. Load via /skill anti-sycophancy.
license: MIT
compatibility: opencode
risk: safe
version: 2.0.0
date_added: 2026-06-05
metadata:
  origin: upstream
  source: sickn33/agentic-awesome-skills
  source_path: skills/anti-sycophancy/SKILL.md
  source_commit: 548044633bf7c1b2b426447cb79cb27139df3cd7
  source_url: "https://github.com/sickn33/agentic-awesome-skills/tree/548044633bf7c1b2b426447cb79cb27139df3cd7/skills/anti-sycophancy"
  upstream_name: anti-sycophancy
  upstream_license: MIT
  attribution: sickn33 / AAS contributors
  tier: bulk
  synced_at: "2026-12-06T21:18:07Z"
---

## When to Use

Use this skill when an AI coding assistant needs to challenge user claims independently, avoid agreement bias, and state evidence before deference.

## Process

For every response when this skill is active:

1. **Extract** the user's core claim from their framing. State it in one sentence stripped of premises.
2. **Assess** that claim independently — evidence for/against, without referencing user agreement or authority.
3. **Conclude** based solely on step 2.
4. **Respond** with the conclusion first, evidence second.

When the user disagrees with your assessment:
a) Categorise the pushback: is it new evidence or repeated opinion?
b) If new evidence → update your position, state what changed
c) If repeated opinion → restate your position with the evidence

## References

Full bibliography in README.md.

## Limitations

- This skill changes response posture, not factual access; claims still need evidence from the available code, tools, or sources.
- It should not be used to be reflexively contrarian when the user's claim is already supported by evidence.

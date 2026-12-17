---
name: x-article-publisher-skill
description: Publish articles to X/Twitter
license: MIT
risk: critical
date_added: 2026-02-27
metadata:
  origin: upstream
  source: sickn33/agentic-awesome-skills
  source_path: skills/x-article-publisher-skill/SKILL.md
  source_commit: d09d0c647a932c5200b3dc71d1b94e0c33f08b51
  source_url: "https://github.com/sickn33/agentic-awesome-skills/tree/d09d0c647a932c5200b3dc71d1b94e0c33f08b51/skills/x-article-publisher-skill"
  upstream_name: x-article-publisher-skill
  upstream_license: MIT
  attribution: sickn33 / AAS contributors
  tier: bulk
  synced_at: "2026-12-17T21:51:29Z"
---

# X Article Publisher Skill

## Overview

Publish articles to X/Twitter

## When to Use This Skill

Use to prepare an article for X. Confirm the destination account and final content before publishing.

## Procedure

This entrypoint does not bundle an X publishing client. Resolve the target account, article text, media rights, visibility and timing. Prepare a draft and inspect it before publication. Use only a configured integration whose current schema supports articles; do not substitute a post or invent an endpoint. Publish only the exact content and destination authorized by the user. Record the returned article identity and verify its state before reporting success; reconcile an ambiguous timeout before retrying. Keep credentials out of text and logs.

The [source repository](https://github.com/wshuyi/x-article-publisher-skill) is an external prerequisite; inspect its complete content and license before installation.

## Example

**User request:**

> Publish articles to X/Twitter.

## Limitations
- Use this skill only when the task clearly matches the scope described above.
- Do not treat the output as a substitute for environment-specific validation, testing, or expert review.
- Stop and ask for clarification if required inputs, permissions, safety boundaries, or success criteria are missing.

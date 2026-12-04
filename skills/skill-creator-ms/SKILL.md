---
name: skill-creator-ms
description: Guide for creating effective skills for AI coding agents working with Azure SDKs and Microsoft Foundry services. Use when creating new skills or updating existing skills.
license: MIT
risk: critical
date_added: 2026-02-27
metadata:
  origin: upstream
  source: sickn33/agentic-awesome-skills
  source_path: skills/skill-creator-ms/SKILL.md
  source_commit: 9e05ce648f142a2231fa2f616bb0928f535e0fd7
  source_url: "https://github.com/sickn33/agentic-awesome-skills/tree/9e05ce648f142a2231fa2f616bb0928f535e0fd7/skills/skill-creator-ms"
  upstream_name: skill-creator-ms
  upstream_license: MIT
  attribution: sickn33 / AAS contributors
  tier: bulk
  synced_at: "2026-12-04T21:17:51Z"
---

# Skill Creator

Guide for creating skills that extend AI agent capabilities, with emphasis on Azure SDKs and Microsoft Foundry.

> **Required Context:** When creating SDK or API skills, establish the SDK package, target language, installed version and primary documentation from the project/user; ask only for missing essentials for the skill to be based on.

## Detailed Guide

Read [the detailed guide](https://github.com/sickn33/agentic-awesome-skills/blob/9e05ce648f142a2231fa2f616bb0928f535e0fd7/skills/skill-creator-ms/references/detailed-guide.md) before executing this skill. It retains the complete procedure and reference material. Treat its safety, prerequisites, and validation requirements as mandatory. For focused work, load the relevant sections; for end-to-end work, read the guide completely.

## When to Use
This skill is applicable to execute the workflow or actions described in the overview.

## Limitations
- Use this skill only when the task clearly matches the scope described above.
- Do not treat the output as a substitute for environment-specific validation, testing, or expert review.
- Stop and ask for clarification if required inputs, permissions, safety boundaries, or success criteria are missing.

## Example

For an Azure Blob SDK skill, identify the installed package version, document
read-only list/download plus a least-privilege credential, and show paging/errors.
Use a synthetic container fixture first; do not create or delete a live storage
account to satisfy a pattern-matching acceptance test.

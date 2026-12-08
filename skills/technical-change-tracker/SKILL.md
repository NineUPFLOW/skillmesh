---
name: technical-change-tracker
description: Track versioned technical changes using primary release notes and repository diffs.
license: MIT
tools: [claude, cursor, gemini, codex]
risk: safe
author: Elkidogz
date_added: 2026-04-05
metadata:
  origin: upstream
  source: sickn33/agentic-awesome-skills
  source_path: skills/technical-change-tracker/SKILL.md
  source_commit: 595eabf38537b79382c29f56f585cfc69e9052c9
  source_url: "https://github.com/sickn33/agentic-awesome-skills/tree/595eabf38537b79382c29f56f585cfc69e9052c9/skills/technical-change-tracker"
  upstream_name: technical-change-tracker
  upstream_license: MIT
  attribution: sickn33 / AAS contributors
  tier: bulk
  synced_at: "2026-12-08T21:18:04Z"
  upstream_category: development
  upstream_tags: change-tracking, session-handoff, documentation, accessibility, state-machine
---

# Technical Change Tracker

## When to Use

Track versioned technical changes using primary release notes and repository diffs.

## Workflow

1. Record each project, the last reviewed version or commit and the current target version.
2. Locate its official release notes and compare the old and new tags. Identify changes affecting the user's dependency range, runtime, public API, configuration and security posture.
3. For each relevant change record the old behavior, new behavior, first affected version, source and validation step. Distinguish a reported change from a reproduced change.
4. Sort by user impact. End with the new checkpoint and unresolved items. If one source is unavailable, state which versions remain unverified.

## Example

Compare two tagged releases of a dependency. Record a renamed setting with the first affected version, migration link and a local config check.

## Limitations

This workflow requires evidence for the system under review. Mark observations that remain unverified.

Historical attribution: [technical-change-skill](https://github.com/Elkidogz/technical-change-skill).

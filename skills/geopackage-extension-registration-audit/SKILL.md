---
name: geopackage-extension-registration-audit
description: Compare selected expected extension registrations with the staged GeoPackage catalogue and detect ambiguous scopes.
license: MIT
risk: safe
author: Koushik-Katkam
date_added: 2026-12-05
metadata:
  origin: upstream
  source: sickn33/agentic-awesome-skills
  source_path: skills/geopackage-extension-registration-audit/SKILL.md
  source_commit: 7de30a6ffb7852ad7c4fc51a8c75cb918cef42cc
  source_url: "https://github.com/sickn33/agentic-awesome-skills/tree/7de30a6ffb7852ad7c4fc51a8c75cb918cef42cc/skills/geopackage-extension-registration-audit"
  upstream_name: geopackage-extension-registration-audit
  upstream_license: MIT
  attribution: sickn33 / AAS contributors
  tier: bulk
  synced_at: "2026-12-12T17:58:47Z"
  upstream_category: development
  upstream_tags: geopackage, validation, offline
---

# GeoPackage Extension Registration Audit

## Overview

Compare selected expected extension registrations with the staged GeoPackage catalogue and detect ambiguous scopes. Interpret findings within the stated evidence profile.

## When to Use

- Use when an exporter creates extension tables or columns but does not publish their expected registrations.
- Choose `geopackage-related-tables-mapping-audit` if registration is present but a relationship points to a missing ID.

## Prerequisites

Use Python 3.12 and the standard library with a small authorized local capture. Prepare [the verification block](https://github.com/sickn33/agentic-awesome-skills/blob/7de30a6ffb7852ad7c4fc51a8c75cb918cef42cc/skills/geopackage-extension-registration-audit/references/verification.md) and inspect the supported inputs before execution.

## How It Works

### 1. Collect the evidence

Supply required and declared arrays of extension, table, column and scope. Use null for package-level or table-level targets as applicable.

### 2. Evaluate the records

Check scope and attachment shape. Match each project-required registration to its chosen scope and describe duplicate declarations.

### 3. Verify the result

Report the first relevant finding codes and locations. Preserve uncertainty from any missing observation. Retain the fixture input and expected output so the result can be independently replayed.

## Examples

> Check this release artifact because an exporter creates extension tables or columns but does not publish their expected registrations.

An expected write-only RTree registration captured as read-write yields selected_extension_registration_disagrees. This is an illustrative result. Run `python -I verify.py --self-test` and compare the structured output.

## Limitations

- Only the supplied expected registrations and selected structural rules are audited. No extension is executed or fetched.
- A clean result applies to the supplied capture and selected profile.

## Safety and side effects

Read one explicitly selected, stable local evidence file. Use a reviewed capture with private paths and identifiers redacted as appropriate. The code makes no network requests and performs no writes or subprocess execution.

## Sources and related skills

- [OGC GeoPackage 1.4.0 extension mechanism](https://www.geopackage.org/spec140/)
- [geospatial-python](https://github.com/sickn33/agentic-awesome-skills/blob/6c7b341823618ce04329bd675b5059e80235691e/skills/geospatial-python/SKILL.md)
- [geoparquet-metadata-validation](https://github.com/sickn33/agentic-awesome-skills/blob/6c7b341823618ce04329bd675b5059e80235691e/skills/geoparquet-metadata-validation/SKILL.md)
- [sqlite-development](https://github.com/sickn33/agentic-awesome-skills/blob/6c7b341823618ce04329bd675b5059e80235691e/skills/sqlite-development/SKILL.md)

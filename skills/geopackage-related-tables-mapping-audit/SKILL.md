---
name: geopackage-related-tables-mapping-audit
description: Detect mapping rows whose base or related IDs no longer exist in a captured GeoPackage relation.
license: MIT
risk: safe
author: Koushik-Katkam
date_added: 2026-12-05
metadata:
  origin: upstream
  source: sickn33/agentic-awesome-skills
  source_path: skills/geopackage-related-tables-mapping-audit/SKILL.md
  source_commit: 7de30a6ffb7852ad7c4fc51a8c75cb918cef42cc
  source_url: "https://github.com/sickn33/agentic-awesome-skills/tree/7de30a6ffb7852ad7c4fc51a8c75cb918cef42cc/skills/geopackage-related-tables-mapping-audit"
  upstream_name: geopackage-related-tables-mapping-audit
  upstream_license: MIT
  attribution: sickn33 / AAS contributors
  tier: bulk
  synced_at: "2026-12-12T17:58:47Z"
  upstream_category: development
  upstream_tags: geopackage, validation, offline
---

# GeoPackage Related Tables Mapping Audit

## Overview

Detect mapping rows whose base or related IDs no longer exist in a captured GeoPackage relation. Interpret findings within the stated evidence profile.

## When to Use

- Use when a packaged map imports successfully while its linked photos or attributes are missing.
- Choose `geopackage-extension-registration-audit` if the relationship extension itself may be unregistered.

## Prerequisites

Use Python 3.12 and the standard library with a small authorized local capture. Prepare [the verification block](https://github.com/sickn33/agentic-awesome-skills/blob/7de30a6ffb7852ad7c4fc51a8c75cb918cef42cc/skills/geopackage-related-tables-mapping-audit/references/verification.md) and inspect the supported inputs before execution.

## How It Works

### 1. Collect the evidence

Supply the captured base_ids and related_ids for one relationship and mapping entries with base_id and related_id.

### 2. Evaluate the records

Compare each mapping pair independently to the referenced primary-key sets. Keep missing base and related keys distinguishable.

### 3. Verify the result

Report the first relevant finding codes and locations. Preserve uncertainty from any missing observation. Retain the fixture input and expected output so the result can be independently replayed.

## Examples

> Check this release artifact because a packaged map imports successfully while its linked photos or attributes are missing.

A media mapping whose related_id is absent yields related_table_related_key_missing. This is an illustrative result. Run `python -I verify.py --self-test` and compare the structured output.

## Limitations

- The Related Tables extension allows empty and many-to-many relationships. This profile does not open media, inspect relation subtypes or re-enforce SQL constraints.
- A clean result applies to the supplied capture and selected profile.

## Safety and side effects

Read one explicitly selected, stable local evidence file. Use a reviewed capture with private paths and identifiers redacted as appropriate. The code makes no network requests and performs no writes or subprocess execution.

## Sources and related skills

- [OGC Related Tables Extension 18-000](https://docs.ogc.org/is/18-000/18-000.html)
- [geospatial-python](https://github.com/sickn33/agentic-awesome-skills/blob/6c7b341823618ce04329bd675b5059e80235691e/skills/geospatial-python/SKILL.md)
- [geoparquet-metadata-validation](https://github.com/sickn33/agentic-awesome-skills/blob/6c7b341823618ce04329bd675b5059e80235691e/skills/geoparquet-metadata-validation/SKILL.md)
- [sqlite-development](https://github.com/sickn33/agentic-awesome-skills/blob/6c7b341823618ce04329bd675b5059e80235691e/skills/sqlite-development/SKILL.md)

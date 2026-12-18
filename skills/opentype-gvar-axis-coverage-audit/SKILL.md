---
name: opentype-gvar-axis-coverage-audit
description: Check that gvar agrees with fvar and maxp and its scaled glyph data offsets fit within the captured table.
license: MIT
risk: safe
author: Koushik-Katkam
date_added: 2026-12-05
metadata:
  origin: upstream
  source: sickn33/agentic-awesome-skills
  source_path: skills/opentype-gvar-axis-coverage-audit/SKILL.md
  source_commit: b1facf792d8ac7b663a0a70d8590b505e6d9d1f1
  source_url: "https://github.com/sickn33/agentic-awesome-skills/tree/b1facf792d8ac7b663a0a70d8590b505e6d9d1f1/skills/opentype-gvar-axis-coverage-audit"
  upstream_name: opentype-gvar-axis-coverage-audit
  upstream_license: MIT
  attribution: sickn33 / AAS contributors
  tier: bulk
  synced_at: "2026-12-18T21:52:42Z"
  upstream_category: development
  upstream_tags: opentype, validation, offline
---

# OpenType gvar Axis and Glyph Coverage Audit

## Overview

Check that gvar agrees with fvar and maxp and its scaled glyph data offsets fit within the captured table. Interpret findings within the stated evidence profile.

## When to Use

- Use when a TrueType variation export has stale axis counts or unusable glyph entries.
- Choose `opentype-loca-glyph-offset-audit` if offsets into the base glyf table are suspect.

## Prerequisites

Use Python 3.12 and the standard library with a small authorized local capture. Prepare [the verification block](https://github.com/sickn33/agentic-awesome-skills/blob/b1facf792d8ac7b663a0a70d8590b505e6d9d1f1/skills/opentype-gvar-axis-coverage-audit/references/verification.md) and inspect the supported inputs before execution.

## How It Works

### 1. Collect the evidence

Supply fvar_axes, maxp_glyphs, gvar_axes, gvar_glyphs, offset_width in bytes, data_base, table_length and raw offsets including the sentinel.

### 2. Evaluate the records

Compare external counts. Scale raw short offsets, check monotonic order and compare the actual variation-data extent with table length.

### 3. Verify the result

Report the first relevant finding codes and locations. Preserve uncertainty from any missing observation. Retain the fixture input and expected output so the result can be independently replayed.

## Examples

> Check this release artifact because a TrueType variation export has stale axis counts or unusable glyph entries.

A gvar axis count of one when fvar has two yields gvar_ecosystem_counts_disagree. This is an illustrative result. Run `python -I verify.py --self-test` and compare the structured output.

## Limitations

- Does not decode shared tuples, delta point sets or glyph variation application. The capture uses the gvar header's selected offset width.
- A clean result applies to the supplied capture and selected profile.

## Safety and side effects

Read one explicitly selected, stable local evidence file. Use a reviewed capture with private paths and identifiers redacted as appropriate. The code makes no network requests and performs no writes or subprocess execution.

## Sources and related skills

- [OpenType 1.9.1, gvar](https://learn.microsoft.com/en-us/typography/opentype/spec/gvar)
- [design-how-make-font](https://github.com/sickn33/agentic-awesome-skills/blob/6c7b341823618ce04329bd675b5059e80235691e/skills/design-how-make-font/SKILL.md)
- [better-typography](https://github.com/sickn33/agentic-awesome-skills/blob/6c7b341823618ce04329bd675b5059e80235691e/skills/better-typography/SKILL.md)

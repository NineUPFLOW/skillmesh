---
name: xdg-desktop-entry-localized-key-resolution-testing
description: Reproduce the localized key chosen for a captured LC_MESSAGES value using Desktop Entry 1.5 locale fallback order.
license: MIT
risk: safe
author: Koushik-Katkam
date_added: 2026-12-05
metadata:
  origin: upstream
  source: sickn33/agentic-awesome-skills
  source_path: skills/xdg-desktop-entry-localized-key-resolution-testing/SKILL.md
  source_commit: d09d0c647a932c5200b3dc71d1b94e0c33f08b51
  source_url: "https://github.com/sickn33/agentic-awesome-skills/tree/d09d0c647a932c5200b3dc71d1b94e0c33f08b51/skills/xdg-desktop-entry-localized-key-resolution-testing"
  upstream_name: xdg-desktop-entry-localized-key-resolution-testing
  upstream_license: MIT
  attribution: sickn33 / AAS contributors
  tier: bulk
  synced_at: "2026-12-17T21:51:29Z"
  upstream_category: development
  upstream_tags: desktop, validation, offline
---

# XDG Desktop Entry Locale Fallback Testing

## Overview

Reproduce the localized key chosen for a captured LC_MESSAGES value using Desktop Entry 1.5 locale fallback order. Interpret findings within the stated evidence profile.

## When to Use

- Use when an exported localized launcher unexpectedly uses a different language, country or modifier variant.
- Choose `xdg-desktop-id-precedence-testing` if the entire desktop file appears to come from the wrong directory.

## Prerequisites

Use Python 3.12 and the standard library with a small authorized local capture. Prepare [the verification block](https://github.com/sickn33/agentic-awesome-skills/blob/d09d0c647a932c5200b3dc71d1b94e0c33f08b51/skills/xdg-desktop-entry-localized-key-resolution-testing/references/verification.md) and inspect the supported inputs before execution.

## How It Works

### 1. Collect the evidence

Supply locale, available locale suffixes for a single key and observed_key. Use default for the nonlocalized key and preserve the observed LC_MESSAGES value.

### 2. Evaluate the records

Remove the encoding suffix while preserving the locale modifier. Walk the documented country and modifier fallback order and compare the selected key.

### 3. Verify the result

Report the first relevant finding codes and locations. Preserve uncertainty from any missing observation. Retain the fixture input and expected output so the result can be independently replayed.

## Examples

> Check this release artifact because an exported localized launcher unexpectedly uses a different language, country or modifier variant.

With sr_RS.UTF-8@latin and no exact match, sr_RS is checked before sr@latin. This is an illustrative result. Run `python -I verify.py --self-test` and compare the structured output.

## Limitations

- The verifier checks one key's selection and accepts a bounded locale format. Name values, text quality and actual process locale remain separate.
- A clean result applies to the supplied capture and selected profile.

## Safety and side effects

Read one explicitly selected, stable local evidence file. Use a reviewed capture with private paths and identifiers redacted as appropriate. The code makes no network requests and performs no writes or subprocess execution.

## Sources and related skills

- [Desktop Entry Specification 1.5 localized keys](https://specifications.freedesktop.org/desktop-entry/1.5/localized-keys.html)
- [electron-development](https://github.com/sickn33/agentic-awesome-skills/blob/6c7b341823618ce04329bd675b5059e80235691e/skills/electron-development/SKILL.md)
- [fedora-hyprland-installer](https://github.com/sickn33/agentic-awesome-skills/blob/6c7b341823618ce04329bd675b5059e80235691e/skills/fedora-hyprland-installer/SKILL.md)

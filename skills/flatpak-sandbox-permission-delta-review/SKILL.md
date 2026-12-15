---
name: flatpak-sandbox-permission-delta-review
description: Compare redacted effective Flatpak permission snapshots and surface new grants for review before a desktop release.
license: MIT
risk: safe
author: Koushik-Katkam
date_added: 2026-12-05
metadata:
  origin: upstream
  source: sickn33/agentic-awesome-skills
  source_path: skills/flatpak-sandbox-permission-delta-review/SKILL.md
  source_commit: 65ee05ebada115b56f09981271188e5a31868344
  source_url: "https://github.com/sickn33/agentic-awesome-skills/tree/65ee05ebada115b56f09981271188e5a31868344/skills/flatpak-sandbox-permission-delta-review"
  upstream_name: flatpak-sandbox-permission-delta-review
  upstream_license: MIT
  attribution: sickn33 / AAS contributors
  tier: bulk
  synced_at: "2026-12-15T23:27:29Z"
  upstream_category: development
  upstream_tags: desktop, validation, offline
---

# Flatpak Sandbox Permission Delta Review

## Overview

Compare redacted effective Flatpak permission snapshots and surface new grants for review before a desktop release. Interpret findings within the stated evidence profile.

## When to Use

- Use when a new build appears to widen file, socket, device, network or D-Bus access.
- Choose `flatpak-exported-desktop-artifact-audit` if the regression concerns exported launchers or metadata filenames.

## Prerequisites

Use Python 3.12 and the standard library with a small authorized local capture. Prepare [the verification block](https://github.com/sickn33/agentic-awesome-skills/blob/65ee05ebada115b56f09981271188e5a31868344/skills/flatpak-sandbox-permission-delta-review/references/verification.md) and inspect the supported inputs before execution.

## How It Works

### 1. Collect the evidence

Supply before and after arrays of effective grant records with kind, capability and mode from a reviewed capture. Use canonical labels and redact personal paths.

### 2. Evaluate the records

Compare exact new records against the independent baseline. Flag every newly observed scope or access mode for project review.

### 3. Verify the result

Report the first relevant finding codes and locations. Preserve uncertainty from any missing observation. Retain the fixture input and expected output so the result can be independently replayed.

## Examples

> Check this release artifact because a new build appears to widen file, socket, device, network or D-Bus access.

Changing a documents grant from read to write yields new_effective_permission_requires_review. This is an illustrative result. Run `python -I verify.py --self-test` and compare the structured output.

## Limitations

- Does not parse raw finish-args, reason about wildcard containment, introspect portals or apply overrides. A changed record is a review finding.
- A clean result applies to the supplied capture and selected profile.

## Safety and side effects

Read one explicitly selected, stable local evidence file. Use a reviewed capture with private paths and identifiers redacted as appropriate. The code makes no network requests and performs no writes or subprocess execution.

## Sources and related skills

- [Flatpak sandbox permissions](https://docs.flatpak.org/en/latest/sandbox-permissions.html)
- [electron-development](https://github.com/sickn33/agentic-awesome-skills/blob/6c7b341823618ce04329bd675b5059e80235691e/skills/electron-development/SKILL.md)
- [fedora-hyprland-installer](https://github.com/sickn33/agentic-awesome-skills/blob/6c7b341823618ce04329bd675b5059e80235691e/skills/fedora-hyprland-installer/SKILL.md)

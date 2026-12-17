---
name: appstream-desktop-launchable-audit
description: Compare declared AppStream desktop-id launchables with the desktop files staged for the same release.
license: MIT
risk: safe
author: Koushik-Katkam
date_added: 2026-12-05
metadata:
  origin: upstream
  source: sickn33/agentic-awesome-skills
  source_path: skills/appstream-desktop-launchable-audit/SKILL.md
  source_commit: d09d0c647a932c5200b3dc71d1b94e0c33f08b51
  source_url: "https://github.com/sickn33/agentic-awesome-skills/tree/d09d0c647a932c5200b3dc71d1b94e0c33f08b51/skills/appstream-desktop-launchable-audit"
  upstream_name: appstream-desktop-launchable-audit
  upstream_license: MIT
  attribution: sickn33 / AAS contributors
  tier: bulk
  synced_at: "2026-12-17T21:51:27Z"
  upstream_category: development
  upstream_tags: desktop, validation, offline
---

# AppStream Desktop Launchable Audit

## Overview

Compare declared AppStream desktop-id launchables with the desktop files staged for the same release. Interpret findings within the stated evidence profile.

## When to Use

- Use when a software center lists the package but its declared launch target is missing.
- Choose `flatpak-exported-desktop-artifact-audit` if the issue is whether exported Flatpak filenames agree with the application ID.

## Prerequisites

Use Python 3.12 and the standard library with a small authorized local capture. Prepare [the verification block](https://github.com/sickn33/agentic-awesome-skills/blob/d09d0c647a932c5200b3dc71d1b94e0c33f08b51/skills/appstream-desktop-launchable-audit/references/verification.md) and inspect the supported inputs before execution.

## How It Works

### 1. Collect the evidence

Supply component_type desktop-application, id, launchables with type and value, staged_ids and intended_id. Project these values from reviewed MetaInfo and staged file listings.

### 2. Evaluate the records

Compare each desktop-id launchable with the staged IDs. Confirm the project-requested explicit launcher is included.

### 3. Verify the result

Report the first relevant finding codes and locations. Preserve uncertainty from any missing observation. Retain the fixture input and expected output so the result can be independently replayed.

## Examples

> Check this release artifact because a software center lists the package but its declared launch target is missing.

A declared launchable that is absent from staged_ids yields desktop_launchable_missing_from_stage. This is an illustrative result. Run `python -I verify.py --self-test` and compare the structured output.

## Limitations

- Validates a selected release projection. No XML parser, software center cache, installation or activation behavior is exercised.
- A clean result applies to the supplied capture and selected profile.

## Safety and side effects

Read one explicitly selected, stable local evidence file. Use a reviewed capture with private paths and identifiers redacted as appropriate. The code makes no network requests and performs no writes or subprocess execution.

## Sources and related skills

- [AppStream 1.2 MetaInfo](https://www.freedesktop.org/software/appstream/docs/chap-Metadata.html)
- [electron-development](https://github.com/sickn33/agentic-awesome-skills/blob/6c7b341823618ce04329bd675b5059e80235691e/skills/electron-development/SKILL.md)
- [fedora-hyprland-installer](https://github.com/sickn33/agentic-awesome-skills/blob/6c7b341823618ce04329bd675b5059e80235691e/skills/fedora-hyprland-installer/SKILL.md)

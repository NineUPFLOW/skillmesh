---
name: bagit-tagmanifest-coverage-audit
description: Check that a BagIt tag manifest covers each payload manifest and avoids forbidden payload or tag-manifest targets.
license: MIT
risk: safe
author: Koushik-Katkam
date_added: 2026-12-05
metadata:
  origin: upstream
  source: sickn33/agentic-awesome-skills
  source_path: skills/bagit-tagmanifest-coverage-audit/SKILL.md
  source_commit: d09d0c647a932c5200b3dc71d1b94e0c33f08b51
  source_url: "https://github.com/sickn33/agentic-awesome-skills/tree/d09d0c647a932c5200b3dc71d1b94e0c33f08b51/skills/bagit-tagmanifest-coverage-audit"
  upstream_name: bagit-tagmanifest-coverage-audit
  upstream_license: MIT
  attribution: sickn33 / AAS contributors
  tier: bulk
  synced_at: "2026-12-17T21:51:27Z"
  upstream_category: development
  upstream_tags: preservation, validation, offline
---

# BagIt Tag Manifest Coverage Audit

## Overview

Check that a BagIt tag manifest covers each payload manifest and avoids forbidden payload or tag-manifest targets. Interpret findings within the stated evidence profile.

## When to Use

- Use when a transfer validates payload paths yet fails to include the payload manifests in tag fixity coverage.
- Choose `bagit-payload-manifest-coverage-audit` if you are comparing files under data/ with the payload manifest.

## Prerequisites

Use Python 3.12 and the standard library with a small authorized local capture. Prepare [the verification block](https://github.com/sickn33/agentic-awesome-skills/blob/d09d0c647a932c5200b3dc71d1b94e0c33f08b51/skills/bagit-tagmanifest-coverage-audit/references/verification.md) and inspect the supported inputs before execution.

## How It Works

### 1. Collect the evidence

Supply payload_manifests as observed filenames and entries from one parsed tag manifest. Use paths relative to the bag directory.

### 2. Evaluate the records

Compare coverage of all payload manifests. Report references into data/ and top-level tag manifests as forbidden.

### 3. Verify the result

Report the first relevant finding codes and locations. Preserve uncertainty from any missing observation. Retain the fixture input and expected output so the result can be independently replayed.

## Examples

> Check this release artifact because a transfer validates payload paths yet fails to include the payload manifests in tag fixity coverage.

A tag manifest that skips manifest-sha256.txt and references itself yields two distinct findings. This is an illustrative result. Run `python -I verify.py --self-test` and compare the structured output.

## Limitations

- The verifier inspects a selected normalized tag inventory. It does not verify file presence, check checksums or require every optional tag file.
- A clean result applies to the supplied capture and selected profile.

## Safety and side effects

Read one explicitly selected, stable local evidence file. Use a reviewed capture with private paths and identifiers redacted as appropriate. The code makes no network requests and performs no writes or subprocess execution.

## Sources and related skills

- [RFC 8493 §2.2.1](https://www.rfc-editor.org/rfc/rfc8493)
- [git-submodule-release-archive-coverage](https://github.com/sickn33/agentic-awesome-skills/blob/6c7b341823618ce04329bd675b5059e80235691e/skills/git-submodule-release-archive-coverage/SKILL.md)
- [git-lfs-pointer-payload-audit](https://github.com/sickn33/agentic-awesome-skills/blob/6c7b341823618ce04329bd675b5059e80235691e/skills/git-lfs-pointer-payload-audit/SKILL.md)

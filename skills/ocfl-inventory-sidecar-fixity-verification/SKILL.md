---
name: ocfl-inventory-sidecar-fixity-verification
description: Verify a SHA-512 OCFL inventory sidecar against the exact staged inventory bytes, including line endings.
license: MIT
risk: safe
author: Koushik-Katkam
date_added: 2026-12-05
metadata:
  origin: upstream
  source: sickn33/agentic-awesome-skills
  source_path: skills/ocfl-inventory-sidecar-fixity-verification/SKILL.md
  source_commit: d09d0c647a932c5200b3dc71d1b94e0c33f08b51
  source_url: "https://github.com/sickn33/agentic-awesome-skills/tree/d09d0c647a932c5200b3dc71d1b94e0c33f08b51/skills/ocfl-inventory-sidecar-fixity-verification"
  upstream_name: ocfl-inventory-sidecar-fixity-verification
  upstream_license: MIT
  attribution: sickn33 / AAS contributors
  tier: bulk
  synced_at: "2026-12-17T21:51:28Z"
  upstream_category: development
  upstream_tags: preservation, validation, offline
---

# OCFL Inventory Sidecar Fixity Verification

## Overview

Verify a SHA-512 OCFL inventory sidecar against the exact staged inventory bytes, including line endings. Interpret findings within the stated evidence profile.

## When to Use

- Use when inventory.json was transferred, normalized or rewritten independently of its checksum sidecar.
- Choose `ocfl-inventory-content-manifest-audit` if the inventory digest matches but a version references missing content.

## Prerequisites

Use Python 3.12 and the standard library with a small authorized local capture. Prepare [the verification block](https://github.com/sickn33/agentic-awesome-skills/blob/d09d0c647a932c5200b3dc71d1b94e0c33f08b51/skills/ocfl-inventory-sidecar-fixity-verification/references/verification.md) and inspect the supported inputs before execution.

## How It Works

### 1. Collect the evidence

Supply inventory_hex for the exact original inventory bytes and sidecar as captured text for the same directory. Keep the represented file within 16 KiB.

### 2. Evaluate the records

Check the sidecar record ends in inventory.json and recompute SHA-512 over the original byte sequence.

### 3. Verify the result

Report the first relevant finding codes and locations. Preserve uncertainty from any missing observation. Retain the fixture input and expected output so the result can be independently replayed.

## Examples

> Check this release artifact because inventory.json was transferred, normalized or rewritten independently of its checksum sidecar.

Deleting a trailing newline from inventory.json with an unchanged sidecar yields inventory_sidecar_digest_disagrees. This is an illustrative result. Run `python -I verify.py --self-test` and compare the structured output.

## Limitations

- This is the single-file SHA-512 sidecar profile. It does not parse the inventory's schema, verify content files or compare version inventories.
- A clean result applies to the supplied capture and selected profile.

## Safety and side effects

Read one explicitly selected, stable local evidence file. Use a reviewed capture with private paths and identifiers redacted as appropriate. The code makes no network requests and performs no writes or subprocess execution.

## Sources and related skills

- [OCFL 1.1 §3.6](https://ocfl.io/1.1/spec/)
- [git-submodule-release-archive-coverage](https://github.com/sickn33/agentic-awesome-skills/blob/6c7b341823618ce04329bd675b5059e80235691e/skills/git-submodule-release-archive-coverage/SKILL.md)
- [git-lfs-pointer-payload-audit](https://github.com/sickn33/agentic-awesome-skills/blob/6c7b341823618ce04329bd675b5059e80235691e/skills/git-lfs-pointer-payload-audit/SKILL.md)

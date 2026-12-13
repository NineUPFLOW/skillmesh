---
name: bagit-payload-fixity-verification
description: Recompute SHA-256 or SHA-512 against the exact authorized bytes of one BagIt payload member.
license: MIT
risk: safe
author: Koushik-Katkam
date_added: 2026-12-05
metadata:
  origin: upstream
  source: sickn33/agentic-awesome-skills
  source_path: skills/bagit-payload-fixity-verification/SKILL.md
  source_commit: 8305ffe578134ffe9630bf7c366bb100742c77cc
  source_url: "https://github.com/sickn33/agentic-awesome-skills/tree/8305ffe578134ffe9630bf7c366bb100742c77cc/skills/bagit-payload-fixity-verification"
  upstream_name: bagit-payload-fixity-verification
  upstream_license: MIT
  attribution: sickn33 / AAS contributors
  tier: bulk
  synced_at: "2026-12-13T05:57:08Z"
  upstream_category: development
  upstream_tags: preservation, validation, offline
---

# BagIt Payload Fixity Verification

## Overview

Recompute SHA-256 or SHA-512 against the exact authorized bytes of one BagIt payload member. Interpret findings within the stated evidence profile.

## When to Use

- Use when a transferred file has the expected size but could have changed during handoff.
- Choose `bagit-payload-manifest-coverage-audit` if you need to find unlisted paths across the bag.

## Prerequisites

Use Python 3.12 and the standard library with a small authorized local capture. Prepare [the verification block](https://github.com/sickn33/agentic-awesome-skills/blob/8305ffe578134ffe9630bf7c366bb100742c77cc/skills/bagit-payload-fixity-verification/references/verification.md) and inspect the supported inputs before execution.

## How It Works

### 1. Collect the evidence

Supply algorithm, digest copied from one manifest, and payload_hex for the complete member up to 16 KiB. Keep the original manifest entry and byte scope with the evidence.

### 2. Evaluate the records

Compute the selected digest over precisely the supplied bytes. Normalize permitted hex case in the manifest digest and compare values.

### 3. Verify the result

Report the first relevant finding codes and locations. Preserve uncertainty from any missing observation. Retain the fixture input and expected output so the result can be independently replayed.

## Examples

> Check this release artifact because a transferred file has the expected size but could have changed during handoff.

Replacing abc with abd without changing the recorded digest yields bagit_payload_digest_disagrees. This is an illustrative result. Run `python -I verify.py --self-test` and compare the structured output.

## Limitations

- This checks byte identity against one recorded digest for a small complete member. It does not establish manifest authenticity, whole-bag inventory or larger-file streaming.
- A clean result applies to the supplied capture and selected profile.

## Safety and side effects

Read one explicitly selected, stable local evidence file. Use a reviewed capture with private paths and identifiers redacted as appropriate. The code makes no network requests and performs no writes or subprocess execution.

## Sources and related skills

- [RFC 8493 §2.1.3, §2.4 and §3](https://www.rfc-editor.org/rfc/rfc8493)
- [git-submodule-release-archive-coverage](https://github.com/sickn33/agentic-awesome-skills/blob/6c7b341823618ce04329bd675b5059e80235691e/skills/git-submodule-release-archive-coverage/SKILL.md)
- [git-lfs-pointer-payload-audit](https://github.com/sickn33/agentic-awesome-skills/blob/6c7b341823618ce04329bd675b5059e80235691e/skills/git-lfs-pointer-payload-audit/SKILL.md)

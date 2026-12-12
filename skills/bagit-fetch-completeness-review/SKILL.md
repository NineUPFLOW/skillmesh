---
name: bagit-fetch-completeness-review
description: Review which saved fetch.txt destinations remain unmaterialized and check the observed size against any declared length.
license: MIT
risk: safe
author: Koushik-Katkam
date_added: 2026-12-05
metadata:
  origin: upstream
  source: sickn33/agentic-awesome-skills
  source_path: skills/bagit-fetch-completeness-review/SKILL.md
  source_commit: 7de30a6ffb7852ad7c4fc51a8c75cb918cef42cc
  source_url: "https://github.com/sickn33/agentic-awesome-skills/tree/7de30a6ffb7852ad7c4fc51a8c75cb918cef42cc/skills/bagit-fetch-completeness-review"
  upstream_name: bagit-fetch-completeness-review
  upstream_license: MIT
  attribution: sickn33 / AAS contributors
  tier: bulk
  synced_at: "2026-12-12T17:58:47Z"
  upstream_category: development
  upstream_tags: preservation, validation, offline
---

# BagIt Fetch Completeness Review

## Overview

Review which saved fetch.txt destinations remain unmaterialized and check the observed size against any declared length. Interpret findings within the stated evidence profile.

## When to Use

- Use when a bag intentionally arrives with payload holes and the reviewer needs an offline inventory of missing files.
- Choose `bagit-payload-fixity-verification` if the member is present and you need to verify its bytes.

## Prerequisites

Use Python 3.12 and the standard library with a small authorized local capture. Prepare [the verification block](https://github.com/sickn33/agentic-awesome-skills/blob/7de30a6ffb7852ad7c4fc51a8c75cb918cef42cc/skills/bagit-fetch-completeness-review/references/verification.md) and inspect the supported inputs before execution.

## How It Works

### 1. Collect the evidence

Supply manifest_paths, fetch with uri, length or null for an unknown length, and path, and local_sizes keyed by authorized paths. Use redacted HTTP or HTTPS placeholder URIs.

### 2. Evaluate the records

Check destination membership in the payload manifest, materialization in the selected local inventory and recorded byte lengths. Preserve missing payload as unverified.

### 3. Verify the result

Report the first relevant finding codes and locations. Preserve uncertainty from any missing observation. Retain the fixture input and expected output so the result can be independently replayed.

## Examples

> Check this release artifact because a bag intentionally arrives with payload holes and the reviewer needs an offline inventory of missing files.

A manifest-listed fetch destination absent from local_sizes yields fetch_payload_not_materialized. This is an illustrative result. Run `python -I verify.py --self-test` and compare the structured output.

## Limitations

- Does not fetch URIs, resolve redirects, evaluate access or prove checksums. This profile excludes other URI schemes and encoded paths.
- A clean result applies to the supplied capture and selected profile.

## Safety and side effects

Read one explicitly selected, stable local evidence file. Use a reviewed capture with private paths and identifiers redacted as appropriate. The code makes no network requests and performs no writes or subprocess execution.

## Sources and related skills

- [RFC 8493 §2.2.3 and §3](https://www.rfc-editor.org/rfc/rfc8493)
- [git-submodule-release-archive-coverage](https://github.com/sickn33/agentic-awesome-skills/blob/6c7b341823618ce04329bd675b5059e80235691e/skills/git-submodule-release-archive-coverage/SKILL.md)
- [git-lfs-pointer-payload-audit](https://github.com/sickn33/agentic-awesome-skills/blob/6c7b341823618ce04329bd675b5059e80235691e/skills/git-lfs-pointer-payload-audit/SKILL.md)

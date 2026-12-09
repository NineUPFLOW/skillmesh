---
name: http-vary-variant-selection-testing
description: Check saved requests and a stored response's Vary fields for incorrect variant matching, including absent fields and the wildcard rule.
license: MIT
risk: safe
author: Koushik-Katkam
date_added: 2026-12-02
metadata:
  origin: upstream
  source: sickn33/agentic-awesome-skills
  source_path: skills/http-vary-variant-selection-testing/SKILL.md
  source_commit: 5ae700262fb751d7861fd292bc115d1bad66e477
  source_url: "https://github.com/sickn33/agentic-awesome-skills/tree/5ae700262fb751d7861fd292bc115d1bad66e477/skills/http-vary-variant-selection-testing"
  upstream_name: http-vary-variant-selection-testing
  upstream_license: MIT
  attribution: sickn33 / AAS contributors
  tier: bulk
  synced_at: "2026-12-09T16:24:24Z"
  upstream_category: development
  upstream_tags: http, cache, testing
---

# HTTP Vary Variant Selection Testing

## Overview

Compare two captured requests against the fields nominated by Vary. Report when a cache's observed variant match conflicts with the declared matching profile. The result applies to the supplied evidence and the selected profile.

## When to Use

- Use when a cache appears to select another language or content-coding variant of the same asset.
- Use a cache age calculation to check freshness after a variant has been selected.

## Prerequisites

Provide comparable requests for one cache key, the stored response's parsed Vary list, and the result of the variant matcher. The harness uses Python 3.12 and its standard library. Use [the verification reference](https://github.com/sickn33/agentic-awesome-skills/blob/5ae700262fb751d7861fd292bc115d1bad66e477/skills/http-vary-variant-selection-testing/references/verification.md) for the input contract and runnable block.

## How It Works

### 1. Establish the inputs

Fix the primary cache key and scope. Combine repeated header fields independently according to their own field definitions before creating the capture.

### 2. Perform the task

Match nominated names case-insensitively. For each supported comparable value, distinguish a missing field from an empty field. A wildcard never matches for direct reuse.

### 3. Verify the result

Compare the observed Vary decision with the expected result. Record freshness, revalidation and other reuse gates separately.

## Examples

The stored response varies by Accept-Language and the new request omits a header present on the original request. The illustrative expected result is no direct Vary match; a reported match produces `vary_match_disagrees`. Run `python -I verify.py --self-test` on the extracted reference. Audit the selected fixture or evidence with `python -I verify.py --audit evidence.json`.

## Limitations

- The profile uses exact comparable values. Header-specific equivalence, repeated raw fields and cache-key construction require separate evidence.
- A match establishes only the Vary part of the reuse decision.
- RFC 9111 defines the wildcard and absence rules. The supported comparable representation is a compatibility profile.

## Safety and side effects

Read saved local requests only. Do not probe shared caches or send headers from private captures.

## Sources and related skills

- [RFC 9111 section 4.1](https://www.rfc-editor.org/rfc/rfc9111#section-4.1)
- [cdn-setup](https://github.com/sickn33/agentic-awesome-skills/blob/00a4cf931d73804619de50f776cf406a85a77844/skills/cdn-setup/SKILL.md)
- [vercel-optimize](https://github.com/sickn33/agentic-awesome-skills/blob/00a4cf931d73804619de50f776cf406a85a77844/skills/vercel-optimize/SKILL.md)

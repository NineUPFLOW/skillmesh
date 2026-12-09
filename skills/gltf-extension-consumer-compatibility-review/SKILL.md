---
name: gltf-extension-consumer-compatibility-review
description: Compare glTF extension declarations and a target consumer's captured supported extensions before delivering an asset.
license: MIT
risk: safe
author: Koushik-Katkam
date_added: 2026-12-05
metadata:
  origin: upstream
  source: sickn33/agentic-awesome-skills
  source_path: skills/gltf-extension-consumer-compatibility-review/SKILL.md
  source_commit: 2bca02e09c507dde1d94a2b1393deecd528d1218
  source_url: "https://github.com/sickn33/agentic-awesome-skills/tree/2bca02e09c507dde1d94a2b1393deecd528d1218/skills/gltf-extension-consumer-compatibility-review"
  upstream_name: gltf-extension-consumer-compatibility-review
  upstream_license: MIT
  attribution: sickn33 / AAS contributors
  tier: bulk
  synced_at: "2026-12-09T21:17:54Z"
  upstream_category: development
  upstream_tags: gltf, validation, offline
---

# glTF Required Extension Compatibility Review

## Overview

Compare glTF extension declarations and a target consumer's captured supported extensions before delivering an asset. Interpret findings within the stated evidence profile.

## When to Use

- Use when an exporter adds an extension that the target client may silently ignore or reject.
- Use the linked related guides for upstream creation or deployment workflows.

## Prerequisites

Use Python 3.12 and the standard library with a small authorized local capture. Prepare [the verification block](https://github.com/sickn33/agentic-awesome-skills/blob/2bca02e09c507dde1d94a2b1393deecd528d1218/skills/gltf-extension-consumer-compatibility-review/references/verification.md) and inspect the supported inputs before execution.

## How It Works

### 1. Collect the evidence

Supply used, required, attached and supported arrays of extension names. Derive attached from actual extension objects and supported from the reviewed target client capabilities.

### 2. Evaluate the records

Compare the required and attached lists independently against extensionsUsed, then identify required names absent from the consumer profile.

### 3. Verify the result

Report the first relevant finding codes and locations. Preserve uncertainty from any missing observation. Retain the fixture input and expected output so the result can be independently replayed.

## Examples

> Check this release artifact because an exporter adds an extension that the target client may silently ignore or reject.

A declared KHR_texture_transform required by the asset and absent from supported yields consumer_missing_required_extension. This is an illustrative result. Run `python -I verify.py --self-test` and compare the structured output.

## Limitations

- Does not validate extension-specific fields, decode compressed data or prove runtime fallback.
- A clean result applies to the supplied capture and selected profile.

## Safety and side effects

Read one explicitly selected, stable local evidence file. Use a reviewed capture with private paths and identifiers redacted as appropriate. The code makes no network requests and performs no writes or subprocess execution.

## Sources and related skills

- [Khronos glTF 2.0 Specification, Extensions §3.12](https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html)
- [threejs-loaders](https://github.com/sickn33/agentic-awesome-skills/blob/6c7b341823618ce04329bd675b5059e80235691e/skills/threejs-loaders/SKILL.md)
- [threejs-animation](https://github.com/sickn33/agentic-awesome-skills/blob/6c7b341823618ce04329bd675b5059e80235691e/skills/threejs-animation/SKILL.md)

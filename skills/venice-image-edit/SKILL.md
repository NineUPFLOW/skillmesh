---
name: venice-image-edit
description: Image edits, upscaling, and background removal via the Venice.ai API.
license: Apache-2.0
triggers: [venice image edit, venice upscale, venice background removal]
metadata:
  origin: upstream
  source: nexu-io/open-design
  source_path: skills/venice-image-edit/SKILL.md
  source_commit: cf58d3857424853f2307c92566c48cdd314c2c12
  source_url: "https://github.com/nexu-io/open-design/tree/cf58d3857424853f2307c92566c48cdd314c2c12/skills/venice-image-edit"
  upstream_name: venice-image-edit
  upstream_license: Apache-2.0
  attribution: nexu-io
  tier: auto
  synced_at: "2026-12-18T10:24:36Z"
  upstream_tags: venice image edit, venice upscale, venice background removal
---

# venice-image-edit

> Curated from the Venice.ai team.

## What it does

Image edits, upscaling, and background removal via the Venice.ai API.

## Source

- Upstream: https://github.com/veniceai/skills
- Category: `image-generation`

## How to use

This catalogue entry advertises the skill in OpenDesign so the agent
discovers it during planning. To run the full upstream workflow with
its original assets, scripts, and references, install the upstream
bundle into your active agent's skills directory:

```bash
# Inspect the upstream README for exact paths
open https://github.com/veniceai/skills
```

Then ask the agent to invoke this skill by name (`venice-image-edit`) or with
one of the trigger phrases listed in this skill's frontmatter.

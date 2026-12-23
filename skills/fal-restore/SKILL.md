---
name: fal-restore
description: "Restore and fix image quality — deblur, denoise, fix faces, and restore old documents using fal.ai's hosted restoration models."
license: Apache-2.0
triggers: [fal restore, restore image, deblur, denoise, fix faces, document restore]
metadata:
  origin: upstream
  source: nexu-io/open-design
  source_path: skills/fal-restore/SKILL.md
  source_commit: 10d1412092580a9d57a48a20ef1bd57c1094a634
  source_url: "https://github.com/nexu-io/open-design/tree/10d1412092580a9d57a48a20ef1bd57c1094a634/skills/fal-restore"
  upstream_name: fal-restore
  upstream_license: Apache-2.0
  attribution: nexu-io
  tier: auto
  synced_at: "2026-12-23T21:38:47Z"
  upstream_tags: fal restore, restore image, deblur, denoise, fix faces, document restore
---

# fal-restore

> Curated from the fal.ai community team.

## What it does

Restore and fix image quality — deblur, denoise, fix faces, and restore old documents using fal.ai's hosted restoration models.

## Source

- Upstream: https://github.com/fal-ai-community/skills
- Category: `image-generation`

## How to use

This catalogue entry advertises the skill in OpenDesign so the agent
discovers it during planning. To run the full upstream workflow with
its original assets, scripts, and references, install the upstream
bundle into your active agent's skills directory:

```bash
# Inspect the upstream README for exact paths
open https://github.com/fal-ai-community/skills
```

Then ask the agent to invoke this skill by name (`fal-restore`) or with
one of the trigger phrases listed in this skill's frontmatter.

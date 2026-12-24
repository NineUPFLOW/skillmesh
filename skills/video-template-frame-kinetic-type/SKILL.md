---
name: video-template-frame-kinetic-type
description: "Use this plugin when the user wants a \"Kinetic Type\" HyperFrames motion video — Bold kinetic typography promo"
license: Apache-2.0
metadata:
  origin: upstream
  source: nexu-io/open-design
  source_path: plugins/_official/video-templates/frame-kinetic-type/SKILL.md
  source_commit: d135716440d37817a35256debba056e291543eff
  source_url: "https://github.com/nexu-io/open-design/tree/d135716440d37817a35256debba056e291543eff/plugins/_official/video-templates/frame-kinetic-type"
  upstream_name: video-template-frame-kinetic-type
  upstream_license: Apache-2.0
  attribution: nexu-io
  tier: auto
  synced_at: "2026-12-24T21:38:08Z"
---

# Kinetic Type

Bold kinetic typography promo

## What this template is

A HyperFrames-ready HTML + CSS + GSAP motion composition, bundled under `source/`. It renders deterministically to MP4 / WEBM at 16:9, default 15s, 30fps.

**Best for:** Promo headline · Bold statement · Punchy intro

## Workflow

1. Read `source/index.html` to understand the named layers and the animation timeline.
2. Replace the sample copy (headlines, figures, labels) with the user's real content; keep the motion timing and visual signature intact.
3. Keep the composition self-contained under `source/`; do not introduce external network assets that would break a headless render.
4. Render to MP4 via the html-video / HyperFrames renderer.

## Attribution

Source: html-video `templates/frame-kinetic-type` (license Apache-2.0). Forked from heygen-com / Hyperframes — https://github.com/heygen-com/hyperframes/tree/main/registry/examples/kinetic-type.

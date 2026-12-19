---
name: video-template-frame-vignelli
description: "Use this plugin when the user wants a \"Vignelli\" HyperFrames motion video — Bold typography with red accents"
license: Apache-2.0
metadata:
  origin: upstream
  source: nexu-io/open-design
  source_path: plugins/_official/video-templates/frame-vignelli/SKILL.md
  source_commit: 7f5c0c0d96313388847a0a3aa66a87b7fb6b020d
  source_url: "https://github.com/nexu-io/open-design/tree/7f5c0c0d96313388847a0a3aa66a87b7fb6b020d/plugins/_official/video-templates/frame-vignelli"
  upstream_name: video-template-frame-vignelli
  upstream_license: Apache-2.0
  attribution: nexu-io
  tier: auto
  synced_at: "2026-12-19T10:02:02Z"
---

# Vignelli

Bold typography with red accents

## What this template is

A HyperFrames-ready HTML + CSS + GSAP motion composition, bundled under `source/`. It renders deterministically to MP4 / WEBM at 9:16, default 10s, 30fps.

**Best for:** Portrait social · Bold statement card · Red-accent promo

## Workflow

1. Read `source/index.html` to understand the named layers and the animation timeline.
2. Replace the sample copy (headlines, figures, labels) with the user's real content; keep the motion timing and visual signature intact.
3. Keep the composition self-contained under `source/`; do not introduce external network assets that would break a headless render.
4. Render to MP4 via the html-video / HyperFrames renderer.

## Attribution

Source: html-video `templates/frame-vignelli` (license Apache-2.0). Forked from heygen-com / Hyperframes — https://github.com/heygen-com/hyperframes/tree/main/registry/examples/vignelli.

---
name: video-template-frame-logo-outro
description: "Use this plugin when the user wants a \"Logo Outro Frame\" HyperFrames motion video — Segmented logo assembly, glow bloom, and tagline reveal for video outros or brand closing frames."
license: Apache-2.0
metadata:
  origin: upstream
  source: nexu-io/open-design
  source_path: plugins/_official/video-templates/frame-logo-outro/SKILL.md
  source_commit: 10d1412092580a9d57a48a20ef1bd57c1094a634
  source_url: "https://github.com/nexu-io/open-design/tree/10d1412092580a9d57a48a20ef1bd57c1094a634/plugins/_official/video-templates/frame-logo-outro"
  upstream_name: video-template-frame-logo-outro
  upstream_license: Apache-2.0
  attribution: nexu-io
  tier: auto
  synced_at: "2026-12-23T21:38:47Z"
---

# Logo Outro Frame

Segmented logo assembly, glow bloom, and tagline reveal for video outros or brand closing frames.

## What this template is

A HyperFrames-ready HTML + CSS + GSAP motion composition, bundled under `source/`. It renders deterministically to MP4 / WEBM at 16:9, 9:16, 1:1, default 15s, 60fps.

**Best for:** Video closing card · Brand outro · Channel sign-off

## Workflow

1. Read `source/index.html` to understand the named layers and the animation timeline.
2. Replace the sample copy (headlines, figures, labels) with the user's real content; keep the motion timing and visual signature intact.
3. Keep the composition self-contained under `source/`; do not introduce external network assets that would break a headless render.
4. Render to MP4 via the html-video / HyperFrames renderer.

## Attribution

Source: html-video `templates/frame-logo-outro` (license Apache-2.0).

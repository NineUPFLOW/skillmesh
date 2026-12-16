---
name: video-template-frame-bold-signal
description: "Use this plugin when the user wants a \"Bold Signal Frame\" HyperFrames motion video — Bold colored card on a dark gradient — big section number, nav breadcrumb, orange card sliding in, title rising."
license: Apache-2.0
metadata:
  origin: upstream
  source: nexu-io/open-design
  source_path: plugins/_official/video-templates/frame-bold-signal/SKILL.md
  source_commit: a23b2a34d55db8ffc1159d877993c630c1f55f5f
  source_url: "https://github.com/nexu-io/open-design/tree/a23b2a34d55db8ffc1159d877993c630c1f55f5f/plugins/_official/video-templates/frame-bold-signal"
  upstream_name: video-template-frame-bold-signal
  upstream_license: Apache-2.0
  attribution: nexu-io
  tier: auto
  synced_at: "2026-12-16T01:17:31Z"
---

# Bold Signal Frame

Bold colored card on a dark gradient — big section number, nav breadcrumb, orange card sliding in, title rising.

## What this template is

A HyperFrames-ready HTML + CSS + GSAP motion composition, bundled under `source/`. It renders deterministically to MP4 / WEBM at 16:9, 9:16, 1:1, default 15s, 60fps.

**Best for:** Section / chapter divider · Bold launch statement · High-impact title card

## Workflow

1. Read `source/index.html` to understand the named layers and the animation timeline.
2. Replace the sample copy (headlines, figures, labels) with the user's real content; keep the motion timing and visual signature intact.
3. Keep the composition self-contained under `source/`; do not introduce external network assets that would break a headless render.
4. Render to MP4 via the html-video / HyperFrames renderer.

## Attribution

Source: html-video `templates/frame-bold-signal` (license Apache-2.0). Derived from frontend-slides (Zara Zhang, MIT) — https://github.com/zarazhangrui/frontend-slides.

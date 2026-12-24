---
name: video-template-frame-creative-voltage
description: "Use this plugin when the user wants a \"Creative Voltage Frame\" HyperFrames motion video — Electric split with hand-drawn script — offset panels slide in, display title rises with an outlined word, script strokes itself in."
license: Apache-2.0
metadata:
  origin: upstream
  source: nexu-io/open-design
  source_path: plugins/_official/video-templates/frame-creative-voltage/SKILL.md
  source_commit: 9b62052db1238c0566b7087552e494636193cb7a
  source_url: "https://github.com/nexu-io/open-design/tree/9b62052db1238c0566b7087552e494636193cb7a/plugins/_official/video-templates/frame-creative-voltage"
  upstream_name: video-template-frame-creative-voltage
  upstream_license: Apache-2.0
  attribution: nexu-io
  tier: auto
  synced_at: "2026-12-24T11:05:23Z"
---

# Creative Voltage Frame

Electric split with hand-drawn script — offset panels slide in, display title rises with an outlined word, script strokes itself in.

## What this template is

A HyperFrames-ready HTML + CSS + GSAP motion composition, bundled under `source/`. It renders deterministically to MP4 / WEBM at 16:9, 1:1, default 15s, 60fps.

**Best for:** Energetic brand / campaign title · Creative reveal with a human, hand-drawn accent · Retro-modern hero

## Workflow

1. Read `source/index.html` to understand the named layers and the animation timeline.
2. Replace the sample copy (headlines, figures, labels) with the user's real content; keep the motion timing and visual signature intact.
3. Keep the composition self-contained under `source/`; do not introduce external network assets that would break a headless render.
4. Render to MP4 via the html-video / HyperFrames renderer.

## Attribution

Source: html-video `templates/frame-creative-voltage` (license Apache-2.0). Derived from frontend-slides (Zara Zhang, MIT) — https://github.com/zarazhangrui/frontend-slides.

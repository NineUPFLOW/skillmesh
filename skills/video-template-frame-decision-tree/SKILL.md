---
name: video-template-frame-decision-tree
description: "Use this plugin when the user wants a \"Decision Tree\" HyperFrames motion video — Animated flowchart with branching paths"
license: Apache-2.0
metadata:
  origin: upstream
  source: nexu-io/open-design
  source_path: plugins/_official/video-templates/frame-decision-tree/SKILL.md
  source_commit: cf58d3857424853f2307c92566c48cdd314c2c12
  source_url: "https://github.com/nexu-io/open-design/tree/cf58d3857424853f2307c92566c48cdd314c2c12/plugins/_official/video-templates/frame-decision-tree"
  upstream_name: video-template-frame-decision-tree
  upstream_license: Apache-2.0
  attribution: nexu-io
  tier: auto
  synced_at: "2026-12-18T10:24:36Z"
---

# Decision Tree

Animated flowchart with branching paths

## What this template is

A HyperFrames-ready HTML + CSS + GSAP motion composition, bundled under `source/`. It renders deterministically to MP4 / WEBM at 16:9, default 15s, 30fps.

**Best for:** How-to flow · Decision branching · Process diagram

## Workflow

1. Read `source/index.html` to understand the named layers and the animation timeline.
2. Replace the sample copy (headlines, figures, labels) with the user's real content; keep the motion timing and visual signature intact.
3. Keep the composition self-contained under `source/`; do not introduce external network assets that would break a headless render.
4. Render to MP4 via the html-video / HyperFrames renderer.

## Attribution

Source: html-video `templates/frame-decision-tree` (license Apache-2.0). Forked from heygen-com / Hyperframes — https://github.com/heygen-com/hyperframes/tree/main/registry/examples/decision-tree.

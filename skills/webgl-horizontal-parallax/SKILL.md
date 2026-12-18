---
name: webgl-horizontal-parallax
description: "A horizontal-scroll WebGL gallery (Three.js): frames glide sideways with lerp smoothing and each image parallaxes its texture (UV shift) by its position in the viewport."
license: Apache-2.0
triggers: [horizontal parallax gallery, webgl gallery]
metadata:
  origin: upstream
  source: nexu-io/open-design
  source_path: plugins/_official/examples/webgl-horizontal-parallax/SKILL.md
  source_commit: cf58d3857424853f2307c92566c48cdd314c2c12
  source_url: "https://github.com/nexu-io/open-design/tree/cf58d3857424853f2307c92566c48cdd314c2c12/plugins/_official/examples/webgl-horizontal-parallax"
  upstream_name: webgl-horizontal-parallax
  upstream_license: Apache-2.0
  attribution: nexu-io
  tier: auto
  synced_at: "2026-12-18T10:24:36Z"
  upstream_tags: horizontal parallax gallery, webgl gallery
---

# Horizontal Parallax Gallery

Produce a single self-contained `index.html` — A horizontal-scroll WebGL gallery (Three.js): frames glide sideways with lerp smoothing and each image parallaxes its texture (UV shift) by its position in the viewport.

## Why this is a powered artifact

OpenDesign detects `getContext('webgl2')` / heavy WebGL and renders this file in **powered preview** (a cross-origin-isolated iframe). The full GPU + scroll pipeline runs; no opaque-sandbox workarounds are needed.

## Resource map

```
webgl-horizontal-parallax/
├── SKILL.md          ← you're reading this
├── example.html      ← the complete, working artifact (READ FIRST)
└── (assets, if any)
```

## Credits / attribution

- effect: David Faure / Codrops (MIT)
- imagery: Original (AI-generated)

Keep any bundled LICENSE and on-screen credit intact. Replace imagery only with license-clean assets (original / AI, Lummi.ai, Unsplash/Pexels — never scraped imagery).

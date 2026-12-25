---
name: webgl-distortion-grain
description: A vertical gallery (Three.js) where planes bend with scroll velocity, ripple under the cursor via simplex noise, and carry a film grain.
license: Apache-2.0
triggers: [distortion & grain, webgl gallery]
metadata:
  origin: upstream
  source: nexu-io/open-design
  source_path: plugins/_official/examples/webgl-distortion-grain/SKILL.md
  source_commit: 43b970b4769fb848cb8e551e2b03a8d587cf3cfb
  source_url: "https://github.com/nexu-io/open-design/tree/43b970b4769fb848cb8e551e2b03a8d587cf3cfb/plugins/_official/examples/webgl-distortion-grain"
  upstream_name: webgl-distortion-grain
  upstream_license: Apache-2.0
  attribution: nexu-io
  tier: auto
  synced_at: "2026-12-25T11:13:07Z"
  upstream_tags: distortion & grain, webgl gallery
---

# Distortion & Grain

Produce a single self-contained `index.html` — A vertical gallery (Three.js) where planes bend with scroll velocity, ripple under the cursor via simplex noise, and carry a film grain.

## Why this is a powered artifact

OpenDesign detects `getContext('webgl2')` / heavy WebGL and renders this file in **powered preview** (a cross-origin-isolated iframe). The full GPU + scroll pipeline runs; no opaque-sandbox workarounds are needed.

## Resource map

```
webgl-distortion-grain/
├── SKILL.md          ← you're reading this
├── example.html      ← the complete, working artifact (READ FIRST)
└── (assets, if any)
```

## Credits / attribution

- effect: Jan Kohlbach / Codrops (MIT)
- imagery: Original (AI-generated)
- simplex noise: Ashima Arts (MIT)

Keep any bundled LICENSE and on-screen credit intact. Replace imagery only with license-clean assets (original / AI, Lummi.ai, Unsplash/Pexels — never scraped imagery).

---
name: javascript-animation
description: "Use for javascript animation requests such as “draw every frame in JavaScript”, “make an animation with no image assets”."
license: MIT
risk: critical
date_added: 2026-12-13
metadata:
  origin: upstream
  source: sickn33/agentic-awesome-skills
  source_path: skills/javascript-animation/SKILL.md
  source_commit: b1facf792d8ac7b663a0a70d8590b505e6d9d1f1
  source_url: "https://github.com/sickn33/agentic-awesome-skills/tree/b1facf792d8ac7b663a0a70d8590b505e6d9d1f1/skills/javascript-animation"
  upstream_name: javascript-animation
  upstream_license: MIT
  attribution: sickn33 / AAS contributors
  tier: bulk
  synced_at: "2026-12-18T21:52:41Z"
---

# JavaScript Animation (every frame drawn in code)

## When to Use

This skill should be used when the user asks to "draw every frame in JavaScript", "make an animation with no image assets", "animate this in code / on a canvas", "make a hand-drawn style animated video", "turn this into a short animated film", "make an animated explainer drawn in code", "make an animated story / picture book of my photos", or "make a zero-asset animation like the Opus 5.5 ones". Produces a single self-contained HTML file whose frames are computed on an HTML canvas (seekable, deterministic), renders it to MP4, and self-checks the result. Pairs with the soundtrack skill for code-synthesized music. NOT for charts from data (use chart-animation) or 3D/WebGL (use threejs-animation / shader-glsl from webgl-animation-skills); pure text motion and depth drawn by projection on the 2D canvas are in scope.

## Limitations

Adapted 2026-12-13 from the [upstream guide](https://github.com/iart-ai/motion-skills/blob/eaa73411fc299ef205c89ada88f0d74f018378d1/skills/javascript-animation/SKILL.md). Resolve relative file paths in [its source directory](https://github.com/iart-ai/motion-skills/tree/eaa73411fc299ef205c89ada88f0d74f018378d1/skills/javascript-animation). Review tools in that checkout before use. Confirm installs, data transfers, charges and publication separately. Keep secrets local and preserve originals.

Make short animated films where every pixel is computed: no images, no fonts to load, no libraries. One HTML file holds the whole piece; a headless browser seeks it frame by frame into an MP4.

## Model

Built and tested with Claude Opus 5.5; drawing quality depends heavily on the model. The self-check below needs image input: if the current model can't see images, say so to the user and treat visual verification as not done. Other models are untested; if the result looks crude, say that a stronger model is likely to help rather than claim it's the best possible.

## Continue the workflow

Continue with the [local guide](https://github.com/sickn33/agentic-awesome-skills/blob/b1facf792d8ac7b663a0a70d8590b505e6d9d1f1/skills/javascript-animation/references/guide.md) before carrying out the remaining steps.

Default flow: don't stop to ask · The look: what reads as "generated" · Self-check (the agent does this; the user never sees it)

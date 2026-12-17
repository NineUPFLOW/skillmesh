---
name: create-game-assets
description: "Plans, generates or sources, and validates consistent game art: style guides, sprites, pixel art, tilesets, icons and textures, with QA and licence records."
license: Apache-2.0
risk: critical
date_added: 2026-12-13
metadata:
  origin: upstream
  source: sickn33/agentic-awesome-skills
  source_path: skills/create-game-assets/SKILL.md
  source_commit: d09d0c647a932c5200b3dc71d1b94e0c33f08b51
  source_url: "https://github.com/sickn33/agentic-awesome-skills/tree/d09d0c647a932c5200b3dc71d1b94e0c33f08b51/skills/create-game-assets"
  upstream_name: create-game-assets
  upstream_license: Apache-2.0
  attribution: sickn33 / AAS contributors
  tier: bulk
  synced_at: "2026-12-17T21:51:27Z"
---

# Create Game Assets

## Limitations

Adapted 2026-12-13 from the [upstream guide](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/38c4a0267b7fc7e454a53186992ba30d209f04ac/skills/disciplines/create-game-assets/SKILL.md). Resolve relative file paths in [its source directory](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/tree/38c4a0267b7fc7e454a53186992ba30d209f04ac/skills/disciplines/create-game-assets). Review tools in that checkout before use. Confirm installs, data transfers, charges and publication separately. Keep secrets local and preserve originals. Match the project’s engine version. Test the smallest playable case before integrating.

Turn a game's visual intent into a consistent, engine-ready asset set. Treat image generation as
one production tool inside a controlled pipeline, never as proof that an asset is shippable.

## When to use

- Defining or refreshing an art direction, or writing a style guide other contributors follow.
- Producing a family of sprites, tiles, icons, backgrounds or textures that must match.
- Generating art with an image tool, or sourcing licensed packs, and making the result usable.
- Auditing what was generated or licensed before release.

**Not this skill:** importing into the engine (`godot-tilemap`, `unity-tilemap-2d`,
`pixijs-rendering`, `threejs-gltf-loading`), animating the sprites (`godot-animation`,
`unity-animation`), atlas and texture-memory budgets at runtime (`gamedev-performance-optimization`).

## Continue the workflow

Continue with the [local guide](https://github.com/sickn33/agentic-awesome-skills/blob/d09d0c647a932c5200b3dc71d1b94e0c33f08b51/skills/create-game-assets/references/guide.md) before carrying out the remaining steps.

Core workflow · Choose the production path · Image-generation handoff

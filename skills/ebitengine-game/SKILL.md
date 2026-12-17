---
name: ebitengine-game
description: "Creates, debugs and packages 2D games in Go with Ebitengine v2: a play-and-retry loop, input, pixel-art scaling, text, audio and desktop, WASM or mobile builds."
license: Apache-2.0
risk: critical
date_added: 2026-12-13
metadata:
  origin: upstream
  source: sickn33/agentic-awesome-skills
  source_path: skills/ebitengine-game/SKILL.md
  source_commit: d09d0c647a932c5200b3dc71d1b94e0c33f08b51
  source_url: "https://github.com/sickn33/agentic-awesome-skills/tree/d09d0c647a932c5200b3dc71d1b94e0c33f08b51/skills/ebitengine-game"
  upstream_name: ebitengine-game
  upstream_license: Apache-2.0
  attribution: sickn33 / AAS contributors
  tier: bulk
  synced_at: "2026-12-17T21:51:27Z"
---

# Ebitengine game

## When to Use

Creates, debugs and packages 2D games in Go with Ebitengine v2: a play-and-retry loop, input, pixel-art scaling, text, audio and desktop, WASM or mobile builds. Use when go.mod requires ebiten/v2 or the user wants a game in Go, or on blurry pixel art, missed key presses or stutter. Not for engine patches; pair with `game-feel`, `game-ui-ux` or a genre skill for design.

## Limitations

Adapted 2026-12-13 from the [upstream guide](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/38c4a0267b7fc7e454a53186992ba30d209f04ac/skills/ebitengine/ebitengine-game/SKILL.md). Resolve relative file paths in [its source directory](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/tree/38c4a0267b7fc7e454a53186992ba30d209f04ac/skills/ebitengine/ebitengine-game). Review tools in that checkout before use. Confirm installs, data transfers, charges and publication separately. Keep secrets local and preserve originals. Match the project’s engine version. Test the smallest playable case before integrating.

Deliver a game that is understandable, responsive and complete at the requested scope. A
scaffold, a clean build or a good screenshot alone is not a finished game. For a focused
fix, keep the project's design and touch only the affected behaviour.

The bundled starter targets **Ebitengine v2.10.6 / Go 1.25+**. Keep an existing project's
versions unless an upgrade is needed and authorized, and check the pinned version's API
before using newer or experimental APIs. Only the bundled scripts and starter are tested
deliverables; reference snippets are patterns to adapt.

## Delivery workflow

1. **Inspect and decide.** Read repository instructions, `go.mod`, the `RunGame` entry
   point and existing tests and assets. For a new game, read
   [Design and quality](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/38c4a0267b7fc7e454a53186992ba30d209f04ac/skills/ebitengine/ebitengine-game/references/design-and-quality.md). Settle the player's goal,
   repeated decision, consequence, end/retry path, look, platform and inputs; infer
   defaults and ask only about choices that change the product. Write a short brief with
   observable acceptance criteria into the project.
2. **Build a representative playable slice.** Make the central interaction and its
   feedback work with the intended controls and look before adding content. Calibrate
   content against what the player can actually do. For an art set, fix perspective,
   scale, anchors and palette first ([Assets and animation](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/38c4a0267b7fc7e454a53186992ba30d209f04ac/skills/ebitengine/ebitengine-game/references/assets-and-animation.md)).
3. **Complete and refine.** Implement the promised start → play → outcome →
   retry/continue loop (or the right persistent/sandbox loop). Refine hierarchy,
   animation, sound, difficulty and transitions in context, reading only the references
   for the systems you use. Fix the defects you find within this delivery.
4. **Verify the product** with the commands under Verification: rules and transitions in
   tests, real input paths, rendered states at important moments, and every promised
   target built. Include failure/retry and boundary cases. For multi-step scripted
   interactions, pair each image with the game state at the same tick
   ([Playtest diagnostics](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/38c4a0267b7fc7e454a53186992ba30d209f04ac/skills/ebitengine/ebitengine-game/references/playtest-diagnostics.md)).
5. **Hand off.** Give launch/build instructions, actual artifact paths and asset licences.
   State what was run and observed and what was not. A scripted demo cannot judge control
   feel and a null audio sink cannot judge sound, so ask the user to play a session and
   report on feel, audio and difficulty. Publishing, purchases and uploads are separate
   actions that need the user's go-ahead.

## Continue the workflow

Continue with the [local guide](https://github.com/sickn33/agentic-awesome-skills/blob/d09d0c647a932c5200b3dc71d1b94e0c33f08b51/skills/ebitengine-game/references/guide.md) before carrying out the remaining steps.

Starting a project · Loop and resource contracts · Essential Ebitengine choices

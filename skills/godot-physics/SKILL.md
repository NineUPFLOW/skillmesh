---
name: godot-physics
description: "Godot 4.7 physics API in 2D and 3D: body and Area types, collision_layer and mask bits, Area signals for hurtboxes, RayCast and space queries, and Jolt (3D default since 4.6)."
license: Apache-2.0
risk: safe
date_added: 2026-12-13
metadata:
  origin: upstream
  source: sickn33/agentic-awesome-skills
  source_path: skills/godot-physics/SKILL.md
  source_commit: d09d0c647a932c5200b3dc71d1b94e0c33f08b51
  source_url: "https://github.com/sickn33/agentic-awesome-skills/tree/d09d0c647a932c5200b3dc71d1b94e0c33f08b51/skills/godot-physics"
  upstream_name: godot-physics
  upstream_license: Apache-2.0
  attribution: sickn33 / AAS contributors
  tier: bulk
  synced_at: "2026-12-17T21:51:28Z"
---

# Godot Physics (4.x, 2D + 3D)

## Limitations

Adapted 2026-12-13 from the [upstream guide](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/38c4a0267b7fc7e454a53186992ba30d209f04ac/skills/godot/godot-physics/SKILL.md). Resolve relative file paths in [its source directory](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/tree/38c4a0267b7fc7e454a53186992ba30d209f04ac/skills/godot/godot-physics). Match the project’s engine version. Test the smallest playable case before integrating.

Pick the body type, wire collision layers and masks, detect overlaps, cast rays, and know
where Jolt differs. Swap the `2D`/`3D` suffix as needed. Targets **Godot 4.7** (see Version
notes). 2D always uses Godot's own 2D engine.

## When to use

- Choosing a body type, setting layers/masks so the right things collide, overlap
  detection (triggers, hurtboxes) with `Area`, forces/impulses on a `RigidBody`, or rays
  for line-of-sight and ground checks.

**When *not* to use:** `move_and_slide` controllers → `godot-2d-movement`; tile collision
setup → `godot-tilemap`; engine-neutral feel (timestep, mass, jitter, CCD strategy) →
`physics-tuning`.

## Core workflow

1. **For 3D, read which engine runs** before debugging behavior. In `project.godot`,
   `[physics]` `3d/physics_engine="Jolt Physics"` means Jolt; no line (`DEFAULT`) means
   GodotPhysics3D. New 4.6+ projects write the Jolt line. The API is the same, but joints,
   ray face indices, kinematic contacts and margins differ (see Gotchas).
2. **Choose the body type:** `StaticBody` never moves; `AnimatableBody` is moved by code or
   animation and pushes others (platforms, doors); `RigidBody` is simulated (move it with
   forces, impulses or `linear_velocity`, never `position`); `CharacterBody` is
   script-driven; `Area` only detects and can override gravity/damping. Every body needs a
   non-empty `CollisionShape`/`CollisionPolygon` child.
3. **Configure layers and masks.** Layers are what a body *is*; masks are what it *scans*.
   A detects B only if B's layer bit is in A's mask. Name the bits in `project.godot` so
   the `.tscn` values are readable:

   ```ini
   [layer_names]
   2d_physics/layer_1="player"
   2d_physics/layer_2="walls"
   2d_physics/layer_3="enemies"
   ```

   In a `.tscn`, `collision_layer = 1` and `collision_mask = 6` (bits 2 and 3) are plain
   integers; bit *n* is `1 << (n - 1)`. In code, `set_collision_mask_value(3, true)` uses
   the same 1-based numbers as the editor checkboxes.
4. **Detect overlaps** with `Area` signals (`body_entered`, `area_entered`); `monitoring`
   on the detecting Area, `monitorable` on the detected one.
5. **Cast rays** with a `RayCast2D/3D` node (polled each physics frame) or a one-shot
   `direct_space_state` query (Pattern 2).
6. **Check before you finish.** Physics runs normally under `--headless`, so prove the
   behavior with a test runner instead of describing it (Pattern 3). Run
   `godot --headless --path . --script res://tests/test_physics.gd` and read the exit code
   and any `SCRIPT ERROR`/`ERROR:` lines. With no Godot binary (`godot`, `godot4` or
   `$GODOT_BIN`), ask the user to run it and paste the output. For a visual check, ask the
   user to run `godot --path . --debug-collisions` and report what overlaps. If you edited
   `.tscn` files by hand, also run the `godot-nodes-scenes` skill's
   `scripts/check_godot_project.py <project-dir>`.

## Continue the workflow

Continue with the [local guide](https://github.com/sickn33/agentic-awesome-skills/blob/d09d0c647a932c5200b3dc71d1b94e0c33f08b51/skills/godot-physics/references/guide.md) before carrying out the remaining steps.

Patterns · Gotchas · References

---
name: blender-pixel-art-style
description: Pixel-art and texel-constrained art direction for Blender assets destined for pixel rendering, low-res textures, or HD-2D-adjacent pixel reads.
license: MIT
risk: safe
date_added: 2026-12-13
metadata:
  origin: upstream
  source: sickn33/agentic-awesome-skills
  source_path: skills/blender-pixel-art-style/SKILL.md
  source_commit: b1facf792d8ac7b663a0a70d8590b505e6d9d1f1
  source_url: "https://github.com/sickn33/agentic-awesome-skills/tree/b1facf792d8ac7b663a0a70d8590b505e6d9d1f1/skills/blender-pixel-art-style"
  upstream_name: blender-pixel-art-style
  upstream_license: MIT
  attribution: sickn33 / AAS contributors
  tier: bulk
  synced_at: "2026-12-18T21:52:40Z"
---

# Pixel Art Style

## When to Use

Pixel-art and texel-constrained art direction for Blender assets destined for pixel rendering, low-res textures, or HD-2D-adjacent pixel reads.

## Limitations

Adapted 2026-12-13 from the [upstream guide](https://github.com/arjun988/blender-skills/blob/7b6c2b12b00c9774d4e504f785db32ce9761f250/.claude/skills/pixel-art-style/SKILL.md). Resolve relative file paths in [its source directory](https://github.com/arjun988/blender-skills/tree/7b6c2b12b00c9774d4e504f785db32ce9761f250/.claude/skills/pixel-art-style). Work on a copy of the scene. Check the Blender version and available MCP operations before making edits.

Texel discipline. Crisp pixels. Limited palette.

## Tenets
1. Declare target texel size / texture res
2. Nearest filtering intent
3. Limited palette
4. Avoid thin triangles that shimmer
5. Ortho or locked angles help readability

## Reference Guide
| Topic | Reference |
|-------|-----------|
| Texel rules | [`references/texel-rules.md`](https://github.com/arjun988/blender-skills/blob/7b6c2b12b00c9774d4e504f785db32ce9761f250/.claude/skills/pixel-art-style/references/texel-rules.md) |

## Examples

Map a brick texture onto a wall with nearest sampling. Pan across the wall to detect uneven texel density.

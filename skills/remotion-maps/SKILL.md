---
name: remotion-maps
description: Plan a reproducible map animation in Remotion and keep route overlays aligned with the camera.
license: MIT
risk: safe
date_added: 2026-12-14
metadata:
  origin: upstream
  source: sickn33/agentic-awesome-skills
  source_path: skills/remotion-maps/SKILL.md
  source_commit: d09d0c647a932c5200b3dc71d1b94e0c33f08b51
  source_url: "https://github.com/sickn33/agentic-awesome-skills/tree/d09d0c647a932c5200b3dc71d1b94e0c33f08b51/skills/remotion-maps"
  upstream_name: remotion-maps
  upstream_license: MIT
  attribution: sickn33 / AAS contributors
  tier: bulk
  synced_at: "2026-12-17T21:51:28Z"
  upstream_category: development
  upstream_tags: remotion-maps, video
---

# Remotion map shots

## When to Use

Plan a reproducible map animation in Remotion and keep route overlays aligned with the camera.

## Prerequisites

Identify the coordinate system, longitude and latitude order, bounds, aspect ratio and permitted imagery. Prefer a licensed local still for a fixed camera.

## How It Works

1. Project waypoints into the image coordinate space using its actual projection. Apply the same crop, scale and translation to the base and overlay. Split crossings at the antimeridian before interpolation.
2. Measure cumulative projected segment lengths and reveal distance by frame fraction. For a moving camera, recalculate screen positions from the same camera state and wait for required tiles before capture.

## Examples

> Reveal a route with two straight legs of 30 and 70 pixels over 101 frames.

### Verification

At local frame 30 the marker should reach the bend. At frame 100 it should reach the endpoint. Check both pins after resizing.

## Limitations

Pixel speed does not measure geographic speed. Live tiles can vary or incur charges. Keep attribution visible and avoid transmitting private coordinates.

## Safety and side effects

Use supplied examples or an authorized local project in read-only mode. Return a proposed change and its checks. Keep private inputs local and label any checks you could not perform.

## Sources and related skills

[Project reference at a fixed revision](https://github.com/remotion-dev/skills/tree/5aa7ec5dea3e3f8dcb97345393b05a4f43648e1a/skills/remotion-maps)

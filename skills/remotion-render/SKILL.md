---
name: remotion-render
description: Export a Remotion video
license: MIT
risk: unknown
version: 4.0.526
date_added: 2026-09-21
metadata:
  origin: upstream
  source: sickn33/agentic-awesome-skills
  source_path: skills/remotion-render/SKILL.md
  source_commit: 7de30a6ffb7852ad7c4fc51a8c75cb918cef42cc
  source_url: "https://github.com/sickn33/agentic-awesome-skills/tree/7de30a6ffb7852ad7c4fc51a8c75cb918cef42cc/skills/remotion-render"
  upstream_name: remotion-render
  upstream_license: MIT
  attribution: sickn33 / AAS contributors
  tier: bulk
  synced_at: "2026-12-12T17:58:47Z"
---

## When to Use
- Use to export an existing Remotion composition to a video file. Check the composition ID, output path and encoding options first.

## General rendering strategy

Render a video using:

```
npx remotion render
```

Full list of options: https://www.remotion.dev/docs/cli/render.md

Render a still using:

```
npx remotion still
```

Full list of options: https://www.remotion.dev/docs/cli/still.md

## Transparent videos

See [Transparent videos](transparent-videos.md) for alpha-compatible codec/pixel-format settings. Confirm composition ID, frame range, output path and installed CLI version before rendering. Use a new output and inspect actual frames, duration, audio and alpha on a contrasting background; the command exiting successfully alone does not establish visual correctness.


## Examples

> Export the final composition at its existing frame rate without overwriting yesterday's file.

Identify the composition, inspect its duration and frame rate, and choose a new output path. After rendering, verify the encoded dimensions, duration and first and last frames.

## Limitations

- Imported upstream skill; verify credentials, permissions, and safety boundaries before execution.
- Does not replace environment-specific validation, testing, or maintainer review.

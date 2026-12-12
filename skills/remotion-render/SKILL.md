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
  source_commit: 9291f6b905c9a1743dbfed38af174dec1a8e722d
  source_url: "https://github.com/sickn33/agentic-awesome-skills/tree/9291f6b905c9a1743dbfed38af174dec1a8e722d/skills/remotion-render"
  upstream_name: remotion-render
  upstream_license: MIT
  attribution: sickn33 / AAS contributors
  tier: bulk
  synced_at: "2026-12-12T07:41:17Z"
---

## When to Use
- Use when this upstream workflow matches the user's stated goal.
- Use when the task requires the procedures documented in this skill.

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

```text
User: Apply this skill to my current task.
Assistant: Follow the workflow in this skill, cite limitations, and ask before risky steps.
```

## Limitations

- Imported upstream skill; verify credentials, permissions, and safety boundaries before execution.
- Does not replace environment-specific validation, testing, or maintainer review.

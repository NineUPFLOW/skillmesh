---
name: remotion-studio
description: Diagnose a missing or incorrect composition preview in Remotion Studio using local project evidence.
license: MIT
risk: safe
date_added: 2026-12-14
metadata:
  origin: upstream
  source: sickn33/agentic-awesome-skills
  source_path: skills/remotion-studio/SKILL.md
  source_commit: 65ee05ebada115b56f09981271188e5a31868344
  source_url: "https://github.com/sickn33/agentic-awesome-skills/tree/65ee05ebada115b56f09981271188e5a31868344/skills/remotion-studio"
  upstream_name: remotion-studio
  upstream_license: MIT
  attribution: sickn33 / AAS contributors
  tier: bulk
  synced_at: "2026-12-15T23:27:31Z"
  upstream_category: development
  upstream_tags: remotion-studio, video
---

# Remotion Studio preview diagnosis

## When to Use

Diagnose a missing or incorrect composition preview in Remotion Studio using local project evidence.

## Prerequisites

Identify the project root, registered entry file, installed CLI version and intended composition ID. Compare the active Studio session with the project path.

## How It Works

1. Trace registerRoot to the Composition declaration. Compare default props with Studio overrides and inspect calculateMetadata results for duration and dimensions. Separate a missing registration from a render exception.
2. Use the existing preview timeline to inspect the first, transition and last frames. Record frame numbers, props and the earliest relevant error. Check asset paths relative to the configured public directory.

## Examples

> A title appears in Studio but disappears in the exported clip.

### Verification

Compare the same frame and input props. If Studio alone overrides the title, report the differing prop and propose a shared input fixture.

## Limitations

A working preview cannot prove headless rendering parity. Avoid starting another server, exposing local ports or sharing private preview links.

## Safety and side effects

Use supplied examples or an authorized local project in read-only mode. Return a proposed change and its checks. Keep private inputs local and label any checks you could not perform.

## Sources and related skills

[Project reference at a fixed revision](https://github.com/remotion-dev/skills/tree/5aa7ec5dea3e3f8dcb97345393b05a4f43648e1a/skills/remotion-studio)

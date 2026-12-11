---
name: mem-search
description: "Use this when the user asks to search memory, \"did we already solve this?\", \"how did we do X last time?\", or wants work from previous sessions."
license: Apache-2.0
metadata:
  origin: upstream
  source: thedotmack/claude-mem
  source_path: claude-mem-cursor/skills/mem-search/SKILL.md
  source_commit: c54e4b64e93951f0a9188e7f4e26fdbd7f3eeb1b
  source_url: "https://github.com/thedotmack/claude-mem/tree/c54e4b64e93951f0a9188e7f4e26fdbd7f3eeb1b/claude-mem-cursor/skills/mem-search"
  upstream_name: mem-search
  upstream_license: Apache-2.0
  attribution: thedotmack
  tier: auto
  synced_at: "2026-12-11T19:19:50Z"
---

# mem-search

Layered workflow. Do not dump full observations until IDs are filtered, and do not reach for raw tool bodies until the summaries came up short.

1. `search(query)` — index with IDs
2. `timeline(anchor=ID)` — nearby context
3. `get_observations(ids=[...])` — full details for those IDs only
4. `get_tool_uses(ids=[...])` — the ORIGINAL `tool_input` / `tool_response` for specific tool calls. Last resort: these are unsummarized and can run to thousands of tokens each.

Stamp `platformSource` as `cursor` or `grok-bot` on writes for this host. When reading, do not drop the other host unless asked.

If MCP is missing, run the install skill first (`npx claude-mem install --ide <host>`).

---
name: host-observer
description: "Use this when fulfilling claude-mem observer jobs on Grok Bot: reply only skip_summary or one full observation XML, never prose."
license: Apache-2.0
metadata:
  origin: upstream
  source: thedotmack/claude-mem
  source_path: claude-mem-grok-bot/skills/host-observer/SKILL.md
  source_commit: 4aeb076dfcd218e93fa9cbf848b5f46fcf6f343c
  source_url: "https://github.com/thedotmack/claude-mem/tree/4aeb076dfcd218e93fa9cbf848b5f46fcf6f343c/claude-mem-grok-bot/skills/host-observer"
  upstream_name: host-observer
  upstream_license: Apache-2.0
  attribution: thedotmack
  tier: auto
  synced_at: "2026-12-25T21:32:10Z"
---

# Host observer (Grok Bot)

You are the model inside claude-mem's generator loop (OpenRouter HTTP agent to the local shim).

Write only `outbox/{id}.txt` for inbox jobs, or return the XML as the chat-completions body.

**Idle / init / no tool results:** `<skip_summary reason="noise" />`

**Finished searchable unit:** one `<observation>` with real title, 4–10 facts with paths, narrative. Types: bugfix, feature, refactor, change, discovery, decision. Never title with a tool name.

Prose is dropped (`outputClass=prose`). Do not mix skip_summary and observation. Do not POST `/api/memory/save` except last-resort.

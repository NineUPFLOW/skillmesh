---
name: telegram
description: Integracao completa com Telegram Bot API. Setup com BotFather, mensagens, webhooks, inline keyboards, grupos, canais. Boilerplates Node.js e Python.
license: MIT
tools: [claude-code, antigravity, cursor, gemini-cli, codex-cli]
risk: critical
author: renat
date_added: 2026-03-06
metadata:
  origin: upstream
  source: sickn33/agentic-awesome-skills
  source_path: skills/telegram/SKILL.md
  source_commit: 9291f6b905c9a1743dbfed38af174dec1a8e722d
  source_url: "https://github.com/sickn33/agentic-awesome-skills/tree/9291f6b905c9a1743dbfed38af174dec1a8e722d/skills/telegram"
  upstream_name: telegram
  upstream_license: MIT
  attribution: sickn33 / AAS contributors
  tier: bulk
  synced_at: "2026-12-12T07:41:18Z"
  upstream_tags: messaging, telegram, bots, webhooks
---

# Telegram Bot API - Integracao Profissional

## Detailed Guide

Read [the detailed guide](https://github.com/sickn33/agentic-awesome-skills/blob/9291f6b905c9a1743dbfed38af174dec1a8e722d/skills/telegram/references/detailed-guide.md) before executing this skill. It retains the complete procedure and reference material. Treat its safety, prerequisites, and validation requirements as mandatory. For focused work, load the relevant sections; for end-to-end work, read the guide completely.

Para os modelos locais, confira as dependências em [package.json](https://github.com/sickn33/agentic-awesome-skills/blob/9291f6b905c9a1743dbfed38af174dec1a8e722d/skills/telegram/assets/boilerplate/nodejs/package.json) para Node.js ou [requirements.txt](https://github.com/sickn33/agentic-awesome-skills/blob/9291f6b905c9a1743dbfed38af174dec1a8e722d/skills/telegram/assets/boilerplate/python/requirements.txt) para Python. Revise os arquivos antes de instalar dependências.

## When to Use This Skill

- When the user mentions "telegram" or related topics
- When the user mentions "bot telegram" or related topics
- When the user mentions "telegram bot" or related topics
- When the user mentions "api telegram" or related topics
- When the user mentions "chatbot telegram" or related topics
- When the user mentions "mensagem telegram" or related topics

## Do Not Use This Skill When

- The task is unrelated to telegram
- A simpler, more specific tool can handle the request
- The user needs general-purpose assistance without domain expertise

## Limitations
- Use this skill only when the task clearly matches the scope described above.
- Do not treat the output as a substitute for environment-specific validation, testing, or expert review.
- Stop and ask for clarification if required inputs, permissions, safety boundaries, or success criteria are missing.

## Execution boundaries

Examples are scoped integration fragments, not a production certification. Sending messages, registering webhooks, moderating chats and charging users require authorization for the actual account and recipients. Preserve pending updates; dropping them is a separate destructive decision. Use disposable fixtures for tests and never print bot tokens or private webhook URLs. The Python webhook boilerplate uses the library-managed lifecycle behind an HTTPS reverse proxy; no Flask health endpoint is provided.

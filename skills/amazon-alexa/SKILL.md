---
name: amazon-alexa
description: Integracao completa com Amazon Alexa para criar skills de voz inteligentes, transformar Alexa em assistente com Claude como cerebro (projeto Auri) e integrar com AWS ecosystem (Lambda, DynamoDB, Polly, Transcribe, Lex, Smart Home).
license: MIT
tools: [claude-code, antigravity, cursor, gemini-cli, codex-cli]
risk: critical
author: renat
date_added: 2026-03-06
metadata:
  origin: upstream
  source: sickn33/agentic-awesome-skills
  source_path: skills/amazon-alexa/SKILL.md
  source_commit: d09d0c647a932c5200b3dc71d1b94e0c33f08b51
  source_url: "https://github.com/sickn33/agentic-awesome-skills/tree/d09d0c647a932c5200b3dc71d1b94e0c33f08b51/skills/amazon-alexa"
  upstream_name: amazon-alexa
  upstream_license: MIT
  attribution: sickn33 / AAS contributors
  tier: bulk
  synced_at: "2026-12-17T21:51:27Z"
  upstream_tags: voice, alexa, aws, smart-home, iot
---

# AMAZON ALEXA — Voz Inteligente com Claude

## Detailed Guide

Read [the detailed guide](https://github.com/sickn33/agentic-awesome-skills/blob/d09d0c647a932c5200b3dc71d1b94e0c33f08b51/skills/amazon-alexa/references/detailed-guide.md) before executing this skill. It retains the complete procedure and reference material. Treat its safety, prerequisites, and validation requirements as mandatory. For focused work, load the relevant sections; for end-to-end work, read the guide completely.

## When to Use This Skill

- Use para projetar intents, frases de exemplo e respostas de voz de uma skill da Alexa.

## Do Not Use This Skill When

- The task is unrelated to amazon alexa
- A simpler, more specific tool can handle the request
- The user needs general-purpose assistance without domain expertise

## Limitations
- Use this skill only when the task clearly matches the scope described above.
- Do not treat the output as a substitute for environment-specific validation, testing, or expert review.
- Stop and ask for clarification if required inputs, permissions, safety boundaries, or success criteria are missing.

## Example

Prototype a read-only `ChatIntent` for one authorized test account. Verify the
interaction model and timeout in the ASK simulator before deploying; keep smart
home control disabled until account linking and device ownership checks pass.

---
name: us-watchlist-alerts
description: Evaluate a US equity watchlist against user-defined price thresholds and report timestamped observations.
license: MIT
tools: [claude, cursor, gemini, codex]
risk: safe
author: eli-alvarado
date_added: 2026-10-21
metadata:
  origin: upstream
  source: sickn33/agentic-awesome-skills
  source_path: skills/us-watchlist-alerts/SKILL.md
  source_commit: 2bca02e09c507dde1d94a2b1393deecd528d1218
  source_url: "https://github.com/sickn33/agentic-awesome-skills/tree/2bca02e09c507dde1d94a2b1393deecd528d1218/skills/us-watchlist-alerts"
  upstream_name: us-watchlist-alerts
  upstream_license: MIT
  attribution: sickn33 / AAS contributors
  tier: bulk
  synced_at: "2026-12-09T21:17:54Z"
  upstream_category: data
  upstream_tags: stocks, watchlist, price-alerts, market-brief, finance
---

# Us Watchlist Alerts

## When to Use

Evaluate a US equity watchlist against user-defined price thresholds and report timestamped observations.

## Workflow

1. Collect symbols, exchange, threshold and direction. Identify the data source and each quote's timestamp and session. Verify the trading calendar when session boundaries affect the evaluation.
2. Evaluate only quotes within the accepted freshness window. For a crossing alert use both the previous eligible observation and current one, and require a transition from the opposite side to the threshold or beyond. With a single quote report threshold status instead.
3. Return symbol, threshold, prior and current quotes, timestamp and result. Keep a local log if requested so an unchanged state does not emit another crossing. Report missing prices and time zone or adjustment differences.
4. The upstream toolkit offers optional automation. Inspect its chosen revision and scripts separately before use. This workflow does not place trades.

## Example

Given a prior eligible quote of 98 and a current quote of 100, record an upward crossing for a threshold of 100. Repeating the quote of 100 does not create another alert.

## Limitations

Provider-specific actions need the corresponding configured tool and authorization. Report any unavailable source or operation.

Upstream project: https://github.com/eli-alvarado/us-watchlist-alerts

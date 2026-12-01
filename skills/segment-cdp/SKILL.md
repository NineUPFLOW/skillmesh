---
name: segment-cdp
description: "Expert patterns for Segment Customer Data Platform including Analytics.js, server-side tracking, tracking plans with Protocols, identity resolution, destinations configuration, and data governance best practices. Use when: segment, analytics.js, customer data platform, cdp, tracking plan."
license: MIT
metadata:
  origin: upstream
  source: davila7/claude-code-templates
  source_path: cli-tool/components/skills/web-development/segment-cdp/SKILL.md
  source_commit: 95bddad8c25fd48d88797b6d14956fd42f2c3406
  source_url: "https://github.com/davila7/claude-code-templates/tree/95bddad8c25fd48d88797b6d14956fd42f2c3406/cli-tool/components/skills/web-development/segment-cdp"
  upstream_name: segment-cdp
  upstream_license: MIT
  attribution: davila7
  tier: community
  synced_at: "2026-12-01T15:19:59Z"
---

# Segment CDP

## Patterns

### Analytics.js Browser Integration

Client-side tracking with Analytics.js. Include track, identify, page,
and group calls. Anonymous ID persists until identify merges with user.


### Server-Side Tracking with Node.js

High-performance server-side tracking using @segment/analytics-node.
Non-blocking with internal batching. Essential for backend events,
webhooks, and sensitive data.


### Tracking Plan Design

Design event schemas using Object + Action naming convention.
Define required properties, types, and validation rules.
Connect to Protocols for enforcement.


## Anti-Patterns

### ❌ Dynamic Event Names

### ❌ Tracking Properties as Events

### ❌ Missing Identify Before Track

## ⚠️ Sharp Edges

| Issue | Severity | Solution |
|-------|----------|----------|
| Issue | medium | See docs |
| Issue | high | See docs |
| Issue | medium | See docs |
| Issue | high | See docs |
| Issue | low | See docs |
| Issue | medium | See docs |
| Issue | medium | See docs |
| Issue | high | See docs |

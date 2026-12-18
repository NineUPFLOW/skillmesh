---
name: mobile-onboarding
description: "A multi-screen mobile onboarding flow rendered as three phone frames side by side — splash, value-prop, sign-in. Status bar, swipe dots, primary CTA. Use when the brief mentions \"mobile onboarding\", \"iOS onboarding\", \"phone signup\", or \"移动端引导\"."
license: Apache-2.0
triggers: [mobile onboarding, ios onboarding, android onboarding, phone signup, app onboarding, "移动端引导"]
metadata:
  origin: upstream
  source: nexu-io/open-design
  source_path: design-templates/mobile-onboarding/SKILL.md
  source_commit: cf58d3857424853f2307c92566c48cdd314c2c12
  source_url: "https://github.com/nexu-io/open-design/tree/cf58d3857424853f2307c92566c48cdd314c2c12/design-templates/mobile-onboarding"
  upstream_name: mobile-onboarding
  upstream_license: Apache-2.0
  attribution: nexu-io
  tier: auto
  synced_at: "2026-12-18T10:24:36Z"
  upstream_tags: "mobile onboarding, ios onboarding, android onboarding, phone signup, app onboarding, 移动端引导"
---

# Mobile Onboarding Skill

Produce a three-screen mobile onboarding flow on a single HTML page.

## Workflow

1. Read DESIGN.md.
2. Identify the app + audience.
3. Layout: three phone frames side by side. Each phone:
   - Status bar (time, battery, signal).
   - Hero artwork or icon.
   - Headline + supporting paragraph.
   - 3-dot pagination.
   - Primary CTA (full-width pill button).
   - "Skip" or alt action top-right.
4. Last phone is the sign-in / continue-with options screen.
5. Strong typography, gentle gradients, accessible contrast.

## Output contract

```
<artifact identifier="mobile-onboarding-name" type="text/html" title="Mobile Onboarding">
<!doctype html>...</artifact>
```

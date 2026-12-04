---
name: ui-design-system
description: UI design system toolkit for Senior UI Designer including design token generation, component documentation, responsive design calculations, and developer handoff tools. Use for creating design systems, maintaining visual consistency, and facilitating design-dev collaboration.
license: MIT
metadata:
  origin: upstream
  source: davila7/claude-code-templates
  source_path: cli-tool/components/skills/creative-design/ui-design-system/SKILL.md
  source_commit: 6c4e8d621e509e2be982764886afd0fcfe4d1f0c
  source_url: "https://github.com/davila7/claude-code-templates/tree/6c4e8d621e509e2be982764886afd0fcfe4d1f0c/cli-tool/components/skills/creative-design/ui-design-system"
  upstream_name: ui-design-system
  upstream_license: MIT
  attribution: davila7
  tier: community
  synced_at: "2026-12-04T21:17:36Z"
---

# UI Design System

Professional toolkit for creating and maintaining scalable design systems.

## Core Capabilities
- Design token generation (colors, typography, spacing)
- Component system architecture
- Responsive design calculations
- Accessibility compliance
- Developer handoff documentation

## Key Scripts

### design_token_generator.py
Generates complete design system tokens from brand colors.

**Usage**: `python scripts/design_token_generator.py [brand_color] [style] [format]`
- Styles: modern, classic, playful
- Formats: json, css, scss

**Features**:
- Complete color palette generation
- Modular typography scale
- 8pt spacing grid system
- Shadow and animation tokens
- Responsive breakpoints
- Multiple export formats

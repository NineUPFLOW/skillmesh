---
name: ui-design-system
description: UI design system toolkit for Senior UI Designer including design token generation, component documentation, responsive design calculations, and developer handoff tools. Use for creating design systems, maintaining visual consistency, and facilitating design-dev collaboration.
license: MIT
metadata:
  origin: upstream
  source: davila7/claude-code-templates
  source_path: cli-tool/components/skills/creative-design/ui-design-system/SKILL.md
  source_commit: b104e8613c7c83b972bfe633c0d3ec016e68d379
  source_url: "https://github.com/davila7/claude-code-templates/tree/b104e8613c7c83b972bfe633c0d3ec016e68d379/cli-tool/components/skills/creative-design/ui-design-system"
  upstream_name: ui-design-system
  upstream_license: MIT
  attribution: davila7
  tier: community
  synced_at: "2026-12-30T21:18:03Z"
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

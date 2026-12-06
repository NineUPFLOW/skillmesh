---
name: agile-product-owner
description: Agile product ownership toolkit for Senior Product Owner including INVEST-compliant user story generation, sprint planning, backlog management, and velocity tracking. Use for story writing, sprint planning, stakeholder communication, and agile ceremonies.
license: MIT
metadata:
  origin: upstream
  source: davila7/claude-code-templates
  source_path: cli-tool/components/skills/business-marketing/agile-product-owner/SKILL.md
  source_commit: 28ca40e4858b33fd711d7765e0ea174e3d1e6f7c
  source_url: "https://github.com/davila7/claude-code-templates/tree/28ca40e4858b33fd711d7765e0ea174e3d1e6f7c/cli-tool/components/skills/business-marketing/agile-product-owner"
  upstream_name: agile-product-owner
  upstream_license: MIT
  attribution: davila7
  tier: community
  synced_at: "2026-12-06T11:42:52Z"
---

# Agile Product Owner

Complete toolkit for Product Owners to excel at backlog management and sprint execution.

## Core Capabilities
- INVEST-compliant user story generation
- Automatic acceptance criteria creation
- Sprint capacity planning
- Backlog prioritization
- Velocity tracking and metrics

## Key Scripts

### user_story_generator.py
Generates well-formed user stories with acceptance criteria from epics.

**Usage**: 
- Generate stories: `python scripts/user_story_generator.py`
- Plan sprint: `python scripts/user_story_generator.py sprint [capacity]`

**Features**:
- Breaks epics into stories
- INVEST criteria validation
- Automatic point estimation
- Priority assignment
- Sprint planning with capacity

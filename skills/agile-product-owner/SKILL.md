---
name: agile-product-owner
description: Agile product ownership toolkit for Senior Product Owner including INVEST-compliant user story generation, sprint planning, backlog management, and velocity tracking. Use for story writing, sprint planning, stakeholder communication, and agile ceremonies.
license: MIT
metadata:
  origin: upstream
  source: davila7/claude-code-templates
  source_path: cli-tool/components/skills/business-marketing/agile-product-owner/SKILL.md
  source_commit: 26a999b59e82b07c191652b4c2b782c841976fff
  source_url: "https://github.com/davila7/claude-code-templates/tree/26a999b59e82b07c191652b4c2b782c841976fff/cli-tool/components/skills/business-marketing/agile-product-owner"
  upstream_name: agile-product-owner
  upstream_license: MIT
  attribution: davila7
  tier: community
  synced_at: "2026-12-02T21:17:46Z"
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

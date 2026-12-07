---
name: geo-technical
description: "Technical SEO audit with GEO-specific checks — crawlability, indexability, security, performance, SSR, and AI crawler access"
license: MIT
compatibility: "Docs-only; upstream helper scripts and templates are not bundled. Site audits need network access to the target site; PDF reports need pandoc and headless Chrome."
allowed-tools: Read, Grep, Glob, Bash, WebFetch, Write
risk: safe
author: geo-seo-claude
version: 1.0.0
date_added: 2026-09-20
metadata:
  origin: upstream
  source: sickn33/agentic-awesome-skills
  source_path: skills/geo-technical/SKILL.md
  source_commit: 286110ba21ec88c52ba7f59a69d5bbe4c0d18cc5
  source_url: "https://github.com/sickn33/agentic-awesome-skills/tree/286110ba21ec88c52ba7f59a69d5bbe4c0d18cc5/skills/geo-technical"
  upstream_name: geo-technical
  upstream_license: MIT
  attribution: sickn33 / AAS contributors
  tier: bulk
  synced_at: "2026-12-07T21:18:03Z"
  upstream_category: seo
  upstream_tags: geo, technical-seo, core-web-vitals, ssr, crawlability, security, performance
---

# GEO Technical SEO Audit

## Purpose

Technical SEO forms the foundation of both traditional search visibility and AI search citation. A technically broken site cannot be crawled, indexed, or cited by any platform. This skill audits 8 categories of technical health with specific attention to GEO requirements — including content available in raw HTML and platform-specific crawler access. Rendering and retrieval capabilities vary; crawler permission alone does not ensure indexing or citation.


## Contents

- [How to Use This Skill](https://github.com/sickn33/agentic-awesome-skills/blob/286110ba21ec88c52ba7f59a69d5bbe4c0d18cc5/skills/geo-technical/references/details.md)
- [Category 1: Crawlability (15 points)](https://github.com/sickn33/agentic-awesome-skills/blob/286110ba21ec88c52ba7f59a69d5bbe4c0d18cc5/skills/geo-technical/references/details.md)
- [Category 2: Indexability (12 points)](https://github.com/sickn33/agentic-awesome-skills/blob/286110ba21ec88c52ba7f59a69d5bbe4c0d18cc5/skills/geo-technical/references/details.md)
- [Category 3: Security (10 points)](https://github.com/sickn33/agentic-awesome-skills/blob/286110ba21ec88c52ba7f59a69d5bbe4c0d18cc5/skills/geo-technical/references/details.md)
- [Category 4: URL Structure (8 points)](https://github.com/sickn33/agentic-awesome-skills/blob/286110ba21ec88c52ba7f59a69d5bbe4c0d18cc5/skills/geo-technical/references/details.md)
- [Category 5: Mobile Optimization (10 points)](https://github.com/sickn33/agentic-awesome-skills/blob/286110ba21ec88c52ba7f59a69d5bbe4c0d18cc5/skills/geo-technical/references/details.md)
- [Category 6: Core Web Vitals (15 points)](https://github.com/sickn33/agentic-awesome-skills/blob/286110ba21ec88c52ba7f59a69d5bbe4c0d18cc5/skills/geo-technical/references/details.md)
- [Category 7: Server-Side Rendering (15 points) — CRITICAL FOR GEO](https://github.com/sickn33/agentic-awesome-skills/blob/286110ba21ec88c52ba7f59a69d5bbe4c0d18cc5/skills/geo-technical/references/details.md)
- [Category 8: Page Speed & Server Performance (15 points)](https://github.com/sickn33/agentic-awesome-skills/blob/286110ba21ec88c52ba7f59a69d5bbe4c0d18cc5/skills/geo-technical/references/details.md)
- [Category 9: Agent-Readiness Signals (non-scoring)](https://github.com/sickn33/agentic-awesome-skills/blob/286110ba21ec88c52ba7f59a69d5bbe4c0d18cc5/skills/geo-technical/references/details.md)
- [IndexNow Protocol](https://github.com/sickn33/agentic-awesome-skills/blob/286110ba21ec88c52ba7f59a69d5bbe4c0d18cc5/skills/geo-technical/references/details.md)
- [Overall Scoring](https://github.com/sickn33/agentic-awesome-skills/blob/286110ba21ec88c52ba7f59a69d5bbe4c0d18cc5/skills/geo-technical/references/details.md)
- [Output Format](https://github.com/sickn33/agentic-awesome-skills/blob/286110ba21ec88c52ba7f59a69d5bbe4c0d18cc5/skills/geo-technical/references/details.md)
- [Technical Score: XX/100](https://github.com/sickn33/agentic-awesome-skills/blob/286110ba21ec88c52ba7f59a69d5bbe4c0d18cc5/skills/geo-technical/references/details.md)
- [Score Breakdown](https://github.com/sickn33/agentic-awesome-skills/blob/286110ba21ec88c52ba7f59a69d5bbe4c0d18cc5/skills/geo-technical/references/details.md)
- [AI Crawler Access](https://github.com/sickn33/agentic-awesome-skills/blob/286110ba21ec88c52ba7f59a69d5bbe4c0d18cc5/skills/geo-technical/references/details.md)
- [Critical Issues (fix immediately)](https://github.com/sickn33/agentic-awesome-skills/blob/286110ba21ec88c52ba7f59a69d5bbe4c0d18cc5/skills/geo-technical/references/details.md)
- [Warnings (fix this month)](https://github.com/sickn33/agentic-awesome-skills/blob/286110ba21ec88c52ba7f59a69d5bbe4c0d18cc5/skills/geo-technical/references/details.md)
- [Recommendations (optimize this quarter)](https://github.com/sickn33/agentic-awesome-skills/blob/286110ba21ec88c52ba7f59a69d5bbe4c0d18cc5/skills/geo-technical/references/details.md)
- [Agent-Readiness Signals (non-scoring)](https://github.com/sickn33/agentic-awesome-skills/blob/286110ba21ec88c52ba7f59a69d5bbe4c0d18cc5/skills/geo-technical/references/details.md)
- [Detailed Findings](https://github.com/sickn33/agentic-awesome-skills/blob/286110ba21ec88c52ba7f59a69d5bbe4c0d18cc5/skills/geo-technical/references/details.md)

## When to Use

- You need a Generative Engine Optimization task for a website: audit, citability, crawlers, schema, llms.txt, content, platform tuning, or client reporting.
- Run read-only analysis first; propose site changes before making any.

## Limitations

- Audits are read-only analysis; never publish, deploy, or modify the target site without explicit approval.
- Scores and citation likelihoods are heuristics, not guarantees from AI search platforms.
- Docs-only import: upstream scripts, agents, hooks, and schema templates are not bundled.

### Example

```bash
curl -s https://example.com/robots.txt
curl -s https://example.com/llms.txt
```

> Adapted from [zubair-trabzada/geo-seo-claude](https://github.com/zubair-trabzada/geo-seo-claude) (MIT); frontmatter, When to Use/Limitations, and safety boundaries added for upstream compliance. Docs-only import: upstream runtime helpers not bundled.

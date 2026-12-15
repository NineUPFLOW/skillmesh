---
name: mcp-ledger-blitz
description: Audit MCP and agent skill manifests, check directory listings for duplicates and prepare a per-destination submission plan.
license: MIT
risk: critical
author: FlicLabs
date_added: 2026-12-12
metadata:
  origin: upstream
  source: sickn33/agentic-awesome-skills
  source_path: skills/mcp-ledger-blitz/SKILL.md
  source_commit: 65ee05ebada115b56f09981271188e5a31868344
  source_url: "https://github.com/sickn33/agentic-awesome-skills/tree/65ee05ebada115b56f09981271188e5a31868344/skills/mcp-ledger-blitz"
  upstream_name: mcp-ledger-blitz
  upstream_license: MIT
  attribution: sickn33 / AAS contributors
  tier: bulk
  synced_at: "2026-12-15T23:27:30Z"
  upstream_category: development
---

# MCP and skill distribution review

## When to Use

Use before submitting a public MCP server or skill to registries. A plugin that loads locally can still point to a missing package or duplicate an existing entry under an old name.

## Prerequisites

Identify the public repository, release commit, supported clients and approved targets. Start with local files. Keep private repository details, environment values and credentials out of external queries.

## How It Works

1. Compare package name, version, entry point and transport in `server.json`, client manifests and published documentation. Check that each declared file exists at the intended revision. For skills, check the directory name, frontmatter, relative links and license notice. Inspect configuration as data without launching the server.
2. Build one row per target. Include the current submission policy, accepted format, canonical URL, previous project names, existing listing and any open or merged proposal. For an authorized public query, search both the directory and its PR history. Treat inaccessible results as unknown.
3. Group aliases by repository and package identity. Skip duplicates and archived targets. For missing entries, draft the smallest compliant change locally. Include the source and date for any metrics. Leave unverifiable claims out.
4. Present each destination, account, draft and potential cost. Stop at the plan unless the user approves that exact submission. Approval for a fork, push, PR, form or fee applies only to the named action. Respect manual review, sign-in and CAPTCHA requirements. Recheck for duplicates immediately before a submission and reconcile its URL before any retry.

## Examples

A renamed server appears absent by display name. Its old entry has the same package and redirects to the current repository. Return the existing entry and propose a correction to its label. Count zero new submissions.

## Limitations

Client schemas and registry rules change independently. A valid local manifest does not prove listing eligibility. No hosted ledger, paid service or bulk submission is required.

## Source

Adapted from [FlicLabs](https://github.com/FlicLabs/awesome-mcp-and-skills/tree/b6968ca976069760e3a134085f0142391ac2fabf/skills/mcp-ledger-blitz) under MIT. The catalog adaptation separates inspection from publication.

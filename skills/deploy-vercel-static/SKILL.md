---
name: deploy-vercel-static
description: Use this plugin when the user wants to deploy an accepted static web artifact to Vercel or prepare an equivalent deployment handoff with preview and production URLs.
license: MIT
metadata:
  origin: upstream
  source: nexu-io/open-design
  source_path: plugins/spec/examples/deploy-vercel-static/SKILL.md
  source_commit: d135716440d37817a35256debba056e291543eff
  source_url: "https://github.com/nexu-io/open-design/tree/d135716440d37817a35256debba056e291543eff/plugins/spec/examples/deploy-vercel-static"
  upstream_name: deploy-vercel-static
  upstream_license: MIT
  attribution: nexu-io
  tier: auto
  synced_at: "2026-12-24T21:38:08Z"
---

# Deploy Vercel Static

## Workflow

1. Confirm the artifact path, project name, and whether this is preview-only or production.
2. Validate that the artifact can run as a static web surface.
3. Prepare deployment files if needed.
4. Ask for confirmation before deployment.
5. Deploy or produce exact deployment instructions and return links.

## Output Contract

Produce `deploy-summary.md` and a preview URL, production URL, or prepared command list.

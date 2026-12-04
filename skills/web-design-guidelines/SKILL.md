---
name: web-design-guidelines
description: "Review UI code for Web Interface Guidelines compliance. Use when asked to \"review my UI\", \"check accessibility\", \"audit design\", \"review UX\", or \"check my site against best practices\"."
license: MIT
metadata:
  origin: upstream
  source: davila7/claude-code-templates
  source_path: cli-tool/components/skills/creative-design/web-design-guidelines/SKILL.md
  source_commit: b3f7377ed6802ba4c944b577562b3a8beb4cb8b0
  source_url: "https://github.com/davila7/claude-code-templates/tree/b3f7377ed6802ba4c944b577562b3a8beb4cb8b0/cli-tool/components/skills/creative-design/web-design-guidelines"
  upstream_name: web-design-guidelines
  upstream_license: MIT
  attribution: davila7
  tier: community
  synced_at: "2026-12-04T04:06:42Z"
---

# Web Interface Guidelines

Review files for compliance with Web Interface Guidelines.

## How It Works

1. Fetch the latest guidelines from the source URL below
2. Read the specified files (or prompt user for files/pattern)
3. Check against all rules in the fetched guidelines
4. Output findings in the terse `file:line` format

## Guidelines Source

Fetch fresh guidelines before each review:

```
https://raw.githubusercontent.com/vercel-labs/web-interface-guidelines/main/command.md
```

Use WebFetch to retrieve the latest rules. The fetched content contains all the rules and output format instructions.

## Usage

When a user provides a file or pattern argument:
1. Fetch guidelines from the source URL above
2. Read the specified files
3. Apply all rules from the fetched guidelines
4. Output findings using the format specified in the guidelines

If no files specified, ask the user which files to review.

---
name: deslop
description: Remove AI-generated code slop from a branch. Use when cleaning up AI-generated code, removing unnecessary comments, defensive checks, or type casts. Checks diff against main and fixes style inconsistencies.
license: MIT
metadata:
  origin: upstream
  source: davila7/claude-code-templates
  source_path: cli-tool/components/skills/sentry/deslop/SKILL.md
  source_commit: 4cf8d5081e80e273b2fc844120bd90a441eea0ea
  source_url: "https://github.com/davila7/claude-code-templates/tree/4cf8d5081e80e273b2fc844120bd90a441eea0ea/cli-tool/components/skills/sentry/deslop"
  upstream_name: deslop
  upstream_license: MIT
  attribution: davila7
  tier: community
  synced_at: "2026-12-13T05:56:50Z"
---

# Remove AI Code Slop

Check the diff against main and remove all AI-generated slop introduced in this branch.

## What to Remove

- Extra comments that a human wouldn't add or are inconsistent with the rest of the file
- Extra defensive checks or try/catch blocks that are abnormal for that area of the codebase (especially if called by trusted/validated codepaths)
- Casts to `any` to get around type issues
- Inline imports in Python (move to top of file with other imports)
- Any other style that is inconsistent with the file

## Process

1. Get the diff against main: `git diff main...HEAD`
2. Review each changed file for slop patterns
3. Remove identified slop while preserving legitimate changes
4. Report a 1-3 sentence summary of what was changed

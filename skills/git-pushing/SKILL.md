---
name: git-pushing
description: "Stage, commit, and push git changes with conventional commit messages. Use when user wants to commit and push changes, mentions pushing to remote, or asks to save and push their work. Also activates when user says \"push changes\", \"commit and push\", \"push this\", \"push to github\", or similar git workflow requests."
license: MIT
metadata:
  origin: upstream
  source: davila7/claude-code-templates
  source_path: cli-tool/components/skills/development/git-pushing/SKILL.md
  source_commit: 1700a93c87f85bd3a2902ef1d6e27a63bd8ac8d1
  source_url: "https://github.com/davila7/claude-code-templates/tree/1700a93c87f85bd3a2902ef1d6e27a63bd8ac8d1/cli-tool/components/skills/development/git-pushing"
  upstream_name: git-pushing
  upstream_license: MIT
  attribution: davila7
  tier: community
  synced_at: "2026-12-20T09:14:48Z"
---

# Git Push Workflow

Stage all changes, create a conventional commit, and push to the remote branch.

## When to Use

Automatically activate when the user:

- Explicitly asks to push changes ("push this", "commit and push")
- Mentions saving work to remote ("save to github", "push to remote")
- Completes a feature and wants to share it
- Says phrases like "let's push this up" or "commit these changes"

## Workflow

**ALWAYS use the script** - do NOT use manual git commands:

```bash
bash skills/git-pushing/scripts/smart_commit.sh
```

With custom message:

```bash
bash skills/git-pushing/scripts/smart_commit.sh "feat: add feature"
```

Script handles: staging, conventional commit message, Claude footer, push with -u flag.

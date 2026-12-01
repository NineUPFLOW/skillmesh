---
name: bash-defensive-patterns
description: Master defensive Bash programming techniques for production-grade scripts. Use when writing robust shell scripts, CI/CD pipelines, or system utilities requiring fault tolerance and safety.
license: MIT
risk: safe
date_added: 2026-02-27
metadata:
  origin: upstream
  source: sickn33/agentic-awesome-skills
  source_path: skills/bash-defensive-patterns/SKILL.md
  source_commit: dcf0f610a4f4dbba623a580df45b4373b7d14e71
  source_url: "https://github.com/sickn33/agentic-awesome-skills/tree/dcf0f610a4f4dbba623a580df45b4373b7d14e71/skills/bash-defensive-patterns"
  upstream_name: bash-defensive-patterns
  upstream_license: MIT
  attribution: sickn33 / AAS contributors
  tier: bulk
  synced_at: "2026-12-01T11:21:40Z"
---

# Bash Defensive Patterns

Comprehensive guidance for writing production-ready Bash scripts using defensive programming techniques, error handling, and safety best practices to prevent common pitfalls and ensure reliability.

## Use this skill when

- Writing production automation scripts
- Building CI/CD pipeline scripts
- Creating system administration utilities
- Developing error-resilient deployment automation
- Writing scripts that must handle edge cases safely
- Building maintainable shell script libraries
- Implementing comprehensive logging and monitoring
- Creating scripts that must work across different platforms

## Do not use this skill when

- You need a single ad-hoc shell command, not a script
- The target environment requires strict POSIX sh only
- The task is unrelated to shell scripting or automation

## Instructions

1. Confirm the target shell, OS, and execution environment.
2. Enable strict mode and safe defaults from the start.
3. Validate inputs, quote variables, and handle files safely.
4. Add logging, error traps, and basic tests.
5. Require explicit user approval before running destructive, irreversible, or high-impact operations.

## Safety

- Require explicit user approval and confirmation before running destructive, irreversible, or high-impact operations.
- Confirm the exact target before deleting resources or applying irreversible changes; ordinary requested edits remain within the user's authorized scope.
- Provide dry-run flags and preview changes before executing modifying actions.
- Do not run scripts or commands as root or with elevated privileges unless strictly authorized and necessary.

Refer to `resources/implementation-playbook.md` for detailed patterns, checklists, and templates.

## Resources

- `resources/implementation-playbook.md` for detailed patterns, checklists, and templates.

## Limitations
- Use this skill only when the task clearly matches the scope described above.
- Do not treat the output as a substitute for environment-specific validation, testing, or expert review.
- Does not authorize destructive or production operations outside the user's explicit scope.
- Stop and ask for clarification if required inputs, permissions, safety boundaries, or success criteria are missing.

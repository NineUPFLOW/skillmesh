---
name: guard
description: "Full safety mode: destructive command warnings + directory-scoped edits. Use for: full safety mode, guard against mistakes. (gstack)"
license: MIT
allowed-tools: [Bash, Read, AskUserQuestion]
triggers: [full safety mode, guard against mistakes, maximum safety]
version: 0.1.0
metadata:
  origin: upstream
  source: garrytan/gstack
  source_path: guard/SKILL.md
  source_commit: 2c4f157d933b7d326d70178d2a6bc11ab982b504
  source_url: "https://github.com/garrytan/gstack/tree/2c4f157d933b7d326d70178d2a6bc11ab982b504/guard"
  upstream_name: guard
  upstream_license: MIT
  attribution: garrytan
  tier: auto
  synced_at: "2026-12-29T13:43:57Z"
  upstream_tags: full safety mode, guard against mistakes, maximum safety
---

<!-- AUTO-GENERATED from SKILL.md.tmpl — do not edit directly -->
<!-- Regenerate: bun run gen:skill-docs -->

# /guard — Full Safety Mode

Activates both destructive command warnings and directory-scoped edit restrictions.
This is the combination of `/careful` + `/freeze` in a single command.

**Dependency note:** This skill references hook scripts from the sibling `/careful`
and `/freeze` skill directories. Both must be installed (they are installed together
by the gstack setup script).

## Setup

Turn on every destructive-command check for this session, in Codex and in
subagents too; pass on what it says if it isn't `CAREFUL_SESSION=on`:
```bash
bash "$HOME/.claude/skills/gstack/careful/bin/careful-session.sh" on
```

Ask the user which directory to restrict edits to. Use AskUserQuestion:

- Question: "Guard mode: which directory should edits be restricted to? Destructive command warnings are now on. Files outside the chosen path will be blocked from editing."
- Text input (not multiple choice) — the user types a path.

Once the user provides a directory path:

Set the user-selected boundary with the shared writer, which resolves a physical absolute path and serializes replacement with investigation cleanup:
```bash
bash "$HOME/.claude/skills/gstack/freeze/bin/freeze-state.sh" set "<user-provided-path>"
```

On helper failure, do not claim the boundary is active. Preserve the state and report recovery; never bypass the shared writer with a direct write or deletion.

Tell the user:
- "**Guard mode active.** Two protections are now running:"
- "1. **Destructive command guard** — rm -rf, SQL DELETE and DROP TABLE, force-push, etc. warn before executing (overridable); catastrophic shapes (recursive delete of /, ~ or a system folder, force-push to main or the default branch, wiping a disk) are hard-denied"
- "2. **Edit boundary** — file edits restricted to `<path>/`. Edits outside this directory are blocked."
- "To remove the persistent edit boundary, run `/unfreeze`. Ending the session stops its hooks but does not delete that boundary."
- Who the edit boundary restricts: this session only when the helper printed `FREEZE_SCOPE=session`, every session without its own when it printed `shared`. Pass on any `FREEZE_NOTE`.

## What's protected

See `/careful` for the full list of destructive command patterns and safe exceptions.
Its SQL rule applies here too: get a yes before any SQL that deletes rows, with
or without a `WHERE`, through any tool. The hook never sees database or MCP tools,
or SQL in a file.
See `/freeze` for how edit boundary enforcement works.

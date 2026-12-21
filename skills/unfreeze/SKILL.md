---
name: unfreeze
description: "Clear the freeze boundary set by /freeze, allowing edits to all directories again. Use for: unfreeze edits, unlock all directories. (gstack)"
license: MIT
allowed-tools: [Bash, Read]
triggers: [unfreeze edits, unlock all directories, remove edit restrictions]
version: 0.1.0
metadata:
  origin: upstream
  source: garrytan/gstack
  source_path: unfreeze/SKILL.md
  source_commit: 0b18d90abcfb72052adc6e0ecdca8547f862d7c5
  source_url: "https://github.com/garrytan/gstack/tree/0b18d90abcfb72052adc6e0ecdca8547f862d7c5/unfreeze"
  upstream_name: unfreeze
  upstream_license: MIT
  attribution: garrytan
  tier: auto
  synced_at: "2026-12-21T23:17:25Z"
  upstream_tags: unfreeze edits, unlock all directories, remove edit restrictions
---

<!-- AUTO-GENERATED from SKILL.md.tmpl — do not edit directly -->
<!-- Regenerate: bun run gen:skill-docs -->

# /unfreeze — Clear Freeze Boundary

Remove the edit restriction set by `/freeze`, allowing edits to all directories.

## Clear the boundary

```bash
bash "$HOME/.claude/skills/gstack/freeze/bin/freeze-state.sh" clear
```

This is explicit user-requested removal, not investigation cleanup. The shared writer serializes it with acquisition, replacement and owner-checked release. On `FREEZE_BUSY` or unexpected state, leave everything untouched and report recovery; never delete state or a possibly active mutation lock directly.

Tell the user the result. Note that `/freeze` hooks are still registered for the
session — they will just allow everything since no state file exists. To re-freeze,
run `/freeze` again.

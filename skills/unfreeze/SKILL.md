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
  source_commit: e5d29ccd21d36e8a71e18755bb15015ebf4d8794
  source_url: "https://github.com/garrytan/gstack/tree/e5d29ccd21d36e8a71e18755bb15015ebf4d8794/unfreeze"
  upstream_name: unfreeze
  upstream_license: MIT
  attribution: garrytan
  tier: auto
  synced_at: "2026-12-27T11:02:13Z"
  upstream_tags: unfreeze edits, unlock all directories, remove edit restrictions
---

<!-- AUTO-GENERATED from SKILL.md.tmpl — do not edit directly -->
<!-- Regenerate: bun run gen:skill-docs -->

# /unfreeze — Clear Freeze Boundary

Remove the edit restriction that applies to this session: its own `/freeze`
boundary, or the shared one when it has none. Other sessions keep theirs.

## Clear the boundary

```bash
bash "$HOME/.claude/skills/gstack/freeze/bin/freeze-state.sh" clear
```

This is explicit user-requested removal, not investigation cleanup. The shared writer serializes it with acquisition, replacement and owner-checked release. On `FREEZE_BUSY` or unexpected state, leave everything untouched and report recovery; never delete state or a possibly active mutation lock directly.

Tell the user the result, including any `FREEZE_NOTE`: a shared boundary may still
apply after this session's own is gone. The `/freeze` hooks stay registered for the
session and allow everything once no boundary applies to it. To re-freeze, run
`/freeze` again.

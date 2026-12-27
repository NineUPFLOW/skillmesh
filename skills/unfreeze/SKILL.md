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
  source_commit: 0e90804552d315be43138e35eb011e1998c98b02
  source_url: "https://github.com/garrytan/gstack/tree/0e90804552d315be43138e35eb011e1998c98b02/unfreeze"
  upstream_name: unfreeze
  upstream_license: MIT
  attribution: garrytan
  tier: auto
  synced_at: "2026-12-27T21:42:08Z"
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

---
name: figmamcp
description: "Use when reading or editing a Figma file through the figmamcp server — inspecting nodes; creating or modifying shapes, frames, text, styles, variables, components, instances, annotations, or prototype reactions; and recovering from the server's structured errors. Explains the plugin's hard constraints (scope locking, name verification, batch validation) and how to pick the right tool."
license: MIT
metadata:
  origin: upstream
  source: davila7/claude-code-templates
  source_path: cli-tool/components/skills/creative-design/figmamcp/SKILL.md
  source_commit: 8094477818a4537e2f002071eb273e49cecdec53
  source_url: "https://github.com/davila7/claude-code-templates/tree/8094477818a4537e2f002071eb273e49cecdec53/cli-tool/components/skills/creative-design/figmamcp"
  upstream_name: figmamcp
  upstream_license: MIT
  attribution: davila7
  tier: community
  synced_at: "2026-12-11T07:36:56Z"
---

# figmamcp

figmamcp lets an agent read and edit a live Figma document through a plugin that **enforces** safety constraints at execution time. Two things to internalize before acting:

1. **Discover before acting.** Every workflow that touches a node starts with a read (`page_info` → `node_info`). IDs and names the user gives you may be stale; verify them.
2. **The plugin can refuse you.** Hard constraints (scope, name verification, per-item batch checks) are checked inside Figma and return structured error codes. There is no way around them — plan calls to comply up front.
3. **Explicit variable scopes.** When creating a new variable, you **must** explicitly provide its `scopes`.

## References

Load the one you need:

- **[references/constraints.md](https://github.com/davila7/claude-code-templates/blob/8094477818a4537e2f002071eb273e49cecdec53/cli-tool/components/skills/creative-design/figmamcp/references/constraints.md)** — the hard rules the plugin enforces (scope locking, name verification, no implicit selection, batch validation, URL IDs) and what to do when a constraint forbids the request.
- **[references/error-playbook.md](https://github.com/davila7/claude-code-templates/blob/8094477818a4537e2f002071eb273e49cecdec53/cli-tool/components/skills/creative-design/figmamcp/references/error-playbook.md)** — every structured error code and its correct recovery.
- **[references/workflows.md](https://github.com/davila7/claude-code-templates/blob/8094477818a4537e2f002071eb273e49cecdec53/cli-tool/components/skills/creative-design/figmamcp/references/workflows.md)** — the discover-before-acting pattern and canonical recipes (find-and-update text, create-in-frame, edit-by-URL, bulk text replacement).
- **[references/tool-selection.md](https://github.com/davila7/claude-code-templates/blob/8094477818a4537e2f002071eb273e49cecdec53/cli-tool/components/skills/creative-design/figmamcp/references/tool-selection.md)** — choosing among overlapping tools, `node_info` field selection (fast vs slow), batch vs single, and streaming progress.

The same content is available over the MCP connection as resources under `figmamcp://guide/*`.

---
name: od-plugin-contribute-open-design
description: Open a pull request adding a local OpenDesign plugin to the OpenDesign community catalog using gh CLI.
license: Apache-2.0
triggers: [contribute plugin, open design pr, github pull request]
metadata:
  origin: upstream
  source: nexu-io/open-design
  source_path: plugins/_official/examples/od-plugin-contribute-open-design/SKILL.md
  source_commit: cf58d3857424853f2307c92566c48cdd314c2c12
  source_url: "https://github.com/nexu-io/open-design/tree/cf58d3857424853f2307c92566c48cdd314c2c12/plugins/_official/examples/od-plugin-contribute-open-design"
  upstream_name: od-plugin-contribute-open-design
  upstream_license: Apache-2.0
  attribution: nexu-io
  tier: auto
  synced_at: "2026-12-18T10:24:36Z"
  upstream_tags: contribute plugin, open design pr, github pull request
---

# Contribute Plugin to OpenDesign

Use this workflow when the active project contains a copied plugin folder and the user wants to propose it for the OpenDesign community catalog.

## Workflow

1. Read the active plugin inputs. `plugin_context_path` is the copied plugin folder relative to the project working directory.
2. Inspect the copied plugin's manifest, skill instructions, examples, and compatibility metadata.
3. Call the local daemon endpoint instead of hand-rolling GitHub commands:
   `curl -sS -X POST "$OD_DAEMON_URL/api/projects/$OD_PROJECT_ID/plugins/contribute-open-design" -H 'content-type: application/json' -d '{"path":"<plugin_context_path>"}'`
4. Read the JSON response. If `ok` is true, report the PR URL, branch name when present in the log, and any useful validation summary.
5. If the endpoint fails, report its `message`, `code`, and useful log lines. When authentication is missing, tell the user to run `gh auth login --hostname github.com`.

Keep the pull request focused. Do not modify unrelated OpenDesign files unless a manifest validation issue requires a tiny supporting change.

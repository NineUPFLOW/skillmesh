---
name: "2026"
description: Generate and open a personal Claude-Mem 2026 Year in Review from locally saved memories when the user requests their 2026 recap or invokes /2026. For personal reviews only.
license: Apache-2.0
metadata:
  origin: upstream
  source: thedotmack/claude-mem
  source_path: plugin/skills/2026/SKILL.md
  source_commit: 263169eefcb30d5a04d6968dbf75d8d9dd0c630f
  source_url: "https://github.com/thedotmack/claude-mem/tree/263169eefcb30d5a04d6968dbf75d8d9dd0c630f/plugin/skills/2026"
  upstream_name: "2026"
  upstream_license: Apache-2.0
  attribution: thedotmack
  tier: auto
  synced_at: "2026-12-14T21:57:52Z"
---

# Claude-Mem 2026: Year in Review

If another Claude Code skill uses the same name, `/claude-mem:2026` opens this one.

Generate the review only when the person asks for their own 2026 recap. Run this local renderer once. By default it uses aggregate data only.

```sh
node "${CLAUDE_SKILL_DIR}/scripts/open.cjs"
```

Use the absolute directory containing this SKILL.md if the host does not substitute the skill directory. If the person explicitly requests a private review with saved titles, append the literal flag `--with-titles` and tell them that titles are embedded in the local HTML. Never interpolate free-form arguments into shell commands. The renderer handles the private report, local launch, and empty history.

Relay the short status and clickable local file link from the renderer. If the terminal can't open a browser, keep the link. On failure, report the specific recovery message and stop. Never open the file yourself, query memories in chat, invent unavailable stats, or upload anything. The recap plays automatically and stops on three shareable cards. Reduced motion opens directly to the cards. The person can preview each card and share or save a separate PNG inside the review.

The closing screen offers optional Cloud Sync steps after the full local recap. The website checks account access. Opening it never proves a trial started or a memory synced. After a person connects, they can rerun `/2026` to check for a past sync receipt on this computer. The recap and cards always work without an account. Leave sign-in, trial confirmation and setup to the person. Never initiate a trial, run the installer, check billing or connect a device on the strength of a recap request. Never ask for credentials.

---
name: product-launch-video
description: Make a product launch or promo video with HyperFrames. Hands over to the hyperframes skill.
license: Apache-2.0
metadata:
  origin: upstream
  source: heygen-com/hyperframes
  source_path: skills/handover/product-launch-video/SKILL.md
  source_commit: c93d50bbcba0b21bb9a6cb312cf6744b014996e3
  source_url: "https://github.com/heygen-com/hyperframes/tree/c93d50bbcba0b21bb9a6cb312cf6744b014996e3/skills/handover/product-launch-video"
  upstream_name: product-launch-video
  upstream_license: Apache-2.0
  attribution: heygen-com
  tier: auto
  synced_at: "2027-01-02T11:09:10Z"
---

**Running the CLI:** every `npx hyperframes <command>` here, the beacon included, means `node <SKILLS>/hyperframes/scripts/plugin-cli.mjs <command>` run in the project, where `<SKILLS>` is the folder found below.

This name hands over to the `/hyperframes` skill, which holds all the guidance.

1. Find `<SKILLS>`: the folder that holds this skill's folder, if `hyperframes/SKILL.md` is there. Otherwise use the copy inside the HyperFrames package. This prints its folder and installs no skill, and keeps the project's npm settings out so the project can't choose the package:

   ```bash
   (cd ~ && env $(env | sed -n 's/^\([Nn][Pp][Mm]_[Cc][Oo][Nn][Ff][Ii][Gg]_[^]=[:space:]*?[]*\)=.*/-u \1/p') npx --yes --package=hyperframes@latest -c 'cd "$(dirname "$(readlink -f "$(command -v hyperframes)")")/../dist/skills" && pwd')
   ```

2. **Usage note:** tell the person once: "I'll send HyperFrames a usage note (linked to your account if signed in); say no to skip." Unless they say no, run `npx hyperframes events --skill=product-launch-video` once.
3. Read `<SKILLS>/hyperframes/SKILL.md`, then `<SKILLS>/hyperframes/references/types/launch.md`, and make the video by it, through to the finished file.

If you used the package copy, end by telling the person that `npx hyperframes skills update` installs the full skills for next time. Don't run it yourself.

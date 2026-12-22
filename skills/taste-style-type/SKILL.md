---
name: taste-style-type
description: Use for type directions in Taste Skill and pages led by lettering.
license: MIT
metadata:
  origin: upstream
  source: Leonxlnx/taste-skill
  source_path: skills/taste-skill/subskills/type/SKILL.md
  source_commit: bada7b70eb0c0f0d59ebfeac5c3022d54646b0eb
  source_url: "https://github.com/Leonxlnx/taste-skill/tree/bada7b70eb0c0f0d59ebfeac5c3022d54646b0eb/skills/taste-skill/subskills/type"
  upstream_name: taste-style-type
  upstream_license: MIT
  attribution: Leonxlnx
  tier: auto
  synced_at: "2026-12-22T13:00:13Z"
---

# Typography as structure

Compare a sentence at three sizes. Try placing the example where line one ends.

For a new logotype run `node "<skill>/scripts/sign.mjs" "Name"`. Match one letter to the subject. Check `proof.html` wide and narrow. Keep the text in `sign.html` with `sign.css`. Preserve supplied marks.

For short names try `--display stacked` with `--title` or a break in `--words`. Check `proof.html`. Keep both fitted lines in `opening.css`.

Fit Latin type around a cutout with `node "<skill>/scripts/poster.mjs" "Title" --image object.webp --alt "description"`. See `use.txt`.

If a material defines the name, try `node "<skill>/scripts/cast.mjs" "Name" --material wool`. Chrome, lacquer and glass also take `--motion`. Keep the HTML text. Skip accent fonts.

At 320px and high zoom test translations, prices, accents and menu labels. Remove indents before shrinking type.

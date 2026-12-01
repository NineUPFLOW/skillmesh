# Contributing

Thanks for improving the catalog. Two ways to help: add a skill, or add a source.

## Add a skill

```bash
git clone https://github.com/NineUPFLOW/skillmesh && cd skillmesh
python3 scripts/new.py my-skill --description "What it does. Use when ..."
$EDITOR skills/my-skill/SKILL.md
python3 scripts/validate.py
python3 scripts/build.py
python3 scripts/check.py
```

Then open a pull request. CI runs the same three commands.

### What a good skill looks like

- **One job.** A skill that does five things is followed for none of them.
- **A description with a trigger.** Say what it does and when to use it, in the
  first 200 characters, because that is what agents match on.
- **Steps, not essays.** Numbered process, concrete commands, expected output.
- **Failure modes.** Tell the agent what to do when the task does not fit.
- **No placeholders.** `TBD`, `your-org`, and invented URLs are rejected in review.

### Hard rules

| Rule | Why |
| --- | --- |
| `name` matches the directory, lowercase, hyphens, ≤ 64 chars | the Agent Skills spec requires it |
| `description` 20–1024 chars | it is the only text an agent sees before loading |
| body ≥ 120 chars, SKILL.md ≤ 128 KiB | avoids stubs and unwieldy files |
| no secrets, tokens or private keys | the repository is public |
| no absolute local paths | skills must work on any machine |
| relative links must resolve | broken references waste an agent's turn |

## Add an upstream source

Edit `config/sources.json`:

```json
{
  "id": "example",
  "repo": "owner/repo",
  "ref": "main",
  "tier": "community",
  "license": "MIT",
  "attribution": "owner",
  "include": "^skills/[^/]+/SKILL\\.md$"
}
```

Requirements:

1. The repository must publish an explicit permissive license (MIT, Apache-2.0,
   BSD, ISC, CC0, CC-BY, Unlicense).
2. `include` must be an anchored regular expression that matches only `SKILL.md`
   files.
3. Set `support_files: true` only when the skill folders contain scripts or
   references you want copied.
4. Run `python3 scripts/sync.py --only <id>` and check the diff.

Sources that require a per-skill license file can set
`"require_skill_license_file": true`.

## Licenses and attribution

- Original skills are MIT. Put `license: MIT` in the frontmatter.
- Synced skills keep their upstream license in `SOURCE.json`.
- Never remove attribution from a copied skill.
- If you are the owner of a repository and want it removed, open an issue. The
  source is deleted from `config/sources.json` and the next sync removes the files.

## Commit style

Conventional commits: `feat(skill):`, `fix(skill):`, `chore(sync):`,
`feat(sources):`, `docs:`.

## Review checklist

- [ ] `scripts/validate.py` passes with no errors
- [ ] `scripts/build.py --check` reports no stale files
- [ ] description states both what and when
- [ ] no secrets, no absolute paths
- [ ] license and provenance are correct

## What gets rejected

- a folder name that does not match `name:` in the frontmatter, or capitals and
  double hyphens in the name;
- a description under 20 characters, over 1024, or with no sense of when the skill
  applies — start it with "Use when …" or "When the user …";
- secrets, absolute local paths and relative links that point outside the skill;
- a licence outside the permissive set in `THIRD_PARTY_NOTICES.md`.

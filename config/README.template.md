<div align="center">

# skillmesh

**A self-updating mesh of skills for AI agents.**

[![skills](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2FNineUPFLOW%2Fskillmesh%2Fmain%2Fstats.json&query=%24.skills&label=skills&color=c8421d)](index.json)
[![categories](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2FNineUPFLOW%2Fskillmesh%2Fmain%2Fstats.json&query=%24.categories&label=categories&color=141310)](catalog)
[![validate](https://github.com/NineUPFLOW/skillmesh/actions/workflows/ci.yml/badge.svg)](https://github.com/NineUPFLOW/skillmesh/actions/workflows/ci.yml)
[![sync](https://github.com/NineUPFLOW/skillmesh/actions/workflows/sync.yml/badge.svg)](https://github.com/NineUPFLOW/skillmesh/actions/workflows/sync.yml)
[![license](https://img.shields.io/badge/license-MIT%20%2B%20upstream-2d3436)](LICENSE)

[**Browse the catalog**](https://nineupflow.github.io/skillmesh) · [Machine index](index.json) · [llms.txt](llms.txt) · [Add a skill](#add-a-skill)

**English** · [Русский](README.ru.md)

</div>

---

A **skill** is a folder with a `SKILL.md` file: YAML frontmatter plus instructions an
agent loads when a task matches. No SDK, no server, no lock-in. skillmesh collects
{{TOTAL}} of them across {{CATEGORIES}} categories, keeps every one traceable to its
upstream commit, and re-syncs itself every night.

- **Machine-first.** `index.json`, `skills.jsonl`, `llms.txt`, per-skill raw URLs.
- **Traceable.** Every skill ships a `SOURCE.json` with repo, path, commit and license.
- **Validated.** Frontmatter, naming, size, secrets and links are checked on every push.
- **Alive.** A scheduled workflow pulls new upstream skills, rebuilds the index and commits.

## Use it in 10 seconds

```bash
# 1. Find a skill
curl -sL https://raw.githubusercontent.com/NineUPFLOW/skillmesh/main/index.json \
  | jq '.skills[] | select(.tags | index("security")) | {name, description, raw_url}'

# 2. Drop it into your agent
mkdir -p .agents/skills && cd .agents/skills
curl -sL https://raw.githubusercontent.com/NineUPFLOW/skillmesh/main/skills/systematic-debugging/SKILL.md \
  -o /tmp/SKILL.md && mkdir systematic-debugging && mv /tmp/SKILL.md systematic-debugging/
```

Works with any agent that reads the [Agent Skills](https://agentskills.io) format:
Claude Code, OpenHands, Codex CLI, Cursor, Gemini CLI, Copilot, and your own loops.

### Install as a plugin marketplace (Claude Code)

```bash
/plugin marketplace add NineUPFLOW/skillmesh
/plugin install skillmesh-security@skillmesh
```

### Install through skills.sh

```bash
npx skills add NineUPFLOW/skillmesh
```

### Give an agent the whole catalog

Point it at [`llms.txt`](llms.txt) or [`index.json`](index.json) and tell it:

> Search the skillmesh index for a skill that matches the task. Fetch its `raw_url`,
> follow the instructions, and cite the skill name in your final answer.

## Featured skills

| Skill | What it does | Category | Tier |
| --- | --- | --- | --- |
{{FEATURED_TABLE}}

## Catalog

| Category | Skills | What lives here |
| --- | ---: | --- |
{{CATEGORY_TABLE}}

The full machine-readable list is [`index.json`](index.json); a line-delimited version
for streaming is [`skills.jsonl`](skills.jsonl).

## Freshly synced

| Skill | What it does | Updated |
| --- | --- | --- |
{{NEW_TABLE}}

Subscribe: [`feed.xml`](feed.xml)

## Where skills come from

| Upstream | Skills | License | Tier |
| --- | ---: | --- | --- |
{{SOURCE_TABLE}}

**Tiers**

- `core` — hand-picked, widely used sources with permissive licenses.
- `community` — large community registries, validated but less curated.
- `bulk` — high-volume aggregators. Great for coverage, score them before trusting them.
- `auto` — sources found by the discovery workflow; promoted to `community` after review.
- `skillmesh` — original skills written for this repository.

Only repositories that publish an explicit permissive license are synced. A skill is
skipped when its upstream marks it as licensed but ships no license file. Nothing is
copied from paid marketplaces or scraped from sites that disallow crawling.

## How it stays fresh

| Workflow | Schedule | What it does |
| --- | --- | --- |
| `sync.yml` | daily 03:17 UTC | Pulls new and updated skills from every source, prunes deleted ones, rebuilds the index and commits. |
| `ci.yml` | every push / PR | Validates every `SKILL.md` against the spec and checks that generated files are current. |
| `grow.yml` | weekly | Picks an idea from the backlog, writes a new original skill with GitHub Models, validates it and commits it. |
| `discover.yml` | weekly | Searches GitHub for new repositories that publish `SKILL.md` files under a permissive license and proposes them as sources. |
| `stats.yml` | daily | Refreshes repository stats and the badge data. |
| `release.yml` | monthly | Tags a release with the month's changelog. |

Nothing here needs a human in the loop. The repository is designed to grow on its own:
new upstream skills arrive nightly, new sources are discovered automatically, and original
skills are written from the backlog whenever the model endpoint is available. Growth never
depends on a single path: if the writer cannot reach a model it records the skip and the
catalog keeps expanding through discovery and sync.

## Add a skill

**Fast path** — open an issue with the *Skill request* template. An agent writes the
skill, validates it and opens a pull request.

**Manual path**

```bash
git clone https://github.com/NineUPFLOW/skillmesh && cd skillmesh
python3 scripts/new.py my-skill-name --description "What it does and when to use it."
$EDITOR skills/my-skill-name/SKILL.md
python3 scripts/validate.py
python3 scripts/build.py
```

**Rules**

1. `name` matches the folder, lowercase, hyphen-separated, max 64 chars.
2. `description` says *what it does* and *when to use it*, 20–1024 chars.
3. Body under ~500 lines; move detail into `references/`, code into `scripts/`.
4. Original work, or an upstream with a permissive license recorded in `SOURCE.json`.
5. No secrets, no absolute local paths, no broken relative links.

See [CONTRIBUTING.md](CONTRIBUTING.md) and the [schema](schema/skill.schema.json).

## Repository layout

```
skills/<name>/SKILL.md   the skill itself
skills/<name>/SOURCE.json  provenance: repo, path, commit, license
index.json               every skill with tags, category and quality score
catalog/<category>.md    human-readable category pages
sources/                 per-source lockfile, health and duplicates
scripts/                 sync, validate, build, discover, new
site/                    static search UI published to GitHub Pages
```

## License

The catalog structure, scripts and original skills are MIT licensed. Synced skills keep
their upstream license, recorded in each `SOURCE.json` and listed in
[THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md). Attribution is never stripped.

<div align="center">
<sub>Updated {{UPDATED}} · built by <a href="https://github.com/NineUPFLOW/skillmesh/actions">GitHub Actions</a></sub>
</div>

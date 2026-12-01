<div align="center">

<a href="{{PAGES}}"><img src="assets/logo.svg" width="72" height="72" alt="skillmesh"></a>

# skillmesh

<p>A self-updating mesh of skills for AI agents.<br>
<sub>{{TOTAL}} skills · {{CATEGORIES}} categories · {{SOURCES}} upstream repositories · rebuilt every night</sub></p>

[![skills](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2FNineUPFLOW%2Fskillmesh%2Fmain%2Fstats.json&query=%24.skills&label=skills&style=flat-square&color=c8421d)](index.json)
[![categories](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2FNineUPFLOW%2Fskillmesh%2Fmain%2Fstats.json&query=%24.categories&label=categories&style=flat-square&color=2f2a25)](catalog)
[![sources](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2FNineUPFLOW%2Fskillmesh%2Fmain%2Fstats.json&query=%24.sources&label=sources&style=flat-square&color=8a8177)](sources/lock.json)
[![validate](https://github.com/NineUPFLOW/skillmesh/actions/workflows/ci.yml/badge.svg?style=flat-square)](https://github.com/NineUPFLOW/skillmesh/actions/workflows/ci.yml)
[![sync](https://github.com/NineUPFLOW/skillmesh/actions/workflows/sync.yml/badge.svg?style=flat-square)](https://github.com/NineUPFLOW/skillmesh/actions/workflows/sync.yml)
[![license](https://img.shields.io/badge/license-MIT%20%2B%20upstream-8a8177?style=flat-square)](LICENSE)

[**Open the catalog**]({{PAGES}}) · [Machine index](index.json) · [llms.txt](llms.txt) · [Add a skill](#add-a-skill) · [Contributing](CONTRIBUTING.md)

**English** · [Русский](README.ru.md)

</div>

A skill is a folder with a `SKILL.md` file: YAML frontmatter plus instructions an agent
loads when a task matches. No SDK, no server, no vendor lock-in.

skillmesh collects {{TOTAL}} of them across {{CATEGORIES}} categories from {{SOURCES}} upstream
repositories. Every skill keeps the commit it came from, a license record and a passing
validation run. The repository syncs, validates and rebuilds itself without anyone watching.

```markdown
---
name: systematic-debugging
description: Find the cause of a bug before changing code. Use when a test fails or behaviour surprises you.
---

# Systematic debugging

1. Reproduce the failure with the smallest input you can.
2. Read the error, then the code path that produced it.
```

## Use it

Install the whole catalog into the agent you already run:

```bash
npx skills add NineUPFLOW/skillmesh
```

Take one skill and keep the rest out of the way:

```bash
mkdir -p .agents/skills/systematic-debugging
curl -sL https://raw.githubusercontent.com/NineUPFLOW/skillmesh/main/skills/systematic-debugging/SKILL.md \
  -o .agents/skills/systematic-debugging/SKILL.md
```

Find a skill by tag, without cloning anything:

```bash
curl -sL https://raw.githubusercontent.com/NineUPFLOW/skillmesh/main/index.json \
  | jq -r '.skills[] | select(.tags | index("security")) | "\(.name)\t\(.raw_url)"' | head
```

Give a whole agent the catalog by pointing it at [`llms.txt`](llms.txt) or
[`index.json`](index.json) and saying:

> Search the skillmesh index for a skill that matches the task. Fetch its `raw_url`,
> follow the instructions, and cite the skill name in your final answer.

The layout is the [Agent Skills](https://agentskills.io) format, so the same folder works
in Claude Code, OpenHands, Codex CLI, Cursor, Gemini CLI, Copilot and your own loops.

## Featured skills

| Skill | What it does | Category | Score |
| --- | --- | --- | ---: |
{{FEATURED_TABLE}}

## Catalog

Bars are relative to the largest category.

| Category | Skills | What lives here |
| --- | --- | --- |
{{CATEGORY_TABLE}}

The machine-readable list is [`index.json`](index.json). For streaming, use
[`skills.jsonl`](skills.jsonl), one JSON object per line.

## Where skills come from

| Upstream | Skills | License | Tier |
| --- | --- | --- | --- |
{{SOURCE_TABLE}}

Tiers:

- `core` — hand-picked sources with permissive licenses and steady maintenance.
- `community` — large community registries, validated but less curated.
- `bulk` — high-volume aggregators. Good for coverage; score a skill before you trust it.
- `auto` — found by the discovery workflow and promoted to `community` after review.
- `skillmesh` — original skills written for this repository.

A skill is synced only when its license allows redistribution: MIT, MIT-0, Apache-2.0,
BSD, ISC, CC0, CC-BY. Copyleft, source-available, proprietary and unknown licenses are
skipped, as are skills that ship no license file where the source requires one. Nothing is
copied from paid marketplaces or from sites that disallow crawling.

## How it stays fresh

```mermaid
flowchart LR
  D[Discovery] -->|new repositories| S[(config/sources.json)]
  S -->|sync, nightly| K[skills/ + SOURCE.json]
  G[Backlog writer] -->|new original skill| K
  K -->|build| I[index.json · llms.txt · catalog]
  I -->|deploy| P[GitHub Pages]
```

| Workflow | Schedule | What it does |
| --- | --- | --- |
| `sync.yml` | daily, 03:17 UTC | Pulls new and updated skills from every source, prunes deleted ones, rebuilds the index and commits. |
| `ci.yml` | every push and pull request | Validates every `SKILL.md` against the spec and checks that generated files are current. |
| `discover.yml` | weekly | Searches GitHub for repositories that publish `SKILL.md` files under a permissive license and adds them as sources. |
| `grow.yml` | weekly | Picks an idea from the backlog and writes a new original skill with GitHub Models. |
| `stats.yml` | daily | Refreshes repository stats and badge data. |
| `release.yml` | monthly | Tags a release with the month's changelog. |

No human is in the loop. Upstream skills arrive nightly, new sources are found
automatically, and original skills are written from the backlog when a model endpoint is
available. If the writer cannot reach a model it records the skip and the catalog keeps
growing through discovery and sync.

## Freshly synced

| Skill | What it does | Updated |
| --- | --- | --- |
{{NEW_TABLE}}

Subscribe with [`feed.xml`](feed.xml).

## Add a skill

Fast path: open an issue with the *Skill request* template. An agent writes the skill,
validates it and opens a pull request.

Manual path:

```bash
git clone https://github.com/NineUPFLOW/skillmesh && cd skillmesh
python3 scripts/new.py my-skill-name --description "What it does and when to use it."
$EDITOR skills/my-skill-name/SKILL.md
python3 scripts/validate.py
python3 scripts/build.py
```

Rules:

1. `name` matches the folder, lowercase, hyphen-separated, up to 64 characters.
2. `description` says what it does and when to use it, between 20 and 1024 characters.
3. Body under about 500 lines; move detail into `references/` and code into `scripts/`.
4. Original work, or an upstream with a permissive license recorded in `SOURCE.json`.
5. No secrets, no absolute local paths, no broken relative links.

See [CONTRIBUTING.md](CONTRIBUTING.md) and the [skill schema](schema/skill.schema.json).

## Repository layout

```
skills/<name>/SKILL.md      the skill itself
skills/<name>/SOURCE.json   provenance: repository, path, commit, license
index.json                  every skill with tags, category and quality score
catalog/<category>.md       readable category pages
sources/                    lockfile, health and duplicate report
scripts/                    sync, validate, build, discover, new
site/                       static search UI published to GitHub Pages
assets/                     logo and static images
```

## License

The catalog structure, the scripts and the original skills are MIT licensed. Synced skills
keep their upstream license, recorded in each `SOURCE.json` and listed in
[THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md). Attribution is never stripped.

<div align="center">
<sub>Updated {{UPDATED}} · built by <a href="https://github.com/NineUPFLOW/skillmesh/actions">GitHub Actions</a></sub>
</div>

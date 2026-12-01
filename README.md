<div align="center">

<a href="https://nineupflow.github.io/skillmesh"><img src="assets/logo.svg" width="72" height="72" alt="skillmesh"></a>

# skillmesh

<p>A self-updating mesh of skills for AI agents.<br>
<sub>3,722 skills · 34 categories · 8 upstream repositories · rebuilt every night</sub></p>

[![skills](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2FNineUPFLOW%2Fskillmesh%2Fmain%2Fstats.json&query=%24.skills&label=skills&style=flat-square&color=c8421d)](index.json)
[![categories](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2FNineUPFLOW%2Fskillmesh%2Fmain%2Fstats.json&query=%24.categories&label=categories&style=flat-square&color=2f2a25)](catalog)
[![sources](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2FNineUPFLOW%2Fskillmesh%2Fmain%2Fstats.json&query=%24.sources&label=sources&style=flat-square&color=8a8177)](sources/lock.json)
[![validate](https://github.com/NineUPFLOW/skillmesh/actions/workflows/ci.yml/badge.svg?style=flat-square)](https://github.com/NineUPFLOW/skillmesh/actions/workflows/ci.yml)
[![sync](https://github.com/NineUPFLOW/skillmesh/actions/workflows/sync.yml/badge.svg?style=flat-square)](https://github.com/NineUPFLOW/skillmesh/actions/workflows/sync.yml)
[![license](https://img.shields.io/badge/license-MIT%20%2B%20upstream-8a8177?style=flat-square)](LICENSE)

[**Open the catalog**](https://nineupflow.github.io/skillmesh) · [Machine index](index.json) · [llms.txt](llms.txt) · [Add a skill](#add-a-skill) · [Contributing](CONTRIBUTING.md)

**English** · [Русский](README.ru.md)

</div>

A skill is a folder with a `SKILL.md` file: YAML frontmatter plus instructions an agent
loads when a task matches. No SDK, no server, no vendor lock-in.

skillmesh collects 3,722 of them across 34 categories from 8 upstream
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
| [`systematic-debugging`](skills/systematic-debugging/SKILL.md) | Use when encountering any bug, test failure, or unexpected behavior, before proposing fixes | 🧪 Testing & Debugging | 87 |
| [`test-driven-development`](skills/test-driven-development/SKILL.md) | Use when implementing any feature or bugfix, before writing implementation code | 🧪 Testing & Debugging | 98 |
| [`frontend-design`](skills/frontend-design/SKILL.md) | Create distinctive, production-grade frontend interfaces with high design quality. Use this skill when the user asks to build web components, pages,… | 🖥️ Frontend & Web Apps | 81 |
| [`brainstorming`](skills/brainstorming/SKILL.md) | You MUST use this before any creative work - creating features, building components, adding functionality, modifying behavior, or planning anything new, in… | ⚡ Productivity | 85 |
| [`code-review`](skills/code-review/SKILL.md) | Review code changes for material correctness, security, compatibility, and maintainability risks, grounded in the current repository and acceptance criteria. | 🔍 Code Quality & Review | 75 |
| [`mcp-builder`](skills/mcp-builder/SKILL.md) | Guide for creating high-quality MCP (Model Context Protocol) servers that enable LLMs to interact with external services through well-designed tools. Use when… | 🧠 Agents & Orchestration | 87 |
| [`skill-creator`](skills/skill-creator/SKILL.md) | This skill should be used when the user wants to "add a skill", "create a skill", "make a new skill", "write a new skill", "improve skill description",… | ✍️ Prompt & Skill Engineering | 98 |
| [`dependency-upgrade`](skills/dependency-upgrade/SKILL.md) | Manage major dependency version upgrades with compatibility analysis, staged rollout, and comprehensive testing. Use when upgrading framework versions,… | 🧪 Testing & Debugging | 85 |
| [`async-python-patterns`](skills/async-python-patterns/SKILL.md) | Master Python asyncio, concurrent programming, and async/await patterns for high-performance applications. Use when building async APIs, concurrent systems,… | 🔌 APIs & Backend | 98 |
| [`hermes-tweet`](skills/hermes-tweet/SKILL.md) | Install and operate Hermes Tweet, a Hermes Agent plugin for X/Twitter research, timeline reading, tweet analysis, and approval-gated private or state-changing… | 💬 Social Media | 98 |
| [`interaction-design`](skills/interaction-design/SKILL.md) | Design and implement microinteractions, motion design, transitions, and user feedback patterns. Use when adding polish to UI interactions, implementing… | 🧩 UX & UI Design | 98 |
| [`langchain-architecture`](skills/langchain-architecture/SKILL.md) | Design LLM applications using LangChain 1.x and LangGraph for agents, memory, and tool integration. Use when building LangChain applications, implementing AI… | 🧠 Agents & Orchestration | 98 |

## Catalog

Bars are relative to the largest category.

| Category | Skills | What lives here |
| --- | --- | --- |
| ⚡ [Productivity](catalog/productivity.md) | `██████████████` 351 | Note-taking, task management, personal knowledge and focus systems. |
| ☁️ [DevOps & Cloud](catalog/devops-cloud.md) | `█████████████░` 324 | CI/CD, containers, Kubernetes, Terraform, observability and incident response. |
| 🧠 [Agents & Orchestration](catalog/agents-orchestration.md) | `████████████░░` 304 | Multi-agent systems, delegation, handoffs, subagents, MCP servers and agent runtimes. |
| 📈 [Marketing & SEO](catalog/marketing-seo.md) | `███████████░░░` 288 | SEO audits, content strategy, campaigns, analytics and growth experiments. |
| 🛡️ [Security](catalog/security.md) | `██████████░░░░` 263 | AppSec, threat modeling, pentesting, secrets, supply chain and compliance hardening. |
| 🔌 [APIs & Backend](catalog/apis-backend.md) | `█████████░░░░░` 215 | REST, GraphQL, gRPC, auth, queues, microservices and server-side architecture. |
| 🗄️ [Data & Databases](catalog/data-databases.md) | `███████░░░░░░░` 167 | SQL, schema design, migrations, analytics engineering and data pipelines. |
| 🔬 [Research & Analysis](catalog/research-analysis.md) | `██████░░░░░░░░` 159 | Literature review, competitive analysis, data analysis and evidence gathering. |
| 🖥️ [Frontend & Web Apps](catalog/frontend-web.md) | `██████░░░░░░░░` 158 | React, Vue, Svelte, Next.js, CSS, accessibility and browser performance. |
| ✍️ [Prompt & Skill Engineering](catalog/prompt-engineering.md) | `██████░░░░░░░░` 142 | Writing prompts, designing skills, evaluation of instructions, context engineering. |
| ⚙️ [LLM Ops](catalog/llm-ops.md) | `█████░░░░░░░░░` 135 | Model serving, fine-tuning, inference cost, evals, observability and guardrails. |
| 🔁 [Workflow Automation](catalog/workflow-automation.md) | `█████░░░░░░░░░` 129 | n8n, Zapier, Make, cron jobs, webhooks and glue code between services. |
| 🧪 [Testing & Debugging](catalog/testing-debugging.md) | `█████░░░░░░░░░` 127 | Unit, integration and e2e tests, TDD, flaky tests, debugging and profiling. |
| 🏢 [Business & Operations](catalog/business-ops.md) | `█████░░░░░░░░░` 124 | Process design, SOPs, vendor management, support and internal tooling. |
| 🔍 [Code Quality & Review](catalog/code-quality.md) | `█████░░░░░░░░░` 114 | Code review, refactoring, linting, static analysis and maintainability. |
| ✒️ [Writing & Content](catalog/writing-content.md) | `████░░░░░░░░░░` 103 | Long-form writing, editing, storytelling, copy and content repurposing. |
| 🎬 [Image & Video](catalog/image-video.md) | `████░░░░░░░░░░` 99 | Image generation, editing, video production, animation and audio. |
| 🧩 [UX & UI Design](catalog/ux-ui-design.md) | `███░░░░░░░░░░░` 65 | User research, wireframes, interaction design, usability and design critique. |
| 📚 [Technical Documentation](catalog/technical-docs.md) | `██░░░░░░░░░░░░` 60 | READMEs, API references, architecture decision records and docs sites. |
| 📱 [Mobile Development](catalog/mobile.md) | `██░░░░░░░░░░░░` 55 | iOS, Android, React Native, Flutter and mobile release workflows. |
| 🎨 [Branding & Design](catalog/branding-design.md) | `██░░░░░░░░░░░░` 54 | Brand identity, visual systems, typography, illustration and design ops. |
| 💬 [Social Media](catalog/social-media.md) | `█░░░░░░░░░░░░░` 37 | Posts, threads, scheduling, community management and platform playbooks. |
| 🗺️ [Product Management](catalog/product-management.md) | `█░░░░░░░░░░░░░` 35 | PRDs, roadmaps, user stories, prioritisation and product discovery. |
| ⚖️ [Legal & Compliance](catalog/legal-compliance.md) | `█░░░░░░░░░░░░░` 35 | Contracts, privacy, GDPR, policy drafting and regulatory mapping. |
| 💰 [Finance & Accounting](catalog/finance-accounting.md) | `█░░░░░░░░░░░░░` 28 | Bookkeeping, invoicing, budgeting, forecasting and financial modelling. |
| 🛒 [E-commerce](catalog/ecommerce.md) | `█░░░░░░░░░░░░░` 27 | Shopify, product pages, checkout, pricing and marketplace operations. |
| 🎓 [Education & Learning](catalog/education.md) | `█░░░░░░░░░░░░░` 26 | Curriculum design, explanations, quizzes, tutoring and study systems. |
| 🤝 [Sales & Lead Gen](catalog/sales-leadgen.md) | `█░░░░░░░░░░░░░` 22 | Outbound, prospecting, CRM hygiene, discovery calls and sales collateral. |
| ⛓️ [Web3 & Crypto](catalog/web3.md) | `█░░░░░░░░░░░░░` 16 | Smart contracts, wallets, DeFi protocols and on-chain tooling. |
| 👥 [HR & Recruiting](catalog/hr-recruiting.md) | `█░░░░░░░░░░░░░` 16 | Hiring pipelines, interviews, onboarding, performance and people ops. |
| 📊 [Trading & Investing](catalog/trading-investing.md) | `█░░░░░░░░░░░░░` 15 | Market analysis, backtesting, portfolio construction and risk management. |
| 🎮 [Game Development](catalog/game-development.md) | `█░░░░░░░░░░░░░` 12 | Gameplay systems, engines, level design, shaders and game art pipelines. |
| 📦 [Digital Products](catalog/digital-products.md) | `█░░░░░░░░░░░░░` 11 | Info products, templates, licensing, launches and productized services. |
| 🌍 [Translation & Localization](catalog/translation.md) | `█░░░░░░░░░░░░░` 6 | Translation, localisation, i18n, terminology and transcreation. |

The machine-readable list is [`index.json`](index.json). For streaming, use
[`skills.jsonl`](skills.jsonl), one JSON object per line.

## Where skills come from

| Upstream | Skills | License | Tier |
| --- | --- | --- | --- |
| [sickn33/agentic-awesome-skills](https://github.com/sickn33/agentic-awesome-skills) | `██████████████` 2569 | MIT, Apache-2.0 +6 | bulk |
| [davila7/claude-code-templates](https://github.com/davila7/claude-code-templates) | `█████░░░░░░░░░` 833 | MIT, CC-BY-4.0 +1 | community |
| [wshobson/agents](https://github.com/wshobson/agents) | `█░░░░░░░░░░░░░` 185 | MIT | core |
| [OpenHands/extensions](https://github.com/OpenHands/extensions) | `█░░░░░░░░░░░░░` 92 | MIT, Apache-2.0 | core |
| [anthropics/skills](https://github.com/anthropics/skills) | `█░░░░░░░░░░░░░` 15 | Apache-2.0 | core |
| [obra/superpowers](https://github.com/obra/superpowers) | `█░░░░░░░░░░░░░` 15 | MIT | core |
| [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | `█░░░░░░░░░░░░░` 7 | MIT | auto |
| [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | `█░░░░░░░░░░░░░` 6 | MIT | auto |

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
| [`async-python-patterns`](skills/async-python-patterns/SKILL.md) | Master Python asyncio, concurrent programming, and async/await patterns for high-performance applications. Use when building… | 2026-12-01 |
| [`hermes-tweet`](skills/hermes-tweet/SKILL.md) | Install and operate Hermes Tweet, a Hermes Agent plugin for X/Twitter research, timeline reading, tweet analysis, and… | 2026-12-01 |
| [`interaction-design`](skills/interaction-design/SKILL.md) | Design and implement microinteractions, motion design, transitions, and user feedback patterns. Use when adding polish to UI… | 2026-12-01 |
| [`langchain-architecture`](skills/langchain-architecture/SKILL.md) | Design LLM applications using LangChain 1.x and LangGraph for agents, memory, and tool integration. Use when building LangChain… | 2026-12-01 |
| [`mobile-ios-design`](skills/mobile-ios-design/SKILL.md) | Master iOS Human Interface Guidelines and SwiftUI patterns for building native iOS apps. Use when designing iOS interfaces,… | 2026-12-01 |
| [`pdf`](skills/pdf/SKILL.md) | Use this skill whenever the user wants to do anything with PDF files. This includes reading or extracting text/tables from PDFs,… | 2026-12-01 |
| [`postmortem-writing`](skills/postmortem-writing/SKILL.md) | Write effective blameless postmortems with root cause analysis, timelines, and action items. Use when conducting incident… | 2026-12-01 |
| [`python-background-jobs`](skills/python-background-jobs/SKILL.md) | Python background job patterns including task queues, workers, and event-driven architecture. Use when implementing async task… | 2026-12-01 |
| [`python-configuration`](skills/python-configuration/SKILL.md) | Python configuration management via environment variables and typed settings. Use when externalizing config, setting up… | 2026-12-01 |
| [`python-error-handling`](skills/python-error-handling/SKILL.md) | Python error handling patterns including input validation, exception hierarchies, and partial failure handling. Use when… | 2026-12-01 |
| [`python-observability`](skills/python-observability/SKILL.md) | Python observability patterns including structured logging, metrics, and distributed tracing. Use when adding logging,… | 2026-12-01 |
| [`python-packaging`](skills/python-packaging/SKILL.md) | Create distributable Python packages with proper project structure, setup.py/pyproject.toml, and publishing to PyPI. Use when… | 2026-12-01 |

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
<sub>Updated 2026-12-01 · built by <a href="https://github.com/NineUPFLOW/skillmesh/actions">GitHub Actions</a></sub>
</div>

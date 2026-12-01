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
3749 of them across 34 categories, keeps every one traceable to its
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
| [`systematic-debugging`](skills/systematic-debugging/SKILL.md) | Use when encountering any bug, test failure, or unexpected behavior, before proposing fixes | 🧪 Testing & Debugging | core |
| [`test-driven-development`](skills/test-driven-development/SKILL.md) | Use when implementing any feature or bugfix, before writing implementation code | 🧪 Testing & Debugging | core |
| [`frontend-design`](skills/frontend-design/SKILL.md) | Create distinctive, production-grade frontend interfaces with high design quality. Use this skill when the user asks to build web components, pages,… | 🖥️ Frontend & Web Apps | core |
| [`brainstorming`](skills/brainstorming/SKILL.md) | You MUST use this before any creative work - creating features, building components, adding functionality, modifying behavior, or planning anything… | ⚡ Productivity | core |
| [`code-review`](skills/code-review/SKILL.md) | Review code changes for material correctness, security, compatibility, and maintainability risks, grounded in the current repository and acceptance… | 🔍 Code Quality & Review | core |
| [`mcp-builder`](skills/mcp-builder/SKILL.md) | Guide for creating high-quality MCP (Model Context Protocol) servers that enable LLMs to interact with external services through well-designed… | 🧠 Agents & Orchestration | core |
| [`skill-creator`](skills/skill-creator/SKILL.md) | This skill should be used when the user wants to "add a skill", "create a skill", "make a new skill", "write a new skill", "improve skill… | ✍️ Prompt & Skill Engineering | core |
| [`dependency-upgrade`](skills/dependency-upgrade/SKILL.md) | Manage major dependency version upgrades with compatibility analysis, staged rollout, and comprehensive testing. Use when upgrading framework… | 🧪 Testing & Debugging | core |
| [`async-python-patterns`](skills/async-python-patterns/SKILL.md) | Master Python asyncio, concurrent programming, and async/await patterns for high-performance applications. Use when building async APIs, concurrent… | 🔌 APIs & Backend | core |
| [`hermes-tweet`](skills/hermes-tweet/SKILL.md) | Install and operate Hermes Tweet, a Hermes Agent plugin for X/Twitter research, timeline reading, tweet analysis, and approval-gated private or… | 💬 Social Media | core |
| [`interaction-design`](skills/interaction-design/SKILL.md) | Design and implement microinteractions, motion design, transitions, and user feedback patterns. Use when adding polish to UI interactions,… | 🧩 UX & UI Design | core |
| [`langchain-architecture`](skills/langchain-architecture/SKILL.md) | Design LLM applications using LangChain 1.x and LangGraph for agents, memory, and tool integration. Use when building LangChain applications,… | 🧠 Agents & Orchestration | core |

## Catalog

| Category | Skills | What lives here |
| --- | ---: | --- |
| 🧠 [Agents & Orchestration](catalog/agents-orchestration.md) | 306 | Multi-agent systems, delegation, handoffs, subagents, MCP servers and agent runtimes. |
| ✍️ [Prompt & Skill Engineering](catalog/prompt-engineering.md) | 144 | Writing prompts, designing skills, evaluation of instructions, context engineering. |
| ⚙️ [LLM Ops](catalog/llm-ops.md) | 136 | Model serving, fine-tuning, inference cost, evals, observability and guardrails. |
| 🖥️ [Frontend & Web Apps](catalog/frontend-web.md) | 159 | React, Vue, Svelte, Next.js, CSS, accessibility and browser performance. |
| 📱 [Mobile Development](catalog/mobile.md) | 55 | iOS, Android, React Native, Flutter and mobile release workflows. |
| 🔌 [APIs & Backend](catalog/apis-backend.md) | 215 | REST, GraphQL, gRPC, auth, queues, microservices and server-side architecture. |
| 🔍 [Code Quality & Review](catalog/code-quality.md) | 116 | Code review, refactoring, linting, static analysis and maintainability. |
| 🧪 [Testing & Debugging](catalog/testing-debugging.md) | 130 | Unit, integration and e2e tests, TDD, flaky tests, debugging and profiling. |
| ☁️ [DevOps & Cloud](catalog/devops-cloud.md) | 324 | CI/CD, containers, Kubernetes, Terraform, observability and incident response. |
| 🗄️ [Data & Databases](catalog/data-databases.md) | 167 | SQL, schema design, migrations, analytics engineering and data pipelines. |
| ⛓️ [Web3 & Crypto](catalog/web3.md) | 16 | Smart contracts, wallets, DeFi protocols and on-chain tooling. |
| 🛡️ [Security](catalog/security.md) | 264 | AppSec, threat modeling, pentesting, secrets, supply chain and compliance hardening. |
| 📚 [Technical Documentation](catalog/technical-docs.md) | 60 | READMEs, API references, architecture decision records and docs sites. |
| 📈 [Marketing & SEO](catalog/marketing-seo.md) | 292 | SEO audits, content strategy, campaigns, analytics and growth experiments. |
| 🤝 [Sales & Lead Gen](catalog/sales-leadgen.md) | 22 | Outbound, prospecting, CRM hygiene, discovery calls and sales collateral. |
| 💬 [Social Media](catalog/social-media.md) | 37 | Posts, threads, scheduling, community management and platform playbooks. |
| 🛒 [E-commerce](catalog/ecommerce.md) | 27 | Shopify, product pages, checkout, pricing and marketplace operations. |
| 📦 [Digital Products](catalog/digital-products.md) | 11 | Info products, templates, licensing, launches and productized services. |
| 🔬 [Research & Analysis](catalog/research-analysis.md) | 161 | Literature review, competitive analysis, data analysis and evidence gathering. |
| 🏢 [Business & Operations](catalog/business-ops.md) | 125 | Process design, SOPs, vendor management, support and internal tooling. |
| 🗺️ [Product Management](catalog/product-management.md) | 35 | PRDs, roadmaps, user stories, prioritisation and product discovery. |
| 🔁 [Workflow Automation](catalog/workflow-automation.md) | 130 | n8n, Zapier, Make, cron jobs, webhooks and glue code between services. |
| ⚡ [Productivity](catalog/productivity.md) | 357 | Note-taking, task management, personal knowledge and focus systems. |
| 💰 [Finance & Accounting](catalog/finance-accounting.md) | 28 | Bookkeeping, invoicing, budgeting, forecasting and financial modelling. |
| ⚖️ [Legal & Compliance](catalog/legal-compliance.md) | 35 | Contracts, privacy, GDPR, policy drafting and regulatory mapping. |
| 📊 [Trading & Investing](catalog/trading-investing.md) | 15 | Market analysis, backtesting, portfolio construction and risk management. |
| 👥 [HR & Recruiting](catalog/hr-recruiting.md) | 17 | Hiring pipelines, interviews, onboarding, performance and people ops. |
| ✒️ [Writing & Content](catalog/writing-content.md) | 103 | Long-form writing, editing, storytelling, copy and content repurposing. |
| 🎨 [Branding & Design](catalog/branding-design.md) | 54 | Brand identity, visual systems, typography, illustration and design ops. |
| 🧩 [UX & UI Design](catalog/ux-ui-design.md) | 65 | User research, wireframes, interaction design, usability and design critique. |
| 🎬 [Image & Video](catalog/image-video.md) | 99 | Image generation, editing, video production, animation and audio. |
| 🎓 [Education & Learning](catalog/education.md) | 26 | Curriculum design, explanations, quizzes, tutoring and study systems. |
| 🌍 [Translation & Localization](catalog/translation.md) | 6 | Translation, localisation, i18n, terminology and transcreation. |
| 🎮 [Game Development](catalog/game-development.md) | 12 | Gameplay systems, engines, level design, shaders and game art pipelines. |

The full machine-readable list is [`index.json`](index.json); a line-delimited version
for streaming is [`skills.jsonl`](skills.jsonl).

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

Subscribe: [`feed.xml`](feed.xml)

## Where skills come from

| Upstream | Skills | License | Tier |
| --- | ---: | --- | --- |
| [sickn33/agentic-awesome-skills](https://github.com/sickn33/agentic-awesome-skills) | 2590 | AGPL-3.0, AGPL-3.0-only, AGPL-3.0-or-later, Apache-2.0, Apache-2.0 OR MIT, BSD-3-Clause, CC-BY-3.0, CC-BY-4.0, CC0-1.0, FSL-1.1-ALv2, GPL-3.0-only, LicenseRef-Treg, MIT, MIT OR Apache-2.0, MIT-0 | bulk |
| [davila7/claude-code-templates](https://github.com/davila7/claude-code-templates) | 839 | Apache-2.0, CC-BY-4.0, Complete terms in LICENSE.txt, MIT, Proprietary. LICENSE.txt has complete terms | community |
| [wshobson/agents](https://github.com/wshobson/agents) | 185 | MIT | core |
| [OpenHands/extensions](https://github.com/OpenHands/extensions) | 92 | Apache-2.0, Complete terms in LICENSE.txt, MIT | core |
| [anthropics/skills](https://github.com/anthropics/skills) | 15 | Complete terms in LICENSE.txt | core |
| [obra/superpowers](https://github.com/obra/superpowers) | 15 | MIT | core |
| [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | 7 | MIT | auto |
| [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | 6 | MIT | auto |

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
<sub>Updated 2026-12-01 · built by <a href="https://github.com/NineUPFLOW/skillmesh/actions">GitHub Actions</a></sub>
</div>

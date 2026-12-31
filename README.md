<p align="center">
  <a href="https://nineupflow.github.io/skillmesh"><img src="assets/banner.svg" alt="skillmesh — a self-updating index of skills for AI agents" width="100%"></a>
</p>

<h1 align="center">skillmesh</h1>

<p align="center">A self-updating mesh of skills for AI agents.<br>
<sub>4,938 skills · 34 categories · 17 upstream repositories · rebuilt every night</sub></p>

<p align="center">
  <a href="stats.json"><img src="https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2FNineUPFLOW%2Fskillmesh%2Fmain%2Fstats.json&query=%24.skills&label=skills&style=flat-square&color=c6f24e&labelColor=0a0b09" alt="skills"></a>
  <a href="stats.json"><img src="https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2FNineUPFLOW%2Fskillmesh%2Fmain%2Fstats.json&query=%24.categories&label=categories&style=flat-square&color=8b9184&labelColor=0a0b09" alt="categories"></a>
  <a href="stats.json"><img src="https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2FNineUPFLOW%2Fskillmesh%2Fmain%2Fstats.json&query=%24.sources&label=sources&style=flat-square&color=8b9184&labelColor=0a0b09" alt="sources"></a>
  <a href="https://github.com/NineUPFLOW/skillmesh/actions/workflows/ci.yml"><img src="https://github.com/NineUPFLOW/skillmesh/actions/workflows/ci.yml/badge.svg?style=flat-square" alt="CI"></a>
  <a href="https://github.com/NineUPFLOW/skillmesh/actions/workflows/sync.yml"><img src="https://github.com/NineUPFLOW/skillmesh/actions/workflows/sync.yml/badge.svg?style=flat-square" alt="Sync"></a>
</p>

<p align="center">
  <b><a href="https://nineupflow.github.io/skillmesh">Open the catalogue</a></b> ·
  <a href="index.json">index.json</a> ·
  <a href="llms.txt">llms.txt</a> ·
  <a href="#use-it">Use it</a> ·
  <a href="CONTRIBUTING.md">Contributing</a>
</p>

<p align="center"><b>English</b> · <a href="README.ru.md">Русский</a></p>

A skill is a folder with a `SKILL.md` inside: YAML frontmatter plus instructions an agent
loads when a task matches. No SDK, no server, no vendor lock-in. Any agent that can read a
file can use one.

skillmesh keeps 4,938 of them in 34 categories, pulled from 17
upstream repositories. Every skill carries the commit it came from, a licence record and a
validation result, so you can trust what you copy.

<p align="center"><img src="assets/anatomy.svg" width="100%" alt="A skill folder: SKILL.md with YAML frontmatter, next to a SOURCE.json provenance record"></p>

## Use it

Install the whole catalog into the agent you already run:

```bash
npx skills add NineUPFLOW/skillmesh
```

Take one skill and leave the rest alone:

```bash
mkdir -p .agents/skills/systematic-debugging
curl -sL https://raw.githubusercontent.com/NineUPFLOW/skillmesh/main/skills/systematic-debugging/SKILL.md \
  -o .agents/skills/systematic-debugging/SKILL.md
```

Or query the index without cloning anything:

```bash
curl -sL https://raw.githubusercontent.com/NineUPFLOW/skillmesh/main/skills.jsonl \
  | grep -i "postgres" | head -5
```

### Install as a plugin

Claude Code can take the whole catalog from this repository:

```bash
/plugin marketplace add NineUPFLOW/skillmesh
/plugin install skillmesh@skillmesh
```

Codex and other agents that read a `plugin.json` can point at `.codex-plugin/plugin.json`.
The catalog version is `1.34.4938` and it moves as the catalog grows.

## The catalogue

<p align="center"><a href="https://nineupflow.github.io/skillmesh"><img src="assets/preview.svg" width="100%" alt="The skillmesh catalogue: a category rail on the left, a searchable list of skills with score meters on the right"></a></p>

Search by name, tag or description. Filter by category and tier, sort by score, name or
date. Open any row for the install command, the licence, the tags and a link to the source
file. Light and dark, English and Russian, keyboard first: `/` focuses search, `Esc` closes
the panel.

| | |
| --- | --- |
| **Skills** | 4,938 |
| **Categories** | 34 |
| **Sources** | 17 |
| **Rebuilt** | 2026-12-31 |

**Every skill is also a plain file.** `index.json` holds the full catalog, `skills.jsonl`
holds one record per line, and `llms.txt` is a compact map for agents that prefer prose.

## Featured skills

| Skill | What it does | Category |
| --- | --- | --- |
| [`systematic-debugging`](skills/systematic-debugging/SKILL.md) | Use when encountering any bug, test failure, or unexpected behavior, before proposing fixes | 🧪 Testing & Debugging |
| [`test-driven-development`](skills/test-driven-development/SKILL.md) | Use when implementing any feature or bugfix, before writing implementation code | 🧪 Testing & Debugging |
| [`frontend-design`](skills/frontend-design/SKILL.md) | Create distinctive, production-grade frontend interfaces with high design quality. Use this skill when the user asks… | 🖥️ Frontend & Web Apps |
| [`brainstorming`](skills/brainstorming/SKILL.md) | You MUST use this before any creative work - creating features, building components, adding functionality, modifying… | ⚡ Productivity |
| [`code-review`](skills/code-review/SKILL.md) | Review code changes for material correctness, security, compatibility, and maintainability risks, grounded in the… | 🔍 Code Quality & Review |
| [`mcp-builder`](skills/mcp-builder/SKILL.md) | Guide for creating high-quality MCP (Model Context Protocol) servers that enable LLMs to interact with external… | 🧠 Agents & Orchestration |
| [`skill-creator`](skills/skill-creator/SKILL.md) | This skill should be used when the user wants to "add a skill", "create a skill", "make a new skill", "write a new… | ✍️ Prompt & Skill Engineering |
| [`security-audit`](skills/security-audit/SKILL.md) | Comprehensive security auditing workflow covering web application testing, API security, penetration testing,… | 🛡️ Security |
| [`prompt-injection-defense`](skills/prompt-injection-defense/SKILL.md) | Defend AI systems against prompt injection and indirect prompt attacks using input controls, tool permissions, output… | 🛡️ Security |
| [`github-issue-triage`](skills/github-issue-triage/SKILL.md) | Prioritize open issues and establish acceptance criteria before marking them ready for development. | 🗺️ Product Management |
| [`api-contract-testing`](skills/api-contract-testing/SKILL.md) | Design and review API contract tests across providers and consumers. Use for schema changes, compatibility regressions… | 🔌 APIs & Backend |
| [`postmortem-writing`](skills/postmortem-writing/SKILL.md) | Write effective blameless postmortems with root cause analysis, timelines, and action items. Use when conducting… | ✒️ Writing & Content |
| [`changelog-automation`](skills/changelog-automation/SKILL.md) | Automate changelog generation from commits, PRs, and releases following Keep a Changelog format. Use when setting up… | 📚 Technical Documentation |
| [`dependency-upgrade`](skills/dependency-upgrade/SKILL.md) | Manage major dependency version upgrades with compatibility analysis, staged rollout, and comprehensive testing. Use… | 🧪 Testing & Debugging |
| [`on-call-handoff-patterns`](skills/on-call-handoff-patterns/SKILL.md) | Master on-call shift handoffs with context transfer, escalation procedures, and documentation. Use this skill when… | 🧠 Agents & Orchestration |
| [`postgresql-table-design`](skills/postgresql-table-design/SKILL.md) | Use this skill when designing or reviewing a PostgreSQL-specific schema. Covers best-practices, data types, indexing,… | 🗄️ Data & Databases |

## How it stays current

<p align="center"><img src="assets/pipeline.svg" width="100%" alt="Pipeline: eight upstream repositories feed sync, validation, build, and publishing"></p>

Nothing here is maintained by hand. Scheduled workflows do the work and commit the result:

- **Sync** runs every night, pulls the upstream repositories, drops duplicates, and refuses
  any skill whose licence does not allow redistribution.
- **Discover** looks for new upstream repositories once a week and adds the good ones.
- **Grow** writes one new skill from the public backlog each week and validates it.
- **Stats** refreshes the counters and rebuilds every derived file.
- **Release** tags a monthly snapshot.
- **Pages** rebuilds the site from the same data on every push.

Descriptions are also translated. `scripts/translate.py` keeps `i18n/ru.json` in step with
the English text — only changed lines are re-sent — and the site serves `data.ru.json` when
you switch to Russian. A description with no translation yet is shown in English rather
than hidden.

If a run finds nothing to change it exits without a commit. If validation fails, nothing is
published. The full history of what changed and when is in `sync-report.json` and the
commit log.

## How skills connect

Every skill is scored against the rest of the catalog — shared tags, shared category and
description overlap — and the three closest ones are written into `index.json` as
`related`. The catalog page shows them under **related**, so a request for a Postgres
schema can lead to migrations, indexing and query tuning without you knowing the names.

Nothing is hand-curated: the graph is recomputed on every build, which is why it covers
all 4,938 skills rather than the ones somebody remembered to cross-link.

<p align="center"><img src="assets/graph.svg" width="100%" alt="Category map: the twelve best-connected categories drawn in a ring, linked by computed neighbour edges, node size showing skill count"></p>

## Where skills come from

| Upstream | Skills | Licence |
| --- | --- | --- |
| [sickn33/agentic-awesome-skills](https://github.com/sickn33/agentic-awesome-skills) | `██████████` 3203 | MIT, Apache-2.0 +6 |
| [davila7/claude-code-templates](https://github.com/davila7/claude-code-templates) | `███░░░░░░░` 840 | MIT, CC-BY-4.0 +1 |
| [nexu-io/open-design](https://github.com/nexu-io/open-design) | `█░░░░░░░░░` 344 | Apache-2.0, MIT |
| [wshobson/agents](https://github.com/wshobson/agents) | `█░░░░░░░░░` 186 | MIT |
| [OpenHands/extensions](https://github.com/OpenHands/extensions) | `█░░░░░░░░░` 93 | MIT, Apache-2.0 |
| [paperclipai/paperclip](https://github.com/paperclipai/paperclip) | `█░░░░░░░░░` 76 | MIT |
| [garrytan/gstack](https://github.com/garrytan/gstack) | `█░░░░░░░░░` 69 | MIT |
| [thedotmack/claude-mem](https://github.com/thedotmack/claude-mem) | `█░░░░░░░░░` 42 | Apache-2.0 |
| [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill) | `█░░░░░░░░░` 16 | MIT |
| [anthropics/skills](https://github.com/anthropics/skills) | `█░░░░░░░░░` 15 | Apache-2.0 |
| [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) | `█░░░░░░░░░` 15 | Apache-2.0 |
| [obra/superpowers](https://github.com/obra/superpowers) | `█░░░░░░░░░` 15 | MIT |
| [KnowifyLab/Understand-Anything](https://github.com/KnowifyLab/Understand-Anything) | `█░░░░░░░░░` 10 | MIT |
| [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | `█░░░░░░░░░` 7 | MIT |
| [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | `█░░░░░░░░░` 5 | MIT |
| [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | `█░░░░░░░░░` 1 | MIT |
| [pbakaus/impeccable](https://github.com/pbakaus/impeccable) | `█░░░░░░░░░` 1 | Apache-2.0 |

A skill is redistributed only when its licence allows it: MIT, MIT-0, Apache-2.0, BSD, ISC,
CC0 or CC-BY. Copyleft, source-available, proprietary and unknown licences are skipped, as
are skills that ship no licence file where the source requires one. Nothing is copied from
paid marketplaces or from sites that disallow crawling.

## Categories

<details>
<summary><b>All 34 categories</b> — click to expand</summary>

| Category | Skills | What lives here |
| --- | --- | --- |
| ⚡ [Productivity](catalog/productivity.md) | `██████████████` 509 | Note-taking, task management, personal knowledge and focus systems. |
| 🧠 [Agents & Orchestration](catalog/agents-orchestration.md) | `███████████░░░` 395 | Multi-agent systems, delegation, handoffs, subagents, MCP servers and agent runtimes. |
| ☁️ [DevOps & Cloud](catalog/devops-cloud.md) | `██████████░░░░` 348 | CI/CD, containers, Kubernetes, Terraform, observability and incident response. |
| 🛡️ [Security](catalog/security.md) | `█████████░░░░░` 317 | AppSec, threat modeling, pentesting, secrets, supply chain and compliance hardening. |
| 📈 [Marketing & SEO](catalog/marketing-seo.md) | `█████████░░░░░` 314 | SEO audits, content strategy, campaigns, analytics and growth experiments. |
| 🎬 [Image & Video](catalog/image-video.md) | `████████░░░░░░` 282 | Image generation, editing, video production, animation and audio. |
| 🔌 [APIs & Backend](catalog/apis-backend.md) | `████████░░░░░░` 277 | REST, GraphQL, gRPC, auth, queues, microservices and server-side architecture. |
| 🖥️ [Frontend & Web Apps](catalog/frontend-web.md) | `███████░░░░░░░` 246 | React, Vue, Svelte, Next.js, CSS, accessibility and browser performance. |
| 🗄️ [Data & Databases](catalog/data-databases.md) | `██████░░░░░░░░` 209 | SQL, schema design, migrations, analytics engineering and data pipelines. |
| 🔬 [Research & Analysis](catalog/research-analysis.md) | `█████░░░░░░░░░` 190 | Literature review, competitive analysis, data analysis and evidence gathering. |
| 🧪 [Testing & Debugging](catalog/testing-debugging.md) | `█████░░░░░░░░░` 169 | Unit, integration and e2e tests, TDD, flaky tests, debugging and profiling. |
| ✍️ [Prompt & Skill Engineering](catalog/prompt-engineering.md) | `█████░░░░░░░░░` 165 | Writing prompts, designing skills, evaluation of instructions, context engineering. |
| 🔍 [Code Quality & Review](catalog/code-quality.md) | `█████░░░░░░░░░` 165 | Code review, refactoring, linting, static analysis and maintainability. |
| ⚙️ [LLM Ops](catalog/llm-ops.md) | `████░░░░░░░░░░` 152 | Model serving, fine-tuning, inference cost, evals, observability and guardrails. |
| 🔁 [Workflow Automation](catalog/workflow-automation.md) | `████░░░░░░░░░░` 150 | n8n, Zapier, Make, cron jobs, webhooks and glue code between services. |
| 🏢 [Business & Operations](catalog/business-ops.md) | `████░░░░░░░░░░` 130 | Process design, SOPs, vendor management, support and internal tooling. |
| ✒️ [Writing & Content](catalog/writing-content.md) | `███░░░░░░░░░░░` 119 | Long-form writing, editing, storytelling, copy and content repurposing. |
| 🧩 [UX & UI Design](catalog/ux-ui-design.md) | `███░░░░░░░░░░░` 99 | User research, wireframes, interaction design, usability and design critique. |
| 🎨 [Branding & Design](catalog/branding-design.md) | `███░░░░░░░░░░░` 91 | Brand identity, visual systems, typography, illustration and design ops. |
| 📱 [Mobile Development](catalog/mobile.md) | `██░░░░░░░░░░░░` 85 | iOS, Android, React Native, Flutter and mobile release workflows. |
| 🎮 [Game Development](catalog/game-development.md) | `██░░░░░░░░░░░░` 82 | Gameplay systems, engines, level design, shaders and game art pipelines. |
| 📚 [Technical Documentation](catalog/technical-docs.md) | `██░░░░░░░░░░░░` 76 | READMEs, API references, architecture decision records and docs sites. |
| 💬 [Social Media](catalog/social-media.md) | `█░░░░░░░░░░░░░` 49 | Posts, threads, scheduling, community management and platform playbooks. |
| 🗺️ [Product Management](catalog/product-management.md) | `█░░░░░░░░░░░░░` 46 | PRDs, roadmaps, user stories, prioritisation and product discovery. |
| ⚖️ [Legal & Compliance](catalog/legal-compliance.md) | `█░░░░░░░░░░░░░` 45 | Contracts, privacy, GDPR, policy drafting and regulatory mapping. |
| 💰 [Finance & Accounting](catalog/finance-accounting.md) | `█░░░░░░░░░░░░░` 38 | Bookkeeping, invoicing, budgeting, forecasting and financial modelling. |
| 🛒 [E-commerce](catalog/ecommerce.md) | `█░░░░░░░░░░░░░` 34 | Shopify, product pages, checkout, pricing and marketplace operations. |
| 🤝 [Sales & Lead Gen](catalog/sales-leadgen.md) | `█░░░░░░░░░░░░░` 33 | Outbound, prospecting, CRM hygiene, discovery calls and sales collateral. |
| 🎓 [Education & Learning](catalog/education.md) | `█░░░░░░░░░░░░░` 29 | Curriculum design, explanations, quizzes, tutoring and study systems. |
| 📦 [Digital Products](catalog/digital-products.md) | `█░░░░░░░░░░░░░` 27 | Info products, templates, licensing, launches and productized services. |
| 👥 [HR & Recruiting](catalog/hr-recruiting.md) | `█░░░░░░░░░░░░░` 21 | Hiring pipelines, interviews, onboarding, performance and people ops. |
| 📊 [Trading & Investing](catalog/trading-investing.md) | `█░░░░░░░░░░░░░` 20 | Market analysis, backtesting, portfolio construction and risk management. |
| ⛓️ [Web3 & Crypto](catalog/web3.md) | `█░░░░░░░░░░░░░` 18 | Smart contracts, wallets, DeFi protocols and on-chain tooling. |
| 🌍 [Translation & Localization](catalog/translation.md) | `█░░░░░░░░░░░░░` 8 | Translation, localisation, i18n, terminology and transcreation. |

</details>

## Add a skill

Put a folder under `skills/` with a `SKILL.md` that has `name` and `description` in its
frontmatter, then run:

```bash
python3 scripts/validate.py && python3 scripts/build.py
```

Or open an issue with the `skill request` template and an agent will draft it for you.

## Quality gates

Every skill has to pass these before it lands, and CI re-runs them on every push:

| Gate | Rule |
| --- | --- |
| Name | equals the folder name, lowercase letters, digits and single hyphens, ≤ 64 chars |
| Description | 20–1024 characters; the good ones open with a trigger ("Use when …") |
| Body | at least one heading, short enough to load into context |
| Secrets | GitHub, OpenAI, AWS, Slack and Google key shapes and PEM headers are rejected |
| Licence | permissive only — MIT, Apache-2.0, BSD, ISC, CC0, CC-BY |
| Links | relative links must resolve inside the skill folder |

`python3 scripts/validate.py --strict` also fails on descriptions with no trigger phrase.

## Licence

The catalog structure, scripts and site are MIT. Each skill keeps the licence of the
repository it came from; the full list is in [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)
and `LICENSES.csv`.

<p align="center">
  <sub>Built by <a href="https://github.com/NineUPFLOW">NineUPFLOW</a> · skills stay with their authors</sub>
</p>

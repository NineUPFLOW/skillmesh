<div align="center">

<a href="https://nineupflow.github.io/skillmesh"><img src="assets/logo.svg" width="72" height="72" alt="skillmesh"></a>

# skillmesh

<p>Самообновляемая сеть навыков для ИИ-агентов.<br>
<sub>навыков — 3,722 · категорий — 34 · источников — 8 · пересобирается каждую ночь</sub></p>

[![навыки](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2FNineUPFLOW%2Fskillmesh%2Fmain%2Fstats.json&query=%24.skills&label=%D0%BD%D0%B0%D0%B2%D1%8B%D0%BA%D0%B8&style=flat-square&color=c8421d)](index.json)
[![категории](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2FNineUPFLOW%2Fskillmesh%2Fmain%2Fstats.json&query=%24.categories&label=%D0%BA%D0%B0%D1%82%D0%B5%D0%B3%D0%BE%D1%80%D0%B8%D0%B8&style=flat-square&color=2f2a25)](catalog)
[![источники](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2FNineUPFLOW%2Fskillmesh%2Fmain%2Fstats.json&query=%24.sources&label=%D0%B8%D1%81%D1%82%D0%BE%D1%87%D0%BD%D0%B8%D0%BA%D0%B8&style=flat-square&color=8a8177)](sources/lock.json)
[![проверка](https://github.com/NineUPFLOW/skillmesh/actions/workflows/ci.yml/badge.svg?style=flat-square)](https://github.com/NineUPFLOW/skillmesh/actions/workflows/ci.yml)
[![синхронизация](https://github.com/NineUPFLOW/skillmesh/actions/workflows/sync.yml/badge.svg?style=flat-square)](https://github.com/NineUPFLOW/skillmesh/actions/workflows/sync.yml)
[![лицензия](https://img.shields.io/badge/license-MIT%20%2B%20upstream-8a8177?style=flat-square)](LICENSE)

[**Открыть каталог**](https://nineupflow.github.io/skillmesh) · [Машинный индекс](index.json) · [llms.txt](llms.txt) · [Добавить навык](#добавить-навык) · [Участие](CONTRIBUTING.md)

[English](README.md) · **Русский**

</div>

Навык — это папка с файлом `SKILL.md`: YAML-заголовок и инструкции, которые агент
загружает, когда задача совпала. Без SDK, без сервера, без привязки к вендору.

skillmesh собирает навыки из 8 репозиториев-источников: сейчас в каталоге
навыков — 3,722, категорий — 34. У каждого навыка остаётся коммит, из
которого он пришёл, запись о лицензии и пройденная проверка. Репозиторий
синхронизируется, проверяется и пересобирается без участия человека.

```markdown
---
name: systematic-debugging
description: Найти причину бага до правки кода. Использовать, когда тест падает или поведение удивляет.
---

# Системная отладка

1. Воспроизведите сбой на самом маленьком входе.
2. Прочитайте ошибку, затем код, который её породил.
```

## Как этим пользоваться

Поставить весь каталог в агента, который у вас уже работает:

```bash
npx skills add NineUPFLOW/skillmesh
```

Взять один навык и не тянуть остальные:

```bash
mkdir -p .agents/skills/systematic-debugging
curl -sL https://raw.githubusercontent.com/NineUPFLOW/skillmesh/main/skills/systematic-debugging/SKILL.md \
  -o .agents/skills/systematic-debugging/SKILL.md
```

Найти навык по тегу, ничего не клонируя:

```bash
curl -sL https://raw.githubusercontent.com/NineUPFLOW/skillmesh/main/index.json \
  | jq -r '.skills[] | select(.tags | index("security")) | "\(.name)\t\(.raw_url)"' | head
```

Чтобы агент видел весь каталог, дайте ему [`llms.txt`](llms.txt) или
[`index.json`](index.json) и задачу:

> Найди в индексе skillmesh навык под текущую задачу. Забери его `raw_url`, следуй
> инструкциям и назови навык в финальном ответе.

Раскладка совпадает с форматом [Agent Skills](https://agentskills.io), поэтому та же
папка работает в Claude Code, OpenHands, Codex CLI, Cursor, Gemini CLI, Copilot и в
ваших собственных циклах.

## Избранные навыки

| Навык | Что делает | Категория | Оценка |
| --- | --- | --- | ---: |
| [`systematic-debugging`](skills/systematic-debugging/SKILL.md) | Use when encountering any bug, test failure, or unexpected behavior, before proposing fixes | 🧪 Тесты и отладка | 87 |
| [`test-driven-development`](skills/test-driven-development/SKILL.md) | Use when implementing any feature or bugfix, before writing implementation code | 🧪 Тесты и отладка | 98 |
| [`frontend-design`](skills/frontend-design/SKILL.md) | Create distinctive, production-grade frontend interfaces with high design quality. Use this skill when the user asks to build web components, pages,… | 🖥️ Фронтенд и веб | 81 |
| [`brainstorming`](skills/brainstorming/SKILL.md) | You MUST use this before any creative work - creating features, building components, adding functionality, modifying behavior, or planning anything new, in… | ⚡ Продуктивность | 85 |
| [`code-review`](skills/code-review/SKILL.md) | Review code changes for material correctness, security, compatibility, and maintainability risks, grounded in the current repository and acceptance criteria. | 🔍 Качество кода | 75 |
| [`mcp-builder`](skills/mcp-builder/SKILL.md) | Guide for creating high-quality MCP (Model Context Protocol) servers that enable LLMs to interact with external services through well-designed tools. Use when… | 🧠 Агенты и оркестрация | 87 |
| [`skill-creator`](skills/skill-creator/SKILL.md) | This skill should be used when the user wants to "add a skill", "create a skill", "make a new skill", "write a new skill", "improve skill description",… | ✍️ Промпты и навыки | 98 |
| [`dependency-upgrade`](skills/dependency-upgrade/SKILL.md) | Manage major dependency version upgrades with compatibility analysis, staged rollout, and comprehensive testing. Use when upgrading framework versions,… | 🧪 Тесты и отладка | 85 |
| [`async-python-patterns`](skills/async-python-patterns/SKILL.md) | Master Python asyncio, concurrent programming, and async/await patterns for high-performance applications. Use when building async APIs, concurrent systems,… | 🔌 API и бэкенд | 98 |
| [`hermes-tweet`](skills/hermes-tweet/SKILL.md) | Install and operate Hermes Tweet, a Hermes Agent plugin for X/Twitter research, timeline reading, tweet analysis, and approval-gated private or state-changing… | 💬 Соцсети | 98 |
| [`interaction-design`](skills/interaction-design/SKILL.md) | Design and implement microinteractions, motion design, transitions, and user feedback patterns. Use when adding polish to UI interactions, implementing… | 🧩 UX/UI-дизайн | 98 |
| [`langchain-architecture`](skills/langchain-architecture/SKILL.md) | Design LLM applications using LangChain 1.x and LangGraph for agents, memory, and tool integration. Use when building LangChain applications, implementing AI… | 🧠 Агенты и оркестрация | 98 |

## Каталог

Полоски считаются от самой большой категории.

| Категория | Навыков | Что здесь лежит |
| --- | --- | --- |
| ⚡ [Продуктивность](catalog/productivity.md) | `██████████████` 351 | Заметки, задачи, личная база знаний и системы фокуса. |
| ☁️ [DevOps и облака](catalog/devops-cloud.md) | `█████████████░` 324 | CI/CD, контейнеры, Kubernetes, Terraform, наблюдаемость и инциденты. |
| 🧠 [Агенты и оркестрация](catalog/agents-orchestration.md) | `████████████░░` 304 | Мультиагентные системы, делегирование, передача задач, сабагенты, MCP-серверы и рантаймы. |
| 📈 [Маркетинг и SEO](catalog/marketing-seo.md) | `███████████░░░` 288 | SEO-аудит, контент-стратегия, кампании, аналитика и рост. |
| 🛡️ [Безопасность](catalog/security.md) | `██████████░░░░` 263 | AppSec, модели угроз, пентест, секреты, цепочка поставок и комплаенс. |
| 🔌 [API и бэкенд](catalog/apis-backend.md) | `█████████░░░░░` 215 | REST, GraphQL, gRPC, авторизация, очереди, микросервисы и серверная архитектура. |
| 🗄️ [Данные и базы](catalog/data-databases.md) | `███████░░░░░░░` 167 | SQL, проектирование схем, миграции, аналитика и пайплайны данных. |
| 🔬 [Исследования и аналитика](catalog/research-analysis.md) | `██████░░░░░░░░` 159 | Обзоры литературы, конкурентный анализ, работа с данными и доказательства. |
| 🖥️ [Фронтенд и веб](catalog/frontend-web.md) | `██████░░░░░░░░` 158 | React, Vue, Svelte, Next.js, CSS, доступность и производительность в браузере. |
| ✍️ [Промпты и навыки](catalog/prompt-engineering.md) | `██████░░░░░░░░` 142 | Написание промптов, проектирование навыков, оценка инструкций, работа с контекстом. |
| ⚙️ [LLM-инфраструктура](catalog/llm-ops.md) | `█████░░░░░░░░░` 135 | Запуск моделей, дообучение, стоимость инференса, evals, наблюдаемость и гардрейлы. |
| 🔁 [Автоматизация](catalog/workflow-automation.md) | `█████░░░░░░░░░` 129 | n8n, Zapier, Make, cron, вебхуки и связки между сервисами. |
| 🧪 [Тесты и отладка](catalog/testing-debugging.md) | `█████░░░░░░░░░` 127 | Юнит-, интеграционные и e2e-тесты, TDD, флаки, отладка и профилирование. |
| 🏢 [Бизнес и операции](catalog/business-ops.md) | `█████░░░░░░░░░` 124 | Процессы, регламенты, вендоры, поддержка и внутренние инструменты. |
| 🔍 [Качество кода](catalog/code-quality.md) | `█████░░░░░░░░░` 114 | Ревью, рефакторинг, линтеры, статический анализ и поддерживаемость. |
| ✒️ [Тексты и контент](catalog/writing-content.md) | `████░░░░░░░░░░` 103 | Лонгриды, редактура, сторителлинг, копирайт и переупаковка. |
| 🎬 [Изображения и видео](catalog/image-video.md) | `████░░░░░░░░░░` 99 | Генерация и обработка изображений, видео, анимация и звук. |
| 🧩 [UX/UI-дизайн](catalog/ux-ui-design.md) | `███░░░░░░░░░░░` 65 | Исследования, вайрфреймы, взаимодействие, юзабилити и дизайн-критика. |
| 📚 [Документация](catalog/technical-docs.md) | `██░░░░░░░░░░░░` 60 | README, справочники API, ADR и сайты документации. |
| 📱 [Мобильная разработка](catalog/mobile.md) | `██░░░░░░░░░░░░` 55 | iOS, Android, React Native, Flutter и релизные процессы. |
| 🎨 [Брендинг и дизайн](catalog/branding-design.md) | `██░░░░░░░░░░░░` 54 | Айдентика, визуальные системы, типографика, иллюстрация и дизайн-операции. |
| 💬 [Соцсети](catalog/social-media.md) | `█░░░░░░░░░░░░░` 37 | Посты, треды, планирование, работа с сообществом и площадки. |
| 🗺️ [Продукт-менеджмент](catalog/product-management.md) | `█░░░░░░░░░░░░░` 35 | PRD, роадмапы, пользовательские истории, приоритизация и дискавери. |
| ⚖️ [Право и комплаенс](catalog/legal-compliance.md) | `█░░░░░░░░░░░░░` 35 | Договоры, приватность, GDPR, политики и карты требований. |
| 💰 [Финансы и учёт](catalog/finance-accounting.md) | `█░░░░░░░░░░░░░` 28 | Бухгалтерия, счета, бюджеты, прогнозы и финансовые модели. |
| 🛒 [Электронная коммерция](catalog/ecommerce.md) | `█░░░░░░░░░░░░░` 27 | Shopify, карточки товаров, чекаут, цены и маркетплейсы. |
| 🎓 [Образование](catalog/education.md) | `█░░░░░░░░░░░░░` 26 | Учебные программы, объяснения, тесты, тьюторинг и учебные системы. |
| 🤝 [Продажи и лиды](catalog/sales-leadgen.md) | `█░░░░░░░░░░░░░` 22 | Аутрич, поиск клиентов, гигиена CRM, звонки и материалы для продаж. |
| ⛓️ [Web3 и крипто](catalog/web3.md) | `█░░░░░░░░░░░░░` 16 | Смарт-контракты, кошельки, DeFi-протоколы и ончейн-инструменты. |
| 👥 [HR и найм](catalog/hr-recruiting.md) | `█░░░░░░░░░░░░░` 16 | Воронка найма, интервью, онбординг, оценка и people-ops. |
| 📊 [Трейдинг и инвестиции](catalog/trading-investing.md) | `█░░░░░░░░░░░░░` 15 | Анализ рынка, бэктесты, портфели и управление риском. |
| 🎮 [Геймдев](catalog/game-development.md) | `█░░░░░░░░░░░░░` 12 | Игровые системы, движки, уровни, шейдеры и пайплайны игровой графики. |
| 📦 [Цифровые продукты](catalog/digital-products.md) | `█░░░░░░░░░░░░░` 11 | Инфопродукты, шаблоны, лицензирование, запуски и продукт-сервисы. |
| 🌍 [Перевод и локализация](catalog/translation.md) | `█░░░░░░░░░░░░░` 6 | Перевод, локализация, i18n, терминология и транскреация. |

Машиночитаемый список — [`index.json`](index.json). Для потоковой обработки —
[`skills.jsonl`](skills.jsonl), по одному JSON-объекту на строку.

## Откуда берутся навыки

| Источник | Навыков | Лицензия | Уровень |
| --- | --- | --- | --- |
| [sickn33/agentic-awesome-skills](https://github.com/sickn33/agentic-awesome-skills) | `██████████████` 2569 | MIT, Apache-2.0 +6 | bulk |
| [davila7/claude-code-templates](https://github.com/davila7/claude-code-templates) | `█████░░░░░░░░░` 833 | MIT, CC-BY-4.0 +1 | community |
| [wshobson/agents](https://github.com/wshobson/agents) | `█░░░░░░░░░░░░░` 185 | MIT | core |
| [OpenHands/extensions](https://github.com/OpenHands/extensions) | `█░░░░░░░░░░░░░` 92 | MIT, Apache-2.0 | core |
| [anthropics/skills](https://github.com/anthropics/skills) | `█░░░░░░░░░░░░░` 15 | Apache-2.0 | core |
| [obra/superpowers](https://github.com/obra/superpowers) | `█░░░░░░░░░░░░░` 15 | MIT | core |
| [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | `█░░░░░░░░░░░░░` 7 | MIT | auto |
| [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | `█░░░░░░░░░░░░░` 6 | MIT | auto |

Уровни:

- `core` — отобранные источники с разрешительной лицензией и регулярной поддержкой.
- `community` — крупные сообщества. Проверены, но курируются меньше.
- `bulk` — массовые агрегаторы. Хороши для охвата; оцените навык, прежде чем доверять.
- `auto` — найдены автоматическим поиском, после проверки переводятся в `community`.
- `skillmesh` — оригинальные навыки, написанные для этого репозитория.

Навык попадает в каталог, только если его лицензия разрешает распространение: MIT,
MIT-0, Apache-2.0, BSD, ISC, CC0, CC-BY. Копилефт, source-available, проприетарные и
неизвестные лицензии пропускаются, как и навыки без файла лицензии там, где источник его
требует. Ничего не копируется из платных маркетплейсов и с сайтов, где запрещён обход.

## Почему каталог не устаревает

```mermaid
flowchart LR
  D[Поиск источников] -->|новые репозитории| S[(config/sources.json)]
  S -->|синхронизация, ночью| K[skills/ + SOURCE.json]
  G[Генератор навыков] -->|новый навык| K
  K -->|сборка| I[index.json · llms.txt · catalog]
  I -->|публикация| P[GitHub Pages]
```

| Workflow | Расписание | Что делает |
| --- | --- | --- |
| `sync.yml` | ежедневно, 03:17 UTC | Забирает новые и обновлённые навыки, удаляет исчезнувшие, пересобирает индекс и коммитит. |
| `ci.yml` | каждый пуш и pull request | Проверяет каждый `SKILL.md` по спецификации и сверяет сгенерированные файлы. |
| `discover.yml` | еженедельно | Ищет на GitHub репозитории с файлами `SKILL.md` под разрешительной лицензией и добавляет их в источники. |
| `grow.yml` | еженедельно | Берёт идею из бэклога и пишет новый оригинальный навык через GitHub Models. |
| `stats.yml` | ежедневно | Обновляет статистику репозитория и данные для бейджей. |
| `release.yml` | ежемесячно | Ставит тег релиза с changelog за месяц. |

Человек в цикле не нужен. Новые навыки приходят ночью, источники находятся
автоматически, оригинальные навыки пишутся из бэклога, когда доступна модель. Если
генератор не может достучаться до модели, он фиксирует пропуск, а каталог продолжает
расти через поиск источников и синхронизацию.

## Недавно синхронизированные

| Навык | Что делает | Обновлён |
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

Подписка — [`feed.xml`](feed.xml).

## Добавить навык

Быстрый путь: откройте issue по шаблону *Skill request*. Агент напишет навык, проверит
его и откроет pull request.

Ручной путь:

```bash
git clone https://github.com/NineUPFLOW/skillmesh && cd skillmesh
python3 scripts/new.py my-skill-name --description "Что делает и когда применять."
$EDITOR skills/my-skill-name/SKILL.md
python3 scripts/validate.py
python3 scripts/build.py
```

Правила:

1. `name` совпадает с папкой: строчные буквы, дефисы, до 64 символов.
2. `description` говорит, что делает навык и когда его брать, от 20 до 1024 символов.
3. Тело до ~500 строк; детали — в `references/`, код — в `scripts/`.
4. Своя работа либо источник с разрешительной лицензией, записанной в `SOURCE.json`.
5. Без секретов, абсолютных локальных путей и битых относительных ссылок.

Смотрите [CONTRIBUTING.md](CONTRIBUTING.md) и [схему навыка](schema/skill.schema.json).

## Структура репозитория

```
skills/<name>/SKILL.md      сам навык
skills/<name>/SOURCE.json   происхождение: репозиторий, путь, коммит, лицензия
index.json                  все навыки с тегами, категорией и оценкой качества
catalog/<category>.md       читаемые страницы категорий
sources/                    lock-файл, состояние источников и дубликаты
scripts/                    sync, validate, build, discover, new
site/                       статический поиск, опубликованный на GitHub Pages
assets/                     логотип и статические изображения
```

## Лицензия

Структура каталога, скрипты и оригинальные навыки — MIT. У синхронизированных навыков
остаётся их лицензия: она записана в каждом `SOURCE.json` и перечислена в
[THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md). Атрибуция не удаляется.

<div align="center">
<sub>Обновлено 2026-12-01 · собрано в <a href="https://github.com/NineUPFLOW/skillmesh/actions">GitHub Actions</a></sub>
</div>

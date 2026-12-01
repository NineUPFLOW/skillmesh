<div align="center">

# skillmesh

**Самообновляемая сеть навыков для ИИ-агентов.**

[![навыки](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2FNineUPFLOW%2Fskillmesh%2Fmain%2Fstats.json&query=%24.skills&label=%D0%BD%D0%B0%D0%B2%D1%8B%D0%BA%D0%B8&color=c8421d)](index.json)
[![категории](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2FNineUPFLOW%2Fskillmesh%2Fmain%2Fstats.json&query=%24.categories&label=%D0%BA%D0%B0%D1%82%D0%B5%D0%B3%D0%BE%D1%80%D0%B8%D0%B8&color=141310)](catalog)
[![проверка](https://github.com/NineUPFLOW/skillmesh/actions/workflows/ci.yml/badge.svg)](https://github.com/NineUPFLOW/skillmesh/actions/workflows/ci.yml)
[![синхронизация](https://github.com/NineUPFLOW/skillmesh/actions/workflows/sync.yml/badge.svg)](https://github.com/NineUPFLOW/skillmesh/actions/workflows/sync.yml)
[![лицензия](https://img.shields.io/badge/license-MIT%20%2B%20upstream-2d3436)](LICENSE)

[**Открыть каталог**](https://nineupflow.github.io/skillmesh) · [Машинный индекс](index.json) · [llms.txt](llms.txt) · [Добавить навык](#добавить-навык)

[English](README.md) · **Русский**

</div>

---

**Навык** — это папка с файлом `SKILL.md`: YAML-заголовок и инструкции, которые агент
загружает, когда задача совпала. Без SDK, без сервера, без привязки к вендору. skillmesh
собирает 3749 навыков в 34 категориях, сохраняет у каждого ссылку на
исходный коммит и синхронизируется сам каждую ночь.

- **Сначала машина.** `index.json`, `skills.jsonl`, `llms.txt` и прямые ссылки на каждый навык.
- **Прослеживаемость.** У каждого навыка есть `SOURCE.json`: репозиторий, путь, коммит и лицензия.
- **Проверка.** Заголовок, имя, размер, секреты и ссылки проверяются на каждый пуш.
- **Живой.** Плановый workflow забирает новые навыки, пересобирает индекс и коммитит.

## Как начать за 10 секунд

```bash
# 1. Найти навык
curl -sL https://raw.githubusercontent.com/NineUPFLOW/skillmesh/main/index.json \
  | jq '.skills[] | select(.tags | index("security")) | {name, description, raw_url}'

# 2. Положить его в агента
mkdir -p .agents/skills && cd .agents/skills
curl -sL https://raw.githubusercontent.com/NineUPFLOW/skillmesh/main/skills/systematic-debugging/SKILL.md \
  -o /tmp/SKILL.md && mkdir systematic-debugging && mv /tmp/SKILL.md systematic-debugging/
```

Работает с любым агентом, который читает формат [Agent Skills](https://agentskills.io):
Claude Code, OpenHands, Codex CLI, Cursor, Gemini CLI, Copilot и ваши собственные циклы.

### Установка как маркетплейс плагинов (Claude Code)

```bash
/plugin marketplace add NineUPFLOW/skillmesh
/plugin install skillmesh-security@skillmesh
```

### Установка через skills.sh

```bash
npx skills add NineUPFLOW/skillmesh
```

### Отдать агенту весь каталог

Укажите ему на [`llms.txt`](llms.txt) или [`index.json`](index.json) и скажите:

> Найди в индексе skillmesh навык, который подходит к задаче. Загрузи его `raw_url`,
> следуй инструкциям и укажи имя навыка в итоговом ответе.

## Избранные навыки

| Навык | Что делает | Категория | Уровень |
| --- | --- | --- | --- |
| [`systematic-debugging`](skills/systematic-debugging/SKILL.md) | Use when encountering any bug, test failure, or unexpected behavior, before proposing fixes | 🧪 Тесты и отладка | core |
| [`test-driven-development`](skills/test-driven-development/SKILL.md) | Use when implementing any feature or bugfix, before writing implementation code | 🧪 Тесты и отладка | core |
| [`frontend-design`](skills/frontend-design/SKILL.md) | Create distinctive, production-grade frontend interfaces with high design quality. Use this skill when the user asks to build web components, pages,… | 🖥️ Фронтенд и веб | core |
| [`brainstorming`](skills/brainstorming/SKILL.md) | You MUST use this before any creative work - creating features, building components, adding functionality, modifying behavior, or planning anything… | ⚡ Продуктивность | core |
| [`code-review`](skills/code-review/SKILL.md) | Review code changes for material correctness, security, compatibility, and maintainability risks, grounded in the current repository and acceptance… | 🔍 Качество кода | core |
| [`mcp-builder`](skills/mcp-builder/SKILL.md) | Guide for creating high-quality MCP (Model Context Protocol) servers that enable LLMs to interact with external services through well-designed… | 🧠 Агенты и оркестрация | core |
| [`skill-creator`](skills/skill-creator/SKILL.md) | This skill should be used when the user wants to "add a skill", "create a skill", "make a new skill", "write a new skill", "improve skill… | ✍️ Промпты и навыки | core |
| [`dependency-upgrade`](skills/dependency-upgrade/SKILL.md) | Manage major dependency version upgrades with compatibility analysis, staged rollout, and comprehensive testing. Use when upgrading framework… | 🧪 Тесты и отладка | core |
| [`async-python-patterns`](skills/async-python-patterns/SKILL.md) | Master Python asyncio, concurrent programming, and async/await patterns for high-performance applications. Use when building async APIs, concurrent… | 🔌 API и бэкенд | core |
| [`hermes-tweet`](skills/hermes-tweet/SKILL.md) | Install and operate Hermes Tweet, a Hermes Agent plugin for X/Twitter research, timeline reading, tweet analysis, and approval-gated private or… | 💬 Соцсети | core |
| [`interaction-design`](skills/interaction-design/SKILL.md) | Design and implement microinteractions, motion design, transitions, and user feedback patterns. Use when adding polish to UI interactions,… | 🧩 UX/UI-дизайн | core |
| [`langchain-architecture`](skills/langchain-architecture/SKILL.md) | Design LLM applications using LangChain 1.x and LangGraph for agents, memory, and tool integration. Use when building LangChain applications,… | 🧠 Агенты и оркестрация | core |

## Каталог

| Категория | Навыков | Что здесь лежит |
| --- | ---: | --- |
| 🧠 [Агенты и оркестрация](catalog/agents-orchestration.md) | 306 | Мультиагентные системы, делегирование, передача задач, сабагенты, MCP-серверы и рантаймы. |
| ✍️ [Промпты и навыки](catalog/prompt-engineering.md) | 144 | Написание промптов, проектирование навыков, оценка инструкций, работа с контекстом. |
| ⚙️ [LLM-инфраструктура](catalog/llm-ops.md) | 136 | Запуск моделей, дообучение, стоимость инференса, evals, наблюдаемость и гардрейлы. |
| 🖥️ [Фронтенд и веб](catalog/frontend-web.md) | 159 | React, Vue, Svelte, Next.js, CSS, доступность и производительность в браузере. |
| 📱 [Мобильная разработка](catalog/mobile.md) | 55 | iOS, Android, React Native, Flutter и релизные процессы. |
| 🔌 [API и бэкенд](catalog/apis-backend.md) | 215 | REST, GraphQL, gRPC, авторизация, очереди, микросервисы и серверная архитектура. |
| 🔍 [Качество кода](catalog/code-quality.md) | 116 | Ревью, рефакторинг, линтеры, статический анализ и поддерживаемость. |
| 🧪 [Тесты и отладка](catalog/testing-debugging.md) | 130 | Юнит-, интеграционные и e2e-тесты, TDD, флаки, отладка и профилирование. |
| ☁️ [DevOps и облака](catalog/devops-cloud.md) | 324 | CI/CD, контейнеры, Kubernetes, Terraform, наблюдаемость и инциденты. |
| 🗄️ [Данные и базы](catalog/data-databases.md) | 167 | SQL, проектирование схем, миграции, аналитика и пайплайны данных. |
| ⛓️ [Web3 и крипто](catalog/web3.md) | 16 | Смарт-контракты, кошельки, DeFi-протоколы и ончейн-инструменты. |
| 🛡️ [Безопасность](catalog/security.md) | 264 | AppSec, модели угроз, пентест, секреты, цепочка поставок и комплаенс. |
| 📚 [Документация](catalog/technical-docs.md) | 60 | README, справочники API, ADR и сайты документации. |
| 📈 [Маркетинг и SEO](catalog/marketing-seo.md) | 292 | SEO-аудит, контент-стратегия, кампании, аналитика и рост. |
| 🤝 [Продажи и лиды](catalog/sales-leadgen.md) | 22 | Аутрич, поиск клиентов, гигиена CRM, звонки и материалы для продаж. |
| 💬 [Соцсети](catalog/social-media.md) | 37 | Посты, треды, планирование, работа с сообществом и площадки. |
| 🛒 [Электронная коммерция](catalog/ecommerce.md) | 27 | Shopify, карточки товаров, чекаут, цены и маркетплейсы. |
| 📦 [Цифровые продукты](catalog/digital-products.md) | 11 | Инфопродукты, шаблоны, лицензирование, запуски и продукт-сервисы. |
| 🔬 [Исследования и аналитика](catalog/research-analysis.md) | 161 | Обзоры литературы, конкурентный анализ, работа с данными и доказательства. |
| 🏢 [Бизнес и операции](catalog/business-ops.md) | 125 | Процессы, регламенты, вендоры, поддержка и внутренние инструменты. |
| 🗺️ [Продукт-менеджмент](catalog/product-management.md) | 35 | PRD, роадмапы, пользовательские истории, приоритизация и дискавери. |
| 🔁 [Автоматизация](catalog/workflow-automation.md) | 130 | n8n, Zapier, Make, cron, вебхуки и связки между сервисами. |
| ⚡ [Продуктивность](catalog/productivity.md) | 357 | Заметки, задачи, личная база знаний и системы фокуса. |
| 💰 [Финансы и учёт](catalog/finance-accounting.md) | 28 | Бухгалтерия, счета, бюджеты, прогнозы и финансовые модели. |
| ⚖️ [Право и комплаенс](catalog/legal-compliance.md) | 35 | Договоры, приватность, GDPR, политики и карты требований. |
| 📊 [Трейдинг и инвестиции](catalog/trading-investing.md) | 15 | Анализ рынка, бэктесты, портфели и управление риском. |
| 👥 [HR и найм](catalog/hr-recruiting.md) | 17 | Воронка найма, интервью, онбординг, оценка и people-ops. |
| ✒️ [Тексты и контент](catalog/writing-content.md) | 103 | Лонгриды, редактура, сторителлинг, копирайт и переупаковка. |
| 🎨 [Брендинг и дизайн](catalog/branding-design.md) | 54 | Айдентика, визуальные системы, типографика, иллюстрация и дизайн-операции. |
| 🧩 [UX/UI-дизайн](catalog/ux-ui-design.md) | 65 | Исследования, вайрфреймы, взаимодействие, юзабилити и дизайн-критика. |
| 🎬 [Изображения и видео](catalog/image-video.md) | 99 | Генерация и обработка изображений, видео, анимация и звук. |
| 🎓 [Образование](catalog/education.md) | 26 | Учебные программы, объяснения, тесты, тьюторинг и учебные системы. |
| 🌍 [Перевод и локализация](catalog/translation.md) | 6 | Перевод, локализация, i18n, терминология и транскреация. |
| 🎮 [Геймдев](catalog/game-development.md) | 12 | Игровые системы, движки, уровни, шейдеры и пайплайны игровой графики. |

Полный машиночитаемый список — [`index.json`](index.json); построчный вариант для
потоковой обработки — [`skills.jsonl`](skills.jsonl).

## Недавно синхронизировано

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

Подписка: [`feed.xml`](feed.xml)

## Откуда берутся навыки

| Источник | Навыков | Лицензия | Уровень |
| --- | ---: | --- | --- |
| [sickn33/agentic-awesome-skills](https://github.com/sickn33/agentic-awesome-skills) | 2590 | AGPL-3.0, AGPL-3.0-only, AGPL-3.0-or-later, Apache-2.0, Apache-2.0 OR MIT, BSD-3-Clause, CC-BY-3.0, CC-BY-4.0, CC0-1.0, FSL-1.1-ALv2, GPL-3.0-only, LicenseRef-Treg, MIT, MIT OR Apache-2.0, MIT-0 | bulk |
| [davila7/claude-code-templates](https://github.com/davila7/claude-code-templates) | 839 | Apache-2.0, CC-BY-4.0, Complete terms in LICENSE.txt, MIT, Proprietary. LICENSE.txt has complete terms | community |
| [wshobson/agents](https://github.com/wshobson/agents) | 185 | MIT | core |
| [OpenHands/extensions](https://github.com/OpenHands/extensions) | 92 | Apache-2.0, Complete terms in LICENSE.txt, MIT | core |
| [anthropics/skills](https://github.com/anthropics/skills) | 15 | Complete terms in LICENSE.txt | core |
| [obra/superpowers](https://github.com/obra/superpowers) | 15 | MIT | core |
| [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | 7 | MIT | auto |
| [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | 6 | MIT | auto |

**Уровни**

- `core` — отобранные вручную, широко используемые источники с разрешительной лицензией.
- `community` — крупные сообщества; проверены валидатором, но курируются меньше.
- `bulk` — массовые агрегаторы. Хороши для покрытия, но оценивайте их перед доверием.
- `auto` — источники, найденные workflow обнаружения; переводятся в `community` после проверки.
- `skillmesh` — оригинальные навыки, написанные для этого репозитория.

Синхронизируются только репозитории с явной разрешительной лицензией. Навык пропускается,
если у источника есть лицензия, но нет файла лицензии рядом с навыком. Ничего не копируется
из платных маркетплейсов и не скрапится с сайтов, где это запрещено.
## Почему репозиторий остаётся свежим

| Workflow | Расписание | Что делает |
| --- | --- | --- |
| `sync.yml` | ежедневно, 03:17 UTC | Забирает новые и обновлённые навыки из всех источников, удаляет исчезнувшие, пересобирает индекс и коммитит. |
| `ci.yml` | каждый пуш и PR | Проверяет каждый `SKILL.md` по спецификации и сверяет сгенерированные файлы с деревом. |
| `grow.yml` | еженедельно | Берёт идею из бэклога, пишет новый оригинальный навык через GitHub Models, валидирует и коммитит. |
| `discover.yml` | еженедельно | Ищет на GitHub новые репозитории с `SKILL.md` под разрешительной лицензией и предлагает их как источники. |
| `stats.yml` | ежедневно | Обновляет статистику репозитория и данные для бейджей. |
| `release.yml` | ежемесячно | Ставит тег релиза с changelog за месяц. |

Человек в цикле не нужен. Репозиторий спроектирован так, чтобы расти самому: новые
навыки приходят ночью, новые источники находятся автоматически, а оригинальные навыки
пишутся из бэклога, когда доступна модель. Рост не зависит от одного пути: если писатель
не может достучаться до модели, он фиксирует пропуск, а каталог продолжает расширяться
через обнаружение и синхронизацию.

## Добавить навык

**Быстрый путь** — создайте issue по шаблону *Skill request*. Агент напишет навык,
проверит его и откроет pull request.

**Вручную**

```bash
git clone https://github.com/NineUPFLOW/skillmesh && cd skillmesh
python3 scripts/new.py my-skill-name --description "What it does and when to use it."
$EDITOR skills/my-skill-name/SKILL.md
python3 scripts/validate.py
python3 scripts/build.py
```

**Правила**

1. `name` совпадает с папкой, строчные буквы, дефисы, не длиннее 64 символов.
2. `description` говорит, *что делает* навык и *когда* его применять, 20–1024 символа.
3. Тело — примерно до 500 строк; детали в `references/`, код в `scripts/`.
4. Собственная работа или источник с разрешительной лицензией, записанной в `SOURCE.json`.
5. Никаких секретов, абсолютных локальных путей и битых относительных ссылок.

Смотрите [CONTRIBUTING.md](CONTRIBUTING.md) и [схему](schema/skill.schema.json).

## Структура репозитория

```
skills/<name>/SKILL.md     сам навык
skills/<name>/SOURCE.json  происхождение: репозиторий, путь, коммит, лицензия
index.json                 все навыки с тегами, категорией и оценкой качества
catalog/<category>.md      страницы категорий для людей
sources/                   lockfile источников, здоровье и дубликаты
scripts/                   sync, validate, build, discover, new
site/                      статический поиск, опубликованный на GitHub Pages
```

## Лицензия

Структура каталога, скрипты и оригинальные навыки — MIT. Синхронизированные навыки
сохраняют лицензию источника: она записана в каждом `SOURCE.json` и перечислена в
[THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md). Атрибуция никогда не удаляется.

<div align="center">
<sub>Обновлено 2026-12-01 · собрано в <a href="https://github.com/NineUPFLOW/skillmesh/actions">GitHub Actions</a></sub>
</div>

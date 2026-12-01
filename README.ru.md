<p align="center">
  <a href="https://nineupflow.github.io/skillmesh"><img src="assets/banner.svg" alt="skillmesh — самообновляемый каталог навыков для ИИ-агентов" width="100%"></a>
</p>

<h1 align="center">skillmesh</h1>

<p align="center">Самообновляемая сеть навыков для ИИ-агентов.<br>
<sub>навыков — 3,789 · категорий — 34 · источников — 10 · пересобирается каждую ночь</sub></p>

<p align="center">
  <a href="stats.json"><img src="https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2FNineUPFLOW%2Fskillmesh%2Fmain%2Fstats.json&query=%24.skills&label=skills&style=flat-square&color=c6f24e&labelColor=0a0b09" alt="skills"></a>
  <a href="stats.json"><img src="https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2FNineUPFLOW%2Fskillmesh%2Fmain%2Fstats.json&query=%24.categories&label=categories&style=flat-square&color=8b9184&labelColor=0a0b09" alt="categories"></a>
  <a href="stats.json"><img src="https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2FNineUPFLOW%2Fskillmesh%2Fmain%2Fstats.json&query=%24.sources&label=sources&style=flat-square&color=8b9184&labelColor=0a0b09" alt="sources"></a>
  <a href="https://github.com/NineUPFLOW/skillmesh/actions/workflows/ci.yml"><img src="https://github.com/NineUPFLOW/skillmesh/actions/workflows/ci.yml/badge.svg?style=flat-square" alt="CI"></a>
  <a href="https://github.com/NineUPFLOW/skillmesh/actions/workflows/sync.yml"><img src="https://github.com/NineUPFLOW/skillmesh/actions/workflows/sync.yml/badge.svg?style=flat-square" alt="Sync"></a>
</p>

<p align="center">
  <b><a href="https://nineupflow.github.io/skillmesh">Открыть каталог</a></b> ·
  <a href="index.json">index.json</a> ·
  <a href="llms.txt">llms.txt</a> ·
  <a href="#как-это-использовать">Как использовать</a> ·
  <a href="CONTRIBUTING.md">Участие</a>
</p>

<p align="center"><a href="README.md">English</a> · <b>Русский</b></p>

Навык — это папка с файлом `SKILL.md`: YAML-заголовок и инструкции, которые агент
загружает, когда задача совпала. Без SDK, без сервера, без привязки к вендору. Подойдёт
любому агенту, который умеет читать файлы.

В skillmesh таких навыков 3,789 в 34 категориях из 10
репозиториев-источников. У каждого записан коммит, из которого он пришёл, лицензия и
результат проверки — видно, что именно вы копируете.

<p align="center"><img src="assets/anatomy.svg" width="100%" alt="Устройство навыка: папка с SKILL.md и записью о происхождении в SOURCE.json"></p>

## Как это использовать

Поставить весь каталог в агента, который у вас уже работает:

```bash
npx skills add NineUPFLOW/skillmesh
```

Взять один навык и не трогать остальные:

```bash
mkdir -p .agents/skills/systematic-debugging
curl -sL https://raw.githubusercontent.com/NineUPFLOW/skillmesh/main/skills/systematic-debugging/SKILL.md \
  -o .agents/skills/systematic-debugging/SKILL.md
```

Или спросить индекс, ничего не клонируя:

```bash
curl -sL https://raw.githubusercontent.com/NineUPFLOW/skillmesh/main/skills.jsonl \
  | grep -i "postgres" | head -5
```

### Установка плагином

Claude Code может забрать весь каталог из этого репозитория:

```bash
/plugin marketplace add NineUPFLOW/skillmesh
/plugin install skillmesh@skillmesh
```

Codex и другие агенты, которые читают `plugin.json`, могут смотреть на
`.codex-plugin/plugin.json`. Версия каталога — `1.34.3789`, она растёт вместе с ним.

## Каталог

<p align="center"><a href="https://nineupflow.github.io/skillmesh"><img src="assets/preview.svg" width="100%" alt="Каталог skillmesh: слева список категорий, справа список навыков с оценками"></a></p>

Поиск по имени, тегам и описанию. Фильтры по категории и уровню, сортировка по качеству,
имени или дате. В карточке — команда установки, лицензия, теги и ссылка на исходный файл.
Светлая и тёмная тема, два языка, управление с клавиатуры: `/` ставит курсор в поиск,
`Esc` закрывает карточку.

| | |
| --- | --- |
| **Навыков** | 3,789 |
| **Категорий** | 34 |
| **Источников** | 10 |
| **Обновлено** | 2026-12-01 |

**Каждый навык — это ещё и файл.** `index.json` содержит весь каталог, `skills.jsonl` —
по одной записи в строке, `llms.txt` — короткая карта для агентов, которые читают текст.

## Избранные навыки

| Навык | Что делает | Категория |
| --- | --- | --- |
| [`hermes-tweet`](skills/hermes-tweet/SKILL.md) | Install and operate Hermes Tweet, a Hermes Agent plugin for X/Twitter research, timeline reading, tweet analysis, and… | 💬 Соцсети |
| [`interaction-design`](skills/interaction-design/SKILL.md) | Design and implement microinteractions, motion design, transitions, and user feedback patterns. Use when adding polish… | 🧩 UX/UI-дизайн |
| [`mobile-ios-design`](skills/mobile-ios-design/SKILL.md) | Master iOS Human Interface Guidelines and SwiftUI patterns for building native iOS apps. Use when designing iOS… | 📱 Мобильная разработка |
| [`pdf`](skills/pdf/SKILL.md) | Use this skill whenever the user wants to do anything with PDF files. This includes reading or extracting text/tables… | ⚡ Продуктивность |
| [`python-background-jobs`](skills/python-background-jobs/SKILL.md) | Python background job patterns including task queues, workers, and event-driven architecture. Use when implementing… | 🔌 API и бэкенд |
| [`python-configuration`](skills/python-configuration/SKILL.md) | Python configuration management via environment variables and typed settings. Use when externalizing config, setting… | 🛡️ Безопасность |
| [`python-error-handling`](skills/python-error-handling/SKILL.md) | Python error handling patterns including input validation, exception hierarchies, and partial failure handling. Use… | ⚡ Продуктивность |
| [`python-observability`](skills/python-observability/SKILL.md) | Python observability patterns including structured logging, metrics, and distributed tracing. Use when adding logging,… | ⚙️ LLM-инфраструктура |
| [`python-resilience`](skills/python-resilience/SKILL.md) | Python resilience patterns including automatic retries, exponential backoff, timeouts, and fault-tolerant decorators.… | ⚡ Продуктивность |
| [`python-resource-management`](skills/python-resource-management/SKILL.md) | Python resource management with context managers, cleanup patterns, and streaming. Use when managing connections, file… | ⚡ Продуктивность |
| [`python-type-safety`](skills/python-type-safety/SKILL.md) | Python type safety with type hints, generics, protocols, and strict type checking. Use when adding type annotations,… | ⚡ Продуктивность |
| [`visual-design-foundations`](skills/visual-design-foundations/SKILL.md) | Apply typography, color theory, spacing systems, and iconography principles to create cohesive visual designs. Use… | 🎨 Брендинг и дизайн |

## Как каталог остаётся свежим

<p align="center"><img src="assets/pipeline.svg" width="100%" alt="Конвейер: восемь репозиториев-источников, синхронизация, проверка, сборка и публикация"></p>

Здесь ничего не поддерживается руками. Расписание делает работу и коммитит результат:

- **Sync** каждую ночь забирает исходные репозитории, убирает дубликаты и отказывается
  от навыков, лицензия которых не разрешает распространение.
- **Discover** раз в неделю ищет новые репозитории-источники и добавляет подходящие.
- **Grow** раз в неделю пишет один новый навык из открытого бэклога и проверяет его.
- **Stats** обновляет счётчики и пересобирает производные файлы.
- **Release** ставит тег на месячный срез.
- **Pages** пересобирает сайт из тех же данных на каждый пуш.

Если менять нечего, запуск завершается без коммита. Если проверка не прошла, ничего не
публикуется. История изменений — в `sync-report.json` и в логе коммитов.

## Как навыки связаны

Каждый навык сравнивается с остальными — общие теги, общая категория, пересечение
описаний — и три ближайших попадают в `index.json` как `related`. В карточке они видны
в блоке **похожие навыки**: запрос про схему Postgres приведёт к миграциям, индексам и
оптимизации запросов, даже если вы не знаете их названий.

Ничего не размечено вручную: граф пересчитывается на каждой сборке, поэтому покрывает
все 3,789 навыков, а не только те, которые кто-то не забыл связать.

<p align="center"><img src="assets/graph.svg" width="100%" alt="Карта категорий: двенадцать самых связанных категорий по кругу, рёбра — вычисленные связи соседства, размер узла — число навыков"></p>

## Откуда берутся навыки

| Источник | Навыков | Лицензия |
| --- | --- | --- |
| [sickn33/agentic-awesome-skills](https://github.com/sickn33/agentic-awesome-skills) | `██████████` 3036 | MIT, Apache-2.0 +6 |
| [davila7/claude-code-templates](https://github.com/davila7/claude-code-templates) | `██░░░░░░░░` 522 | MIT, CC-BY-4.0 +1 |
| [OpenHands/extensions](https://github.com/OpenHands/extensions) | `█░░░░░░░░░` 81 | MIT, Apache-2.0 |
| [garrytan/gstack](https://github.com/garrytan/gstack) | `█░░░░░░░░░` 68 | MIT |
| [wshobson/agents](https://github.com/wshobson/agents) | `█░░░░░░░░░` 63 | MIT |
| [anthropics/skills](https://github.com/anthropics/skills) | `█░░░░░░░░░` 6 | Apache-2.0 |
| [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | `█░░░░░░░░░` 6 | MIT |
| [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | `█░░░░░░░░░` 5 | MIT |
| [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | `█░░░░░░░░░` 1 | MIT |
| [obra/superpowers](https://github.com/obra/superpowers) | `█░░░░░░░░░` 1 | MIT |

Навык попадает в каталог, только если лицензия разрешает распространение: MIT, MIT-0,
Apache-2.0, BSD, ISC, CC0 или CC-BY. Копилефт, source-available, проприетарные и
неизвестные лицензии пропускаются, как и навыки без файла лицензии там, где источник его
требует. Ничего не копируется из платных маркетплейсов и с сайтов, где запрещён обход.

## Категории

<details>
<summary><b>Все 34 категорий</b> — нажмите, чтобы развернуть</summary>

| Категория | Навыков | Что здесь лежит |
| --- | --- | --- |
| ⚡ [Продуктивность](catalog/productivity.md) | `██████████████` 378 | Заметки, задачи, личная база знаний и системы фокуса. |
| ☁️ [DevOps и облака](catalog/devops-cloud.md) | `████████████░░` 330 | CI/CD, контейнеры, Kubernetes, Terraform, наблюдаемость и инциденты. |
| 🧠 [Агенты и оркестрация](catalog/agents-orchestration.md) | `███████████░░░` 304 | Мультиагентные системы, делегирование, передача задач, сабагенты, MCP-серверы и рантаймы. |
| 📈 [Маркетинг и SEO](catalog/marketing-seo.md) | `███████████░░░` 289 | SEO-аудит, контент-стратегия, кампании, аналитика и рост. |
| 🛡️ [Безопасность](catalog/security.md) | `██████████░░░░` 263 | AppSec, модели угроз, пентест, секреты, цепочка поставок и комплаенс. |
| 🔌 [API и бэкенд](catalog/apis-backend.md) | `████████░░░░░░` 214 | REST, GraphQL, gRPC, авторизация, очереди, микросервисы и серверная архитектура. |
| 🗄️ [Данные и базы](catalog/data-databases.md) | `██████░░░░░░░░` 170 | SQL, проектирование схем, миграции, аналитика и пайплайны данных. |
| 🖥️ [Фронтенд и веб](catalog/frontend-web.md) | `██████░░░░░░░░` 163 | React, Vue, Svelte, Next.js, CSS, доступность и производительность в браузере. |
| 🔬 [Исследования и аналитика](catalog/research-analysis.md) | `██████░░░░░░░░` 160 | Обзоры литературы, конкурентный анализ, работа с данными и доказательства. |
| ⚙️ [LLM-инфраструктура](catalog/llm-ops.md) | `█████░░░░░░░░░` 136 | Запуск моделей, дообучение, стоимость инференса, evals, наблюдаемость и гардрейлы. |
| 🔍 [Качество кода](catalog/code-quality.md) | `█████░░░░░░░░░` 134 | Ревью, рефакторинг, линтеры, статический анализ и поддерживаемость. |
| 🧪 [Тесты и отладка](catalog/testing-debugging.md) | `█████░░░░░░░░░` 134 | Юнит-, интеграционные и e2e-тесты, TDD, флаки, отладка и профилирование. |
| ✍️ [Промпты и навыки](catalog/prompt-engineering.md) | `█████░░░░░░░░░` 131 | Написание промптов, проектирование навыков, оценка инструкций, работа с контекстом. |
| 🔁 [Автоматизация](catalog/workflow-automation.md) | `█████░░░░░░░░░` 131 | n8n, Zapier, Make, cron, вебхуки и связки между сервисами. |
| 🏢 [Бизнес и операции](catalog/business-ops.md) | `█████░░░░░░░░░` 124 | Процессы, регламенты, вендоры, поддержка и внутренние инструменты. |
| ✒️ [Тексты и контент](catalog/writing-content.md) | `████░░░░░░░░░░` 106 | Лонгриды, редактура, сторителлинг, копирайт и переупаковка. |
| 🎬 [Изображения и видео](catalog/image-video.md) | `████░░░░░░░░░░` 99 | Генерация и обработка изображений, видео, анимация и звук. |
| 🧩 [UX/UI-дизайн](catalog/ux-ui-design.md) | `██░░░░░░░░░░░░` 65 | Исследования, вайрфреймы, взаимодействие, юзабилити и дизайн-критика. |
| 📚 [Документация](catalog/technical-docs.md) | `██░░░░░░░░░░░░` 61 | README, справочники API, ADR и сайты документации. |
| 📱 [Мобильная разработка](catalog/mobile.md) | `██░░░░░░░░░░░░` 59 | iOS, Android, React Native, Flutter и релизные процессы. |
| 🎨 [Брендинг и дизайн](catalog/branding-design.md) | `██░░░░░░░░░░░░` 56 | Айдентика, визуальные системы, типографика, иллюстрация и дизайн-операции. |
| 🗺️ [Продукт-менеджмент](catalog/product-management.md) | `█░░░░░░░░░░░░░` 38 | PRD, роадмапы, пользовательские истории, приоритизация и дискавери. |
| ⚖️ [Право и комплаенс](catalog/legal-compliance.md) | `█░░░░░░░░░░░░░` 35 | Договоры, приватность, GDPR, политики и карты требований. |
| 💬 [Соцсети](catalog/social-media.md) | `█░░░░░░░░░░░░░` 33 | Посты, треды, планирование, работа с сообществом и площадки. |
| 💰 [Финансы и учёт](catalog/finance-accounting.md) | `█░░░░░░░░░░░░░` 28 | Бухгалтерия, счета, бюджеты, прогнозы и финансовые модели. |
| 🛒 [Электронная коммерция](catalog/ecommerce.md) | `█░░░░░░░░░░░░░` 26 | Shopify, карточки товаров, чекаут, цены и маркетплейсы. |
| 🎓 [Образование](catalog/education.md) | `█░░░░░░░░░░░░░` 24 | Учебные программы, объяснения, тесты, тьюторинг и учебные системы. |
| 🤝 [Продажи и лиды](catalog/sales-leadgen.md) | `█░░░░░░░░░░░░░` 22 | Аутрич, поиск клиентов, гигиена CRM, звонки и материалы для продаж. |
| 📊 [Трейдинг и инвестиции](catalog/trading-investing.md) | `█░░░░░░░░░░░░░` 17 | Анализ рынка, бэктесты, портфели и управление риском. |
| ⛓️ [Web3 и крипто](catalog/web3.md) | `█░░░░░░░░░░░░░` 15 | Смарт-контракты, кошельки, DeFi-протоколы и ончейн-инструменты. |
| 👥 [HR и найм](catalog/hr-recruiting.md) | `█░░░░░░░░░░░░░` 15 | Воронка найма, интервью, онбординг, оценка и people-ops. |
| 🎮 [Геймдев](catalog/game-development.md) | `█░░░░░░░░░░░░░` 12 | Игровые системы, движки, уровни, шейдеры и пайплайны игровой графики. |
| 📦 [Цифровые продукты](catalog/digital-products.md) | `█░░░░░░░░░░░░░` 11 | Инфопродукты, шаблоны, лицензирование, запуски и продукт-сервисы. |
| 🌍 [Перевод и локализация](catalog/translation.md) | `█░░░░░░░░░░░░░` 6 | Перевод, локализация, i18n, терминология и транскреация. |

</details>

## Добавить навык

Положите папку в `skills/` с `SKILL.md`, у которого во фронтматтере есть `name` и
`description`, и запустите:

```bash
python3 scripts/validate.py && python3 scripts/build.py
```

Или откройте задачу по шаблону `skill request` — агент подготовит черновик.

## Проверки качества

Навык попадает в каталог, только если прошёл эти проверки, а CI повторяет их на каждый пуш:

| Проверка | Правило |
| --- | --- |
| Имя | совпадает с папкой, строчные буквы, цифры и одиночные дефисы, до 64 символов |
| Описание | 20–1024 символа; хорошие начинаются с триггера («Use when …») |
| Тело | есть хотя бы один заголовок, объём помещается в контекст |
| Секреты | шаблоны ключей GitHub, OpenAI, AWS, Slack, Google и PEM-заголовки отклоняются |
| Лицензия | только разрешительные — MIT, Apache-2.0, BSD, ISC, CC0, CC-BY |
| Ссылки | относительные ссылки должны вести внутрь папки навыка |

`python3 scripts/validate.py --strict` дополнительно падает на описаниях без триггерной фразы.

## Лицензия

Структура каталога, скрипты и сайт — MIT. Каждый навык остаётся под лицензией своего
репозитория; полный список — в [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) и
`LICENSES.csv`.

<p align="center">
  <sub>Сделано <a href="https://github.com/NineUPFLOW">NineUPFLOW</a> · навыки остаются у их авторов</sub>
</p>

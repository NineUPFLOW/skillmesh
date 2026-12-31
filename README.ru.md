<p align="center">
  <a href="https://nineupflow.github.io/skillmesh"><img src="assets/banner.svg" alt="skillmesh — самообновляемый каталог навыков для ИИ-агентов" width="100%"></a>
</p>

<h1 align="center">skillmesh</h1>

<p align="center">Самообновляемая сеть навыков для ИИ-агентов.<br>
<sub>навыков — 4,940 · категорий — 34 · источников — 17 · пересобирается каждую ночь</sub></p>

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

В skillmesh таких навыков 4,940 в 34 категориях из 17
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
`.codex-plugin/plugin.json`. Версия каталога — `1.34.4940`, она растёт вместе с ним.

## Каталог

<p align="center"><a href="https://nineupflow.github.io/skillmesh"><img src="assets/preview.svg" width="100%" alt="Каталог skillmesh: слева список категорий, справа список навыков с оценками"></a></p>

Поиск по имени, тегам и описанию. Фильтры по категории и уровню, сортировка по качеству,
имени или дате. В карточке — команда установки, лицензия, теги и ссылка на исходный файл.
Светлая и тёмная тема, два языка, управление с клавиатуры: `/` ставит курсор в поиск,
`Esc` закрывает карточку.

| | |
| --- | --- |
| **Навыков** | 4,940 |
| **Категорий** | 34 |
| **Источников** | 17 |
| **Обновлено** | 2026-12-31 |

**Каждый навык — это ещё и файл.** `index.json` содержит весь каталог, `skills.jsonl` —
по одной записи в строке, `llms.txt` — короткая карта для агентов, которые читают текст.

## Избранные навыки

| Навык | Что делает | Категория |
| --- | --- | --- |
| [`systematic-debugging`](skills/systematic-debugging/SKILL.md) | Используйте при обнаружении какой-либо ошибки, сбоя теста или неожиданного поведения, прежде чем предлагать исправления. | 🧪 Тесты и отладка |
| [`test-driven-development`](skills/test-driven-development/SKILL.md) | Используйте при реализации какой-либо функции или исправления ошибок перед написанием кода реализации. | 🧪 Тесты и отладка |
| [`frontend-design`](skills/frontend-design/SKILL.md) | Создавайте уникальные интерфейсы промышленного уровня с высоким качеством дизайна. Используйте этот навык, когда… | 🖥️ Фронтенд и веб |
| [`brainstorming`](skills/brainstorming/SKILL.md) | Вы ДОЛЖНЫ использовать это перед любой творческой работой — созданием функций, созданием компонентов, добавлением… | ⚡ Продуктивность |
| [`code-review`](skills/code-review/SKILL.md) | Просмотрите изменения кода на предмет существенных рисков корректности, безопасности, совместимости и удобства… | 🔍 Качество кода |
| [`mcp-builder`](skills/mcp-builder/SKILL.md) | Руководство по созданию высококачественных серверов MCP (Model Context Protocol), которые позволяют LLM… | 🧠 Агенты и оркестрация |
| [`skill-creator`](skills/skill-creator/SKILL.md) | Этот навык следует использовать, когда пользователь хочет «добавить навык», «создать навык», «создать новый навык»,… | ✍️ Промпты и навыки |
| [`security-audit`](skills/security-audit/SKILL.md) | Комплексный рабочий процесс аудита безопасности, охватывающий тестирование веб-приложений, безопасность API,… | 🛡️ Безопасность |
| [`prompt-injection-defense`](skills/prompt-injection-defense/SKILL.md) | Защитите системы искусственного интеллекта от внедрения подсказок и непрямых атак подсказок, используя элементы… | 🛡️ Безопасность |
| [`github-issue-triage`](skills/github-issue-triage/SKILL.md) | Расставьте приоритеты по открытым проблемам и установите критерии приемки, прежде чем отмечать их как готовые к… | 🗺️ Продукт-менеджмент |
| [`api-contract-testing`](skills/api-contract-testing/SKILL.md) | Разрабатывайте и проверяйте тесты контрактов API между поставщиками и потребителями. Используйте для изменений схемы,… | 🔌 API и бэкенд |
| [`postmortem-writing`](skills/postmortem-writing/SKILL.md) | Напишите эффективное и безупречное вскрытие с анализом первопричин, сроками и действиями. Используйте при проведении… | ✒️ Тексты и контент |
| [`changelog-automation`](skills/changelog-automation/SKILL.md) | Автоматизируйте создание журнала изменений на основе коммитов, PR и выпусков в соответствии с форматом «Сохранить… | 📚 Документация |
| [`dependency-upgrade`](skills/dependency-upgrade/SKILL.md) | Управляйте обновлениями основных версий зависимостей с помощью анализа совместимости, поэтапного развертывания и… | 🧪 Тесты и отладка |
| [`on-call-handoff-patterns`](skills/on-call-handoff-patterns/SKILL.md) | Освойте передачу смен по вызову с передачей контекста, процедурами эскалации и документацией. Используйте этот навык… | 🧠 Агенты и оркестрация |
| [`postgresql-table-design`](skills/postgresql-table-design/SKILL.md) | Используйте этот навык при разработке или проверке схемы, специфичной для PostgreSQL. Охватывает лучшие практики, типы… | 🗄️ Данные и базы |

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

Описания ещё и переводятся. `scripts/translate.py` держит `i18n/ru.json` в согласии с
английским текстом — заново отправляются только изменившиеся строки — а сайт отдаёт
`data.ru.json`, когда вы переключаетесь на русский. Если перевода ещё нет, описание
показывается по-английски, а не пропадает.

Если менять нечего, запуск завершается без коммита. Если проверка не прошла, ничего не
публикуется. История изменений — в `sync-report.json` и в логе коммитов.

## Как навыки связаны

Каждый навык сравнивается с остальными — общие теги, общая категория, пересечение
описаний — и три ближайших попадают в `index.json` как `related`. В карточке они видны
в блоке **похожие навыки**: запрос про схему Postgres приведёт к миграциям, индексам и
оптимизации запросов, даже если вы не знаете их названий.

Ничего не размечено вручную: граф пересчитывается на каждой сборке, поэтому покрывает
все 4,940 навыков, а не только те, которые кто-то не забыл связать.

<p align="center"><img src="assets/graph.svg" width="100%" alt="Карта категорий: двенадцать самых связанных категорий по кругу, рёбра — вычисленные связи соседства, размер узла — число навыков"></p>

## Откуда берутся навыки

| Источник | Навыков | Лицензия |
| --- | --- | --- |
| [sickn33/agentic-awesome-skills](https://github.com/sickn33/agentic-awesome-skills) | `██████████` 3203 | MIT, Apache-2.0 +6 |
| [davila7/claude-code-templates](https://github.com/davila7/claude-code-templates) | `███░░░░░░░` 840 | MIT, CC-BY-4.0 +1 |
| [nexu-io/open-design](https://github.com/nexu-io/open-design) | `█░░░░░░░░░` 344 | Apache-2.0, MIT |
| [wshobson/agents](https://github.com/wshobson/agents) | `█░░░░░░░░░` 186 | MIT |
| [OpenHands/extensions](https://github.com/OpenHands/extensions) | `█░░░░░░░░░` 94 | MIT, Apache-2.0 |
| [paperclipai/paperclip](https://github.com/paperclipai/paperclip) | `█░░░░░░░░░` 76 | MIT |
| [garrytan/gstack](https://github.com/garrytan/gstack) | `█░░░░░░░░░` 69 | MIT |
| [thedotmack/claude-mem](https://github.com/thedotmack/claude-mem) | `█░░░░░░░░░` 42 | Apache-2.0 |
| [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) | `█░░░░░░░░░` 16 | Apache-2.0 |
| [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill) | `█░░░░░░░░░` 16 | MIT |
| [anthropics/skills](https://github.com/anthropics/skills) | `█░░░░░░░░░` 15 | Apache-2.0 |
| [obra/superpowers](https://github.com/obra/superpowers) | `█░░░░░░░░░` 15 | MIT |
| [KnowifyLab/Understand-Anything](https://github.com/KnowifyLab/Understand-Anything) | `█░░░░░░░░░` 10 | MIT |
| [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | `█░░░░░░░░░` 7 | MIT |
| [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | `█░░░░░░░░░` 5 | MIT |
| [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | `█░░░░░░░░░` 1 | MIT |
| [pbakaus/impeccable](https://github.com/pbakaus/impeccable) | `█░░░░░░░░░` 1 | Apache-2.0 |

Навык попадает в каталог, только если лицензия разрешает распространение: MIT, MIT-0,
Apache-2.0, BSD, ISC, CC0 или CC-BY. Копилефт, source-available, проприетарные и
неизвестные лицензии пропускаются, как и навыки без файла лицензии там, где источник его
требует. Ничего не копируется из платных маркетплейсов и с сайтов, где запрещён обход.

## Категории

<details>
<summary><b>Все 34 категорий</b> — нажмите, чтобы развернуть</summary>

| Категория | Навыков | Что здесь лежит |
| --- | --- | --- |
| ⚡ [Продуктивность](catalog/productivity.md) | `██████████████` 509 | Заметки, задачи, личная база знаний и системы фокуса. |
| 🧠 [Агенты и оркестрация](catalog/agents-orchestration.md) | `███████████░░░` 395 | Мультиагентные системы, делегирование, передача задач, сабагенты, MCP-серверы и рантаймы. |
| ☁️ [DevOps и облака](catalog/devops-cloud.md) | `██████████░░░░` 348 | CI/CD, контейнеры, Kubernetes, Terraform, наблюдаемость и инциденты. |
| 🛡️ [Безопасность](catalog/security.md) | `█████████░░░░░` 317 | AppSec, модели угроз, пентест, секреты, цепочка поставок и комплаенс. |
| 📈 [Маркетинг и SEO](catalog/marketing-seo.md) | `█████████░░░░░` 314 | SEO-аудит, контент-стратегия, кампании, аналитика и рост. |
| 🎬 [Изображения и видео](catalog/image-video.md) | `████████░░░░░░` 282 | Генерация и обработка изображений, видео, анимация и звук. |
| 🔌 [API и бэкенд](catalog/apis-backend.md) | `████████░░░░░░` 277 | REST, GraphQL, gRPC, авторизация, очереди, микросервисы и серверная архитектура. |
| 🖥️ [Фронтенд и веб](catalog/frontend-web.md) | `███████░░░░░░░` 246 | React, Vue, Svelte, Next.js, CSS, доступность и производительность в браузере. |
| 🗄️ [Данные и базы](catalog/data-databases.md) | `██████░░░░░░░░` 209 | SQL, проектирование схем, миграции, аналитика и пайплайны данных. |
| 🔬 [Исследования и аналитика](catalog/research-analysis.md) | `█████░░░░░░░░░` 190 | Обзоры литературы, конкурентный анализ, работа с данными и доказательства. |
| 🧪 [Тесты и отладка](catalog/testing-debugging.md) | `█████░░░░░░░░░` 169 | Юнит-, интеграционные и e2e-тесты, TDD, флаки, отладка и профилирование. |
| 🔍 [Качество кода](catalog/code-quality.md) | `█████░░░░░░░░░` 166 | Ревью, рефакторинг, линтеры, статический анализ и поддерживаемость. |
| ✍️ [Промпты и навыки](catalog/prompt-engineering.md) | `█████░░░░░░░░░` 165 | Написание промптов, проектирование навыков, оценка инструкций, работа с контекстом. |
| ⚙️ [LLM-инфраструктура](catalog/llm-ops.md) | `████░░░░░░░░░░` 152 | Запуск моделей, дообучение, стоимость инференса, evals, наблюдаемость и гардрейлы. |
| 🔁 [Автоматизация](catalog/workflow-automation.md) | `████░░░░░░░░░░` 150 | n8n, Zapier, Make, cron, вебхуки и связки между сервисами. |
| 🏢 [Бизнес и операции](catalog/business-ops.md) | `████░░░░░░░░░░` 130 | Процессы, регламенты, вендоры, поддержка и внутренние инструменты. |
| ✒️ [Тексты и контент](catalog/writing-content.md) | `███░░░░░░░░░░░` 119 | Лонгриды, редактура, сторителлинг, копирайт и переупаковка. |
| 🧩 [UX/UI-дизайн](catalog/ux-ui-design.md) | `███░░░░░░░░░░░` 99 | Исследования, вайрфреймы, взаимодействие, юзабилити и дизайн-критика. |
| 🎨 [Брендинг и дизайн](catalog/branding-design.md) | `███░░░░░░░░░░░` 91 | Айдентика, визуальные системы, типографика, иллюстрация и дизайн-операции. |
| 📱 [Мобильная разработка](catalog/mobile.md) | `██░░░░░░░░░░░░` 85 | iOS, Android, React Native, Flutter и релизные процессы. |
| 🎮 [Геймдев](catalog/game-development.md) | `██░░░░░░░░░░░░` 82 | Игровые системы, движки, уровни, шейдеры и пайплайны игровой графики. |
| 📚 [Документация](catalog/technical-docs.md) | `██░░░░░░░░░░░░` 77 | README, справочники API, ADR и сайты документации. |
| 💬 [Соцсети](catalog/social-media.md) | `█░░░░░░░░░░░░░` 49 | Посты, треды, планирование, работа с сообществом и площадки. |
| 🗺️ [Продукт-менеджмент](catalog/product-management.md) | `█░░░░░░░░░░░░░` 46 | PRD, роадмапы, пользовательские истории, приоритизация и дискавери. |
| ⚖️ [Право и комплаенс](catalog/legal-compliance.md) | `█░░░░░░░░░░░░░` 45 | Договоры, приватность, GDPR, политики и карты требований. |
| 💰 [Финансы и учёт](catalog/finance-accounting.md) | `█░░░░░░░░░░░░░` 38 | Бухгалтерия, счета, бюджеты, прогнозы и финансовые модели. |
| 🛒 [Электронная коммерция](catalog/ecommerce.md) | `█░░░░░░░░░░░░░` 34 | Shopify, карточки товаров, чекаут, цены и маркетплейсы. |
| 🤝 [Продажи и лиды](catalog/sales-leadgen.md) | `█░░░░░░░░░░░░░` 33 | Аутрич, поиск клиентов, гигиена CRM, звонки и материалы для продаж. |
| 🎓 [Образование](catalog/education.md) | `█░░░░░░░░░░░░░` 29 | Учебные программы, объяснения, тесты, тьюторинг и учебные системы. |
| 📦 [Цифровые продукты](catalog/digital-products.md) | `█░░░░░░░░░░░░░` 27 | Инфопродукты, шаблоны, лицензирование, запуски и продукт-сервисы. |
| 👥 [HR и найм](catalog/hr-recruiting.md) | `█░░░░░░░░░░░░░` 21 | Воронка найма, интервью, онбординг, оценка и people-ops. |
| 📊 [Трейдинг и инвестиции](catalog/trading-investing.md) | `█░░░░░░░░░░░░░` 20 | Анализ рынка, бэктесты, портфели и управление риском. |
| ⛓️ [Web3 и крипто](catalog/web3.md) | `█░░░░░░░░░░░░░` 18 | Смарт-контракты, кошельки, DeFi-протоколы и ончейн-инструменты. |
| 🌍 [Перевод и локализация](catalog/translation.md) | `█░░░░░░░░░░░░░` 8 | Перевод, локализация, i18n, терминология и транскреация. |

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

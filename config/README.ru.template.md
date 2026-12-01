<p align="center">
  <a href="{{PAGES}}"><img src="assets/banner.svg" alt="skillmesh — самообновляемый каталог навыков для ИИ-агентов" width="100%"></a>
</p>

<h1 align="center">skillmesh</h1>

<p align="center">Самообновляемая сеть навыков для ИИ-агентов.<br>
<sub>навыков — {{TOTAL}} · категорий — {{CATEGORIES}} · источников — {{SOURCES}} · пересобирается каждую ночь</sub></p>

<p align="center">
  <a href="stats.json"><img src="https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2FNineUPFLOW%2Fskillmesh%2Fmain%2Fstats.json&query=%24.skills&label=skills&style=flat-square&color=c6f24e&labelColor=0a0b09" alt="skills"></a>
  <a href="stats.json"><img src="https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2FNineUPFLOW%2Fskillmesh%2Fmain%2Fstats.json&query=%24.categories&label=categories&style=flat-square&color=8b9184&labelColor=0a0b09" alt="categories"></a>
  <a href="stats.json"><img src="https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2FNineUPFLOW%2Fskillmesh%2Fmain%2Fstats.json&query=%24.sources&label=sources&style=flat-square&color=8b9184&labelColor=0a0b09" alt="sources"></a>
  <a href="https://github.com/NineUPFLOW/skillmesh/actions/workflows/ci.yml"><img src="https://github.com/NineUPFLOW/skillmesh/actions/workflows/ci.yml/badge.svg?style=flat-square" alt="CI"></a>
  <a href="https://github.com/NineUPFLOW/skillmesh/actions/workflows/sync.yml"><img src="https://github.com/NineUPFLOW/skillmesh/actions/workflows/sync.yml/badge.svg?style=flat-square" alt="Sync"></a>
</p>

<p align="center">
  <b><a href="{{PAGES}}">Открыть каталог</a></b> ·
  <a href="index.json">index.json</a> ·
  <a href="llms.txt">llms.txt</a> ·
  <a href="#как-это-использовать">Как использовать</a> ·
  <a href="CONTRIBUTING.md">Участие</a>
</p>

<p align="center"><a href="README.md">English</a> · <b>Русский</b></p>

Навык — это папка с файлом `SKILL.md`: YAML-заголовок и инструкции, которые агент
загружает, когда задача совпала. Без SDK, без сервера, без привязки к вендору. Подойдёт
любому агенту, который умеет читать файлы.

В skillmesh таких навыков {{TOTAL}} в {{CATEGORIES}} категориях из {{SOURCES}}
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
`.codex-plugin/plugin.json`. Версия каталога — `{{VERSION}}`, она растёт вместе с ним.

## Каталог

<p align="center"><a href="{{PAGES}}"><img src="assets/preview.svg" width="100%" alt="Каталог skillmesh: слева список категорий, справа список навыков с оценками"></a></p>

Поиск по имени, тегам и описанию. Фильтры по категории и уровню, сортировка по качеству,
имени или дате. В карточке — команда установки, лицензия, теги и ссылка на исходный файл.
Светлая и тёмная тема, два языка, управление с клавиатуры: `/` ставит курсор в поиск,
`Esc` закрывает карточку.

| | |
| --- | --- |
| **Навыков** | {{TOTAL}} |
| **Категорий** | {{CATEGORIES}} |
| **Источников** | {{SOURCES}} |
| **Обновлено** | {{UPDATED}} |

**Каждый навык — это ещё и файл.** `index.json` содержит весь каталог, `skills.jsonl` —
по одной записи в строке, `llms.txt` — короткая карта для агентов, которые читают текст.

## Избранные навыки

| Навык | Что делает | Категория |
| --- | --- | --- |
{{FEATURED_TABLE}}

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
все {{TOTAL}} навыков, а не только те, которые кто-то не забыл связать.

<p align="center"><img src="assets/graph.svg" width="100%" alt="Карта категорий: двенадцать самых связанных категорий по кругу, рёбра — вычисленные связи соседства, размер узла — число навыков"></p>

## Откуда берутся навыки

| Источник | Навыков | Лицензия |
| --- | --- | --- |
{{SOURCE_TABLE}}

Навык попадает в каталог, только если лицензия разрешает распространение: MIT, MIT-0,
Apache-2.0, BSD, ISC, CC0 или CC-BY. Копилефт, source-available, проприетарные и
неизвестные лицензии пропускаются, как и навыки без файла лицензии там, где источник его
требует. Ничего не копируется из платных маркетплейсов и с сайтов, где запрещён обход.

## Категории

<details>
<summary><b>Все {{CATEGORIES}} категорий</b> — нажмите, чтобы развернуть</summary>

| Категория | Навыков | Что здесь лежит |
| --- | --- | --- |
{{CATEGORY_TABLE}}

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

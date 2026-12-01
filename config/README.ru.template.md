<div align="center">

<a href="{{PAGES}}"><img src="assets/logo.svg" width="72" height="72" alt="skillmesh"></a>

# skillmesh

<p>Самообновляемая сеть навыков для ИИ-агентов.<br>
<sub>навыков — {{TOTAL}} · категорий — {{CATEGORIES}} · источников — {{SOURCES}} · пересобирается каждую ночь</sub></p>

[![навыки](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2FNineUPFLOW%2Fskillmesh%2Fmain%2Fstats.json&query=%24.skills&label=%D0%BD%D0%B0%D0%B2%D1%8B%D0%BA%D0%B8&style=flat-square&color=c8421d)](index.json)
[![категории](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2FNineUPFLOW%2Fskillmesh%2Fmain%2Fstats.json&query=%24.categories&label=%D0%BA%D0%B0%D1%82%D0%B5%D0%B3%D0%BE%D1%80%D0%B8%D0%B8&style=flat-square&color=2f2a25)](catalog)
[![источники](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2FNineUPFLOW%2Fskillmesh%2Fmain%2Fstats.json&query=%24.sources&label=%D0%B8%D1%81%D1%82%D0%BE%D1%87%D0%BD%D0%B8%D0%BA%D0%B8&style=flat-square&color=8a8177)](sources/lock.json)
[![проверка](https://github.com/NineUPFLOW/skillmesh/actions/workflows/ci.yml/badge.svg?style=flat-square)](https://github.com/NineUPFLOW/skillmesh/actions/workflows/ci.yml)
[![синхронизация](https://github.com/NineUPFLOW/skillmesh/actions/workflows/sync.yml/badge.svg?style=flat-square)](https://github.com/NineUPFLOW/skillmesh/actions/workflows/sync.yml)
[![лицензия](https://img.shields.io/badge/license-MIT%20%2B%20upstream-8a8177?style=flat-square)](LICENSE)

[**Открыть каталог**]({{PAGES}}) · [Машинный индекс](index.json) · [llms.txt](llms.txt) · [Добавить навык](#добавить-навык) · [Участие](CONTRIBUTING.md)

[English](README.md) · **Русский**

</div>

Навык — это папка с файлом `SKILL.md`: YAML-заголовок и инструкции, которые агент
загружает, когда задача совпала. Без SDK, без сервера, без привязки к вендору.

skillmesh собирает навыки из {{SOURCES}} репозиториев-источников: сейчас в каталоге
навыков — {{TOTAL}}, категорий — {{CATEGORIES}}. У каждого навыка остаётся коммит, из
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
{{FEATURED_TABLE}}

## Каталог

Полоски считаются от самой большой категории.

| Категория | Навыков | Что здесь лежит |
| --- | --- | --- |
{{CATEGORY_TABLE}}

Машиночитаемый список — [`index.json`](index.json). Для потоковой обработки —
[`skills.jsonl`](skills.jsonl), по одному JSON-объекту на строку.

## Откуда берутся навыки

| Источник | Навыков | Лицензия | Уровень |
| --- | --- | --- | --- |
{{SOURCE_TABLE}}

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
{{NEW_TABLE}}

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
<sub>Обновлено {{UPDATED}} · собрано в <a href="https://github.com/NineUPFLOW/skillmesh/actions">GitHub Actions</a></sub>
</div>

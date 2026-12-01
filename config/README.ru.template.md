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
собирает {{TOTAL}} навыков в {{CATEGORIES}} категориях, сохраняет у каждого ссылку на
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
{{FEATURED_TABLE}}

## Каталог

| Категория | Навыков | Что здесь лежит |
| --- | ---: | --- |
{{CATEGORY_TABLE}}

Полный машиночитаемый список — [`index.json`](index.json); построчный вариант для
потоковой обработки — [`skills.jsonl`](skills.jsonl).

## Недавно синхронизировано

| Навык | Что делает | Обновлён |
| --- | --- | --- |
{{NEW_TABLE}}

Подписка: [`feed.xml`](feed.xml)

## Откуда берутся навыки

| Источник | Навыков | Лицензия | Уровень |
| --- | ---: | --- | --- |
{{SOURCE_TABLE}}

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
<sub>Обновлено {{UPDATED}} · собрано в <a href="https://github.com/NineUPFLOW/skillmesh/actions">GitHub Actions</a></sub>
</div>

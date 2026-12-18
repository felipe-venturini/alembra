<p align="center">
  <img src="https://raw.githubusercontent.com/felipe-venturini/alembra/main/plugins/alembra/.claude-plugin/icon.png" alt="Alembra logo" width="120">
</p>

# Alembra — ИИ «второй мозг» для Obsidian (Claude Code, Codex и любой агент с AGENTS.md)

**Превратите своего ИИ-агента в проактивный «второй мозг»: протоколы встреч, задачи, ежедневные сводки и решения хранятся в простом Markdown в вашем собственном хранилище Obsidian.**

[![Latest release](https://img.shields.io/github/v/release/felipe-venturini/alembra?label=release)](https://github.com/felipe-venturini/alembra/releases/latest)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](https://github.com/felipe-venturini/alembra/blob/main/LICENSE)
[![Claude Code](https://img.shields.io/badge/Claude%20Code-plugin-d97757)](#claude-code-cli)
[![Codex](https://img.shields.io/badge/Codex-plugin-10a37f)](#codex)
[![AGENTS.md](https://img.shields.io/badge/AGENTS.md-compatible-4f46e5)](https://agents.md)

> 🌍 Доступно на: [English](README.md) · [Português (BR)](README.pt-BR.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [中文](README.zh.md) · [हिन्दी](README.hi.md) · [العربية](README.ar.md) · [বাংলা](README.bn.md) · [Русский](README.ru.md) · [اردو](README.ur.md)
>
> 📖 **Документация и руководства** → [GitHub Wiki](https://github.com/felipe-venturini/alembra/wiki) · 🌐 **Сайт** → [felipe-venturini.github.io/alembra](https://felipe-venturini.github.io/alembra)

> 🔁 **Mind++ теперь называется Alembra.** Тот же плагин под новым именем (v2.0.0). Уже пользуетесь Mind++? Хранилище менять не нужно, установка переедет сама; см. [Переход с Mind++](#alembra-2).

**Alembra — бесплатный плагин с открытым исходным кодом, который превращает Obsidian в ИИ «второй мозг».** Он работает с [Claude](https://claude.ai/download) (настольное приложение и Claude Code), с [OpenAI Codex](https://developers.openai.com/codex) и с любым агентом, который читает [`AGENTS.md`](https://agents.md) и [Agent Skills](https://agentskills.io): Cursor, GitHub Copilot, Gemini CLI и другими. Он превращает встречи в структурированные заметки, отслеживает ваши обязательства по клиентам и проектам, каждое утро даёт сводку, а каждую неделю — обзор, записывает решения в виде ADR и передаёт бизнес-вопросы 68 специалистам, работающим только на чтение. Всё хранится в Markdown в хранилище [Obsidian](https://obsidian.md), которое принадлежит вам: без базы данных, без привязки к поставщику, и плагин никуда не отправляет ваши данные.

**Скачать → [последняя версия](https://github.com/felipe-venturini/alembra/releases/latest)** · **Установить для → [Каталог плагинов Claude](https://claude.ai/customize/plugins/id/fab74e03-03dd-47d3-8318-4625ed107587%40anthropic-plugin-directory?via=directory) · [Claude desktop](#claude-desktop-app) · [Claude Code](#claude-code-cli) · [Codex](#codex) · [Gemini CLI](#gemini-cli) · [другие агенты](#other-agents)**

| **2 800+** | **100+** | **0** | **600 000+** |
|:---:|:---:|:---:|:---:|
| установок | организаций | удалений на сегодня | загрузок без единой ошибки |

<sub>Аналитика плагинов Claude, 20 сентября – 16 декабря 2026 г.</sub>

---

## Впервые с таким сталкиваетесь? Начните здесь.

**Obsidian** — бесплатное приложение ([obsidian.md](https://obsidian.md)), которое читает папку с текстовыми файлами `.md` (Markdown) на вашем компьютере и показывает её как красивый блокнот со связями. Поскольку всё хранится в обычном тексте, **ваши заметки остаются вашими навсегда**: без подписки и без поставщика, который может исчезнуть.

**ИИ-агент** (Claude через [claude.ai/download](https://claude.ai/download) или командную строку `claude`, Codex через настольное приложение ChatGPT или командную строку `codex`, или другой) умеет читать и записывать файлы на вашем компьютере. После установки Alembra агент знает, как упорядочивать заметки в этой папке: когда вы говорите «у меня была встреча с Иваном», он пишет протокол, выделяет задачи и обновляет ваш список дел.

**Не нужно быть разработчиком.** Не нужно знать Git или YAML. Alembra отвечает за структуру, а вы просто разговариваете с агентом.

> 💡 **Что такое «терминал»?** Это приложение, в котором вводят команды: **Терминал** в macOS, **PowerShell** в Windows. Когда увидите блок кода ниже, скопируйте его, вставьте в терминал и нажмите Enter. Если вы пользуетесь только настольными приложениями (Claude или ChatGPT), он вам почти не понадобится.

---

## Почему Alembra?

- **Без привязки к поставщику**: ваши данные — это файлы `.md`, которые открываются в любом редакторе
- **Без привязки к модели**: одно и то же хранилище работает с Claude, Codex и любым агентом, совместимым с `AGENTS.md`
- **Приватность по умолчанию**: всё остаётся в вашей папке, на вашем компьютере
- **Родной для Obsidian**: типизированные свойства, готовые представления **Bases** (встречи, решения, идеи, по клиентам), шаблоны и задачи в формате **Tasks/Dataview**
- **ИИ обрабатывает, вы подтверждаете**: ничего не перемещается и не удаляется без вашего согласия
- **Проактивность**: сам показывает просроченные задачи и клиентов без контакта
- **Многоязычность**: работает на том языке, на котором вы пишете

---

## Работает с

| Платформа | Как работает | Установка |
|------|------|------|
| **Claude desktop** | Плагин (13 навыков + 68 субагентов) | [`.plugin`](#claude-desktop-app) |
| **Claude Code** (CLI, IDE, web) | Плагин через маркетплейс (навыки + субагенты) | [`claude plugins install`](#claude-code-cli) |
| **OpenAI Codex** (CLI, IDE, ChatGPT desktop) | Плагин через маркетплейс (навыки) + 68 нативных агентов Codex | [`codex plugin add`](#codex) |
| **Gemini CLI** | Extension: skills + context + 68 sub-agents | [`gemini extensions install`](#gemini-cli) |
| **Cursor, GitHub Copilot, Gemini CLI…** | Agent Skills + `AGENTS.md` | [`plugins/alembra/skills/`](#other-agents) |

Хранилище настраивается файлом **`AGENTS.md`** — открытым стандартом, который читает большинство агентов, — и однострочным `CLAUDE.md`, который его импортирует, чтобы Claude загружал те же инструкции.

---

## Как это выглядит

Вы вставляете расшифровку (или просто говорите *«у меня была встреча с ACME о запуске в первом квартале: бюджет утвердили, Ана пришлёт обновлённый план к пятнице»*). Alembra записывает три вещи:

**1. Протокол встречи** — `clients/acme/meetings/2026-12-17 Q1 launch kickoff.md`

```markdown
---
title: 2026-12-17 Q1 launch kickoff
date: 2026-12-17
type: meeting
client: "[[ACME]]"
tags: [meeting, acme]
participants: [Me, Ana Souza (ACME)]
---
# 2026-12-17 — Q1 launch kickoff
> Meeting with [[ACME]]. [[Tasks ACME]] updated with 1 action.

## Decisions
- Q1 launch budget approved.
## Next steps
- [ ] Send the revised launch plan [owner:: Ana] 📅 2026-12-19
```

**2. Список задач** — В `Tasks ACME.md` добавляется `- [ ] Send the revised launch plan [owner:: Ana] ([[2026-12-17 Q1 launch kickoff]]) 📅 2026-12-19` в формате, который понимает плагин Obsidian **Tasks**.

**3. Панель клиента** — В `ACME.md` появляется *Последняя встреча: [[2026-12-17 Q1 launch kickoff]]*, а встроенная таблица **Bases** показывает все встречи и решения по ACME.

На следующее утро *«brief»* покажет расписание, просроченное и то, что план Аны ждут в пятницу.

---

## Быстрый старт за 5 минут

### 1. Установите инструменты

| Инструмент | Для чего | Link |
|------|------|------|
| **ИИ-агент (обязательно)** | Запускает плагин; выберите один | [Claude](https://claude.ai/download) · [Claude Code](https://code.claude.com/docs) · [Codex](https://developers.openai.com/codex) |
| **Obsidian** | Визуальный просмотр заметок (настоятельно рекомендуется) | [obsidian.md](https://obsidian.md) |
| **Синхронизация (необязательно)** | Резервная копия и доступ отовсюду: [Obsidian Git](https://github.com/Vinzent03/obsidian-git), Google Drive, iCloud, OneDrive или Dropbox | [Sync Strategies](https://github.com/felipe-venturini/alembra/wiki/Sync-Strategies) |

### 2. Выберите, где будет хранилище

Выберите папку на компьютере. В ней будут храниться все заметки, встречи и решения.

- **Проще всего**: создайте папку, например `~/Documents/Alembra`
- **С автоматическим облачным резервированием**: создайте её внутри синхронизируемой папки (`~/Google Drive/Alembra`, `~/OneDrive/Alembra`, `~/Dropbox/Alembra` или iCloud Drive)
- **Для опытных**: используйте [Obsidian Git](https://github.com/Vinzent03/obsidian-git), чтобы вести версии хранилища в приватном репозитории GitHub

### 3. Установите плагин Alembra

<a id="claude-desktop-app"></a>
#### Настольное приложение Claude

**Рекомендуется — из официального каталога плагинов Claude:** откройте **[Alembra в каталоге плагинов Claude](https://claude.ai/customize/plugins/id/fab74e03-03dd-47d3-8318-4625ed107587%40anthropic-plugin-directory?via=directory)** и нажмите **Установить**. Обновления приходят автоматически.

**Вариант 1: из файла**

1. Скачайте файл [`alembra.plugin`](https://github.com/felipe-venturini/alembra/releases/latest)
2. Откройте Claude → **Настройки** → **Плагины**
3. Перетащите файл `.plugin` в панель (или нажмите **Установить из файла**)

**Вариант 2: из маркетплейса (с обновлениями):** в Claude → **Настройки** → **Плагины** добавьте маркетплейс по адресу `https://github.com/felipe-venturini/alembra`

<a id="claude-code-cli"></a>
#### Claude Code (CLI)

Внутри Claude Code (v2.1.275+), одним шагом:

```
/plugin install alembra --marketplace felipe-venturini/alembra
```

Или в терминале:

```bash
claude plugins marketplace add https://github.com/felipe-venturini/alembra.git
claude plugins install alembra@felipe-venturini
```

Перезапустите Claude Code (`/quit` и откройте снова).

<a id="codex"></a>
#### Codex (CLI)

Вставьте в терминал:

```bash
codex plugin marketplace add felipe-venturini/alembra
codex plugin add alembra@felipe-venturini
```

Или, добавив маркетплейс, установите плагин командой `/plugins` внутри Codex.

**Настольное приложение Codex (ChatGPT / Codex):** приложение использует ту же конфигурацию плагинов (`~/.codex`), что и командная строка. Один раз выполните две команды выше в терминале, перезапустите приложение, и Alembra появится в разделе **Плагины**. Пользуйтесь навыками обычной речью или через упоминание `@alembra`.

<a id="codex-agents"></a>
##### Установите 68 агентов-специалистов в Codex (рекомендуется)

Плагины Codex устанавливают навыки, но не агентов, поэтому Alembra поставляет своих агентов в нативном формате Codex в [`integrations/codex/agents/`](https://github.com/felipe-venturini/alembra/tree/main/integrations/codex/agents). Выберите способ:

- **Автоматически:** в своём хранилище скажите Codex **«настрой мой второй мозг»** и согласитесь установить агентов. Настройка скопирует их в `.codex/agents/` хранилища.
- **Вручную, только для этого хранилища** (macOS / Linux):
  ```bash
  cd ~/Documents/Alembra
  mkdir -p .codex/agents
  cp ~/.codex/plugins/cache/felipe-venturini/alembra/*/integrations/codex/agents/*.toml .codex/agents/
  ```
- **Вручную, для всех проектов:** скопируйте те же файлы в `~/.codex/agents/`.
- **Windows (PowerShell):**
  ```powershell
  New-Item -ItemType Directory -Force "$HOME\.codex\agents" | Out-Null
  Copy-Item "$HOME\.codex\plugins\cache\felipe-venturini\alembra\*\integrations\codex\agents\*.toml" "$HOME\.codex\agents\"
  ```

Нет кэша плагина? Выполните `git clone https://github.com/felipe-venturini/alembra.git` и скопируйте из `alembra/integrations/codex/agents/`. Перезапустите Codex и спросите *«каких агентов Alembra ты можешь использовать?»* — вы должны увидеть имена вроде `vault-researcher`. Без этих файлов Alembra всё равно работает в Codex с универсальными субагентами.

<a id="other-agents"></a>
#### Gemini CLI

Alembra — это [расширение Gemini CLI](https://geminicli.com/docs/extensions/) (оно есть и в [галерее расширений](https://geminicli.com/extensions/)). В терминале (вне сессии Gemini):

```bash
gemini extensions install https://github.com/felipe-venturini/alembra
```

Подтвердите запрос и запустите Gemini CLI из папки вашего vault (`cd ~/Documents/Alembra && gemini`). Проверьте командой `/extensions list` (должно быть **alembra** с 13 skills) и скажите **«set up my second brain»**.

- **Обновление:** `gemini extensions update alembra` (или установите с `--auto-update`).
- **Что входит:** 13 skills, файл контекста, который просит Gemini читать `AGENTS.md` вашего vault, и 68 специалистов как суб-агенты только для чтения.
- **Инструкции vault:** по умолчанию Gemini CLI читает `GEMINI.md`, а не `AGENTS.md`. Настройка предложит создать однострочный `GEMINI.md` (`@AGENTS.md`).
- **Удаление:** `gemini extensions uninstall alembra`. Ваши заметки не затрагиваются.

#### Cursor, Copilot, Gemini CLI и другие агенты

Любой агент, совместимый с [Agent Skills](https://agentskills.io), использует навыки Alembra напрямую:

```bash
git clone https://github.com/felipe-venturini/alembra.git
cp -R alembra/plugins/alembra/skills/* ~/.agents/skills/
```

Где находится папка навыков, смотрите в документации вашего агента.

### 4. Откройте агента в папке хранилища

- **Настольные приложения (Claude, ChatGPT/Codex):** выберите папку из шага 2 как папку проекта.
- **Командная строка (`claude`, `codex`):** перейдите в папку (`cd ~/Documents/Alembra`) и запустите там `claude` или `codex`.

### 5. Запустите настройку

Скажите агенту:

> **"настрой мой второй мозг"**

Настройка спросит о вашем контексте (клиенты, продукты, инструменты), создаст папки, напишет персональный **`AGENTS.md`** (и мост `CLAUDE.md`), создаст представления Obsidian Bases и шаблоны и предложит запланировать ежедневную сводку и еженедельный обзор.

### 6. Начните пользоваться

- Каждое утро говорите **«brief»** → расписание на день, просроченные задачи и напоминания
- После каждого звонка говорите **«у меня была встреча с X»** → агент пишет протокол и обновляет ваши задачи
- Каждую пятницу говорите **«weekly review»** → агент подводит итоги недели

---

## Что внутри плагина

### 13 навыков

Навыки следуют открытому формату [Agent Skills](https://agentskills.io) и работают на всех платформах выше.

| Skill | Для чего | Пример |
|------|------|------|
| `setup-alembra` | Создаёт хранилище с нуля (или обновляет существующее) | «настрой мой второй мозг» |
| `user-profile` | Сохраняет ваш профессиональный и личный профиль | «обнови мой профиль» |
| `new-meeting` | Превращает расшифровки или заметки в протоколы с задачами | «у меня была встреча с X» |
| `meeting-prep` | Готовит к встрече: последние протоколы, задачи, темы | «подготовь встречу с X» |
| `capture-idea` | Быстрая запись идей с автоматической сортировкой | «запиши: …» |
| `new-decision` | Фиксирует решение (ADR) | «запиши решение» |
| `knowledge-search` | Поиск по хранилищу с выводами и источниками | «что я знаю о X?» |
| `stakeholder-update` | Отчёт о статусе клиента или проекта | «статус X» |
| `daily-brief` | Утренняя сводка: расписание, просрочки, напоминания | «brief» |
| `weekly-review` | Итоги пятницы: сделано, под угрозой, дальше | «weekly review» |
| `process-inbox` | Разбирает файлы без места назначения, с подтверждением | «разбери входящие» |
| `process-meeting-emails` | Письма Gemini / Fireflies / Otter → протоколы | «обработай письма о встречах» |
| `specialist` | Передаёт вопрос специалистам, а судья сводит их ответы | «/specialist marketing …» |

### 68 агентов

Агенты — автономные подпроцессы, работающие только на чтение. Claude Code запускает их как нативных субагентов; в Codex они устанавливаются как нативные агенты (см. выше); на других платформах навыки `specialist` и `knowledge-search` запускают их как универсальных субагентов или прямо в диалоге.

| Агент | Для чего | Когда |
|------|------|------|
| `vault-researcher` | Читает много файлов, не перегружая диалог | Когда `knowledge-search` находит больше 15 файлов |
| `vault-auditor` | Проверка состояния хранилища | По запросу или еженедельно |
| `specialist-judge` | Арбитр: выбирает специалистов и сводит их отчёты | Через `specialist` |
| `marketing-*` | BI, медиа, SEO, соцсети, планирование, работа с клиентами, креатив, продакшн, операции | `specialist marketing` |
| `tech-*` | Разработка и инфраструктура | `specialist tech` |
| `finance-*` | Контроллинг и финансовые операции | `specialist finance` |
| `hr-*` | HR: CHRO, бизнес-партнёр, подбор, обучение, культура | `specialist hr` |
| `dp-*` | Кадровое делопроизводство: зарплата, льготы | `specialist dp` |
| `legal-*` | Юридические консультации и комплаенс (DPO/LGPD) | `specialist legal` |
| `admin-*` | Администрирование и хозяйственная служба | `specialist admin` |

### Задачи по расписанию

Настройка предложит запланировать их через планировщик вашей платформы или готовой строкой cron (`claude -p` / `codex exec`):

| Задача | Когда | Skill |
|------|------|------|
| Daily brief | 8:00, по будням | `daily-brief` |
| Weekly review | 17:00, пятница | `weekly-review` |
| Письма о встречах | Каждые 2 часа | `process-meeting-emails` |
| Аудит хранилища | 9:00, понедельник | `vault-auditor` |

---

## Как устроено хранилище

Alembra создаёт и поддерживает эту структуру; агент знает, где что лежит.

```
AGENTS.md               ← инструкции хранилища, их читает любой агент
CLAUDE.md               ← однострочный мост (@AGENTS.md) для Claude
clients/{client}/       ← по папке на клиента
  {Client}.md           ← панель: контакты, проекты, статус (+ представление Bases)
  meetings/             ← YYYY-MM-DD ….md
  decisions/            ← ADRs — NNN ….md
  references/           ← справочные документы
  Tasks {Client}.md     ← открытые задачи
products/               ← ваши продукты (если есть)
operational/            ← внутренняя работа, настройка
personal/               ← личные проекты и цели
shared/                 ← шаблоны, представления Bases (.base), вложения
inbox/                  ← то, чему ещё не нашлось места
archive/                ← завершённое: переносится сюда, никогда не удаляется
```

> 💡 **В Obsidian:** откройте `shared/bases/Meetings.base`, чтобы увидеть все встречи в виде таблицы. Установите плагин сообщества **Tasks**, чтобы сроки `📅` в задачах работали как фильтры и напоминания.

---

<a id="upgrading"></a>
<a id="alembra-2"></a>

## Переход с Mind++ (1.x) на Alembra 2.0

В v2.0.0 Mind++ переименован в **Alembra**. Это тот же плагин: те же навыки, агенты и формат хранилища. **Ваши заметки менять не нужно.** Папка `Mind++`, заголовок `# Mind++ — vault instructions` и запланированные задачи `mind-plus-plus-*` продолжают работать.

- **Claude Code и приложение Claude (из маркетплейса):** маркетплейс сообщает, что `mind-plus-plus` теперь `alembra`, и при следующем обновлении установка и настройки переезжают сами. Чтобы не ждать: `claude plugin marketplace update felipe-venturini`, затем `/reload-plugins` или перезапуск.
- **Приложение Claude (файл `.plugin`):** установите [`alembra.plugin`](https://github.com/felipe-venturini/alembra/releases/latest) и удалите Mind++, чтобы навыки не дублировались.
- **Codex:** `mind-plus-plus@felipe-venturini` остаётся на 1.3.0, потому что Codex не отслеживает переименования: он работает, но больше не обновляется. Чтобы получить 2.0 и новее: `codex plugin remove mind-plus-plus@felipe-venturini` + `codex plugin add alembra@felipe-venturini`.
- **Другие агенты (git clone):** репозиторий переехал в `felipe-venturini/alembra`, GitHub перенаправляет старый адрес. `git remote set-url origin https://github.com/felipe-venturini/alembra.git`
- Команды с пространством имён меняются: `/alembra:daily-brief` вместо `/mind-plus-plus:daily-brief`. Запросы на естественном языке работают как раньше. Навык настройки теперь `setup-alembra`; `setup-mind-plus-plus` остаётся псевдонимом в 2.x.
- Видите `Plugin "mind-plus-plus" not found in marketplace`? Ваш Claude Code старше поддержки переименований: обновите его или выполните `claude plugin uninstall mind-plus-plus@felipe-venturini` и `claude plugin install alembra@felipe-venturini`.

---

## Обновление с 1.2.x (CLAUDE.md → AGENTS.md)

**Ничего не сломается.** Хранилища, созданные до v1.3.0, держат инструкции в `CLAUDE.md`, и все навыки продолжают его читать. Чтобы Codex и другие агенты тоже могли работать с вашим хранилищем, обновите плагин и снова скажите **«настрой мой второй мозг»**. Настройка *предложит* (но не заставит) скопировать ваш `CLAUDE.md` в новый `AGENTS.md`, оставить `CLAUDE.md` мостом `@AGENTS.md` и сохранить резервную копию в `archive/CLAUDE.pre-1.3.0.md`.

---

## Конфиденциальность

Всё остаётся на вашем компьютере. Alembra никуда не отправляет ваши данные. Участвуют только выбранный вами поставщик модели и подключённые вами коннекторы (например, Gmail или Google Календарь), и они необязательны. Ваш профиль хранится в скрытой папке `.auto-memory/` хранилища.

---

## Частые вопросы

**Работает с Codex/ChatGPT или только с Claude?** С обоими, а также с Cursor, Copilot, Gemini CLI и другими агентами, совместимыми с `AGENTS.md`.

**Это бесплатно?** Да, лицензия MIT. Вы платите только за ИИ-агента, которым уже пользуетесь.

**Нужно ли знать Markdown?** Нет. Агент пишет его за вас.

**Можно без Obsidian?** Да, нужна только папка, но Obsidian настоятельно рекомендуется.

**Работает на русском?** Да. Укажите язык при настройке, и агент будет писать на нём. Названия папок остаются английскими для переносимости.

**Я уже пользуюсь Alembra с Claude. Обновление сломает хранилище?** Нет. См. [Обновление с 1.2.x](#upgrading).

Другие вопросы — в [Wiki](https://github.com/felipe-venturini/alembra/wiki/FAQ).

---

## Авторы

**Соавторы:** [Felipe Venturini](https://github.com/felipe-venturini) и [sioux1to1](https://github.com/sioux1to1). Вдохновлено сообществом [Obsidian](https://obsidian.md) и построено на открытых стандартах: [AGENTS.md](https://agents.md), [Agent Skills](https://agentskills.io) и [Agent Plugins](https://agent-plugins.org).

---

## Планы

- Демо-видео и скриншоты хранилища в Obsidian
- Живые данные для BI-специалистов (коннекторы `~~analytics`)
- Больше областей специалистов и переводов: [предложите свою](https://github.com/felipe-venturini/alembra/issues/new/choose)

Что уже вышло, смотрите в [открытых issue](https://github.com/felipe-venturini/alembra/issues) и в [CHANGELOG](https://github.com/felipe-venturini/alembra/blob/main/CHANGELOG.md).

---

## Участие в проекте

Alembra — проект с открытым кодом (MIT). Ошибки и идеи → [создайте issue](https://github.com/felipe-venturini/alembra/issues). Код → [CONTRIBUTING.md](https://github.com/felipe-venturini/alembra/blob/main/CONTRIBUTING.md). Если Alembra вам полезен, ⭐ на GitHub поможет другим его найти.

🙌 **Впервые участвуете?** Выберите issue с меткой [good first issue](https://github.com/felipe-venturini/alembra/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22) или [help wanted](https://github.com/felipe-venturini/alembra/issues?q=is%3Aissue+is%3Aopen+label%3A%22help+wanted%22). Перевод или новый специалист — отличный первый pull request, и для них не нужно писать код.

<a href="https://github.com/felipe-venturini/alembra/graphs/contributors"><img src="https://contrib.rocks/image?repo=felipe-venturini/alembra" alt="Contributors"></a>

[![Star History Chart](https://api.star-history.com/svg?repos=felipe-venturini/alembra&type=Date)](https://star-history.com/#felipe-venturini/alembra&Date)

---

## Лицензия

MIT: можно свободно использовать, изменять, распространять и применять в коммерческих целях. См. [LICENSE](https://github.com/felipe-venturini/alembra/blob/main/LICENSE).

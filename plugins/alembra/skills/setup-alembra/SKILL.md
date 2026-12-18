---
name: setup-alembra
description: "Sets up the Alembra second brain from scratch — creates vault folder structure, captures the user profile, and generates configuration files. Use this skill when the user installs the plugin for the first time, says 'set up my second brain', 'set up alembra', 'setup-alembra', 'set up Mind++', 'start from scratch', 'configure vault', or when no vault structure is found. Also trigger when the user wants to reset or update the base configuration of the system."
---

# Skill: setup-alembra

## What this skill does

Bootstraps the second brain from zero: creates the Obsidian vault folder structure, captures who the user is and their context, and generates the configuration files that all other skills will use.

Can be run in two modes:
- **First time:** empty vault — create everything
- **Reconfiguration:** existing vault — update context and config without deleting data

---

## Step 1 — Detect current state

Check whether the vault already has structure:
- Does `operational/config/` exist? → reconfiguration mode
- Does `clients/` exist with subfolders? → list existing clients
- Does `AGENTS.md` exist? → read and preserve customizations (current format)
- Does `CLAUDE.md` exist? → read and preserve customizations. If it holds the vault
  instructions and there is **no** `AGENTS.md`, this is a **legacy vault** (created
  before v1.3.0) — it keeps working as-is; offer the migration in Step 5
- Does `GEMINI.md` exist? → leave it alone unless the user asks (see Step 5)

> **Vault instructions file.** Since v1.3.0 the vault's instructions live in
> `AGENTS.md` — the open standard read by Codex, Cursor, GitHub Copilot, Gemini CLI,
> Claude Code (v2.1.277+), and most other coding agents. `CLAUDE.md` is kept as a
> one-line bridge (`@AGENTS.md`) for the Claude desktop app and older Claude Code
> versions. Every Alembra skill reads `AGENTS.md` first and falls back to `CLAUDE.md`.

> **Vaults created as Mind++.** Alembra was called Mind++ before v2.0.0. A vault
> created back then is a normal Alembra vault: a `# Mind++ — vault instructions`
> heading, a vault folder named `Mind++`, or scheduled tasks named
> `mind-plus-plus-*` all keep working. Never rename them on your own. In
> reconfiguration mode you may offer once to change the heading to
> `# Alembra — vault instructions`; do it only if the user agrees. Treat existing
> `mind-plus-plus-*` scheduled tasks as the same tasks as `alembra-*` ones, so you
> never create duplicates.

---

## Step 2 — Capture user profile

Ask conversationally (not as a form — keep it natural):

1. **Who are you?** — name, role, area of work
2. **What's your work context?** — company or freelancer, main clients, active projects
3. **What do you want to track?** — client meetings, personal projects, learning, all of the above?
4. **Do you use a meeting transcription tool?** — Gemini Meeting Notes, Fireflies, Otter, other
5. **What's your work email domain?** — to classify internal vs. external meetings
6. **What's your preferred language for vault content?** — English, Portuguese, Spanish, other

Save the answers to `.auto-memory/user_profile.md` using the memory system format.

---

## Step 3 — Create folder structure

Create only the folders that make sense for the user's context:

### Base structure (always create)
```
clients/            # One directory per client/project
products/           # Own products or services (if applicable)
operational/
  tasks/            # Open tasks and aggregate
  config/           # domain-mapping.yml, client-aliases.yml
  daily/            # Saved briefs and reviews
  meetings/         # Internal meetings
  decisions/        # Organizational ADRs
  mocs/             # Maps of Content
personal/
  notes/
  learning/
  goals/
  daily/
  projects/
shared/
  templates/        # Obsidian templates (Step 4b)
  bases/            # Obsidian Bases views (Step 4b)
  prompts/
  attachments/
inbox/              # Inbox — triage with process-inbox skill
archive/            # Closed items — move here, never delete
```

For each client mentioned in Step 2, create:
```
clients/{client-slug}/
  {Client}.md           # Dashboard (template: shared/templates/Client dashboard.md)
  meetings/
  references/
  decisions/
  Tasks {Client}.md
```

---

## Step 4 — Generate configuration files

### `operational/config/domain-mapping.yml`
Generate with the domains mentioned by the user:
```yaml
# Email domain → client context mapping
# Add your clients' email domains here

domains:
  # example-company.com: client-slug

internal:
  - {user-domain}  # your work email domain = internal meeting
```

### `operational/config/client-aliases.yml`
```yaml
# Keywords that identify each context in meeting titles and content
# aliases:
#   acme: acme-corp
#   project-name: client-slug

aliases: {}

internal: []
```

### `operational/tasks/Open Tasks.md`
Create the aggregate file with the identified clients listed.

---

## Step 4b — Obsidian integration (Bases, templates, settings)

Follow `references/obsidian.md` (next to this file). In short — creating only
files that don't exist yet:

1. **Bases** — `shared/bases/Meetings.base`, `Decisions.base`, `Ideas.base` and
   `Context.base` (embedded as `![[Context.base]]` in each dashboard).
2. **Templates** — `shared/templates/Meeting.md`, `Decision (ADR).md`, `Idea.md`,
   `Client dashboard.md`; use the dashboard template for every client created in
   Step 3.
3. **Settings** — if `.obsidian/` exists, *offer* to set the attachments and
   templates folders and wikilink format (only keys the user hasn't set).
4. **Plugins** — recommend the community **Tasks** plugin (and optionally
   **Dataview**) for the task format; Bases and Templates are core plugins.

On a reconfiguration, offer these as an upgrade; existing notes keep working
(Bases match them by tag and folder) and are never rewritten without asking.

---

## Step 5 — Create or update the vault instructions (AGENTS.md + bridges)

Pick the case that matches what Step 1 found. **Never delete or overwrite user
content** — every change here is additive or a move the user confirmed.

### Case A — New vault (neither `AGENTS.md` nor `CLAUDE.md` exists)

1. Create `AGENTS.md` at the vault root from the template at the end of this skill:
   - Vault identity (personalized to the user)
   - Obsidian conventions (wikilinks, frontmatter)
   - Trigger flows for each plugin skill
   - Folder structure
   - Reference to config files
   - User's preferred language for content
2. Create `CLAUDE.md` at the vault root containing exactly the bridge below, so
   Claude surfaces that read only `CLAUDE.md` load the same instructions:

   ```markdown
   @AGENTS.md

   <!-- Alembra: the vault instructions live in AGENTS.md (shared by every AI agent).
        Add Claude-only notes below this line if you ever need them. -->
   ```

### Case B — Current vault (`AGENTS.md` exists)

Preserve its content and only add missing sections. If `CLAUDE.md` is missing,
create the bridge from Case A. If `CLAUDE.md` exists but does not contain
`@AGENTS.md`, add `@AGENTS.md` as its first line and keep everything else.

### Case C — Legacy vault (`CLAUDE.md` holds the instructions, no `AGENTS.md`)

The vault already works — do not change anything without asking. Offer once:

> "Your vault uses the older `CLAUDE.md` format, which only Claude reads. Want me to
> move it to `AGENTS.md` so Codex, Cursor, Copilot, Gemini and other agents can use
> your vault too? Claude keeps working exactly as before."

- **If the user accepts:** copy the full content of `CLAUDE.md` into a new
  `AGENTS.md` (verbatim, then add any missing sections), then replace `CLAUDE.md`
  with the bridge from Case A. Keep a copy of the original as
  `archive/CLAUDE.pre-1.3.0.md` so nothing is lost.
- **If the user declines:** leave `CLAUDE.md` untouched and only add missing
  sections to it. Every skill keeps reading it as the fallback.

### Codex: install the specialist agents (optional)

If the user runs Alembra in **Codex**, offer once:

> "Want me to install Alembra's 68 read-only specialist agents for Codex, so
> `specialist` and `knowledge-search` can call them by name?"

If yes, copy every `*.toml` from the Alembra plugin's `integrations/codex/agents/`
folder into the vault's `.codex/agents/` (create it). In Codex the plugin root is
the folder that holds `.codex-plugin/`, four levels above this skill
(`../../../../integrations/codex/agents/`). Overwrite only files whose name starts with a
Alembra prefix (`core__`, `marketing__`, `tech__`, `finance__`, `hr__`, `dp__`,
`legal__`, `admin__`); never touch other files there. Mention that the user can
copy them to `~/.codex/agents/` instead to use them in every project, and that
re-running setup after a plugin update refreshes them. Without them, Codex still
works through the `specialist` skill's portable dispatch.

### Optional bridges for other agents

Most agents read `AGENTS.md` natively. Gemini CLI reads `GEMINI.md` by default —
if the user says they use Gemini CLI, offer to create `GEMINI.md` containing
`@AGENTS.md` (or to set `context.fileName` to `AGENTS.md` in their Gemini settings).

---

## Step 6 — Offer scheduled tasks

Recurring runs make the vault proactive. Offer to create any of the following (one
by one, waiting for explicit confirmation for each):

| Task | Suggested cron | Purpose |
|------|----------------|---------|
| Daily brief | `0 8 * * 1-5` (8:00 AM, weekdays) | Run `daily-brief` every weekday morning |
| Weekly review | `0 17 * * 5` (5:00 PM, Friday) | Run `weekly-review` at end of week |
| Meeting email pipeline | `0 */2 * * *` (every 2 hours) | Run `process-meeting-emails` to triage new Gemini / Fireflies / Otter emails |
| Vault audit | `0 9 * * 1` (9:00 AM, Monday) | Run `vault-auditor` agent weekly to catch inconsistencies |

For each, ask: "Want me to schedule {task} at {time}? You can customize the time or skip."

When confirmed, use whatever scheduling capability the current host provides, in
this order:

1. **A native scheduling tool** exposed in this session (for example a
   scheduled-task, automation, routine or trigger tool). Use a kebab-case name
   (e.g., `alembra-daily-brief`), the cron expression in the user's local
   timezone, and a self-contained prompt that re-triggers the skill (example:
   "Run the daily-brief skill for today").
2. **No scheduling tool available:** give the user a ready-to-paste cron/launchd/
   Task Scheduler line that runs their agent's headless mode from the vault folder,
   for example `cd ~/Alembra && claude -p "Run the daily-brief skill for today"` or
   `cd ~/Alembra && codex exec "Run the daily-brief skill for today"`. Do not
   install it yourself without explicit confirmation.

Caveat to mention: depending on the host, schedules may only fire while the app or
computer is running; missed runs may be skipped or queued until the next session.

---

## Step 7 — Confirm and guide next steps

At the end, inform the user:
- What was created (folders, configs, `AGENTS.md` + `CLAUDE.md` bridge, Bases, templates, scheduled tasks)
- That opening `shared/bases/Meetings.base` in Obsidian shows every meeting as a table, and that the **Tasks** community plugin makes due dates clickable
- How to add new clients (`clients/{name}/`)
- How `new-meeting` will capture meetings
- How to set up GitHub sync (optional, for mobile access via Obsidian Git)
- How to trigger other skills on demand (`capture-idea`, `new-decision`, `knowledge-search`, `stakeholder-update`, `meeting-prep`)
- That the user can always say "schedule X at Y" later to create or edit any scheduled task

---

## Template: AGENTS.md

When creating `AGENTS.md` from scratch, use this structure:

```markdown
# Alembra — vault instructions

<!-- Read by every AI agent working in this vault (Claude, Codex, Cursor, Copilot,
     Gemini, …). CLAUDE.md only imports this file. -->

Personal and professional knowledge management system.

## Preferred language
{user's preferred language}

## Core principles
1. Wikilinks always — internal links use [[]], never [text](path.md)
2. Markdown is the source of truth — everything persists in files
3. Every meeting generates tasks — absolute invariant
4. Proactive coverage — surface overdue items and silent contacts unprompted

## Skill triggers
| Trigger | Skill |
|---------|-------|
| Meeting, transcript, notes | new-meeting |
| "prep for meeting with X" | meeting-prep |
| "note this", "idea:", "save this" | capture-idea |
| "record a decision", "new ADR" | new-decision |
| "what do I know about X" | knowledge-search |
| "status update for X" | stakeholder-update |
| "brief", "what do I have today" | daily-brief |
| "weekly review", "close the week" | weekly-review |
| "process inbox", "triage files" | process-inbox |
| "process emails", automatic pipeline | process-meeting-emails |

## Agents (autonomous subprocesses, when the host supports them)
- `vault-researcher` — invoked by `knowledge-search` for large queries; reads many files in isolation and returns a synthesis
- `vault-auditor` — runs on schedule or on demand; finds inconsistencies, orphan tasks, stale dashboards
- No subagent support in this agent? Read the agent's definition from the Alembra plugin's `agents/` folder and follow it inline, read-only

## Conventions
- File names: readable, date-prefixed when relevant (YYYY-MM-DD Title.md)
- Folder names: lowercase with hyphens, no accents
- Frontmatter: title, date, tags (YAML list)
- Tags: always as a list — never inline
- Confidence threshold for auto-classification: 80%
- Properties: every note has `type` (meeting, decision, idea, client, product,
  tasks); link properties are quoted wikilinks, e.g. `client: "[[ACME]]"`
- Tasks: `- [ ] Action [owner:: Name] ([[source note]]) 📅 YYYY-MM-DD`, done adds
  `✅ YYYY-MM-DD` (Obsidian Tasks / Dataview). Read legacy `— due YYYY-MM-DD —` too
- Views: Obsidian Bases in `shared/bases/`; templates in `shared/templates/`
```

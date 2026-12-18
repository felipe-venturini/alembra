<p align="center">
  <img src="plugins/alembra/.claude-plugin/icon.png" alt="Alembra logo" width="120">
</p>

# Alembra — AI second brain for Obsidian (Claude, Codex, Gemini CLI & any AGENTS.md agent)

**Turn your AI agent into a proactive second brain: meeting notes, tasks, daily briefs and decisions — stored as plain Markdown in your own Obsidian vault.**

[![Latest release](https://img.shields.io/github/v/release/felipe-venturini/alembra?label=release)](https://github.com/felipe-venturini/alembra/releases/latest)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Validate plugin](https://github.com/felipe-venturini/alembra/actions/workflows/validate.yml/badge.svg)](https://github.com/felipe-venturini/alembra/actions/workflows/validate.yml)
[![Claude plugin directory](https://img.shields.io/badge/Claude-plugin%20directory-d97757)](https://claude.ai/customize/plugins/id/fab74e03-03dd-47d3-8318-4625ed107587%40anthropic-plugin-directory?via=directory)
[![Works with Claude Code](https://img.shields.io/badge/Claude%20Code-plugin-d97757)](#claude-code-cli)
[![Works with Codex](https://img.shields.io/badge/Codex-plugin-10a37f)](#codex)
[![Gemini CLI extension](https://img.shields.io/badge/Gemini%20CLI-extension-4285f4)](#gemini-cli)
[![AGENTS.md](https://img.shields.io/badge/AGENTS.md-compatible-4f46e5)](https://agents.md)
[![Agent Skills](https://img.shields.io/badge/Agent%20Skills-13-7c3aed)](#13-skills)

> 🌍 Available in (on the website): English (this page) · [Português (BR)](https://felipe-venturini.github.io/alembra/README.pt-BR.html) · [Español](https://felipe-venturini.github.io/alembra/README.es.html) · [Français](https://felipe-venturini.github.io/alembra/README.fr.html) · [Deutsch](https://felipe-venturini.github.io/alembra/README.de.html) · [中文](https://felipe-venturini.github.io/alembra/README.zh.html) · [हिन्दी](https://felipe-venturini.github.io/alembra/README.hi.html) · [العربية](https://felipe-venturini.github.io/alembra/README.ar.html) · [বাংলা](https://felipe-venturini.github.io/alembra/README.bn.html) · [Русский](https://felipe-venturini.github.io/alembra/README.ru.html) · [اردو](https://felipe-venturini.github.io/alembra/README.ur.html)
>
> 📖 **Full docs & guides** → [GitHub Wiki](https://github.com/felipe-venturini/alembra/wiki) · 🌐 **Website** → [felipe-venturini.github.io/alembra](https://felipe-venturini.github.io/alembra)

> 🔁 **Mind++ is now Alembra.** Same plugin, new name (v2.0.0). Already a Mind++ user? Your vault needs no changes and your install migrates; see [Upgrading from Mind++](#upgrading-from-mind-1x-to-alembra-20).

**Alembra is a free, open-source AI second-brain plugin for Obsidian.** It works with [Claude](https://claude.ai/download) (desktop app and Claude Code), [OpenAI Codex](https://developers.openai.com/codex), [Gemini CLI](https://geminicli.com) (as an extension), and any coding agent that reads [`AGENTS.md`](https://agents.md) and [Agent Skills](https://agentskills.io) — Cursor, GitHub Copilot and more. It is listed in the [official Claude plugin directory](https://claude.ai/customize/plugins/id/fab74e03-03dd-47d3-8318-4625ed107587%40anthropic-plugin-directory?via=directory). It captures meetings into structured notes, tracks commitments per client and project, delivers a morning brief and a weekly review, records decisions as ADRs, and routes business questions to 68 read-only domain specialists. Everything is stored as plain Markdown in an [Obsidian](https://obsidian.md) vault you own — no database, no lock-in, no data sent anywhere by the plugin.

**Download → [latest release](https://github.com/felipe-venturini/alembra/releases/latest)** · **Install for → [Claude (plugin directory)](https://claude.ai/customize/plugins/id/fab74e03-03dd-47d3-8318-4625ed107587%40anthropic-plugin-directory?via=directory) · [Claude desktop](#claude-desktop-app) · [Claude Code](#claude-code-cli) · [Codex](#codex) · [Gemini CLI](#gemini-cli) · [other agents](#cursor-copilot-and-other-agents)**

| **2,800+** | **100+** | **0** | **600,000+** |
|:---:|:---:|:---:|:---:|
| installs | organizations | uninstalls so far | loads, zero errors |

<sub>Claude plugin analytics, Sep 20 – Dec 16, 2026.</sub>

---

## Contents

- [Never used this before? Start here](#never-used-this-before-start-here)
- [Why Alembra?](#why-alembra)
- [Works with](#works-with)
- [See it in action](#see-it-in-action)
- [Quickstart in 5 minutes](#quickstart-in-5-minutes)
- [What's inside: 13 skills and 68 agents](#whats-inside-the-plugin)
- [How your vault gets organized](#how-your-vault-gets-organized)
- [Upgrading from Mind++ (1.x) to Alembra 2.0](#upgrading-from-mind-1x-to-alembra-20)
- [Upgrading from 1.2.x (CLAUDE.md → AGENTS.md)](#upgrading-from-12x-claudemd--agentsmd)
- [Privacy](#privacy)
- [FAQ](#frequently-asked-questions)
- [Roadmap](#roadmap)
- [Contributing](#contributing)
- [Support Alembra](#support-alembra)

---

## Never used this before? Start here.

If you've never heard of Obsidian or written a Markdown note, don't worry. Here's the one-paragraph version:

**Obsidian** is a free app ([obsidian.md](https://obsidian.md)) that reads a folder of `.md` (Markdown) text files on your computer and shows them as a beautiful, linked notebook. Because everything is plain text, **your notes are yours forever** — no cloud lock-in, no paid subscription, no vendor that can disappear. Alembra uses Obsidian's folder structure as the foundation because it's the most durable and private format for personal knowledge that exists today.

**An AI agent** — Claude ([claude.ai/download](https://claude.ai/download) or the `claude` CLI), Codex (the ChatGPT desktop app or the `codex` CLI), or another agent — can read and write files on your computer. When you install Alembra, the agent learns a specific way of organizing your notes inside that folder — so when you say "I had a meeting with John," it writes the note, extracts the action items, and updates your task list automatically.

**You do not need to be a developer.** You don't need to know Git. You don't need to know YAML. Alembra handles the structure; you just talk to your agent.

> 💡 **What's a "terminal"?** It's the app where you type commands — **Terminal** on macOS, **PowerShell** on Windows. When you see a code block below, copy it, paste it into the terminal and press Enter. If you only use the desktop apps (Claude or ChatGPT), you'll barely need it.

---

## Why Alembra?

- **No vendor lock-in** — your data is plain `.md` files, readable in any text editor, anywhere
- **No model lock-in** — the same vault works with Claude, Codex, and any `AGENTS.md`-compatible agent; switch tools without migrating notes
- **Privacy by default** — everything stays in your folder, on your computer
- **Obsidian-native** — typed properties, ready-made **Bases** views (meetings, decisions, ideas, per-client), templates, and tasks in the **Tasks/Dataview** format; graph view and backlinks work out of the box
- **AI-powered, human-verified** — the agent processes; you confirm before anything is moved or deleted
- **Proactive, not reactive** — surfaces overdue tasks and silent clients without being asked
- **Multilingual** — works in any language you write in; the agent adapts to you

---

## Works with

| Host | How Alembra runs | Install |
|------|-----------------|---------|
| **Claude desktop app** | Plugin (skills + 68 subagents) | [Claude plugin directory](https://claude.ai/customize/plugins/id/fab74e03-03dd-47d3-8318-4625ed107587%40anthropic-plugin-directory?via=directory) or [`.plugin` file](#claude-desktop-app) |
| **Claude Code** (CLI, IDE, web) | Plugin via marketplace (skills + subagents) | [`claude plugins install`](#claude-code-cli) |
| **OpenAI Codex** (CLI, IDE, ChatGPT desktop) | Plugin via marketplace (skills) + 68 native Codex agents that setup installs | [`codex plugin marketplace add`](#codex) |
| **Gemini CLI** | Extension (skills + context + 68 sub-agents) | [`gemini extensions install`](#gemini-cli) |
| **Cursor, GitHub Copilot, others** | Agent Skills + `AGENTS.md` | [copy `plugins/alembra/skills/`](#cursor-copilot-and-other-agents) |

The vault itself is configured with an **`AGENTS.md`** file — the open standard most agents read — plus a one-line `CLAUDE.md` bridge so every Claude surface loads the same instructions.

---

## See it in action

You paste a transcript (or just say *"I had a meeting with ACME about the Q1 launch — they approved the budget, Ana sends the revised plan by Friday"*). Alembra writes three things:

**1. The meeting note** — `clients/acme/meetings/2026-12-17 Q1 launch kickoff.md`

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

**2. The task list** — `Tasks ACME.md` gets `- [ ] Send the revised launch plan [owner:: Ana] ([[2026-12-17 Q1 launch kickoff]]) 📅 2026-12-19`, in the format the Obsidian **Tasks** plugin understands.

**3. The client dashboard** — `ACME.md` gets *Last meeting: [[2026-12-17 Q1 launch kickoff]]*, and its embedded **Bases** table lists every ACME meeting and decision.

Next morning, *"brief"* shows the agenda, what's overdue, and that Ana's plan is due Friday.

---

## Quickstart in 5 minutes

> 👉 **Prefer a detailed walkthrough?** → [Installation Guide on the Wiki](https://github.com/felipe-venturini/alembra/wiki/Installation-Guide)

### 1. Install the tools

| Tool | What it does | Link |
|------|-------------|------|
| **An AI agent** (required) | Runs the plugin — pick one | [Claude](https://claude.ai/download) · [Claude Code](https://code.claude.com/docs) · [Codex](https://developers.openai.com/codex) |
| **Obsidian** (highly recommended) | Visual navigator for your notes | [obsidian.md](https://obsidian.md) |
| **Your sync choice** (optional) | Back up and access notes anywhere — pick one: [Obsidian Git](https://github.com/Vinzent03/obsidian-git), Google Drive, iCloud Drive, OneDrive, or Dropbox | see [Sync Strategies](https://github.com/felipe-venturini/alembra/wiki/Sync-Strategies) |

### 2. Choose where your vault will live

Pick a folder on your computer. This is where every note, meeting, and decision will be stored.

- **Simplest** — create a folder like `~/Documents/Alembra`
- **Backed up to the cloud automatically** — create the folder inside a cloud-synced location: `~/Google Drive/Alembra`, `~/OneDrive/Alembra`, `~/Dropbox/Alembra`, or `~/Library/Mobile Documents/com~apple~CloudDocs/Alembra` (iCloud). Obsidian and your agent will read the same files, and the cloud service versions and syncs them to all your devices.
- **Power user path** — use the [Obsidian Git plugin](https://github.com/Vinzent03/obsidian-git) to version your vault in a private GitHub repo (gives you commit history, rollback, and Android/iOS sync via the Obsidian mobile app)

> See the [Sync Strategies Wiki page](https://github.com/felipe-venturini/alembra/wiki/Sync-Strategies) for trade-offs and a recommendation per use case.

### 3. Install the Alembra plugin

#### Claude desktop app

**Recommended — from the official Claude plugin directory:** open **[Alembra in the Claude plugin directory](https://claude.ai/customize/plugins/id/fab74e03-03dd-47d3-8318-4625ed107587%40anthropic-plugin-directory?via=directory)** and click **Install**. Updates arrive automatically.

**Option 1 — from the file:**

1. Download the latest [`alembra.plugin`](https://github.com/felipe-venturini/alembra/releases/latest) file
2. Open Claude → **Settings** → **Plugins**
3. Drag the `.plugin` file into the plugins panel (or click **Install from file**)

**Option 2 — from the marketplace (gets updates):** in Claude → **Settings** → **Plugins**, add a marketplace with the URL `https://github.com/felipe-venturini/alembra` and install **alembra** from it.

#### Claude Code (CLI)

Inside Claude Code (v2.1.275+), one step:

```
/plugin install alembra --marketplace felipe-venturini/alembra
```

Or from your shell:

```bash
claude plugins marketplace add https://github.com/felipe-venturini/alembra.git
claude plugins install alembra@felipe-venturini
```

Restart Claude Code (`/quit`, then reopen).

#### Codex

```bash
codex plugin marketplace add felipe-venturini/alembra
codex plugin add alembra@felipe-venturini
```

Or, after adding the marketplace, install it from `/plugins` in the Codex CLI.

**Codex desktop app (ChatGPT / Codex app):** the app shares its plugin settings (`~/.codex`) with the CLI, so run the two commands above once in a terminal, restart the app, and Alembra appears under **Plugins**. If you don't have the CLI, add the marketplace `felipe-venturini/alembra` from the app's **Plugins** screen. Invoke skills in natural language ("set up my second brain") or with an `@alembra` mention.

##### Install the 68 specialist agents in Codex (recommended)

Codex plugins install skills but not agents, so Alembra ships its agents as native Codex custom agents in [`integrations/codex/agents/`](integrations/codex/agents/). Pick one way:

- **Automatic:** in your vault, tell Codex **"set up my second brain"** (or run it again on an existing vault) and accept the offer to install the agents. Setup copies them to the vault's `.codex/agents/`.
- **Manual — this vault only** (macOS / Linux):
  ```bash
  cd ~/Documents/Alembra            # your vault folder
  mkdir -p .codex/agents
  cp ~/.codex/plugins/cache/felipe-venturini/alembra/*/integrations/codex/agents/*.toml .codex/agents/
  ```
- **Manual — every project** (global): copy the same files to `~/.codex/agents/` instead.
- **Windows (PowerShell):**
  ```powershell
  New-Item -ItemType Directory -Force "$HOME\.codex\agents" | Out-Null
  Copy-Item "$HOME\.codex\plugins\cache\felipe-venturini\alembra\*\integrations\codex\agents\*.toml" "$HOME\.codex\agents\"
  ```

No plugin cache (e.g. you use the skills without the plugin)? `git clone https://github.com/felipe-venturini/alembra.git` and copy from `alembra/integrations/codex/agents/`. Restart Codex, then check: ask *"which Alembra agents can you spawn?"* — you should see names like `vault-researcher` and `marketing-bi-insights`. After a plugin update, repeat the copy (or re-run setup) to refresh them. Without these files Alembra still works in Codex — the skills fall back to generic subagents.

#### Gemini CLI

Alembra is a [Gemini CLI extension](https://geminicli.com/docs/extensions/) (it also appears in the [extension gallery](https://geminicli.com/extensions/)). In your terminal (not inside a Gemini session):

```bash
gemini extensions install https://github.com/felipe-venturini/alembra
```

Confirm the prompt, then start Gemini CLI from your vault folder (`cd ~/Documents/Alembra && gemini`). Check it with `/extensions list` (you should see **alembra** with 13 agent skills) and say **"set up my second brain"**.

- **Updates:** `gemini extensions update alembra` (or install with `--auto-update`). Each GitHub release ships a ready-made bundle that Gemini CLI downloads for your platform.
- **What you get:** the 13 skills, a short context file that tells Gemini to read your vault's `AGENTS.md`, and the 68 specialists as read-only Gemini sub-agents.
- **Vault instructions:** Gemini CLI reads `GEMINI.md`, not `AGENTS.md`, by default. Setup offers to add a one-line `GEMINI.md` (`@AGENTS.md`) to your vault; or set `"context": {"fileName": ["AGENTS.md", "GEMINI.md"]}` in `~/.gemini/settings.json`.
- **Uninstall:** `gemini extensions uninstall alembra`. Your notes are not touched.

#### Cursor, Copilot and other agents

Any agent that supports [Agent Skills](https://agentskills.io) can use Alembra's skills directly:

```bash
git clone https://github.com/felipe-venturini/alembra.git
# copy (or symlink) the skills into your agent's skills folder, for example:
cp -R alembra/plugins/alembra/skills/* ~/.agents/skills/
```

Check your agent's docs for its skills folder. Hosts that support the [Agent Plugins](https://agent-plugins.org) format can install the `alembra.plugin` file from the [latest release](https://github.com/felipe-venturini/alembra/releases/latest), which includes a portable `plugin.json`.

### 4. Point your agent at your vault folder

- **Desktop apps (Claude, ChatGPT/Codex):** select the folder you chose in step 2 as the project/workspace folder.
- **CLIs (`claude`, `codex`, `gemini`, …):** start the agent from inside your vault folder — it uses the current directory as the project root.

### 5. Run the setup

Tell your agent:

> **"set up my second brain"**

Setup asks about your work context (clients, products, tools), creates the folder structure, writes a personalized **`AGENTS.md`** (plus a `CLAUDE.md` bridge) with your context, and offers to schedule a daily brief and weekly review.

### 6. Start using it

- Say **"brief"** every morning → today's agenda, overdue tasks, and follow-ups
- Say **"I just had a meeting with X"** after any call → the agent writes the note and updates your tasks
- Say **"weekly review"** every Friday → the agent consolidates the week

That's it. The more you use it, the more your vault becomes a true second brain.

---

## What's inside the plugin

### 13 skills

Skills follow the open [Agent Skills](https://agentskills.io) format (`plugins/alembra/skills/<name>/SKILL.md`), so they work in every host listed above.

| Skill | What it does | Example trigger |
|-------|--------------|-----------------|
| `setup-alembra` | Bootstraps your vault from scratch (or upgrades an existing one) | "set up my second brain" |
| `user-profile` | Captures your professional and personal profile | "update my profile" |
| `new-meeting` | Turns transcripts or notes into structured meeting records with action items | "I had a meeting with X" |
| `meeting-prep` | Pre-meeting briefing — last meetings, open tasks, talking points | "prep for meeting with X" |
| `capture-idea` | Quick low-friction idea capture, auto-classified to the right folder | "note this: …" |
| `new-decision` | Records an Architecture Decision Record (ADR) in the right scope | "record a decision" |
| `knowledge-search` | Semantic search across the vault with a synthesis and source links | "what do I know about X" |
| `stakeholder-update` | External-facing status report for a client, product, or project | "status update on X" |
| `daily-brief` | Morning briefing: agenda, overdue tasks, pending follow-ups | "brief" |
| `weekly-review` | Friday consolidation: what got done, what's at risk, what's next | "weekly review" |
| `process-inbox` | Triages files with no home, proposes a destination, waits for confirmation | "process inbox" |
| `process-meeting-emails` | Automatic pipeline: Gemini / Fireflies / Otter emails → structured notes | "run meeting pipeline" |
| `specialist` | Routes a request through the universal judge, which triages specialists, arbitrates their reports (bounded bounce-back loop), and proposes a deliverable | "/specialist marketing …" |

### 68 agents

Agents are autonomous, read-only subprocesses that run in isolation and return a clean result. Claude Code runs them as native subagents. For Codex, every agent also ships as a native Codex custom agent (`integrations/codex/agents/`), which setup installs into your vault's `.codex/agents/`. On other hosts the `specialist` and `knowledge-search` skills run the same definitions through **portable dispatch** — as generic subagents, or inline when the host has none.

| Agent | What it does | When it runs |
|-------|-------------|-------------|
| `vault-researcher` | Deep read across many files without flooding your main conversation | Automatically, when `knowledge-search` matches >15 files |
| `vault-auditor` | Full vault health check: overdue tasks, silent clients, orphan files, stale decisions | On demand ("audit my vault") or scheduled weekly |
| `specialist-judge` | Universal arbiter: triages which specialists to run, reconciles reports, and rules on open doubts (bounce-back / ask-user / gap) | Via `specialist` (all domains) |
| `marketing-*` (9 disciplines) | Marketing specialists: bi, media, seo, social, planning, client-services, creative, production, ops | Via `specialist marketing` |
| `tech-*` | Technology: engineering (CTO, front/back, CRM/automation, QA) and infrastructure (infra, infosec, help-desk) | Via `specialist tech` |
| `finance-*` | Finance: controllership (CFO, controller) and operations (payable, receivable, treasury) | Via `specialist finance` |
| `hr-*` | HR / people: CHRO, business-partner, recruiter, training, culture | Via `specialist hr` |
| `dp-*` | Departamento Pessoal (payroll & personnel admin): coordinator, payroll, benefits, assistant | Via `specialist dp` |
| `legal-*` | Legal: advisory (general-counsel, corporate, labor, IP) and compliance (DPO/LGPD) | Via `specialist legal` |
| `admin-*` | Administrative & facilities: manager, office-manager, receptionist | Via `specialist admin` |

> **Specialist agents** are flat files named `plugins/alembra/agents/{domain}__{discipline}__{role}.md`
> with a fully-qualified `name:` (`{domain}-{discipline}-{role}`). They're auto-discovered
> and routed by their `domain` frontmatter field, so new specialists can be added without
> changing the `specialist` skill. Domains: `marketing`, `tech`, `finance`, `hr`, `dp`, `legal`, `admin`.

### Scheduled tasks

Setup offers to schedule these, using your host's scheduler (Claude scheduled tasks, Codex automations, …) or a ready-to-paste cron line for headless mode (`claude -p` / `codex exec`):

| Task | Default schedule | Skill |
|------|------------------|-------|
| Daily brief | 8:00 AM, weekdays | `daily-brief` |
| Weekly review | 5:00 PM, Friday | `weekly-review` |
| Meeting-email pipeline | Every 2 hours | `process-meeting-emails` |
| Vault audit | 9:00 AM, Monday | `vault-auditor` agent |

---

## How your vault gets organized

Alembra creates and maintains this structure. You don't have to memorize it — your agent knows where things go.

```
AGENTS.md               ← vault instructions, read by every AI agent
CLAUDE.md               ← one-line bridge (@AGENTS.md) for Claude
clients/{client}/       ← one folder per client
  {Client}.md           ← dashboard with contacts, active projects, status
  meetings/             ← YYYY-MM-DD Meeting Title.md
  decisions/            ← ADRs — NNN Title.md
  references/           ← briefings, spreadsheets, supporting docs
  Tasks {Client}.md     ← open tasks tracker

products/{product}/     ← your own products (if any)
operational/            ← internal company work, team, config
personal/               ← personal projects, goals, notes
shared/                 ← templates, Bases views (.base), prompts, attachments
inbox/                  ← uncertain items — triage with process-inbox
archive/                ← closed items — moved here, never deleted
```

More detail on the [Wiki](https://github.com/felipe-venturini/alembra/wiki).

---

## Upgrading from Mind++ (1.x) to Alembra 2.0

Mind++ was renamed **Alembra** in v2.0.0. It is the same plugin: same skills, same agents, same vault format. **Your notes need no changes.** A vault folder called `Mind++`, a `# Mind++ — vault instructions` heading or scheduled tasks named `mind-plus-plus-*` all keep working.

| Where you installed it | What happens | What you do |
|---|---|---|
| **Claude Code** (CLI) | The marketplace tells Claude Code that `mind-plus-plus` is now `alembra`. On the next marketplace update it switches your install and settings to `alembra@felipe-venturini` by itself. | Run `claude plugin marketplace update felipe-venturini` (or wait for auto-update), then `/reload-plugins` or restart. |
| **Claude desktop app**, from the marketplace | Same as Claude Code. | Update the marketplace under **Settings → Plugins**. If Alembra doesn't appear, remove Mind++ and install **alembra** from the same marketplace. |
| **Claude desktop app**, from a `.plugin` file | Files don't update by themselves. | Install [`alembra.plugin`](https://github.com/felipe-venturini/alembra/releases/latest), then remove Mind++ so skills don't show up twice. |
| **Codex** | Codex can't follow renames, so `mind-plus-plus@felipe-venturini` stays on 1.3.0: it keeps working but gets no more updates. | To get 2.0 and later: `codex plugin remove mind-plus-plus@felipe-venturini` and `codex plugin add alembra@felipe-venturini`. |
| **Other agents** (git clone) | The repository moved to `felipe-venturini/alembra`; GitHub redirects the old URL. | `git remote set-url origin https://github.com/felipe-venturini/alembra.git` |

Good to know:

- Fully qualified slash commands use the new namespace: `/alembra:daily-brief` instead of `/mind-plus-plus:daily-brief`. Plain-language requests ("give me my daily brief") work as before. If a script or scheduled prompt spells out `mind-plus-plus`, change it to `alembra`.
- The setup skill is now `setup-alembra`. The old `setup-mind-plus-plus` still works as an alias in 2.x.
- Seeing `Plugin "mind-plus-plus" not found in marketplace`? Your Claude Code is older than the rename support. Update Claude Code, or run `claude plugin uninstall mind-plus-plus@felipe-venturini` and `claude plugin install alembra@felipe-venturini`.

## Upgrading from 1.2.x (CLAUDE.md → AGENTS.md)

**Nothing breaks.** Vaults created before v1.3.0 keep their instructions in `CLAUDE.md`, and every skill still reads it as a fallback — Claude keeps working exactly as before.

To make your vault usable by Codex, Cursor, Copilot and other agents too, update the plugin and say **"set up my second brain"** again. Setup detects the legacy vault and *offers* (never forces) to:

1. copy your `CLAUDE.md` content verbatim into a new `AGENTS.md`;
2. replace `CLAUDE.md` with the one-line bridge `@AGENTS.md`;
3. keep a backup at `archive/CLAUDE.pre-1.3.0.md`.

In 1.3.0 the plugin name, marketplace (`felipe-venturini`) and every skill/agent name stayed the same, so installs updated in place. (The 2.0.0 rename to Alembra is covered in the section above.)

---

## Privacy

Everything stays on your computer. Alembra does not send your data anywhere. The only external services involved are the model provider you chose and the connectors/MCP servers you explicitly enable (e.g., Gmail for the meeting-email pipeline, Google Calendar for the daily brief) — and those are opt-in.

If you use Obsidian Git or a cloud-synced folder (Drive, OneDrive, Dropbox, iCloud), your notes are replicated to that service — but you chose it and you control it.

Your user profile and memories live locally in a hidden `.auto-memory/` folder inside your vault.

---

## Frequently asked questions

A short list — full FAQ on the [Wiki](https://github.com/felipe-venturini/alembra/wiki/FAQ).

**What is Alembra?** An open-source "second brain" plugin that teaches an AI agent (Claude, Codex, or any `AGENTS.md`-compatible agent) to manage an Obsidian vault: meeting notes, tasks, daily briefs, weekly reviews, decision records and knowledge search, all in plain Markdown.

**Does it work with Codex / ChatGPT or Gemini, or only Claude?** All of them. Alembra ships manifests for Claude (`.claude-plugin/`), Codex (`.codex-plugin/`, `.agents/plugins/`) and the portable Agent Plugins format (`integrations/agent-plugins/plugin.json`, inside the release bundle). It is also a Gemini CLI extension (`gemini-extension.json`; see [Gemini CLI](#gemini-cli)). Its skills use the open Agent Skills format and the vault uses `AGENTS.md`, so Cursor, GitHub Copilot and other agents work too.

**Is Alembra in the official Claude plugin directory?** Yes: [Alembra in the Claude plugin directory](https://claude.ai/customize/plugins/id/fab74e03-03dd-47d3-8318-4625ed107587%40anthropic-plugin-directory?via=directory).

**Is it free?** Yes — MIT-licensed. You only pay for whichever AI agent you already use.

**Do I need to know Markdown?** No. The agent writes the Markdown for you. You just talk in natural language.

**Can I use this without Obsidian?** Yes — the plugin only needs the folder. Obsidian is highly recommended because the graph view and backlinks make the vault useful, but technically you can browse the files in any editor.

**Can I use this in a language other than English?** Yes. Tell your agent your preferred language during setup (or at any time), and it will write notes, briefs, and reviews in that language. Folder names stay in English for portability; your content is in your language.

**What if I already have notes in Obsidian?** Point Alembra at your existing vault. Setup detects existing files and integrates rather than overwriting.

**What happened to Mind++?** It was renamed Alembra in v2.0.0. Same plugin, and your vault needs no changes. See [Upgrading from Mind++](#upgrading-from-mind-1x-to-alembra-20).

**I already use Alembra with Claude. Will this update break my vault?** No. See [Upgrading from 1.2.x](#upgrading-from-12x-claudemd--agentsmd).

**How do I get my notes on mobile?** Use Obsidian Git (syncs to a private GitHub repo you access via the Obsidian mobile app), or put your vault in a cloud folder (Drive / OneDrive / Dropbox / iCloud) and open it on your phone.

---

## Credits

**Co-authored by** [Felipe Venturini](https://github.com/felipe-venturini) and [sioux1to1](https://github.com/sioux1to1).

Inspired by the [Obsidian](https://obsidian.md) community and built on open standards: [AGENTS.md](https://agents.md), [Agent Skills](https://agentskills.io) and [Agent Plugins](https://agent-plugins.org).

---

## Roadmap

- Demo video and screenshots of the vault in Obsidian
- Live data for the BI specialists (`~~analytics` connectors)
- More specialist domains and translations — [suggest one](https://github.com/felipe-venturini/alembra/issues/new/choose)

See [open issues](https://github.com/felipe-venturini/alembra/issues) and the [CHANGELOG](CHANGELOG.md) for what shipped.

---

## Contributing

Alembra is open source under the MIT license. Contributions are welcome — from humans and from AI agents (start with [`AGENTS.md`](AGENTS.md)).

- **Bug reports and feature requests** → [open an issue](https://github.com/felipe-venturini/alembra/issues)
- **Code contributions** → see [CONTRIBUTING.md](CONTRIBUTING.md)
- **Translations** → add a `docs/README.{lang}.md` file and open a PR
- **New skills** → follow the format in `plugins/alembra/skills/*/SKILL.md` and open a PR

If Alembra is useful to you, a ⭐ on GitHub helps other people find it.

🙌 **First time contributing?** Pick an issue labeled [good first issue](https://github.com/felipe-venturini/alembra/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22) or [help wanted](https://github.com/felipe-venturini/alembra/issues?q=is%3Aissue+is%3Aopen+label%3A%22help+wanted%22). A translation or a new specialist makes a great first pull request, and you don't need to write code for either.

<a href="https://github.com/felipe-venturini/alembra/graphs/contributors"><img src="https://contrib.rocks/image?repo=felipe-venturini/alembra" alt="Contributors"></a>

[![Star History Chart](https://api.star-history.com/svg?repos=felipe-venturini/alembra&type=Date)](https://star-history.com/#felipe-venturini/alembra&Date)

---

## Support Alembra

Alembra is free and maintained in spare time. If it helps you, you can support it:

- **GitHub Sponsors** → [github.com/sponsors/felipe-venturini](https://github.com/sponsors/felipe-venturini)
- **PIX** (Brazil) → key `7b48f914-f976-4da7-9f12-e14e27f520aa`

---

## License

MIT — free to use, modify, distribute, and commercialize. See [LICENSE](LICENSE).

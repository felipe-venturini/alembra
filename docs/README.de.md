<p align="center">
  <img src="https://raw.githubusercontent.com/felipe-venturini/mind-plus-plus/main/.claude-plugin/icon.png" alt="Mind++ logo" width="120">
</p>

# Mind++ — KI-Second-Brain für Obsidian (Claude Code, Codex und jeder AGENTS.md-Agent)

**Mach deinen KI-Agenten zu einem proaktiven zweiten Gehirn: Meeting-Protokolle, Aufgaben, tägliche Briefings und Entscheidungen, gespeichert als einfaches Markdown in deinem eigenen Obsidian-Vault.**

[![Latest release](https://img.shields.io/github/v/release/felipe-venturini/mind-plus-plus?label=release)](https://github.com/felipe-venturini/mind-plus-plus/releases/latest)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](https://github.com/felipe-venturini/mind-plus-plus/blob/main/LICENSE)
[![Claude Code](https://img.shields.io/badge/Claude%20Code-plugin-d97757)](#claude-code-cli)
[![Codex](https://img.shields.io/badge/Codex-plugin-10a37f)](#codex)
[![AGENTS.md](https://img.shields.io/badge/AGENTS.md-compatible-4f46e5)](https://agents.md)

> 🌍 Verfügbar auf: [English](README.md) · [Português (BR)](README.pt-BR.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [中文](README.zh.md) · [हिन्दी](README.hi.md) · [العربية](README.ar.md) · [বাংলা](README.bn.md) · [Русский](README.ru.md) · [اردو](README.ur.md)
>
> 📖 **Dokumentation und Anleitungen** → [GitHub Wiki](https://github.com/felipe-venturini/mind-plus-plus/wiki) · 🌐 **Website** → [felipe-venturini.github.io/mind-plus-plus](https://felipe-venturini.github.io/mind-plus-plus)

**Mind++ ist ein kostenloses Open-Source-Plugin, das Obsidian zu einem KI-Second-Brain macht.** Es funktioniert mit [Claude](https://claude.ai/download) (Desktop-App und Claude Code), mit [OpenAI Codex](https://developers.openai.com/codex) und mit jedem Agenten, der [`AGENTS.md`](https://agents.md) und [Agent Skills](https://agentskills.io) liest: Cursor, GitHub Copilot, Gemini CLI und weitere. Es macht aus Meetings strukturierte Notizen, verfolgt deine Zusagen pro Kunde und Projekt, gibt dir jeden Morgen ein Briefing und jede Woche einen Rückblick, hält Entscheidungen als ADRs fest und leitet Fachfragen an 68 schreibgeschützte Spezialisten weiter. Alles bleibt als Markdown in einem [Obsidian](https://obsidian.md)-Vault, der dir gehört: keine Datenbank, kein Anbieter-Lock-in, und das Plugin sendet deine Daten nirgendwohin.

**Herunterladen → [neueste Version](https://github.com/felipe-venturini/mind-plus-plus/releases/latest)** · **Installieren für → [Claude desktop](#claude-desktop-app) · [Claude Code](#claude-code-cli) · [Codex](#codex) · [andere Agenten](#other-agents)**

---

## Noch nie so etwas benutzt? Hier anfangen.

**Obsidian** ist eine kostenlose App ([obsidian.md](https://obsidian.md)), die einen Ordner mit `.md`-Textdateien (Markdown) auf deinem Computer liest und als schönes, verlinktes Notizbuch anzeigt. Weil alles einfacher Text ist, **gehören deine Notizen für immer dir**: kein Abo, kein Anbieter, der verschwinden kann.

**Ein KI-Agent** (Claude über [claude.ai/download](https://claude.ai/download) oder die Kommandozeile `claude`, Codex über die ChatGPT-Desktop-App oder die Kommandozeile `codex`, oder ein anderer) kann Dateien auf deinem Computer lesen und schreiben. Mit Mind++ lernt der Agent eine bestimmte Art, deine Notizen in diesem Ordner zu ordnen: Wenn du sagst „ich hatte ein Meeting mit Jan“, schreibt er das Protokoll, zieht die Aufgaben heraus und aktualisiert deine Aufgabenliste.

**Du musst kein Entwickler sein.** Du musst weder Git noch YAML kennen. Mind++ kümmert sich um die Struktur; du sprichst einfach mit deinem Agenten.

> 💡 **Was ist ein „Terminal“?** Die App, in der man Befehle eintippt: **Terminal** auf macOS, **PowerShell** unter Windows. Wenn du unten einen Codeblock siehst, kopiere ihn, füge ihn im Terminal ein und drücke Enter. Wenn du nur die Desktop-Apps (Claude oder ChatGPT) nutzt, brauchst du es kaum.

---

## Warum Mind++?

- **Kein Anbieter-Lock-in**: deine Daten sind `.md`-Dateien, lesbar in jedem Editor
- **Kein Modell-Lock-in**: derselbe Vault funktioniert mit Claude, Codex und jedem `AGENTS.md`-kompatiblen Agenten
- **Privat by default**: alles bleibt in deinem Ordner, auf deinem Computer
- **Obsidian-nativ**: typisierte Eigenschaften, fertige **Bases**-Ansichten (Meetings, Entscheidungen, Ideen, pro Kunde), Vorlagen und Aufgaben im **Tasks/Dataview**-Format
- **Die KI verarbeitet, du bestätigst**: nichts wird ohne deine Zustimmung verschoben oder gelöscht
- **Proaktiv**: zeigt überfällige Aufgaben und Kunden ohne Kontakt, ohne dass du fragst
- **Mehrsprachig**: funktioniert in der Sprache, in der du schreibst

---

## Funktioniert mit

| Host | So funktioniert es | Installation |
|------|------|------|
| **Claude desktop** | Plugin (13 Skills + 68 Subagenten) | [`.plugin`](#claude-desktop-app) |
| **Claude Code** (CLI, IDE, web) | Plugin über Marketplace (Skills + Subagenten) | [`claude plugins install`](#claude-code-cli) |
| **OpenAI Codex** (CLI, IDE, ChatGPT desktop) | Plugin über Marketplace (Skills) + 68 native Codex-Agenten | [`codex plugin add`](#codex) |
| **Cursor, GitHub Copilot, Gemini CLI…** | Agent Skills + `AGENTS.md` | [`skills/`](#other-agents) |

Der Vault wird über eine **`AGENTS.md`**-Datei konfiguriert, den offenen Standard, den die meisten Agenten lesen, plus eine einzeilige `CLAUDE.md`, die sie importiert, damit Claude dieselben Anweisungen lädt.

---

## So sieht es aus

Du fügst ein Transkript ein (oder sagst einfach *„ich hatte ein Meeting mit ACME zum Q1-Launch: Budget genehmigt, Ana schickt den überarbeiteten Plan bis Freitag“*). Mind++ schreibt drei Dinge:

**1. Das Meeting-Protokoll** — `clients/acme/meetings/2026-12-17 Q1 launch kickoff.md`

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

**2. Die Aufgabenliste** — `Tasks ACME.md` erhält `- [ ] Send the revised launch plan [owner:: Ana] ([[2026-12-17 Q1 launch kickoff]]) 📅 2026-12-19`, im Format, das das Obsidian-Plugin **Tasks** versteht.

**3. Das Kunden-Dashboard** — `ACME.md` erhält *Letztes Meeting: [[2026-12-17 Q1 launch kickoff]]*, und seine eingebettete **Bases**-Tabelle listet alle Meetings und Entscheidungen zu ACME.

Am nächsten Morgen zeigt *„brief“* die Termine, was überfällig ist, und dass Anas Plan am Freitag fällig ist.

---

## Schnellstart in 5 Minuten

### 1. Werkzeuge installieren

| Werkzeug | Wofür | Link |
|------|------|------|
| **Ein KI-Agent (erforderlich)** | Führt das Plugin aus; wähle einen | [Claude](https://claude.ai/download) · [Claude Code](https://code.claude.com/docs) · [Codex](https://developers.openai.com/codex) |
| **Obsidian** | Visueller Browser für deine Notizen (dringend empfohlen) | [obsidian.md](https://obsidian.md) |
| **Synchronisation (optional)** | Backup und Zugriff von überall: [Obsidian Git](https://github.com/Vinzent03/obsidian-git), Google Drive, iCloud, OneDrive oder Dropbox | [Sync Strategies](https://github.com/felipe-venturini/mind-plus-plus/wiki/Sync-Strategies) |

### 2. Wähle den Ort für deinen Vault

Wähle einen Ordner auf deinem Computer. Dort werden alle Notizen, Meetings und Entscheidungen gespeichert.

- **Am einfachsten**: lege einen Ordner wie `~/Documents/Mind++` an
- **Mit automatischem Cloud-Backup**: lege ihn in einem synchronisierten Ordner an (`~/Google Drive/Mind++`, `~/OneDrive/Mind++`, `~/Dropbox/Mind++` oder iCloud Drive)
- **Fortgeschritten**: nutze [Obsidian Git](https://github.com/Vinzent03/obsidian-git), um den Vault in einem privaten GitHub-Repository zu versionieren

### 3. Mind++-Plugin installieren

<a id="claude-desktop-app"></a>
#### Claude-Desktop-App

**Option 1: aus der Datei**

1. Lade die Datei herunter [`mind-plus-plus.plugin`](https://github.com/felipe-venturini/mind-plus-plus/releases/latest)
2. Öffne Claude → **Einstellungen** → **Plugins**
3. Ziehe die `.plugin`-Datei in das Fenster (oder klicke auf **Aus Datei installieren**)

**Option 2: über den Marketplace (erhält Updates):** in Claude → **Einstellungen** → **Plugins** einen Marketplace mit dieser URL hinzufügen `https://github.com/felipe-venturini/mind-plus-plus`

<a id="claude-code-cli"></a>
#### Claude Code (CLI)

In Claude Code (v2.1.275+), in einem Schritt:

```
/plugin install mind-plus-plus --marketplace felipe-venturini/mind-plus-plus
```

Oder im Terminal:

```bash
claude plugins marketplace add https://github.com/felipe-venturini/mind-plus-plus.git
claude plugins install mind-plus-plus@felipe-venturini
```

Starte Claude Code neu (`/quit` und erneut öffnen).

<a id="codex"></a>
#### Codex (CLI)

Im Terminal einfügen:

```bash
codex plugin marketplace add felipe-venturini/mind-plus-plus
codex plugin add mind-plus-plus@felipe-venturini
```

Oder nach dem Hinzufügen des Marketplace mit `/plugins` in Codex installieren.

**Codex-Desktop-App (ChatGPT / Codex):** Die App teilt die Plugin-Konfiguration (`~/.codex`) mit der Kommandozeile. Führe die beiden Befehle oben einmal im Terminal aus, starte die App neu, und Mind++ erscheint unter **Plugins**. Nutze die Skills in natürlicher Sprache oder mit einer `@mind-plus-plus`-Erwähnung.

<a id="codex-agents"></a>
##### Die 68 Spezialisten-Agenten in Codex installieren (empfohlen)

Codex-Plugins installieren Skills, aber keine Agenten. Deshalb liefert Mind++ seine Agenten im nativen Codex-Format in [`integrations/codex/agents/`](https://github.com/felipe-venturini/mind-plus-plus/tree/main/integrations/codex/agents) mit. Wähle einen Weg:

- **Automatisch:** sag Codex in deinem Vault **„richte mein Second Brain ein“** und nimm das Angebot an, die Agenten zu installieren. Das Setup kopiert sie nach `.codex/agents/` im Vault.
- **Manuell, nur dieser Vault** (macOS / Linux):
  ```bash
  cd ~/Documents/Mind++
  mkdir -p .codex/agents
  cp ~/.codex/plugins/cache/felipe-venturini/mind-plus-plus/*/integrations/codex/agents/*.toml .codex/agents/
  ```
- **Manuell, für alle Projekte:** kopiere dieselben Dateien nach `~/.codex/agents/`.
- **Windows (PowerShell):**
  ```powershell
  New-Item -ItemType Directory -Force "$HOME\.codex\agents" | Out-Null
  Copy-Item "$HOME\.codex\plugins\cache\felipe-venturini\mind-plus-plus\*\integrations\codex\agents\*.toml" "$HOME\.codex\agents\"
  ```

Kein Plugin-Cache vorhanden? Führe `git clone https://github.com/felipe-venturini/mind-plus-plus.git` aus und kopiere aus `mind-plus-plus/integrations/codex/agents/`. Starte Codex neu und frage *„welche Mind++-Agenten kannst du nutzen?“*: du solltest Namen wie `vault-researcher` sehen. Ohne diese Dateien funktioniert Mind++ in Codex trotzdem, mit generischen Subagenten.

<a id="other-agents"></a>
#### Cursor, Copilot, Gemini CLI und andere Agenten

Jeder [Agent Skills](https://agentskills.io)-kompatible Agent nutzt die Mind++-Skills direkt:

```bash
git clone https://github.com/felipe-venturini/mind-plus-plus.git
cp -R mind-plus-plus/skills/* ~/.agents/skills/
```

In der Dokumentation deines Agenten steht, welcher Ordner für Skills gilt.

### 4. Öffne deinen Agenten im Vault-Ordner

- **Desktop-Apps (Claude, ChatGPT/Codex):** wähle den Ordner aus Schritt 2 als Projektordner.
- **Kommandozeile (`claude`, `codex`):** wechsle in den Ordner (`cd ~/Documents/Mind++`) und starte dort `claude` oder `codex`.

### 5. Setup ausführen

Sag deinem Agenten:

> **"richte mein Second Brain ein"**

Das Setup fragt nach deinem Kontext (Kunden, Produkte, Werkzeuge), legt die Ordner an, schreibt eine persönliche **`AGENTS.md`** (plus die `CLAUDE.md`-Brücke), erstellt Obsidian-Bases-Ansichten und Vorlagen und bietet an, das tägliche Briefing und den Wochenrückblick zu planen.

### 6. Loslegen

- Sag jeden Morgen **„brief“** → Termine des Tages, überfällige Aufgaben und Nachfassaktionen
- Sag nach jedem Gespräch **„ich hatte ein Meeting mit X“** → der Agent schreibt das Protokoll und aktualisiert deine Aufgaben
- Sag jeden Freitag **„weekly review“** → der Agent fasst die Woche zusammen

---

## Was im Plugin steckt

### 13 Skills

Die Skills folgen dem offenen [Agent Skills](https://agentskills.io)-Format und funktionieren auf allen oben genannten Hosts.

| Skill | Wofür | Beispiel |
|------|------|------|
| `setup-mind-plus-plus` | Baut deinen Vault von Grund auf (oder aktualisiert einen bestehenden) | „richte mein Second Brain ein“ |
| `user-profile` | Speichert dein berufliches und persönliches Profil | „aktualisiere mein Profil“ |
| `new-meeting` | Macht aus Transkripten oder Notizen Protokolle mit Aufgaben | „ich hatte ein Meeting mit X“ |
| `meeting-prep` | Bereitet ein Meeting vor: letzte Protokolle, Aufgaben, Themen | „bereite das Meeting mit X vor“ |
| `capture-idea` | Schnelles Festhalten von Ideen, automatisch einsortiert | „notier das: …“ |
| `new-decision` | Hält eine Entscheidung fest (ADR) | „halte eine Entscheidung fest“ |
| `knowledge-search` | Durchsucht den Vault mit Zusammenfassung und Quellen | „was weiß ich über X?“ |
| `stakeholder-update` | Statusbericht für Kunde oder Projekt | „Status von X“ |
| `daily-brief` | Morgen-Briefing: Termine, Überfälliges, Nachfassen | „brief“ |
| `weekly-review` | Freitagsabschluss: erledigt, gefährdet, als Nächstes | „weekly review“ |
| `process-inbox` | Sortiert Dateien ohne Ziel, mit Bestätigung | „bearbeite die Inbox“ |
| `process-meeting-emails` | E-Mails von Gemini / Fireflies / Otter → Protokolle | „verarbeite die Meeting-E-Mails“ |
| `specialist` | Leitet die Frage an Spezialisten weiter, mit einem Richter, der abwägt | „/specialist marketing …“ |

### 68 Agenten

Agenten sind autonome, schreibgeschützte Subprozesse. Claude Code führt sie als native Subagenten aus; in Codex werden sie als native Agenten installiert (siehe oben); auf anderen Hosts führen die Skills `specialist` und `knowledge-search` sie als generische Subagenten oder direkt im Gespräch aus.

| Agent | Wofür | Wann |
|------|------|------|
| `vault-researcher` | Liest viele Dateien, ohne das Gespräch zu überladen | Wenn `knowledge-search` mehr als 15 Dateien findet |
| `vault-auditor` | Gesundheitscheck des Vaults | Auf Anfrage oder wöchentlich |
| `specialist-judge` | Schiedsrichter: wählt Spezialisten und gleicht ihre Berichte ab | Über `specialist` |
| `marketing-*` | BI, Media, SEO, Social, Planung, Kundenberatung, Kreation, Produktion, Operations | `specialist marketing` |
| `tech-*` | Engineering und Infrastruktur | `specialist tech` |
| `finance-*` | Controlling und Finanzoperationen | `specialist finance` |
| `hr-*` | Personal: CHRO, Business Partner, Recruiting, Weiterbildung, Kultur | `specialist hr` |
| `dp-*` | Personalverwaltung: Gehaltsabrechnung, Benefits | `specialist dp` |
| `legal-*` | Rechtsberatung und Compliance (DSB/LGPD) | `specialist legal` |
| `admin-*` | Verwaltung und Facility Management | `specialist admin` |

### Geplante Aufgaben

Das Setup bietet an, sie mit dem Planer deines Hosts oder mit einer fertigen Cron-Zeile (`claude -p` / `codex exec`) zu planen:

| Aufgabe | Wann | Skill |
|------|------|------|
| Daily brief | 8:00, werktags | `daily-brief` |
| Weekly review | 17:00, freitags | `weekly-review` |
| Meeting-E-Mails | Alle 2 Stunden | `process-meeting-emails` |
| Vault-Audit | 9:00, montags | `vault-auditor` |

---

## So ist dein Vault aufgebaut

Mind++ legt diese Struktur an und pflegt sie; dein Agent weiß, wohin was gehört.

```
AGENTS.md               ← Vault-Anweisungen, von jedem Agenten gelesen
CLAUDE.md               ← einzeilige Brücke (@AGENTS.md) für Claude
clients/{client}/       ← ein Ordner pro Kunde
  {Client}.md           ← Dashboard: Kontakte, Projekte, Status (+ Bases-Ansicht)
  meetings/             ← YYYY-MM-DD ….md
  decisions/            ← ADRs — NNN ….md
  references/           ← Begleitdokumente
  Tasks {Client}.md     ← offene Aufgaben
products/               ← deine Produkte (falls vorhanden)
operational/            ← interne Arbeit, Einrichtung
personal/               ← persönliche Projekte und Ziele
shared/                 ← Vorlagen, Bases-Ansichten (.base), Anhänge
inbox/                  ← Dinge ohne Ziel
archive/                ← Abgeschlossenes: wird hierher verschoben, nie gelöscht
```

> 💡 **In Obsidian:** öffne `shared/bases/Meetings.base`, um alle Meetings als Tabelle zu sehen. Installiere das Community-Plugin **Tasks**, damit die `📅`-Fälligkeitsdaten als Filter und Erinnerungen funktionieren.

---

<a id="upgrading"></a>
## Update von 1.2.x (CLAUDE.md → AGENTS.md)

**Nichts geht kaputt.** Vaults, die vor v1.3.0 erstellt wurden, haben ihre Anweisungen in `CLAUDE.md`, und alle Skills lesen sie weiterhin. Damit auch Codex und andere Agenten deinen Vault nutzen, aktualisiere das Plugin und sag noch einmal **„richte mein Second Brain ein“**. Das Setup *bietet an* (zwingt nie), deine `CLAUDE.md` in eine neue `AGENTS.md` zu kopieren, `CLAUDE.md` als `@AGENTS.md`-Brücke zu behalten und eine Sicherung in `archive/CLAUDE.pre-1.3.0.md` abzulegen.

---

## Datenschutz

Alles bleibt auf deinem Computer. Mind++ sendet deine Daten nirgendwohin. Beteiligt sind nur der Modellanbieter, den du gewählt hast, und die Connectoren, die du aktivierst (zum Beispiel Gmail oder Google Kalender), und die sind optional. Dein Profil liegt im versteckten Ordner `.auto-memory/` des Vaults.

---

## Häufige Fragen

**Funktioniert es mit Codex/ChatGPT oder nur mit Claude?** Mit beiden, und mit Cursor, Copilot, Gemini CLI und anderen `AGENTS.md`-kompatiblen Agenten.

**Ist es kostenlos?** Ja, MIT-Lizenz. Du zahlst nur für den KI-Agenten, den du ohnehin nutzt.

**Muss ich Markdown können?** Nein. Der Agent schreibt es für dich.

**Geht es ohne Obsidian?** Ja, es braucht nur den Ordner, aber Obsidian ist dringend empfohlen.

**Funktioniert es auf Deutsch?** Ja. Gib im Setup deine Sprache an, und der Agent schreibt darin. Die Ordnernamen bleiben aus Portabilitätsgründen englisch.

**Ich nutze Mind++ schon mit Claude. Macht das Update meinen Vault kaputt?** Nein. Siehe [Update von 1.2.x](#upgrading).

Weitere Fragen im [Wiki](https://github.com/felipe-venturini/mind-plus-plus/wiki/FAQ).

---

## Mitwirkende

**Co-Autoren:** [Felipe Venturini](https://github.com/felipe-venturini) und [sioux1to1](https://github.com/sioux1to1). Inspiriert von der [Obsidian](https://obsidian.md)-Community und aufgebaut auf offenen Standards: [AGENTS.md](https://agents.md), [Agent Skills](https://agentskills.io) und [Agent Plugins](https://agent-plugins.org).

---

## Roadmap

- Demo-Video und Screenshots des Vaults in Obsidian
- Live-Daten für die BI-Spezialisten (`~~analytics`-Connectoren)
- Mehr Spezialistenbereiche und Übersetzungen: [schlag einen vor](https://github.com/felipe-venturini/mind-plus-plus/issues/new/choose)

Sieh dir die [offenen Issues](https://github.com/felipe-venturini/mind-plus-plus/issues) und das [CHANGELOG](https://github.com/felipe-venturini/mind-plus-plus/blob/main/CHANGELOG.md) an, um zu sehen, was schon erschienen ist.

---

## Mitmachen

Mind++ ist Open Source (MIT). Fehler und Ideen → [Issue eröffnen](https://github.com/felipe-venturini/mind-plus-plus/issues). Code → [CONTRIBUTING.md](https://github.com/felipe-venturini/mind-plus-plus/blob/main/CONTRIBUTING.md). Wenn dir Mind++ hilft, hilft ein ⭐ auf GitHub anderen, es zu finden.

<a href="https://github.com/felipe-venturini/mind-plus-plus/graphs/contributors"><img src="https://contrib.rocks/image?repo=felipe-venturini/mind-plus-plus" alt="Contributors"></a>

[![Star History Chart](https://api.star-history.com/svg?repos=felipe-venturini/mind-plus-plus&type=Date)](https://star-history.com/#felipe-venturini/mind-plus-plus&Date)

---

## Lizenz

MIT: frei nutzbar, veränderbar, weitergebbar und kommerziell verwendbar. Siehe [LICENSE](https://github.com/felipe-venturini/mind-plus-plus/blob/main/LICENSE).

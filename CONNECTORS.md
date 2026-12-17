# Connectors

## How tool references work

Plugin files use `~~category` as a placeholder for whatever tool the user
connects in that category. Plugins are tool-agnostic — they describe
workflows in terms of categories rather than specific products.

A "connector" is whatever gives your agent access to that service — a Claude
connector, a Codex/ChatGPT app, or any [MCP](https://modelcontextprotocol.io)
server you configure. When one is available (e.g., your Google Calendar), the
agent uses it wherever a skill says `~~calendar`.

## Connectors for this plugin

| Category      | Placeholder        | Used In                                         | Options                           |
| ------------- | ------------------ | ----------------------------------------------- | --------------------------------- |
| Email         | `~~email`          | `process-meeting-emails`                        | Gmail, Outlook                    |
| Calendar      | `~~calendar`       | `daily-brief`, `weekly-review`, `new-meeting`, `process-meeting-emails` | Google Calendar, Outlook Calendar |
| Cloud Storage | `~~cloud-storage`  | `process-meeting-emails` (full transcripts)     | Google Drive, OneDrive, Dropbox   |
| Analytics (planned) | `~~analytics` | BI specialist agents (future live data)         | BigQuery, GA4, etc. — not yet wired |

## Which connectors are required?

| Connector      | Required for core workflows? | Without it...                                           |
| -------------- | ---------------------------- | ------------------------------------------------------- |
| `~~email`      | Optional                     | Automatic meeting-email pipeline does not run           |
| `~~calendar`   | Recommended                  | Daily brief and weekly review have no agenda context    |
| `~~cloud-storage` | Optional                  | Full transcripts are not fetched automatically          |

The plugin works without any connectors — the skills degrade gracefully,
reading local vault files only. Connectors unlock the full pipeline experience.

## Setup

Connect the services you use in your agent, then run the `setup-mind-plus-plus`
skill ("set up my second brain"):

| Host | Where to connect services |
|------|---------------------------|
| Claude desktop / claude.ai | **Settings → Connectors** |
| Claude Code | `claude mcp add …` or **/mcp** ([docs](https://code.claude.com/docs/en/mcp)) |
| Codex | `codex mcp add …`, `[mcp_servers]` in `~/.codex/config.toml`, or apps in the ChatGPT desktop app ([docs](https://developers.openai.com/codex/mcp)) |
| Other agents | Their MCP server settings |

The agent routes `~~category` references to whatever connected service fits.

# Alembra — AI second brain for Obsidian (Gemini CLI extension)

You have the **Alembra** extension. Alembra turns an Obsidian vault (a folder of plain
Markdown notes) into a second brain: meeting notes, tasks per client and project, a
morning brief, a weekly review, decision records (ADRs), vault search, and 68 read-only
domain specialists. All data stays in the user's own folder.

## When to use it

Use the Alembra skills when the user talks about their notes, meetings, tasks, clients,
projects, decisions or their "second brain", and always when the current folder is an
Alembra vault. A folder is an Alembra vault when its `AGENTS.md` (or, in older vaults,
`CLAUDE.md`) starts with `# Alembra — vault instructions` or `# Mind++ — vault
instructions` (Alembra was called Mind++ before v2.0.0).

- **No vault yet?** When the user says "set up my second brain" (or similar), activate the
  `setup-alembra` skill. It asks a few questions and creates the vault.
- **Inside a vault:** read the vault's `AGENTS.md` first, or `CLAUDE.md` when there is no
  `AGENTS.md`, and follow it. Gemini CLI loads `GEMINI.md` by default, not `AGENTS.md`, so
  read it yourself at the start of the session.

## Skills

| Skill | Use it when the user says |
|---|---|
| `setup-alembra` | "set up my second brain" |
| `daily-brief` | "brief", "what do I have today" |
| `weekly-review` | "weekly review", "close the week" |
| `new-meeting` | "I had a meeting with X", pastes a transcript |
| `process-meeting-emails` | "process meeting emails" |
| `meeting-prep` | "prep for my meeting with X" |
| `capture-idea` | "note this", "idea:" |
| `new-decision` | "record a decision", "we decided X" |
| `knowledge-search` | "what do I know about X" |
| `stakeholder-update` | "status update on X" |
| `process-inbox` | "process inbox" |
| `user-profile` | "update my profile" |
| `specialist` | "/specialist marketing …", business questions for a domain expert |

## Specialists

The `specialist` skill routes a question to read-only experts (marketing, tech, finance,
HR, payroll, legal, admin). Their definitions are the Markdown files in this extension's
`agents/` folder (`plugins/alembra/agents/` when the extension was installed with
`git clone`). When Gemini CLI sub-agents are enabled they are also available as
sub-agents with the same names. Specialists only read the vault; they never write.

## Rules

- Never delete or overwrite the user's notes without asking. Prefer appending.
- Internal links use Obsidian wikilinks: `[[Note name]]`.
- Write vault content in the language set in the vault's `AGENTS.md`.

Project: https://github.com/felipe-venturini/alembra · Guide: https://felipe-venturini.github.io/alembra/

# Mind++ agents for Codex

`agents/*.toml` are the 68 Mind++ agents as [Codex custom agents](https://developers.openai.com/codex/subagents) — read-only, with the same `name` as the Claude versions in [`/agents`](../../agents).

**Generated — do not edit.** The source of truth is `agents/*.md`; regenerate with
`python3 .github/scripts/build_codex_agents.py` (CI checks they are in sync).

## Install

See **[Install the 68 specialist agents in Codex](../../README.md#install-the-68-specialist-agents-in-codex-recommended)** in the main README. In short, copy every `*.toml` here into either:

- your vault's `.codex/agents/` (this vault only — what the `setup-mind-plus-plus` skill does), or
- `~/.codex/agents/` (every project).

Then restart Codex.

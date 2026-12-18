# Contributing to Alembra

Thank you for your interest in contributing! Alembra is designed to be forked, extended, and improved by the community. This document explains how.

> **Using an AI coding agent?** Point it at [`AGENTS.md`](AGENTS.md) — it holds the repository rules in a format Claude Code, Codex, Cursor, Copilot and Gemini CLI read automatically.

---

## Ways to contribute

### Report bugs or request features
Open an issue at https://github.com/felipe-venturini/alembra/issues

Include:
- What you expected to happen
- What actually happened
- Steps to reproduce (if a bug)
- Your agent and version (Claude desktop, Claude Code, Codex, Cursor, …)

### Submit a pull request

1. Fork the repository
2. Create a branch: `git checkout -b feature/your-feature-name`
3. Make your changes (see guidelines below)
4. Run `python3 .github/scripts/validate.py` (needs `pip install pyyaml`) and, if you have
   Claude Code, `claude plugin validate --strict .` and `claude plugin validate --strict plugins/alembra` — CI runs all of them
5. Open a pull request with a clear description

### Add a translation

Add a `docs/README.{language-code}.md` file (e.g., `docs/README.fr.md` for French) following the structure of the existing `docs/README.md`, add it to the `include:` list in `docs/_config.yml`, and add the website landing page: copy `docs/_data/i18n/en.yml` to `docs/_data/i18n/{code}.yml` and translate it, create `docs/{code}/index.html` (copy `docs/pt-BR/index.html` and change `lang` and `permalink`), and add the language to `docs/_data/languages.yml`. Translations live only under `docs/` (they power the website at felipe-venturini.github.io/alembra); the repo root keeps only the English `README.md`. Then open a PR.

### Contribute a new skill

New skills should follow the format in existing `plugins/alembra/skills/*/SKILL.md` files.
Each skill is a **flat** folder directly under `plugins/alembra/skills/` (one folder per skill):

```
skills/
  your-skill-name/
    SKILL.md         ← required
    references/      ← optional: detailed reference files
```

**`SKILL.md` frontmatter:**
```yaml
---
name: your-skill-name
description: "Third-person description with specific trigger phrases the user would say."
---
```

**Then register it** in `plugins/alembra/.claude-plugin/plugin.json` under `"skills"` — list the
skill's folder path explicitly (e.g. `"./skills/your-skill-name/"`).
Listing the folder directly makes the `name:` frontmatter the authoritative
invocation name. An unlisted skill is silently not loaded by Claude. Codex
(`.codex-plugin/plugin.json` → `"skills": "./plugins/alembra/skills/"`) and Agent Plugins hosts
(`integrations/agent-plugins/plugin.json`, shipped in the release bundle) discover `plugins/alembra/skills/` automatically. The validator fails if a skill
is not registered.

**Guidelines for skill content:**
- Write the body as instructions FOR the agent, not documentation for the user —
  and for *any* agent: don't depend on one host's tool names. If a host-specific
  tool helps (e.g. a structured-question or scheduling tool), name it as an example
  and give a fallback that works without it
- When a skill reads the vault's instructions, read `AGENTS.md` first and fall back
  to `CLAUDE.md` (vaults created before v1.3.0)
- Use imperative sentences: "Read the file", not "You should read the file"
- Keep the SKILL.md body under 3,000 words — move detail to `references/`
- Use `~~category` placeholders for external tools (e.g., `~~email`, `~~calendar`)
- Never hardcode personal names, company names, or specific client data

---

## Code guidelines

- **No personal data** — skills must be fully generic, with no names, companies, or client-specific logic
- **Use `~~` placeholders** for any external service reference (see `CONNECTORS.md`)
- **Markdown only** — the plugin is pure `.md` and `.json`, no code execution required
- **Preserve conventions** — wikilinks (`[[]]`), YAML frontmatter, and vault structure should be consistent across skills

---

## Plugin structure

```
alembra/
├── AGENTS.md                    # Rules for AI agents & contributors
├── llms.txt                     # LLM-friendly project summary (mirrored in docs/)
├── .claude-plugin/
│   └── marketplace.json         # Claude marketplace (source: ./plugins/alembra)
├── .codex-plugin/
│   └── plugin.json              # Codex manifest (plugin = repo root, skills in ./plugins/alembra/skills/)
├── .agents/plugins/
│   └── marketplace.json         # Codex marketplace
├── gemini-extension.json        # Gemini CLI extension manifest (repo root = extension root)
├── skills -> plugins/alembra/skills   # symlink so Gemini CLI finds the skills
├── plugins/alembra/                # THE PLUGIN — also the folder submitted to the Claude directory.
│   │                            # Only .md/.txt/.json/.yaml/images here, ≤ 500 KiB of text.
│   ├── plugin.json              # Portable Agent Plugins 1.0 manifest (+ OpenAI extension)
│   ├── .claude-plugin/
│   │   ├── plugin.json          # Claude manifest
│   │   └── icon.png
│   ├── skills/                  # FLAT — one folder per skill directly under skills/
│   │   ├── setup-alembra/
│   │   ├── new-meeting/
│   │   ├── …
│   │   └── specialist/          # Orchestrator: routes requests to specialist agents
│   └── agents/                  # FLAT — auto-discovered; files named {domain}__{discipline}__{role}.md
│       ├── core__vault_researcher.md    # name: vault-researcher — deep multi-file research
│       ├── core__vault_auditor.md       # name: vault-auditor — vault health check
│       ├── core__specialist_judge.md    # name: specialist-judge — universal arbiter
│       ├── marketing__bi__data_analyst.md
│       ├── …                            # 65 business specialists across the 7 domains
│       └── admin__facilities__receptionist.md
├── integrations/codex/agents/   # GENERATED Codex custom agents (TOML) — do not edit
├── .github/
│   ├── ISSUE_TEMPLATE/
│   ├── PULL_REQUEST_TEMPLATE.md
│   ├── scripts/validate.py      # Manifest / skill / agent validator (run by CI)
│   ├── scripts/build_codex_agents.py  # plugins/alembra/agents/*.md → integrations/codex/agents/*.toml
│   └── workflows/validate.yml
├── CONNECTORS.md
├── CONTRIBUTING.md
├── CODE_OF_CONDUCT.md
├── SECURITY.md
├── CHANGELOG.md
├── LICENSE
├── README.md                    # English (repo landing); translations live in docs/
└── docs/                        # GitHub Pages site — README.md + per-language README.{lang}.md
```

> **Where docs live:** `docs/` is the **website** source (GitHub Pages) — the
> English `README.md` plus per-language translations. **User-facing
> documentation** (installation, FAQ, sync strategies) lives in the
> [GitHub Wiki](https://github.com/felipe-venturini/alembra/wiki).
> Internal planning notes are kept locally in `.planning/` (git-ignored).

---

## Domain organization

Both `plugins/alembra/skills/` and `plugins/alembra/agents/` are **flat** on disk so the plugin reads as a
single, coherent unit:

- **`skills/`** is the shared interaction layer — one folder per skill directly
  under `skills/` (e.g. `skills/new-meeting/SKILL.md`), each registered in
  `plugin.json`. Skills are cross-cutting, so the domain axis lives in the agents,
  not in skill subfolders.
- **`agents/`** holds every specialist as a **flat** `.md` file (Claude Code
  auto-discovers `agents/*.md`; other hosts reach them through the `specialist`
  skill's portable dispatch; discovery is not recursive, so agents must not be
  nested). The domain axis lives in the **filename**, not in folders or frontmatter:
  files are named `{domain}__{discipline}__{role}.md`. `core__*` files are cross-cutting agents
  (`vault-researcher`, `vault-auditor`, `specialist-judge`) that belong to no
  business domain; the other files cover the seven business domains
  (`marketing`, `tech`, `finance`, `hr`, `dp`, `legal`, `admin`).

The `specialist` skill (in `skills/specialist/`) is the bridge: it discovers the
domain's specialists, then hands routing and arbitration to the universal
`specialist-judge` agent (`agents/core__specialist_judge.md`) — which triages the
minimal set of specialists to run and reconciles their reports — while the skill
itself is the only component that dispatches agents and writes to the vault.

**Naming convention** for domain specialists: files live **flat** at
`agents/<domain>__<discipline>__<role>.md` — a **double underscore** (`__`)
between hierarchy levels and a **single underscore** (`_`) within a name (BI /
database style, e.g. `marketing__bi__data_analyst.md`,
`marketing__creative__art_director.md`). The `name:` frontmatter stays the
fully-qualified `<domain>-<discipline>-<role>` (e.g. `marketing-bi-data-analyst`)
— that `name:`, not the filename, is what Claude Code and the `specialist` skill
dispatch on, so keep it stable: renaming it silently breaks every reference.
Routing keys off the `<domain>__` file-name prefix: you invoke `/specialist <domain>
…` and the judge triages disciplines and roles.

> **Why flat?** The Claude plugin uploader treats `agents` manifest entries as
> directories and rejects file paths, and default agent discovery is not
> recursive. A flat `agents/` with encoded filenames is the layout that both the
> uploader and local tooling accept.

**Domain slugs:** `marketing`, `tech`, `finance`, `hr`, `dp`, `legal`, `admin`
(plus `core` for cross-cutting agents). All seven business domains are populated.

**Adding a new agent — one step:** drop the `.md` file at
`plugins/alembra/agents/<domain>__<discipline>__<role>.md` with a fully-qualified
`name:`, a one-line `description:`, `tools:` and `model:` (no other frontmatter
keys: the Claude directory refuses them), then regenerate the Codex copy with
`python3 .github/scripts/build_codex_agents.py`. Claude Code auto-discovers it (no
`plugin.json` edit needed) and the `specialist` skill routes to it by the `<domain>__` file-name prefix.

---

## Releasing (maintainers)

1. Bump `version` in `plugins/alembra/.claude-plugin/plugin.json`, `.codex-plugin/plugin.json` and
   `integrations/agent-plugins/plugin.json` and `gemini-extension.json` (the validator fails if they differ) and in `docs/_config.yml` (`alembra_version`, used by the website JSON-LD).
2. Move `[Unreleased]` notes in `CHANGELOG.md` under the new version.
3. Merge the PR into `main`. That's it: the **Release** workflow sees a version with no
   release yet, validates, builds `alembra.plugin` (`.claude-plugin`, `agents`,
   `skills`, `README.md`, `LICENSE`) and the Gemini CLI archives (`darwin.alembra.tar.gz`, `linux.alembra.tar.gz`, `win32.alembra.zip`), creates the `vX.Y.Z` tag on the merge commit and
   publishes the GitHub release with the CHANGELOG notes.

PRs that don't change the version (docs, fixes waiting for the next release, Dependabot
bumps) publish nothing: the workflow finds the release already exists and stops.
Pushing a `vX.Y.Z` tag by hand, or **Actions → Release → Run workflow**, also works.

---

## Questions?

Open an issue and tag it `question`. We're happy to help.

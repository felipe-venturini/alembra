# Changelog

All notable changes to Alembra (called Mind++ before v2.0.0) are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [2.1.0] - 2026-12-18

### Added

- **Gemini CLI extension.** Install with
  `gemini extensions install https://github.com/felipe-venturini/alembra`.
  The repository root is now a Gemini CLI extension (`gemini-extension.json`, a
  `skills` link to `plugins/alembra/skills`, and the context file
  `integrations/gemini/GEMINI.md`), so it can be listed in the
  [Gemini CLI extension gallery](https://geminicli.com/extensions/). Each release
  also ships `darwin.alembra.tar.gz`, `linux.alembra.tar.gz` and
  `win32.alembra.zip`, which Gemini CLI downloads for the user's platform. They
  include the 68 specialists as Gemini sub-agents (read-only tools only), built by
  `.github/scripts/build_gemini_extension.py`.
- Links to Alembra's page in the official Claude plugin directory in the READMEs,
  the website and `llms.txt`.
- `.github/FUNDING.yml` and a "Support Alembra" README section: **Sponsor** button for GitHub Sponsors and a PIX key.
- CI now also checks the Claude directory listing fields (display name,
  description, PNG icon, https documentation/support/privacy/terms URLs, plugin
  README), and that the `release/directory` build keeps the plugin id
  `mind-plus-plus`, the version, the `/mind-plus-plus:` commands and only accepted
  file types. It also validates the Gemini manifest and the sub-agent format.

## [2.0.5] - 2026-12-18

### Added

- `release/directory` branch for the Claude directory listing. Its settings only
  let you change the tracked branch, and they read the repository root, so the
  Release workflow now publishes `plugins/alembra/` as the root of that branch.
  The plugin id there stays `mind-plus-plus`, so people who installed Alembra
  from the directory keep getting updates. CI validates that tree on every PR.

## [2.0.4] - 2026-12-18

### Changed

- The portable Agent Plugins manifest moved from `plugins/alembra/plugin.json` to
  `integrations/agent-plugins/plugin.json`. The Claude directory flagged a second
  manifest in the plugin folder. The release still adds it to `alembra.plugin`, so
  Agent Plugins hosts that install the bundle see no change.

## [2.0.3] - 2026-12-18

### Changed

- Display name is now "Alembra: AI Second Brain" in Claude and Codex. The plugin
  id stays `alembra`, so nothing changes for installs.

### Added

- **Adoption numbers** on the website (all 11 languages), in the README and every
  translation, and in `llms.txt`: 2,800+ installs, 100+ organizations, 0 uninstalls and
  600,000+ loads with zero errors (Claude plugin analytics, Sep 20 – Dec 16, 2026). The
  website JSON-LD carries the install count (`alembra_installs` in `docs/_config.yml`).
- **Call to contribute**: a new "Built in the open" section on the website with ways to
  help that need no code, plus links to *good first issue* and *help wanted* issues on the
  website and in every README.

## [2.0.2] - 2026-12-18

Fills in the Claude directory listing.

### Added

- Listing fields in `plugins/alembra/.claude-plugin/plugin.json`: `displayName`
  ("Alembra"), `icon`, `documentationUrl`, `supportUrl`, `privacyPolicyUrl` and
  `termsOfServiceUrl`.
- `PRIVACY.md`: Alembra collects nothing; what stays on your computer and which
  services you choose see your data.
- `plugins/alembra/README.md`: short description read by the directory.

### Changed

- Plugin `description` shortened to fit the directory's short description.
- Plugin `homepage` now points to the website.

## [2.0.1] - 2026-12-18

Makes Alembra acceptable to the Claude directory for unverified publishers, without
changing how anyone installs or uses it.

### Added

- **New visual identity**: logo (a violet “A” with a copper drop, the distilled note)
  replaces the generic icon in `plugins/alembra/.claude-plugin/icon.png`, so the Claude and Codex plugin
  lists, the README and the website all show it. Source SVG and a 1280×640 social preview
  image live in `docs/assets/img/`.
- **Redesigned website** for non-technical readers: a new landing page in all 11
  languages (`/alembra/<code>/`), with a language menu, a suggestion banner in the
  visitor's language (never an automatic redirect), `hreflang` links, per-language
  `SoftwareApplication` + `FAQPage` structured data and Open Graph images. The full
  guides (README translations) use the same design. Strings live in
  `docs/_data/i18n/<code>.yml`.

### Changed

- **The plugin now lives in `plugins/alembra/`** (skills, agents, Claude and portable
  manifests, icon). That folder holds only Markdown, JSON and images, which is what
  the Claude directory accepts from publishers that are not Verified organizations;
  scripts, Codex TOML, docs and `AGENTS.md` stay at the repo root. Installs keep
  working: the Claude marketplace entry now points at `./plugins/alembra` (verified:
  Claude Code 2.1.352 updated 2.0.0 → 2.0.1 in place), and the Codex plugin is still
  the repo root, with `.codex-plugin/plugin.json` → `"skills": "./plugins/alembra/skills/"`
  (verified: Codex CLI 0.179 loads all 14 skills; the 68 Codex agents stay in `integrations/`).
- **Agent frontmatter is directory-safe:** only `name`, one-line `description`,
  `tools` and `model`. The custom `domain:`/`discipline:` keys are gone; the
  `specialist` skill now routes on the file name (`agents/<domain>__*.md`), which
  already encoded the same information. `validate.py` enforces the directory's
  file types, the 500 KiB limit and the allowed frontmatter keys.
- The website JSON-LD version now comes from `alembra_version` in `docs/_config.yml`
  (was `docs/index.md`); the validator checks it, and that every language has a landing
  page and a translation file.

## [2.0.0] - 2026-12-18

**Mind++ is now Alembra.** Same plugin, same skills and agents, same vault format —
only the name changed. Your notes need no changes. Existing installs are migrated
instead of broken; see [Upgrading from Mind++](README.md#upgrading-from-mind-1x-to-alembra-20).

Why a major version: the plugin id changes from `mind-plus-plus@felipe-venturini` to
`alembra@felipe-venturini`, and fully qualified slash commands change from
`/mind-plus-plus:<skill>` to `/alembra:<skill>`. Scripts or scheduled prompts that
spell out the old id or namespace need a one-line edit, which under Semantic
Versioning is a breaking change even though installs migrate automatically.

### Changed

- **BREAKING (with migration): plugin renamed `mind-plus-plus` → `alembra`.**
  - Claude Code / Claude desktop (marketplace installs): `.claude-plugin/marketplace.json`
    now has `"renames": {"mind-plus-plus": "alembra"}`. On the next marketplace
    update, Claude Code switches the install and rewrites `enabledPlugins` to
    `alembra@felipe-venturini` by itself. Verified with Claude Code 2.1.352. Older
    Claude Code versions that do not know `renames` report
    `Plugin "mind-plus-plus" not found`: update Claude Code, or reinstall as `alembra`.
  - Codex: Codex has no renames and requires the manifest name to match the
    marketplace entry, so `.agents/plugins/marketplace.json` keeps a legacy
    `mind-plus-plus` entry pinned to the v1.3.0 tag. Existing Codex installs keep
    working on 1.3.0 instead of failing to update (verified with Codex CLI 0.179);
    to get 2.0 and later, switch with
    `codex plugin remove mind-plus-plus@felipe-venturini` and
    `codex plugin add alembra@felipe-venturini`.
  - Claude desktop `.plugin` file: the release ships `alembra.plugin` and, for old
    links, the same bundle as `mind-plus-plus.plugin`.
- **Repository renamed `felipe-venturini/mind-plus-plus` → `felipe-venturini/alembra`.**
  GitHub redirects the old URL, `git` remotes and `marketplace add felipe-venturini/mind-plus-plus`.
  The website moves to `felipe-venturini.github.io/alembra`.
- Skill `setup-mind-plus-plus` renamed `setup-alembra`. `setup-mind-plus-plus`
  stays as an alias for all of 2.x. Every other skill and agent `name:` is unchanged.
- New icon, README (all 11 languages), website, `llms.txt`, manifests, skills and
  agents use the new name. The marketplace name `felipe-venturini` is unchanged.
- Releases are automatic: merging a version bump into `main` creates the tag and
  the GitHub release with the `.plugin` bundle. No manual tag push needed.

### Unchanged for your vault

- Vaults created as Mind++ (a `Mind++` folder, a `# Mind++ — vault instructions`
  heading, `mind-plus-plus-*` scheduled tasks) keep working. Setup may offer to
  rename the heading, never without asking.

## [1.3.0] - 2026-12-17

Mind++ now works with any AI agent — Claude (desktop and Claude Code), OpenAI
Codex, and any agent that reads `AGENTS.md` and Agent Skills (Cursor, GitHub
Copilot, Gemini CLI, …). **Nothing breaks for existing users:** the plugin name,
marketplace name and every skill/agent `name:` are unchanged, and vaults that only
have `CLAUDE.md` keep working.

### Added

- **`AGENTS.md` as the vault instructions file.** `setup-mind-plus-plus` now writes
  the vault's instructions to `AGENTS.md` (read natively by Codex, Cursor, Copilot,
  Gemini CLI and Claude Code v2.1.277+) and a one-line `CLAUDE.md` bridge
  (`@AGENTS.md`) for the Claude desktop app and older Claude Code versions.
- **Opt-in migration for legacy vaults.** Re-running setup on a vault that only has
  `CLAUDE.md` offers to move its content verbatim to `AGENTS.md`, replace
  `CLAUDE.md` with the bridge, and back up the original to
  `archive/CLAUDE.pre-1.3.0.md`. Declining leaves the vault untouched.
- **Optional `GEMINI.md` bridge** offered to Gemini CLI users.
- **Codex support:** `.codex-plugin/plugin.json` and `.agents/plugins/marketplace.json`
  — install with `codex plugin marketplace add felipe-venturini/mind-plus-plus` and
  `codex plugin add mind-plus-plus@felipe-venturini`. Verified with Codex CLI 0.178.
- **Portable Agent Plugins 1.0 manifest** (`plugin.json`) with OpenAI interface
  metadata under `extensions.com.openai`.
- **Portable dispatch** in the `specialist` skill: named subagents where the host
  has them (Claude Code), generic subagents elsewhere (Codex, Cursor, …), or inline
  sequential execution when the host has no subagents. `knowledge-search` gained
  the same fallback for `vault-researcher`.
- **Native Codex agents:** the 68 agents are also generated as Codex custom
  agents (`integrations/codex/agents/*.toml`, read-only, same `name:`) by
  `.github/scripts/build_codex_agents.py`; CI fails if they drift from
  `agents/*.md`. On Codex, setup offers to install them into the vault's
  `.codex/agents/`, so `specialist` dispatches them by name there too. Verified:
  Codex CLI 0.178 registers all 68 as agent roles.
- **Repository `AGENTS.md`** — rules for AI coding agents and contributors.
- **CI is back:** `.github/workflows/validate.yml` runs
  `.github/scripts/validate.py` (manifests, version sync, skill registration and
  frontmatter, agent naming and uniqueness) and `claude plugin validate --strict`. Also added Dependabot for GitHub
  Actions, `CODEOWNERS`, `.editorconfig` and `.gitattributes`.
- **Release workflow:** pushing a `v*` tag validates, builds `mind-plus-plus.plugin` and
  publishes the GitHub release with the CHANGELOG notes.
- **Install docs** for all four surfaces (Claude desktop, Claude Code, Codex CLI,
  Codex desktop) plus a step-by-step for installing the Codex agents.
- **Plugin icon** (`.claude-plugin/icon.png`), also used as the Codex logo.
- **Discoverability:** `llms.txt` (repo root and website), sitemap, schema.org
  JSON-LD and richer SEO metadata on the GitHub Pages site, whose home page now
  renders the README instead of a redirect.

- **Deeper Obsidian integration** (new notes; existing notes keep working):
  - **Obsidian Bases:** setup creates `shared/bases/Meetings.base`,
    `Decisions.base`, `Ideas.base` and `Context.base` (embedded in each client
    dashboard). Filters also match pre-1.3.0 notes by tag and folder.
  - **Typed properties:** meetings, decisions, ideas, dashboards and task files get
    a `type` property and a `client: "[[…]]"` link property; ADRs keep `status` as
    a plain value and move the replacing ADR to `superseded_by`.
  - **Tasks in Obsidian Tasks / Dataview format:**
    `- [ ] Action [owner:: Name] ([[source]]) 📅 YYYY-MM-DD`, with `✅ YYYY-MM-DD`
    when done. Every reader (briefs, reviews, auditor) accepts the legacy
    `— due YYYY-MM-DD —` format too; legacy lines are never rewritten silently.
  - **Templates** for hand-made notes in `shared/templates/` (meeting, ADR, idea,
    client dashboard) and an opt-in to set Obsidian's attachments/templates folders.

### Changed

- **Model-agnostic wording** across skills, agents and docs ("Mind++ for Claude" →
  "Mind++"; instructions address "the agent", not a specific product).
- **Scheduling** no longer depends on a Claude-only tool: setup uses the host's
  scheduler when one exists, otherwise it offers a ready-to-paste cron line for
  headless mode (`claude -p` / `codex exec`).
- **`specialist`** asks open questions with a structured-question tool when the
  host has one, or in a single numbered message otherwise; its description and
  docs now list all seven domains (it previously said only `marketing`).
- **README rewritten** for every host (install paths for Claude desktop, Claude
  Code, Codex and other agents, a "Works with" table, an upgrade guide and an
  expanded FAQ). `CONNECTORS.md`, `CONTRIBUTING.md`, `SECURITY.md` and the issue /
  PR templates updated accordingly; translations updated for the new install
  paths and the `AGENTS.md` file.

### Removed

- Internal planning docs under `docs/superpowers/` — they were being published on
  the public website (`.planning/` stays the local-only home for them).

## [1.2.5] - 2026-07-14

### Fixed

- **Agent description token limit resolved.** Removed `<example>` blocks from the
  `description` YAML field of all 68 agents — examples belong in the agent body
  (system prompt), not in the dispatch-trigger field. Total description tokens
  dropped from 17,817 to 5,682 (62% reduction), clearing the 15,000-token limit
  that produced the `Agent descriptions are over the 15.0k-token limit` warning in
  Claude Code.
- **`model` field added to all 68 agents.** Without it, agents inherited the
  session model (typically Opus — expensive for read-only vault work). 67 agents
  now declare `model: haiku`; `core__specialist_judge` declares `model: sonnet`
  because it performs cross-report synthesis and judgment.

### Changed

- **Installation docs: Claude Code CLI path added.** The README (root + `docs/`,
  all 12 language versions) now documents two installation paths side by side:
  - **Desktop app** (drag-and-drop `.plugin` file via Claude → Settings → Plugins)
  - **Claude Code CLI** (`claude plugins marketplace add` + `claude plugins install
    mind-plus-plus@felipe-venturini`)
- **"Claude Cowork" branding removed throughout.** Every file that referenced
  "Claude Cowork" (an unofficial name) has been updated to "Claude" or
  "Claude desktop app" as appropriate. Affected files: all 12 README variants,
  `CONTRIBUTING.md`, `SECURITY.md`, `CONNECTORS.md`, `docs/_config.yml`,
  `.github/ISSUE_TEMPLATE/bug_report.md`, and
  `skills/setup-mind-plus-plus/SKILL.md`.

## [1.2.4] - 2026-07-02

### Fixed

- **Plugin now passes `claude plugin validate --strict`.** Removed the non-schema
  `contributors` field from `plugin.json` — the plugin manifest schema does not
  define it, so strict validation (used when adding the repo as a marketplace in
  the Claude app) failed with "Falha ao criar marketplace." Co-author credit for
  sioux1to1 remains in the README and CHANGELOG.
- **Marketplace manifest** (`.claude-plugin/marketplace.json`, added this cycle)
  renamed to `felipe-venturini` so the marketplace name is distinct from the
  `mind-plus-plus` plugin name; install id is `mind-plus-plus@felipe-venturini`.

## [1.2.3] - 2026-07-02

### Changed

- **Skills are now flat under `skills/`** — each skill folder moved from
  `skills/core/<name>/` to `skills/<name>/`, mirroring the flat `agents/` layout.
  The `plugin.json` skill paths were updated accordingly; each skill's `name:`
  frontmatter (the invocation key) is unchanged.

### Removed

- **`scripts/validate_plugin.py` and the `Validate plugin` CI workflow** — the
  plugin validator and its GitHub Actions job were removed, along with the
  references in the PR template and `CONTRIBUTING.md`. The `scripts/` directory is
  no longer part of the repository.

## [1.2.2] - 2026-07-02

### Changed

- **Agent files are now flat in `agents/`**, named
  `{domain}__{discipline}__{role}` — double underscore between hierarchy levels,
  single underscore within a name (à la BI/database naming, e.g.
  `marketing__bi__data_analyst.md`). The nested
  `agents/{domain}/{discipline}/{role}.md` layout is gone.
- **`plugin.json` no longer lists `agents`** — agents are auto-discovered from the
  flat `agents/` directory. Agent `name:` frontmatter (the dispatch key) and
  domain-based routing are unchanged; only file locations/names changed.

### Fixed

- **Plugin upload** — the Claude plugin uploader treats `agents` manifest entries
  as directories and rejected explicit file paths ("No agent files found in
  specified directories"). Auto-discovery is non-recursive, so agents are now flat
  in `agents/`, which lets the uploader find all 68.

## [1.2.1] - 2026-07-02

> First published build of this work. The `1.2.0` tag was retired under GitHub
> immutable releases before its plugin bundle could be attached, so `1.2.1` ships
> the same changes plus the packaging fix below.

### Added

- **`specialist` orchestrator skill** — the single entry point to Mind++'s
  specialist agents. You invoke it by **domain** (`/specialist marketing ...`,
  `/specialist finance ...`) or through natural-language phrases such as "qual o
  ROAS/ROI de ...". It loads the relevant vault history, hands routing and
  arbitration to the universal judge, dispatches the selected read-only
  specialists, and is the only component that writes to the vault — always after
  the user confirms.
- **`specialist-judge` universal agent** (`agents/core/specialist-judge.md`) — a
  single, discipline-agnostic arbiter that serves every specialist. It runs in
  two modes:
  - **Triage** — selects the minimal set of specialists a request actually needs
    (never all of them by default), matching on each specialist's description.
  - **Arbitration** — reconciles the specialists' reports, surfaces divergent
    numbers instead of silently merging them, and rules on each open doubt:
    bounce it back to a specialist (capped at 2 rounds), escalate it to the user,
    or record it as a gap. User questions are batched into a single prompt with
    suggested answers. Read-only: it decides; the skill executes its rulings.
- **Specialists now surface open doubts** — every specialist report includes a
  "Dúvidas em aberto" section and accepts a targeted judge follow-up, which is
  what feeds the arbitration loop.
- **Full org-chart specialist roster — 65 read-only specialists across seven
  business domains** (all analyze-and-propose, never write), plus the 3
  cross-cutting `core` agents (68 agents total):
  - `marketing` (35 specialists): `bi`, `media`, `seo`, `social`, `planning`,
    `client-services`, `creative`, `production`, `ops`.
  - `tech` (8): `engineering`, `infrastructure`.
  - `finance` (5): `controllership`, `operations`.
  - `hr` (5): `people`.
  - `dp` (4): `personnel` (Departamento Pessoal).
  - `legal` (5): `advisory`, `compliance` (LGPD/DPO).
  - `admin` (3): `facilities`.

### Changed

- **Routing is by `domain`, and agents live at
  `agents/{domain}/{discipline}/{role}.md`.** The `/specialist` argument is the
  domain; discovery greps the `domain:` frontmatter field and the judge triages
  the disciplines and roles within it. The `discipline:` field is now grouping
  metadata, not the routing key. Agent `name:` fields stay fully-qualified
  (`{domain}-{discipline}-{role}`) and remain the authoritative dispatch key.
- Reorganized both `skills/` and `agents/` by **domain** for a single, coherent
  plugin layout:
  - `agents/core/` for cross-cutting agents (`vault-researcher`, `vault-auditor`,
    `specialist-judge`); business specialists nested under
    `agents/{domain}/{discipline}/`.
  - All 13 skills moved under `skills/core/` (the shared interaction layer);
    future domain-specific skills get their own subfolder.
  - Skill and agent paths are declared explicitly in `plugin.json` under
    `"skills"` and `"agents"`, which makes `name:` authoritative and is robust to
    nesting.
  - The `agents/{domain}/{discipline}/{role}.md` convention and the registration
    rule are documented in `CONTRIBUTING.md`.
- Deduplicated the per-language READMEs by moving them to `docs/` (the translated
  copies are no longer kept at the repository root).
- Documented the specialist skill, the judge, and the full agent roster in the
  README and `docs/`.
- Added open-source community-health files: `CODE_OF_CONDUCT.md` (Contributor
  Covenant 2.1), `SECURITY.md`, GitHub issue templates (bug, feature, new
  skill/agent, translation) and a pull-request template under `.github/`.

### Fixed

- **Packaging** — the release now ships a proper `mind-plus-plus.plugin` bundle (a
  zip of `.claude-plugin/`, `agents/`, and `skills/`) as a downloadable asset, so the
  Claude plugin uploader receives all 68 nested agent files.

### Internal

- Added `scripts/validate_plugin.py` and a GitHub Actions workflow
  (`.github/workflows/validate-plugin.yml`) that fail when a skill or agent is
  not registered in `plugin.json`, missing on disk, or missing a `name:` field.
- Moved internal planning artifacts out of `docs/` to a top-level `.planning/`
  (still git-ignored) so they can never leak into the GitHub Pages site.

## [1.1.0] - 2026-04-15

### Changed

- **BREAKING:** Renamed the `setup` skill to `setup-mind-plus-plus`. The
  original name was too generic and risked trigger collisions with other
  plugins. The slash command is now `/setup-mind-plus-plus`; natural-language
  phrases like "set up my second brain" continue to trigger it. All README
  tables (11 languages, root and `docs/`), `CONNECTORS.md`, and the
  `user-profile` skill reference were updated, and `plugin.json` bumped to
  1.1.0.

## [1.0.0] - 2026-04-15

### Added

- Initial release of Mind++ for Claude — a second brain that captures meetings,
  tracks commitments, delivers daily briefs, and maintains a living knowledge
  base.
- Multi-language README, GitHub Pages, and canonical GitHub Wiki source
  (Home, Installation Guide, FAQ, Sync Strategies).

[2.0.5]: https://github.com/felipe-venturini/alembra/compare/v2.0.4...v2.0.5
[2.0.4]: https://github.com/felipe-venturini/alembra/compare/v2.0.3...v2.0.4
[2.0.3]: https://github.com/felipe-venturini/alembra/compare/v2.0.2...v2.0.3
[2.0.2]: https://github.com/felipe-venturini/alembra/compare/v2.0.1...v2.0.2
[2.0.1]: https://github.com/felipe-venturini/alembra/compare/v2.0.0...v2.0.1
[2.0.0]: https://github.com/felipe-venturini/alembra/compare/v1.3.0...v2.0.0
[1.3.0]: https://github.com/felipe-venturini/alembra/compare/v1.2.5...v1.3.0
[1.2.5]: https://github.com/felipe-venturini/alembra/compare/v1.2.4...v1.2.5
[1.2.4]: https://github.com/felipe-venturini/alembra/compare/v1.2.3...v1.2.4
[1.2.3]: https://github.com/felipe-venturini/alembra/compare/v1.2.2...v1.2.3
[1.2.2]: https://github.com/felipe-venturini/alembra/compare/v1.2.1...v1.2.2
[1.2.1]: https://github.com/felipe-venturini/alembra/compare/v1.1.0...v1.2.1
[1.1.0]: https://github.com/felipe-venturini/alembra/compare/v1.0.0...v1.1.0
[1.0.0]: https://github.com/felipe-venturini/alembra/releases/tag/v1.0.0

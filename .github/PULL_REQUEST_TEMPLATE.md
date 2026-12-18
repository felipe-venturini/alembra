<!-- Thanks for contributing to Alembra! Keep this concise. -->

## What does this PR do?

<!-- One or two sentences. Link any related issue: Closes #123 -->

## Type

- [ ] New skill / agent
- [ ] Change to an existing skill / agent
- [ ] Translation
- [ ] Docs
- [ ] Tooling / CI

## Checklist

- [ ] No personal, company, or client data hardcoded — skills stay generic
- [ ] External tools referenced via `~~category` placeholders (see `CONNECTORS.md`)
- [ ] `name:` frontmatter is set and unchanged for existing skills/agents (renaming breaks references)
- [ ] `CHANGELOG.md` updated under `[Unreleased]` (for user-facing changes)
- [ ] Docs/README updated if behavior or structure changed
- [ ] Works without host-specific tools (or names them only as examples, with a fallback) — see `AGENTS.md`
- [ ] `python3 .github/scripts/validate.py` passes

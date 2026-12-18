#!/usr/bin/env python3
"""Validate the Alembra plugin: manifests, versions, skills and agents.

Usage: python3 .github/scripts/validate.py   (requires PyYAML)
Exits non-zero and prints every problem found.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

try:
    import yaml
except ImportError:  # pragma: no cover
    sys.exit("PyYAML is required: pip install pyyaml")

ROOT = Path(__file__).resolve().parents[2]
PLUGIN_NAME = "alembra"
LEGACY_NAME = "mind-plus-plus"  # name before v2.0.0; keep the shims below for all of 2.x
MARKETPLACE_NAME = "felipe-venturini"
SKILL_NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
DOMAINS = {"marketing", "tech", "finance", "hr", "dp", "legal", "admin"}

errors: list[str] = []


def err(msg: str) -> None:
    errors.append(msg)


def load_json(rel: str) -> dict:
    path = ROOT / rel
    if not path.exists():
        err(f"{rel}: missing")
        return {}
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        err(f"{rel}: invalid JSON ({e})")
        return {}


def frontmatter(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        err(f"{path.relative_to(ROOT)}: missing YAML frontmatter")
        return {}
    end = text.find("\n---", 4)
    if end == -1:
        err(f"{path.relative_to(ROOT)}: unterminated frontmatter")
        return {}
    try:
        data = yaml.safe_load(text[4:end]) or {}
    except yaml.YAMLError as e:
        err(f"{path.relative_to(ROOT)}: invalid frontmatter YAML ({e})")
        return {}
    if not isinstance(data, dict):
        err(f"{path.relative_to(ROOT)}: frontmatter is not a mapping")
        return {}
    return data


# --- Manifests ---------------------------------------------------------------
claude = load_json(".claude-plugin/plugin.json")
codex = load_json(".codex-plugin/plugin.json")
portable = load_json("plugin.json")
cmarket = load_json(".claude-plugin/marketplace.json")
amarket = load_json(".agents/plugins/marketplace.json")

for rel, manifest in (
    (".claude-plugin/plugin.json", claude),
    (".codex-plugin/plugin.json", codex),
    ("plugin.json", portable),
):
    if manifest and manifest.get("name") != PLUGIN_NAME:
        err(f"{rel}: name must stay '{PLUGIN_NAME}' (renaming breaks installs)")

versions = {
    rel: m.get("version")
    for rel, m in (
        (".claude-plugin/plugin.json", claude),
        (".codex-plugin/plugin.json", codex),
        ("plugin.json", portable),
    )
}
if len(set(versions.values())) != 1:
    err(f"plugin versions out of sync: {versions}")
version = versions[".claude-plugin/plugin.json"]
if version and f"## [{version}]" not in (ROOT / "CHANGELOG.md").read_text(encoding="utf-8"):
    err(f"CHANGELOG.md: no entry for version {version}")

site_config = ROOT / "docs" / "_config.yml"
if version and f'alembra_version: "{version}"' not in site_config.read_text(encoding="utf-8"):
    err(f"docs/_config.yml: alembra_version (website JSON-LD) is not {version}")
for code in ("pt-BR", "es", "fr", "de", "zh", "hi", "ar", "bn", "ru", "ur"):
    if not (ROOT / "docs" / code / "index.html").exists():
        err(f"docs/{code}/index.html: missing landing page")
    if not (ROOT / "docs" / "_data" / "i18n" / f"{code}.yml").exists():
        err(f"docs/_data/i18n/{code}.yml: missing landing translation")
if (ROOT / "llms.txt").read_text(encoding="utf-8") != (ROOT / "docs" / "llms.txt").read_text(encoding="utf-8"):
    err("docs/llms.txt must be an exact copy of llms.txt")

for rel, market in (
    (".claude-plugin/marketplace.json", cmarket),
    (".agents/plugins/marketplace.json", amarket),
):
    if market and market.get("name") != MARKETPLACE_NAME:
        err(f"{rel}: marketplace name must stay '{MARKETPLACE_NAME}'")
    names = [p.get("name") for p in market.get("plugins", [])]
    if market and PLUGIN_NAME not in names:
        err(f"{rel}: does not list '{PLUGIN_NAME}'")

# Mind++ -> Alembra rename shims (see AGENTS.md, rule 1).
if cmarket and (cmarket.get("renames") or {}).get(LEGACY_NAME) != PLUGIN_NAME:
    err(f".claude-plugin/marketplace.json: renames must map '{LEGACY_NAME}' to '{PLUGIN_NAME}' (migrates Claude installs)")
if cmarket and LEGACY_NAME in [p.get("name") for p in cmarket.get("plugins", [])]:
    err(f".claude-plugin/marketplace.json: '{LEGACY_NAME}' must live in renames, not in plugins")
if amarket:
    entries = {p.get("name"): p for p in amarket.get("plugins", [])}
    if LEGACY_NAME not in entries:
        err(f".agents/plugins/marketplace.json: keep the legacy '{LEGACY_NAME}' entry (Codex has no renames)")
    elif (entries[LEGACY_NAME].get("source") or {}).get("ref") != "v1.3.0":
        # Codex rejects a manifest whose name differs from the entry, so the legacy
        # entry must point at the last release still named mind-plus-plus.
        err(f".agents/plugins/marketplace.json: legacy '{LEGACY_NAME}' entry must be pinned to ref v1.3.0")
if not (ROOT / "skills" / f"setup-{LEGACY_NAME}" / "SKILL.md").exists():
    err(f"skills/setup-{LEGACY_NAME}/: keep the legacy alias of setup-{PLUGIN_NAME} during 2.x")

# --- Skills ------------------------------------------------------------------
skill_dirs = sorted(p.parent for p in (ROOT / "skills").glob("*/SKILL.md"))
registered = {s.rstrip("/").removeprefix("./") for s in claude.get("skills", [])}
on_disk = {str(d.relative_to(ROOT)) for d in skill_dirs}
for missing in sorted(on_disk - registered):
    err(f".claude-plugin/plugin.json: skill '{missing}' is not registered")
for ghost in sorted(registered - on_disk):
    err(f".claude-plugin/plugin.json: lists '{ghost}' but it has no SKILL.md")

for d in skill_dirs:
    rel = d.relative_to(ROOT) / "SKILL.md"
    fm = frontmatter(d / "SKILL.md")
    name, desc = fm.get("name"), fm.get("description")
    if name != d.name:
        err(f"{rel}: name '{name}' must match folder '{d.name}'")
    if not isinstance(name, str) or not SKILL_NAME_RE.match(name or "") or len(name) > 64:
        err(f"{rel}: name must be lowercase kebab-case, max 64 chars")
    if not isinstance(desc, str) or not desc.strip():
        err(f"{rel}: description is required")
    elif len(desc) > 1024:
        err(f"{rel}: description is {len(desc)} chars (Agent Skills max is 1024)")

# --- Agents ------------------------------------------------------------------
seen: dict[str, Path] = {}
agent_files = sorted((ROOT / "agents").glob("*.md"))
if any((ROOT / "agents").glob("*/**/*.md")):
    err("agents/: nested agent files are not discovered — keep agents/ flat")
for f in agent_files:
    rel = f.relative_to(ROOT)
    fm = frontmatter(f)
    name = fm.get("name")
    if not isinstance(name, str) or not name:
        err(f"{rel}: name is required")
        continue
    if name in seen:
        err(f"{rel}: duplicate agent name '{name}' (also {seen[name].relative_to(ROOT)})")
    seen[name] = f
    if not isinstance(fm.get("description"), str) or not fm["description"].strip():
        err(f"{rel}: description is required")
    parts = f.stem.split("__")
    if parts[0] == "core":
        continue
    if len(parts) != 3:
        err(f"{rel}: filename must be <domain>__<discipline>__<role>.md")
        continue
    domain, discipline, role = parts
    expected = f"{domain}-{discipline}-{role}".replace("_", "-")
    if name != expected:
        err(f"{rel}: name '{name}' should be '{expected}'")
    if fm.get("domain") != domain or domain not in DOMAINS:
        err(f"{rel}: domain frontmatter must be '{domain}' (one of {sorted(DOMAINS)})")
    if fm.get("discipline") != discipline.replace("_", "-"):
        err(f"{rel}: discipline frontmatter must be '{discipline.replace('_', '-')}'")

# --- Report ------------------------------------------------------------------
if errors:
    print(f"✗ {len(errors)} problem(s) found:\n")
    for e in errors:
        print(f"  - {e}")
    sys.exit(1)
print(f"✓ Alembra {version}: {len(skill_dirs)} skills, {len(agent_files)} agents, manifests in sync")

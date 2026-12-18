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
PLUGIN_DIR = "plugins/alembra"  # the plugin folder (Claude marketplace, Claude directory, Agent Plugins)
PLUGIN = ROOT / PLUGIN_DIR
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
claude = load_json(f"{PLUGIN_DIR}/.claude-plugin/plugin.json")
codex = load_json(".codex-plugin/plugin.json")
portable = load_json("integrations/agent-plugins/plugin.json")
cmarket = load_json(".claude-plugin/marketplace.json")
amarket = load_json(".agents/plugins/marketplace.json")
gemini = load_json("gemini-extension.json")

for rel, manifest in (
    (f"{PLUGIN_DIR}/.claude-plugin/plugin.json", claude),
    (".codex-plugin/plugin.json", codex),
    ("integrations/agent-plugins/plugin.json", portable),
    ("gemini-extension.json", gemini),
):
    if manifest and manifest.get("name") != PLUGIN_NAME:
        err(f"{rel}: name must stay '{PLUGIN_NAME}' (renaming breaks installs)")

versions = {
    rel: m.get("version")
    for rel, m in (
        (f"{PLUGIN_DIR}/.claude-plugin/plugin.json", claude),
        (".codex-plugin/plugin.json", codex),
        ("integrations/agent-plugins/plugin.json", portable),
        ("gemini-extension.json", gemini),
    )
}
if len(set(versions.values())) != 1:
    err(f"plugin versions out of sync: {versions}")
version = versions[f"{PLUGIN_DIR}/.claude-plugin/plugin.json"]
if version and f"## [{version}]" not in (ROOT / "CHANGELOG.md").read_text(encoding="utf-8"):
    err(f"CHANGELOG.md: no entry for version {version}")

# --- Gemini CLI extension (repository root = extension root) -----------------
# The gallery (geminicli.com/extensions) indexes gemini-extension.json at the root
# of the default branch; skills/ must sit next to it, so `skills` links to the plugin.
if gemini:
    desc = gemini.get("description")
    if not isinstance(desc, str) or not desc.strip():
        err("gemini-extension.json: description is required (shown in the Gemini CLI gallery)")
    ctx = gemini.get("contextFileName")
    if not isinstance(ctx, str) or not (ROOT / ctx).is_file():
        err(f"gemini-extension.json: contextFileName '{ctx}' does not exist")
link = ROOT / "skills"
if not link.is_symlink() or Path(link.readlink()).as_posix() != f"{PLUGIN_DIR}/skills":
    err(f"skills: must be a symlink to {PLUGIN_DIR}/skills (Gemini CLI loads skills/ at the extension root)")
if (ROOT / "agents").exists():
    err("agents/ at the repository root would load as Gemini sub-agents in the Claude format and fail; keep agents in the plugin folder")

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
if not (PLUGIN / "skills" / f"setup-{LEGACY_NAME}" / "SKILL.md").exists():
    err(f"skills/setup-{LEGACY_NAME}/: keep the legacy alias of setup-{PLUGIN_NAME} during 2.x")

# --- Skills ------------------------------------------------------------------
skill_dirs = sorted(p.parent for p in (PLUGIN / "skills").glob("*/SKILL.md"))
registered = {s.rstrip("/").removeprefix("./") for s in claude.get("skills", [])}
on_disk = {str(d.relative_to(PLUGIN)) for d in skill_dirs}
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
agent_files = sorted((PLUGIN / "agents").glob("*.md"))
if any((PLUGIN / "agents").glob("*/**/*.md")):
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
    if domain not in DOMAINS:
        err(f"{rel}: domain '{domain}' must be one of {sorted(DOMAINS)}")

# --- Claude directory rules (unverified publishers) --------------------------
# The directory refuses, from organizations that are not Verified: frontmatter
# keys outside its allowed list or written as block/nested values, files other
# than Markdown/text/JSON/YAML/images, AGENTS.md/CLAUDE.md, and more than 500 KiB
# of non-image files. Keep plugins/alembra/ inside those limits.
ALLOWED_FM = {"skill": {"name", "description", "arguments"}, "agent": {"name", "description", "tools", "model"}}
ACCEPTED_EXT = {".md", ".txt", ".json", ".yaml", ".yml", ".png", ".jpg", ".jpeg", ".gif", ".webp", ".ico"}
IMAGE_EXT = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".ico"}
FORBIDDEN_NAMES = {"AGENTS.md", "CLAUDE.md", "CLAUDE.local.md"}


def raw_frontmatter_lines(path: Path) -> list[str]:
    text = path.read_text(encoding="utf-8")
    end = text.find("\n---", 4)
    return text[4:end].splitlines() if text.startswith("---\n") and end != -1 else []


for kind, files in (("skill", [d / "SKILL.md" for d in skill_dirs]), ("agent", agent_files)):
    for f in files:
        rel = f.relative_to(ROOT)
        for line in raw_frontmatter_lines(f):
            key, sep, value = line.partition(":")
            if not sep or line[:1] in (" ", "\t") or not key.strip():
                err(f"{rel}: frontmatter must be plain one-line 'key: value' lines ({line.strip()[:40]!r})")
                continue
            if key not in ALLOWED_FM[kind]:
                err(f"{rel}: frontmatter key '{key}' is not accepted by the Claude directory")
            if value.strip() in ("|", ">", "|-", ">-", ""):
                err(f"{rel}: frontmatter '{key}' must be a single-line value")

text_bytes = 0
for f in sorted(p for p in PLUGIN.rglob("*") if p.is_file()):
    rel = f.relative_to(ROOT)
    if f.name in FORBIDDEN_NAMES or ".claude/rules" in str(rel):
        err(f"{rel}: not accepted in the Claude directory plugin folder")
    if f.suffix.lower() not in ACCEPTED_EXT:
        err(f"{rel}: file type not accepted in the Claude directory plugin folder")
    if f.suffix.lower() not in IMAGE_EXT:
        text_bytes += f.stat().st_size
if (PLUGIN / "plugin.json").exists():
    err(f"{PLUGIN_DIR}/plugin.json: keep the Agent Plugins manifest in integrations/agent-plugins/ (the directory flags it here)")
if text_bytes > 500 * 1024:
    err(f"{PLUGIN_DIR}: {text_bytes // 1024} KiB of non-image files (Claude directory limit: 500 KiB)")

# --- Claude directory listing ------------------------------------------------
# The submit form shows these fields read-only, straight from the plugin manifest
# and plugins/alembra/README.md: keep them filled and valid.
if claude:
    for key in ("displayName", "description"):
        if not isinstance(claude.get(key), str) or not claude[key].strip():
            err(f"{PLUGIN_DIR}/.claude-plugin/plugin.json: '{key}' is required by the directory listing")
    icon = claude.get("icon")
    if not isinstance(icon, str) or not (PLUGIN / icon).is_file() or not icon.endswith(".png"):
        err(f"{PLUGIN_DIR}/.claude-plugin/plugin.json: icon '{icon}' must be a PNG inside the plugin folder")
    for key in ("homepage", "documentationUrl", "supportUrl", "privacyPolicyUrl", "termsOfServiceUrl"):
        url = claude.get(key)
        if not isinstance(url, str) or not url.startswith("https://"):
            err(f"{PLUGIN_DIR}/.claude-plugin/plugin.json: '{key}' must be an https:// URL (directory listing)")
if not (PLUGIN / "README.md").is_file():
    err(f"{PLUGIN_DIR}/README.md: missing (the directory listing reads it)")

# The listing tracks release/directory, whose root is plugins/alembra/ with the
# plugin id kept as mind-plus-plus (see build_directory_tree.py). Check the build.
import subprocess
import tempfile

with tempfile.TemporaryDirectory() as tmp:
    tree = Path(tmp) / "directory"
    run = subprocess.run(
        [sys.executable, str(ROOT / ".github/scripts/build_directory_tree.py"), str(tree)],
        capture_output=True, text=True,
    )
    if run.returncode != 0:
        err(f"build_directory_tree.py failed: {run.stderr.strip() or run.stdout.strip()}")
    else:
        built = json.loads((tree / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
        if built.get("name") != "mind-plus-plus":
            err("release/directory: plugin id must stay 'mind-plus-plus' (the live directory listing)")
        if built.get("version") != version:
            err("release/directory: version differs from the plugin")
        for skill in tree.glob("skills/*/SKILL.md"):
            if "/alembra:" in skill.read_text(encoding="utf-8"):
                err(f"release/directory: {skill.relative_to(tree)} still has '/alembra:' commands")
        for f in tree.rglob("*"):
            if f.is_file() and (f.name in FORBIDDEN_NAMES or f.suffix.lower() not in ACCEPTED_EXT):
                err(f"release/directory: {f.relative_to(tree)} is not accepted by the Claude directory")

# --- Report ------------------------------------------------------------------
if errors:
    print(f"✗ {len(errors)} problem(s) found:\n")
    for e in errors:
        print(f"  - {e}")
    sys.exit(1)
print(f"✓ Alembra {version}: {len(skill_dirs)} skills, {len(agent_files)} agents, manifests in sync")

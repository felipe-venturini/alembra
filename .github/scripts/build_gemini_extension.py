#!/usr/bin/env python3
"""Build the Gemini CLI extension bundle attached to every GitHub release.

    python3 .github/scripts/build_gemini_extension.py OUT_DIR             # extension folder
    python3 .github/scripts/build_gemini_extension.py OUT_DIR --archives  # + release archives

`gemini extensions install https://github.com/felipe-venturini/alembra` downloads the
latest GitHub release. Gemini CLI picks the asset whose name starts with the user's
platform (`darwin.`, `linux.`, `win32.`), so the release ships the same bundle three
times: darwin.alembra.tar.gz, linux.alembra.tar.gz and win32.alembra.zip.
Docs: https://geminicli.com/docs/extensions/releasing/

Bundle layout (an extension needs skills/ and agents/ at its root):
    gemini-extension.json
    integrations/gemini/GEMINI.md   context file (contextFileName in the manifest)
    skills/                         plugins/alembra/skills, without the Mind++ alias
    agents/                         plugins/alembra/agents in Gemini sub-agent format
    README.md, LICENSE

The repository root is also an extension (gemini-extension.json + a `skills` link to
plugins/alembra/skills) for installs with --ref and for the extension gallery.
"""
from __future__ import annotations

import json
import re
import shutil
import sys
import tarfile
import zipfile
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
PLUGIN = ROOT / "plugins" / "alembra"
NAME = "alembra"
LEGACY_SKILL = "setup-mind-plus-plus"  # alias for vaults made as Mind++; Gemini users never had it
# Gemini CLI names of the read-only tools the agents use (Read, Glob, Grep in Claude).
GEMINI_TOOLS = ["read_file", "glob", "grep_search", "list_directory"]
ARCHIVES = [f"darwin.{NAME}.tar.gz", f"linux.{NAME}.tar.gz", f"win32.{NAME}.zip"]

PREAMBLE = """\
This is an Alembra agent running in Gemini CLI. Tool names below come from the original
definition: "Read" = read_file, "Glob" = glob, "Grep" = grep_search.
You are strictly READ-ONLY: never create, edit, move or delete files.

"""


def render_agent(md: Path) -> str:
    text = md.read_text(encoding="utf-8")
    end = text.find("\n---", 4)
    fm = yaml.safe_load(text[4:end])
    body = text[end + 4 :].lstrip("\n")
    # Gemini's sub-agent schema is strict: only these keys, tools as a list, and no
    # Claude model aliases (haiku/sonnet), so the agent inherits the session model.
    header = {
        "name": fm["name"],
        "description": " ".join(str(fm["description"]).split()),
        "tools": GEMINI_TOOLS,
    }
    front = yaml.safe_dump(header, sort_keys=False, allow_unicode=True, width=10_000)
    return f"---\n{front}---\n\n{PREAMBLE}{body}"


def check_agents(folder: Path) -> None:
    """Mirror Gemini CLI's strict sub-agent schema, which skips an agent that fails it."""
    problems = []
    for md in sorted(folder.glob("*.md")):
        text = md.read_text(encoding="utf-8")
        fm = yaml.safe_load(text[4 : text.find("\n---", 4)])
        if set(fm) - {"name", "description", "tools"}:
            problems.append(f"{md.name}: keys {sorted(set(fm))}")
        if not re.fullmatch(r"[a-z0-9_-]+", str(fm.get("name", ""))):
            problems.append(f"{md.name}: name '{fm.get('name')}' is not a valid slug")
        if not isinstance(fm.get("tools"), list) or set(fm["tools"]) - set(GEMINI_TOOLS):
            problems.append(f"{md.name}: tools {fm.get('tools')}")
    if problems:
        sys.exit("Gemini sub-agents would not load:\n  " + "\n  ".join(problems))


def build(out: Path) -> dict:
    if out.exists() and any(out.iterdir()):
        sys.exit(f"{out} is not empty")
    out.mkdir(parents=True, exist_ok=True)

    manifest = json.loads((ROOT / "gemini-extension.json").read_text(encoding="utf-8"))
    (out / "gemini-extension.json").write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    context = out / manifest["contextFileName"]
    context.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(ROOT / manifest["contextFileName"], context)

    shutil.copytree(
        PLUGIN / "skills",
        out / "skills",
        ignore=lambda d, names: [n for n in names if n == LEGACY_SKILL],
    )
    (out / "agents").mkdir()
    for md in sorted((PLUGIN / "agents").glob("*.md")):
        (out / "agents" / md.name).write_text(render_agent(md), encoding="utf-8")

    check_agents(out / "agents")
    shutil.copy2(PLUGIN / "README.md", out / "README.md")
    shutil.copy2(ROOT / "LICENSE", out / "LICENSE")
    return manifest


def archive(src: Path, dest_dir: Path) -> list[Path]:
    dest_dir.mkdir(parents=True, exist_ok=True)
    files = sorted(p for p in src.rglob("*") if p.is_file())
    written = []
    for name in ARCHIVES:
        target = dest_dir / name
        if name.endswith(".zip"):
            with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as z:
                for f in files:
                    z.write(f, f.relative_to(src).as_posix())
        else:
            with tarfile.open(target, "w:gz") as t:
                for f in files:
                    t.add(f, f.relative_to(src).as_posix())
        written.append(target)
    return written


def main() -> None:
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if len(args) != 1:
        sys.exit(__doc__)
    out = Path(args[0]).resolve()
    manifest = build(out / NAME if "--archives" in sys.argv else out)
    if "--archives" in sys.argv:
        for f in archive(out / NAME, out):
            print(f"wrote {f}")
    print(f"Built Gemini CLI extension {manifest['name']} {manifest['version']}")


if __name__ == "__main__":
    main()

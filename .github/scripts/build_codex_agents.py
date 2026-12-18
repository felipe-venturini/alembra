#!/usr/bin/env python3
"""Generate Codex custom agents (TOML) from the Claude-format agents in plugins/alembra/agents/*.md.

    python3 .github/scripts/build_codex_agents.py          # write integrations/codex/agents/
    python3 .github/scripts/build_codex_agents.py --check  # fail if out of date (CI)

plugins/alembra/agents/*.md stays the single source of truth; never edit the generated TOML by hand.
Codex custom agents: https://developers.openai.com/codex/subagents
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "plugins" / "alembra" / "agents"
OUT = ROOT / "integrations" / "codex" / "agents"

PREAMBLE = """\
This is a Alembra agent running in Codex. Tool names below come from the original
definition: "Read" = read a file, "Glob" = list files by pattern, "Grep" = search file
contents — use read-only shell commands (cat, ls, find, rg/grep) for them.
You are strictly READ-ONLY: never create, edit, move or delete files.

"""


def toml_str(value: str) -> str:
    """Multiline literal string when safe, else a JSON-escaped basic string (valid TOML)."""
    if "'''" not in value:
        return "'''\n" + value + "'''"
    return json.dumps(value, ensure_ascii=False)


def render(md: Path) -> tuple[str, str]:
    text = md.read_text(encoding="utf-8")
    end = text.find("\n---", 4)
    fm = yaml.safe_load(text[4:end])
    body = text[end + 4 :].lstrip("\n")
    name = fm["name"]
    description = " ".join(str(fm["description"]).split())
    out = (
        "# GENERATED from plugins/alembra/agents/{src} by .github/scripts/build_codex_agents.py — do not edit.\n"
        "name = {name}\n"
        "description = {desc}\n"
        "developer_instructions = {instr}\n"
    ).format(
        src=md.name,
        name=json.dumps(name),
        desc=json.dumps(description, ensure_ascii=False),
        instr=toml_str(PREAMBLE + body),
    )
    return f"{md.stem}.toml", out


def main() -> int:
    check = "--check" in sys.argv
    expected = dict(render(p) for p in sorted(SRC.glob("*.md")))
    existing = {p.name for p in OUT.glob("*.toml")} if OUT.exists() else set()
    stale = sorted(
        n for n, c in expected.items()
        if not (OUT / n).exists() or (OUT / n).read_text(encoding="utf-8") != c
    ) + sorted(existing - expected.keys())
    if check:
        if stale:
            print("✗ Codex agents out of date — run: python3 .github/scripts/build_codex_agents.py")
            for n in stale:
                print(f"  - integrations/codex/agents/{n}")
            return 1
        print(f"✓ {len(expected)} Codex agents in sync with agents/")
        return 0
    OUT.mkdir(parents=True, exist_ok=True)
    for n in existing - expected.keys():
        (OUT / n).unlink()
    for n, c in expected.items():
        (OUT / n).write_text(c, encoding="utf-8")
    print(f"wrote {len(expected)} agents to {OUT.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

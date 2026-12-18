#!/usr/bin/env python3
"""Build the tree published on the `release/directory` branch.

The Claude directory listing was created (as Mind++) with the plugin at the
repository root, and its settings can only change the tracked branch, not the
path. So the release workflow publishes `plugins/alembra/` as the root of the
`release/directory` branch, and the listing tracks that branch.

The listing's plugin id stays `mind-plus-plus`, so people who installed it from
the directory keep getting updates. The name they see is `displayName`.

Usage: build_directory_tree.py OUT_DIR   (OUT_DIR must be empty or not exist,
apart from a .git entry)
"""
import json
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "plugins" / "alembra"
DIRECTORY_ID = "mind-plus-plus"
ITEMS = [".claude-plugin", "skills", "agents", "README.md"]


def main() -> None:
    out = Path(sys.argv[1]).resolve()
    out.mkdir(parents=True, exist_ok=True)
    leftovers = [p.name for p in out.iterdir() if p.name != ".git"]
    if leftovers:
        sys.exit(f"{out} is not empty: {leftovers}")
    for item in ITEMS:
        src = SRC / item
        if src.is_dir():
            shutil.copytree(src, out / item)
        else:
            shutil.copy2(src, out / item)

    manifest_path = out / ".claude-plugin" / "plugin.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    manifest["name"] = DIRECTORY_ID
    manifest_path.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    # Fully-qualified slash commands use the plugin id as namespace.
    for skill in (out / "skills").glob("*/SKILL.md"):
        text = skill.read_text(encoding="utf-8")
        new = text.replace("/alembra:", f"/{DIRECTORY_ID}:")
        if new != text:
            skill.write_text(new, encoding="utf-8")

    print(f"Built {out} ({DIRECTORY_ID} {manifest['version']})")


if __name__ == "__main__":
    main()

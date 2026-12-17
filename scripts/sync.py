#!/usr/bin/env python3
"""Refresh the parts of both books that are copied or generated from the Drift source.

Usage: scripts/sync.py /path/to/drift

Updates:
  * the hooks guide, MPRIS guide and changelog (copied from the Drift repo)
  * the default key tables (generated from src/config/keys.rs)
"""
import re
import sys
from pathlib import Path

if len(sys.argv) != 2:
    sys.exit(__doc__)

drift = Path(sys.argv[1])
root = Path(__file__).resolve().parent.parent
dev = root / "developer-guide" / "src"
usr = root / "user-guide" / "src"

for needed in ("src/config/keys.rs", "docs/hooks.md", "docs/mpris.md", "CHANGELOG.md"):
    if not (drift / needed).exists():
        sys.exit(f"{drift / needed} not found; is that a Drift checkout?")


def demote(text: str) -> str:
    return re.sub(r"^(#{2,6}) ", lambda m: m.group(1)[1:] + " ", text, flags=re.M)


def write(path: Path, text: str) -> None:
    old = path.read_text() if path.exists() else None
    if old != text:
        path.write_text(text)
        print("updated", path.relative_to(root))
    else:
        print("unchanged", path.relative_to(root))


hooks = demote((drift / "docs/hooks.md").read_text())
mpris = demote((drift / "docs/mpris.md").read_text())
mpris_user = mpris.replace("(#lyrics)", "(lyrics-cover.md)")
mpris_dev = mpris.replace("(#lyrics)", "(../user-guide/lyrics-cover.html)")

write(dev / "appendix-07-hooks.md", hooks)
write(dev / "appendix-08-mpris.md", mpris_dev)
write(dev / "appendix-10-changelog.md", (drift / "CHANGELOG.md").read_text())
write(usr / "ref-hooks.md", hooks)
write(usr / "ref-mpris.md", mpris_user)

keys_rs = (drift / "src/config/keys.rs").read_text()
defaults = re.search(r"const DEFAULTS.*?\];", keys_rs, re.S).group(0)
rows = re.findall(r'\("(\w+)",\s*Action::(\w+),\s*&\[(.*?)\]\)', defaults, re.S)
needs_block = re.search(r"fn needs_row.*?matches!\(\s*self,(.*?)\)\s*\}", keys_rs, re.S)
needs = set(re.findall(r"Action::(\w+)", needs_block.group(1))) if needs_block else set()


def keys_of(raw: str) -> str:
    return " ".join(f"`{k}`" for k in re.findall(r'"([^"]*)"', raw))


dev_table = ["| Config name | `Action` | Default keys | Needs a row |", "| --- | --- | --- | :---: |"]
usr_table = ["| Name | Default keys |", "| --- | --- |"]
for name, action, raw in rows:
    dev_table.append(f"| `{name}` | `{action}` | {keys_of(raw)} | {'yes' if action in needs else ''} |")
    usr_table.append(f"| `{name}` | {keys_of(raw)} |")


def replace_table(path: Path, header_start: str, table: list[str], after: str | None = None) -> None:
    text = path.read_text()
    start = text.index(header_start)
    end = text.index("\n\n", start)
    text = text[:start] + "\n".join(table) + text[end:]
    if after:
        text = re.sub(r"There are \d+ actions\.", f"There are {len(rows)} actions.", text)
    write(path, text)


replace_table(dev / "appendix-02-keys.md", "| Config name |", dev_table, after="count")
replace_table(usr / "ref-keys.md", "| Name | Default keys |", usr_table)
print(f"{len(rows)} actions found")

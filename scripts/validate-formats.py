#!/usr/bin/env python3
"""Check every format pack in ../formats. Prints OK or the problems per pack. Stdlib only."""
import re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "formats"
REQUIRED = ["key", "template", "guide"]
PATH_FIELDS = ["template", "guide", "voice", "samples"]


def read_card(path):
    text = path.read_text(encoding="utf-8")
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not m:
        return None
    card = {}
    for line in m.group(1).splitlines():
        if ":" in line and not line.startswith(" "):
            k, v = line.split(":", 1)
            card[k.strip()] = v.strip().strip('"')
    return card


def check(pack):
    errors = []
    fm = pack / "format.md"
    if not fm.exists():
        return ["missing format.md"]
    card = read_card(fm)
    if card is None:
        return ["format.md has no YAML block at the top"]
    for f in REQUIRED:
        if not card.get(f):
            errors.append(f"missing field: {f}")
    if card.get("key") and card["key"] != pack.name:
        errors.append(f"key '{card['key']}' does not match folder '{pack.name}'")
    for f in PATH_FIELDS:
        v = card.get(f)
        if v and not (pack / v).exists():
            errors.append(f"{f}: file not found: {v}")
    return errors


def main():
    packs = sorted(p for p in ROOT.iterdir() if p.is_dir()) if ROOT.is_dir() else []
    if not packs:
        print("No format packs installed in", ROOT, "(unzip a pack there to add a format)")
        return 0
    bad = 0
    keys = {}
    for p in packs:
        errs = check(p)
        card = read_card(p / "format.md") if (p / "format.md").exists() else None
        if card and card.get("key"):
            if card["key"] in keys:
                errs.append(f"duplicate key, also in {keys[card['key']]}")
            keys[card["key"]] = p.name
        print(("OK   " if not errs else "FAIL ") + p.name)
        for e in errs:
            print("     -", e)
        bad += bool(errs)
    return 1 if bad else 0


sys.exit(main())

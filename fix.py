#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
auto_replace.py — One-shot replacement of Ƭᴀɴᴠɪʀ → Ƭᴀɴᴠɪʀ in all project files.
Creates .bak backups. Safe to re-run (skips if already done).
"""

from pathlib import Path
import shutil
import sys

OLD = "Ƭᴀɴᴠɪʀ"          # 4 unicode small-caps chars
NEW = "Ƭᴀɴᴠɪʀ"        # 6 unicode small-caps chars

EXTS       = {".py", ".json", ".html", ".js", ".css", ".txt", ".md", ".sh"}
SKIP_DIRS  = {".git", "__pycache__", "node_modules", "venv", ".venv", "backup", "backups"}
SKIP_FILES = {"auto_replace.py"}

def main():
    root = Path.cwd()
    modified, skipped = [], []
    total_hits = 0

    for path in sorted(root.rglob("*")):
        if not path.is_file():
            continue
        if any(part in SKIP_DIRS for part in path.parts):
            continue
        if path.name in SKIP_FILES:
            continue
        if path.suffix.lower() not in EXTS:
            continue

        try:
            text = path.read_text(encoding="utf-8")
        except (UnicodeDecodeError, PermissionError):
            skipped.append((path, "not UTF-8 / permission denied"))
            continue

        if OLD not in text:
            continue

        hits = text.count(OLD)
        total_hits += hits

        bak = path.with_suffix(path.suffix + ".bak")
        if not bak.exists():
            shutil.copy2(path, bak)

        path.write_text(text.replace(OLD, NEW), encoding="utf-8")
        modified.append((path, hits))
        print(f"✅ {path.relative_to(root)}  ({hits} × replaced)")

    print()
    if modified:
        print(f"🎯 DONE — {total_hits} occurrence(s) of '{OLD}' → '{NEW}'")
        print(f"   Files changed : {len(modified)}")
        print(f"   Backups       : *.bak  (delete when happy)")
    else:
        print(f"ℹ️  No occurrences of '{OLD}' found. Nothing to do.")

    if skipped:
        print(f"\n⚠️  Skipped {len(skipped)} file(s):")
        for p, r in skipped:
            print(f"   - {p.relative_to(root)}: {r}")

if __name__ == "__main__":
    main()
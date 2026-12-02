#!/usr/bin/env python3
"""SessionStart hook: prints a short foundations note that Claude sees as context.

Silent unless foundations is set up (~/.claude/foundations exists). Never fails the session.
"""
import datetime as dt
import re
import sys
from pathlib import Path

HOME = Path.home()
FD = HOME / ".claude" / "foundations"
CLAUDE_MD = HOME / ".claude" / "CLAUDE.md"


def days_since(name):
    p = FD / name
    try:
        d = dt.date.fromisoformat(p.read_text().strip()[:10])
        return (dt.date.today() - d).days
    except Exception:
        return None


def main():
    if not FD.is_dir():
        return
    notes = []
    try:
        text = CLAUDE_MD.read_text()
        m = re.search(r"foundations:learned-rules:start -->(.*?)<!-- foundations:learned-rules:end",
                      text, re.S)
        if m:
            n = len(re.findall(r"^\s*-\s*\*\*L\d+", m.group(1), re.M)) or \
                len(re.findall(r"^\s*-\s*L\d+", m.group(1), re.M))
            notes.append(f"{n} learned rule(s) active in ~/.claude/CLAUDE.md.")
    except OSError:
        pass
    try:
        rows = [l for l in (FD / "corrections.md").read_text().splitlines()
                if l.startswith("| C") and "| open |" in l]
        if rows:
            notes.append(f"{len(rows)} open correction(s) in ~/.claude/foundations/corrections.md;"
                         " avoid those patterns.")
    except OSError:
        pass
    imp, swp = days_since("last-improve"), days_since("last-sweep")
    if imp is None or imp >= 7:
        notes.append("The weekly improve review is due. Mention it once, briefly, at a natural pause.")
    if swp is None or swp >= 30:
        notes.append("The monthly sweep is due. Mention it once, briefly, at a natural pause.")
    if notes:
        print("Foundations: " + " ".join(notes))


if __name__ == "__main__":
    try:
        main()
    except Exception:
        pass
    sys.exit(0)

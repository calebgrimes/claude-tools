#!/usr/bin/env python3
"""Stop hook: if the project opted in, run its ./bin/verify.sh before Claude finishes.

Opt-in per project: the hook does nothing unless the project's full folder path is a line in
~/.claude/foundations/verify-projects.txt. That list lives in the user's own Claude folder, so a
downloaded project cannot add itself. Without a listed path, no project script ever runs.
Observe mode (default): run the check and log the result to
~/.claude/foundations/verify-log.md. Claude is never blocked.
Enforce mode: create ~/.claude/foundations/verify-enforce (or .claude/verify-enforce in the
project). A failing check then sends the failure back to Claude to fix (exit 2). After 3
rounds in a row it tells Claude to stop and ask the user. Loop guard: stop_hook_active.
"""
import datetime as dt
import json
import os
import subprocess
import sys
from pathlib import Path

FD = Path.home() / ".claude" / "foundations"


def main():
    try:
        data = json.load(sys.stdin)
    except Exception:
        data = {}
    cwd = Path(data.get("cwd") or os.getcwd())
    check = cwd / "bin" / "verify.sh"
    trusted = FD / "verify-projects.txt"
    listed = {l.strip() for l in trusted.read_text().splitlines() if l.strip()} if trusted.is_file() else set()
    if str(cwd.resolve()) not in {str(Path(l).expanduser().resolve()) for l in listed} or not check.is_file():
        return 0
    enforce = (FD / "verify-enforce").exists() or (cwd / ".claude" / "verify-enforce").exists()
    count_file = FD / ".verify-rounds"
    rounds = int(count_file.read_text() or 0) if count_file.exists() else 0
    if not data.get("stop_hook_active"):
        rounds = 0
    try:
        r = subprocess.run(["sh", str(check)], cwd=cwd, capture_output=True, text=True, timeout=100)
        ok, out = r.returncode == 0, (r.stdout + r.stderr)
    except subprocess.TimeoutExpired:
        ok, out = False, "verify.sh timed out after 100 seconds"
    stamp = dt.datetime.now().strftime("%Y-%m-%d %H:%M")
    fails = [l for l in out.splitlines() if l.strip()][-15:]
    with (FD / "verify-log.md").open("a") as f:
        f.write(f"- {stamp} {cwd.name}: {'pass' if ok else 'FAIL'}"
                f"{' (enforce)' if enforce else ' (observe)'}\n")
    if ok or not enforce:
        count_file.write_text("0")
        return 0
    rounds += 1
    count_file.write_text(str(rounds))
    if rounds > 3:
        count_file.write_text("0")
        print("verify.sh still fails after 3 tries. Stop, tell the user what fails, and ask how "
              "to proceed.", file=sys.stderr)
        return 2
    print("bin/verify.sh failed. Fix this before finishing:\n" + "\n".join(fails), file=sys.stderr)
    return 2


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception:
        sys.exit(0)

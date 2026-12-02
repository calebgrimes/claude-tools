#!/usr/bin/env python3
"""sweep: find and tidy clutter around Claude Code work, safely.

Files are not deleted on apply. They are moved to a quarantine folder with a
restore script. Apply deletes a merged branch (git branch -D) and writes its
restore line. `purge` deletes quarantine older than N days.

Commands:
  scan   [--root DIR ...] [--json]     list items labeled SAFE / ASK / KEEP
  apply  --safe | --ids ID,ID [--limit N]   quarantine items from the last scan
  restore STAMP                        put a quarantine batch back
  purge  --older-than-days N           delete quarantine batches older than N days
  keep   PATH                          never touch PATH again
  status                               show quarantine batches and last scan

Standard library only. Works on macOS, Linux and WSL.
"""
import shlex, argparse
import datetime as dt
import fnmatch
import json
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

HOME = Path(os.environ.get("SWEEP_HOME", Path.home()))
STATE = HOME / ".sweep"
QUAR = STATE / "quarantine"
KEEPFILE = STATE / "keep.txt"
LASTSCAN = STATE / "last-scan.json"
CLAUDE = HOME / ".claude"

JUNK_NAMES = {".DS_Store", "Thumbs.db", "desktop.ini"}
JUNK_DIRS = {"__pycache__", ".pytest_cache", ".mypy_cache", ".ruff_cache"}
JUNK_GLOBS = ["*.pyc", "*.tmp", "*~", "*.swp", "*.orig", "*.rej"]
SKIP_DIRS = {".git", "node_modules", ".venv", "venv", ".sweep", "Library"}

# Claude config that sweep must never touch.
PROTECTED = [
    "settings.json", "settings.local.json", "CLAUDE.md", "skills", "hooks",
    "plugins", "agents", "commands", "rules", "output-styles", "foundations",
    "keybindings.json", "projects/*/memory",
]

DAY = 86400


def now():
    return time.time()


def age_days(p):
    try:
        return (now() - p.stat().st_mtime) / DAY
    except OSError:
        return 0


def load_keep():
    keep = set()
    if KEEPFILE.exists():
        for line in KEEPFILE.read_text().splitlines():
            line = line.strip()
            if line and not line.startswith("#"):
                keep.add(str(Path(line).expanduser().resolve()))
    return keep


def is_protected(p):
    p = Path(p).resolve()
    try:
        rel = p.relative_to(CLAUDE.resolve())
    except ValueError:
        return False
    rels = str(rel)
    for pat in PROTECTED:
        if rels == pat or rels.startswith(pat + os.sep) or fnmatch.fnmatch(rels, pat) \
                or fnmatch.fnmatch(rels, pat + "/*"):
            return True
    return False


def is_kept(p, keep):
    p = Path(p).resolve()
    s = str(p)
    for k in keep:
        if s == k or s.startswith(k + os.sep):
            return True
    for parent in [p] + list(p.parents):
        if (parent / ".sweepkeep").exists():
            return True
    return False


def item(kind, path, label, why, size=0):
    return {"kind": kind, "path": str(path), "label": label, "why": why, "size": size}


def du(p):
    p = Path(p)
    if p.is_file() or p.is_symlink():
        try:
            return p.lstat().st_size
        except OSError:
            return 0
    total = 0
    for root, _, files in os.walk(p):
        for f in files:
            try:
                total += os.lstat(os.path.join(root, f)).st_size
            except OSError:
                pass
    return total


def scan_junk(root):
    out = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for d in list(dirnames):
            if d in JUNK_DIRS:
                p = Path(dirpath) / d
                out.append(item("junk", p, "SAFE", "cache folder, rebuilt automatically", du(p)))
                dirnames.remove(d)
        for f in filenames:
            if f in JUNK_NAMES or any(fnmatch.fnmatch(f, g) for g in JUNK_GLOBS):
                p = Path(dirpath) / f
                out.append(item("junk", p, "SAFE", "system or editor leftover", du(p)))
    return out


def git(args, cwd):
    try:
        r = subprocess.run(["git"] + args, cwd=cwd, capture_output=True, text=True, timeout=20)
        return r.stdout if r.returncode == 0 else ""
    except (OSError, subprocess.TimeoutExpired):
        return ""


def find_repos(root):
    repos = []
    for dirpath, dirnames, _ in os.walk(root):
        if ".git" in dirnames or (Path(dirpath) / ".git").is_file():
            repos.append(Path(dirpath))
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
    return repos


def scan_git(repo):
    out = []
    # Worktrees git already knows are gone or stale.
    for block in git(["worktree", "list", "--porcelain"], repo).split("\n\n"):
        if "prunable" in block:
            path = block.splitlines()[0].replace("worktree ", "")
            # ASK, not SAFE: a worktree folder can hold uncommitted work.
            it = item("worktree", path, "ASK",
                      f"git says this worktree is prunable ({repo.name})")
            it["repo"] = str(repo)
            out.append(it)
    # Local branches already merged into the main branch.
    main = "main" if git(["rev-parse", "--verify", "main"], repo) else "master"
    if git(["rev-parse", "--verify", main], repo):
        current = git(["branch", "--show-current"], repo).strip()
        for b in git(["branch", "--merged", main, "--format=%(refname:short)"], repo).split():
            if b not in (main, current, "master", "main", "develop"):
                sha = git(["rev-parse", b], repo).strip()
                out.append(item("branch", f"{repo}::{b}", "ASK",
                                f"merged into {main}, restore with: "
                                f"git branch {shlex.quote(b)} {shlex.quote(sha)}"))
    return out


def scan_claude():
    out = []
    if not CLAUDE.exists():
        return out
    for name, days, label in [("shell-snapshots", 14, "SAFE"), ("todos", 30, "SAFE"),
                              ("debug", 14, "SAFE")]:
        d = CLAUDE / name
        if d.is_dir():
            for p in d.iterdir():
                if age_days(p) > days:
                    out.append(item("claude-tmp", p, label,
                                    f"Claude Code scratch, older than {days} days", du(p)))
    proj = CLAUDE / "projects"
    if proj.is_dir():
        for p in proj.glob("*/*.jsonl"):
            if age_days(p) > 90:
                out.append(item("transcript", p, "ASK",
                                "session transcript older than 90 days (improve reads 7)", du(p)))
    return out


def do_scan(roots):
    keep = load_keep()
    found = []
    for r in roots:
        r = Path(r).expanduser()
        if not r.exists():
            continue
        found += scan_junk(r)
        for repo in find_repos(r):
            found += scan_git(repo)
    found += scan_claude()
    seen, items = set(), []
    for it in found:
        if it["path"] in seen:
            continue
        seen.add(it["path"])
        p = it["path"].split("::")[0]
        if is_protected(p):
            continue
        if is_kept(p, keep):
            it["label"], it["why"] = "KEEP", "on the keep list"
        items.append(it)
    order = {"SAFE": 0, "ASK": 1, "KEEP": 2}
    items.sort(key=lambda x: (order[x["label"]], x["kind"], x["path"]))
    for i, it in enumerate(items, 1):
        it["id"] = i
    STATE.mkdir(parents=True, exist_ok=True)
    LASTSCAN.write_text(json.dumps({"time": now(), "roots": [str(r) for r in roots],
                                    "items": items}, indent=1))
    return items


def human(n):
    for u in ["B", "KB", "MB", "GB"]:
        if n < 1024:
            return f"{n:.0f}{u}"
        n /= 1024
    return f"{n:.1f}TB"


def print_items(items):
    if not items:
        print("Nothing to sweep.")
        return
    for it in items:
        print(f"{it['id']:>4}  {it['label']:<4}  {it['kind']:<11} {human(it['size']):>7}  "
              f"{it['path']}\n            {it['why']}")
    counts = {l: sum(1 for i in items if i["label"] == l) for l in ("SAFE", "ASK", "KEEP")}
    total = sum(i["size"] for i in items if i["label"] == "SAFE")
    print(f"\nSAFE {counts['SAFE']} ({human(total)}), ASK {counts['ASK']}, KEEP {counts['KEEP']}")


def quarantine(items):
    stamp = dt.datetime.now().strftime("%Y%m%d-%H%M%S")
    batch = QUAR / stamp
    batch.mkdir(parents=True, exist_ok=True)
    restore = ["#!/bin/sh", "# Puts this sweep batch back. Run: sh restore.sh", "set -e"]
    done = []
    for it in items:
        if it["kind"] == "branch":
            repo, b = it["path"].split("::")
            sha = git(["rev-parse", b], repo).strip()
            if sha and subprocess.run(["git", "branch", "-D", b], cwd=repo,
                                      capture_output=True).returncode == 0:
                restore.append(f"git -C {shlex.quote(str(repo))} branch {shlex.quote(b)} {shlex.quote(sha)}")
                done.append(it)
            continue
        src = Path(it["path"])
        if not src.exists() or is_protected(src):
            continue
        rel = str(src.resolve()).lstrip(os.sep)
        dst = batch / "files" / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.move(str(src), str(dst))
        restore.append(f"mkdir -p {shlex.quote(str(src.parent))} && mv {shlex.quote(str(dst))} {shlex.quote(str(src))}")  # shlex.quote: a file name must never become a command
        done.append(it)
        if it["kind"] == "worktree" and it.get("repo"):
            git(["worktree", "prune"], it["repo"])
    (batch / "restore.sh").write_text("\n".join(restore) + "\n")
    (batch / "manifest.json").write_text(json.dumps(done, indent=1))
    return stamp, done


def cmd_apply(a):
    if not LASTSCAN.exists():
        sys.exit("Run scan first.")
    items = json.loads(LASTSCAN.read_text())["items"]
    if a.ids:
        want = {int(x) for x in a.ids.split(",") if x.strip()}
        pick = [i for i in items if i["id"] in want and i["label"] != "KEEP"]
    elif a.safe:
        pick = [i for i in items if i["label"] == "SAFE"]
    else:
        sys.exit("Say --safe or --ids.")
    if a.limit:
        pick = pick[: a.limit]
    stamp, done = quarantine(pick)
    print(f"Moved {len(done)} item(s) to quarantine {stamp}.")
    print(f"Undo: sh {QUAR / stamp / 'restore.sh'}")


def cmd_restore(a):
    script = QUAR / a.stamp / "restore.sh"
    if not script.exists():
        sys.exit(f"No batch {a.stamp}.")
    r = subprocess.run(["sh", str(script)])
    if r.returncode == 0:
        shutil.rmtree(QUAR / a.stamp)
        print(f"Restored {a.stamp}.")
    sys.exit(r.returncode)


def cmd_purge(a):
    if not QUAR.exists():
        print("Quarantine is empty.")
        return
    gone = 0
    for b in sorted(QUAR.iterdir()):
        if b.is_dir() and age_days(b) > a.older_than_days:
            shutil.rmtree(b)
            gone += 1
    print(f"Deleted {gone} batch(es) older than {a.older_than_days} days.")


def cmd_keep(a):
    STATE.mkdir(parents=True, exist_ok=True)
    p = str(Path(a.path).expanduser().resolve())
    with KEEPFILE.open("a") as f:
        f.write(p + "\n")
    print(f"Keeping {p}.")


def cmd_status(_):
    if LASTSCAN.exists():
        d = json.loads(LASTSCAN.read_text())
        when = dt.datetime.fromtimestamp(d["time"]).strftime("%Y-%m-%d %H:%M")
        print(f"Last scan {when}: {len(d['items'])} item(s).")
    else:
        print("No scan yet.")
    if QUAR.exists():
        for b in sorted(QUAR.iterdir()):
            if b.is_dir():
                n = len(json.loads((b / "manifest.json").read_text()))
                print(f"Quarantine {b.name}: {n} item(s), {age_days(b):.0f} days old, "
                      f"{human(du(b))}")


def main(argv=None):
    ap = argparse.ArgumentParser(description="Tidy clutter safely.")
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("scan")
    s.add_argument("--root", action="append")
    s.add_argument("--json", action="store_true")
    p = sub.add_parser("apply")
    p.add_argument("--safe", action="store_true")
    p.add_argument("--ids")
    p.add_argument("--limit", type=int)
    r = sub.add_parser("restore")
    r.add_argument("stamp")
    g = sub.add_parser("purge")
    g.add_argument("--older-than-days", type=int, default=14)
    k = sub.add_parser("keep")
    k.add_argument("path")
    sub.add_parser("status")
    a = ap.parse_args(argv)
    if a.cmd == "scan":
        roots = a.root or [str(Path.cwd())]
        items = do_scan(roots)
        print(json.dumps(items, indent=1) if a.json else "", end="")
        if not a.json:
            print_items(items)
    else:
        {"apply": cmd_apply, "restore": cmd_restore, "purge": cmd_purge,
         "keep": cmd_keep, "status": cmd_status}[a.cmd](a)


if __name__ == "__main__":
    main()

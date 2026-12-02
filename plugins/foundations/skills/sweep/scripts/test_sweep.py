#!/usr/bin/env python3
"""Self-test for sweep.py. Run: python3 test_sweep.py  (uses a temp HOME, touches nothing real)."""
import importlib.util
import os
import subprocess
import sys
import tempfile
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load(home):
    os.environ["SWEEP_HOME"] = str(home)
    spec = importlib.util.spec_from_file_location("sweep", HERE / "sweep.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def main():
    with tempfile.TemporaryDirectory() as t:
        home = Path(t)
        work = home / "work"
        (work / "proj" / "__pycache__").mkdir(parents=True)
        (work / "proj" / "__pycache__" / "a.pyc").write_text("x")
        (work / "proj" / ".DS_Store").write_text("x")
        (work / "proj" / "main.py").write_text("print(1)")
        (work / "kept").mkdir()
        (work / "kept" / ".sweepkeep").write_text("")
        (work / "kept" / "old.tmp").write_text("x")
        claude = home / ".claude"
        (claude / "skills" / "x").mkdir(parents=True)
        (claude / "skills" / "x" / "junk.tmp").write_text("x")  # protected
        (claude / "shell-snapshots").mkdir()
        snap = claude / "shell-snapshots" / "s1.sh"
        snap.write_text("x")
        old = time.time() - 40 * 86400
        os.utime(snap, (old, old))

        sw = load(home)
        items = sw.do_scan([str(work)])
        paths = {i["path"]: i["label"] for i in items}
        assert paths[str(work / "proj" / "__pycache__")] == "SAFE"
        assert paths[str(work / "proj" / ".DS_Store")] == "SAFE"
        assert paths[str(work / "kept" / "old.tmp")] == "KEEP"
        assert str(work / "proj" / "main.py") not in paths
        assert not any("skills" in p for p in paths), "protected path listed"
        assert paths[str(snap)] == "SAFE"

        stamp, done = sw.quarantine([i for i in items if i["label"] == "SAFE"])
        assert not (work / "proj" / ".DS_Store").exists()
        assert (work / "proj" / "main.py").exists()
        assert (claude / "skills" / "x" / "junk.tmp").exists()
        r = subprocess.run(["sh", str(home / ".sweep" / "quarantine" / stamp / "restore.sh")])
        assert r.returncode == 0
        assert (work / "proj" / ".DS_Store").exists(), "restore failed"

        # Git: a prunable worktree is ASK, and a branch name is quoted in the restore hint.
        repo = home / "repo"
        repo.mkdir()
        g = ["git", "-c", "user.name=t", "-c", "user.email=t@t", "-C", str(repo)]
        subprocess.run(g + ["init", "-q", "-b", "main"], check=True)
        (repo / "f").write_text("x")
        subprocess.run(g + ["add", "f"], check=True)
        subprocess.run(g + ["commit", "-q", "-m", "x"], check=True)
        subprocess.run(g + ["branch", "x;echo"], check=True)
        wt = home / "wt"
        subprocess.run(g + ["worktree", "add", "-q", "--detach", str(wt)], check=True)
        subprocess.run(["rm", "-rf", str(wt)], check=True)  # folder gone: git now says prunable
        gitems = {i["kind"]: i for i in sw.do_scan([str(repo)]) if i["kind"] in ("worktree", "branch")}
        assert gitems["worktree"]["label"] == "ASK", gitems["worktree"]
        assert gitems["worktree"]["repo"] == str(repo)
        assert "'x;echo'" in gitems["branch"]["why"], gitems["branch"]["why"]
    print("sweep tests passed")


if __name__ == "__main__":
    sys.exit(main())

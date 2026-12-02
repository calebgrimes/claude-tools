---
name: sweep
description: Monthly clean-up of clutter around Claude Code work (cache folders, editor leftovers, prunable git worktrees, merged branches, old Claude scratch files), done safely. Files are not deleted on apply; they go to a quarantine folder with a restore script. A merged branch that the user names is deleted, with a restore line. Use when the user says "run sweep", "clean up", "tidy my computer" or when the session-start note says sweep is due.
argument-hint: "[folder to scan]"
---

# Sweep

Clutter slows Claude down and hides real work. Sweep finds it, labels it, and moves it to quarantine only with the user's say-so. Rules of the road:

- **SAFE**: rebuilt automatically or known leftovers. Quarantined on one yes for the whole group. The full SAFE list:
  - cache folders: `__pycache__`, `.pytest_cache`, `.mypy_cache`, `.ruff_cache`
  - system files: `.DS_Store`, `Thumbs.db`, `desktop.ini`
  - leftover files: `*.pyc`, `*.tmp`, `*~`, `*.swp`, `*.orig`, `*.rej` (a `*.swp` or `*.tmp` file can belong to an editor that is open; tell the user to close their editors first)
  - Claude Code scratch under `~/.claude`: `shell-snapshots` and `debug` items older than 14 days, `todos` items older than 30 days
- **ASK**: probably clutter but worth a look (prunable git worktrees, merged branches, transcripts older than 90 days). A worktree folder can hold work that is not committed; check it with the user before they name it. Quarantined only by ID after the user names them. A merged branch is deleted with `git branch -D`; the batch's `restore.sh` holds the line that brings it back. Tell the user this before they name a branch.
- **KEEP**: on the keep list or inside a folder with a `.sweepkeep` file. Never touched.
- Claude's own setup (`settings.json`, `CLAUDE.md`, skills, hooks, plugins, agents, commands, rules, memory, foundations) is never listed.

The script: `python3 "${CLAUDE_PLUGIN_ROOT}/skills/sweep/scripts/sweep.py"` (call it SWEEP below).

## Steps

1. **Scan.** Ask which folders hold their work (default: the current folder; suggest their main work folder). Run `SWEEP scan --root <folder>` (repeat `--root` for more). Nothing changes yet.
2. **Explain** the result in plain words: how many SAFE items and how much space, then each ASK item in one line with why. Never paste the whole list if it is long; group by kind.
3. **Test first.** On their yes to SAFE, run `SWEEP apply --safe --limit 1`, show what moved and the undo line, then run `SWEEP apply --safe` for the rest.
4. **ASK items.** Only the IDs the user names: `SWEEP apply --ids 4,7`. For a worktree, apply moves its folder to quarantine and runs `git worktree prune` in its repo. Restore puts the folder back, but not git's record of the worktree.
5. **Keep list.** If they say "never touch that", run `SWEEP keep <path>`.
6. **Report**: what moved, the quarantine name, and how to undo: `SWEEP restore <stamp>`.
7. **Purge**: quarantine older than 14 days can be deleted with `SWEEP purge --older-than-days 14`. Ask first. Purge and the branch delete in step 4 are the only steps that delete anything. Purge cannot be undone.
8. Write today's date to `~/.claude/foundations/last-sweep` and log the run in `~/.claude/foundations/changelog.md`.

## Check it works

`python3 "${CLAUDE_PLUGIN_ROOT}/skills/sweep/scripts/test_sweep.py"` runs a self-test in a temporary folder.

## Never

- Use `rm` for sweep items. Move to quarantine.
- Sweep a folder the user did not name, or anything under `~/.claude` except the scratch folders the script lists.
- Schedule sweep to run by itself. Suggest the monthly reminder from the session-start hook instead.

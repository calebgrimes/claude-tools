# foundations

A self-improving, self-cleaning base setup for Claude Code. It gives Claude a short personal CLAUDE.md, a way to learn from your corrections, a weekly review that proposes small rule changes (you approve each one), a way to fix the instruction behind a bug, and a safe monthly clean-up.

Built from patterns that work in daily use, and from Anthropic's own guidance: keep CLAUDE.md short, add rules from real evidence, test before trusting, and never delete what you can quarantine.

## Install (Claude Code)

```
claude plugin marketplace add ~/business-launch
claude plugin install foundations@business-launch
```

Then open Claude Code and say: **run onboard**.

## The skills

| Skill | What it does | When |
|---|---|---|
| onboard | Interviews you, then (each with a backup first and only on your yes) can rewrite `~/.claude/CLAUDE.md`, create `~/.claude/rules/`, and merge a permissions preset into `~/.claude/settings.json`. Creates the foundations files, suggests official plugins | Once |
| log-correction | Saves a correction as a pattern so the mistake stops repeating | "log that correction" |
| bug-trace | Fixes a bug and the instruction that allowed it, with a failing check first | "trace this bug" |
| improve | Reads your last 7 days of sessions and proposes up to 8 rule changes, each with evidence | Weekly, "run improve" |
| sweep | Finds clutter, labels it SAFE / ASK / KEEP, moves it to quarantine with an undo script. SAFE: cache folders (`__pycache__`, `.pytest_cache`, `.mypy_cache`, `.ruff_cache`), `.DS_Store`, `Thumbs.db`, `desktop.ini`, `*.pyc`, `*.tmp`, `*~`, `*.swp`, `*.orig`, `*.rej`, and old Claude Code scratch files. ASK: prunable worktrees, merged branches, transcripts older than 90 days | Monthly, "run sweep" |

## Hooks (on automatically)

- **Session start:** reads 4 files (`~/.claude/CLAUDE.md`, and `corrections.md`, `last-improve`, `last-sweep` in `~/.claude/foundations/`) and gives Claude a one-line note: how many learned rules are active, how many corrections are open, if improve is due (7 days or more), and if sweep is due (30 days or more). It only reads files and writes nothing. Silent until you run onboard.
- **Stop check:** does nothing unless you list the project's full folder path, one per line, in `~/.claude/foundations/verify-projects.txt`. A project you download cannot add itself to that list. For a listed project that has `bin/verify.sh`, the hook runs `sh bin/verify.sh` (up to 100 seconds) each time Claude finishes, and logs pass or fail to `~/.claude/foundations/verify-log.md`. It runs that script without asking, so list only projects you made or trust, and read their `bin/verify.sh` first. It only blocks Claude if you turn on enforce mode by creating `~/.claude/foundations/verify-enforce`, or `.claude/verify-enforce` inside the project.

No hook or script sends data over the network or needs a password or key.

## Where things live

- `~/.claude/CLAUDE.md`: your instructions, with a learned-rules block (max 20) that only improve edits, with your yes.
- `~/.claude/foundations/`: corrections, rules ledger, changelog, last run dates, backups, improve reports.
- `~/.sweep/`: last scan, keep list, quarantine. Quarantine older than 14 days can be purged on your yes.

## Official plugins it recommends

`skill-creator` (build and test new skills), `claude-md-management` (tidy CLAUDE.md), `hookify` (turn a repeat mistake into a hook). Onboard installs them only if you say yes.

## What it will never do

- Edit your CLAUDE.md, settings or rules without showing the change and getting your yes.
- Delete files on a sweep. Files go to quarantine. Two exceptions, both only on your yes: `purge` deletes old quarantine, and a merged git branch that you name is deleted, with a restore line saved in the quarantine batch.
- Save passwords, keys or private details in any log.

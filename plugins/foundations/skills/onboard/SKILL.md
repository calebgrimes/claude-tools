---
name: onboard
description: Set up a clean, self-improving Claude Code foundation. Interviews the user about how they work, writes a lean global instructions file with a capped learned-rules block, creates the feedback files, suggests a permissions preset, and recommends Anthropic's official helper plugins. Use when someone says "set up my Claude", "onboard me", "clean up my Claude setup" or "start foundations".
---

# Onboard: a self-improving Claude Code setup

## The idea in one paragraph

Claude gets better for you when your corrections turn into written rules, the rules stay few and sharp, and old clutter gets cleaned out. This plugin gives you the three loops that do that: **capture** (log-correction, bug-trace), **review** (improve, weekly), and **clean** (sweep, monthly). Everything that changes your instructions waits for your yes.

## Steps

1. **Look before changing anything.** Read (do not edit) `~/.claude/CLAUDE.md`, `~/.claude/settings.json`, `~/.claude/rules/` if present, and the current project's `CLAUDE.md` and `.claude/` folder. Summarize in five lines what exists: length, duplicates, contradictions, stale bits.
2. **Back up first.** Before any edit, copy each file you will change to `~/.claude/foundations/backup/<date>/`. Tell the user where.
3. **Interview (two or three questions per turn, voice-friendly):**
   - What do you use Claude for most? (work, school, a business, coding, writing)
   - How do you like answers: short or detailed, bullets or prose, ask first or just do it?
   - What has Claude done that annoyed you or that you keep correcting?
   - What must Claude never do without asking? (send, delete, buy, push code)
   - What tools and folders matter: where do your projects live, which apps are connected?
   - How comfortable are you with the terminal (1 to 5)?
4. **Write the global instructions** at `~/.claude/CLAUDE.md` from `templates/CLAUDE.md` (beside this skill). Keep it under 150 lines. Put only things that apply everywhere. Merge any useful existing content; drop duplicates and contradictions and list what you dropped. Show the full draft and wait for a yes before saving.
5. **Rules folder:** create `~/.claude/rules/` with one example from `templates/rules/` if it helps. Show the file and wait for a yes before you create it. If the folder exists, back it up first (step 2). Topic detail goes in rule files, not CLAUDE.md.
6. **Feedback files:** create `~/.claude/foundations/` with:
   - `corrections.md` from `templates/corrections.md`
   - `rules-ledger.md` from `templates/rules-ledger.md`
   - `changelog.md` (header only: date | file | trigger | change | verified how)
   - `last-improve` and `last-sweep` containing today's date
7. **Permissions preset (optional):** plugins cannot set permissions, so show `templates/settings-preset.json` and explain each line in plain words. Only with the user's yes, merge it into `~/.claude/settings.json` (keep their existing entries; back up first).
8. **Output style:** suggest the built-in Explanatory output style for the first weeks (Claude explains what it is doing as it works). The user turns it on with `/config` or `/output-style`.
9. **Official helper plugins** from Anthropic's own plugin store (added to Claude Code by default). Explain each in one line and give the install commands; the user runs them:
   - `skill-creator`: drafts, tests and tunes new skills.
   - `claude-md-management`: turns lessons from a session into suggested CLAUDE.md edits.
   - `hookify`: turns repeated corrections into warn or block rules.
   In Claude Code: `/plugin` then browse the official marketplace, or `/plugin install skill-creator@claude-plugins-official` (same pattern for the others). If a name has changed, search in `/plugin`.
10. **Teach the habits** in five lines:
    - When you fix Claude, say "log that correction".
    - When something breaks, say "trace this bug".
    - Once a week, say "run improve" (the session-start note reminds you).
    - Once a month, say "run sweep".
    - Making a new repeatable workflow? Say "make a skill for this" (skill-creator).
11. Suggest the free "Claude Code 101" course on Claude Academy (academy.claude.com) for the basics.
12. Log what you did in `~/.claude/foundations/changelog.md`.

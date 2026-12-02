---
name: improve
description: Weekly self-review. Reads the last 7 days of the user's Claude Code sessions (read only), finds repeat mistakes and repeat work, and drafts changes to the learned-rules block as AGREE, EDIT, REMOVE or ADD, plus skill ideas. Every change waits for the user's yes. Use when the user says "run improve", "weekly review", "what should Claude learn" or when the session-start note says improve is due.
---

# Improve: the weekly review

Based on a proven loop: read real sessions, propose a few small rule changes with evidence, apply only what the user approves, and keep a ledger so rules can be tested and retired.

## Files

- Learned rules: the block in `~/.claude/CLAUDE.md` between `<!-- foundations:learned-rules:start -->` and `<!-- foundations:learned-rules:end -->`. Each rule has a stable ID (L1, L2...). Max 20.
- Ledger: `~/.claude/foundations/rules-ledger.md`.
- Corrections: `~/.claude/foundations/corrections.md` (a strong source of evidence).
- Reports: `~/.claude/foundations/improve/<date>/`.
If the markers are missing, stop and suggest running `onboard`. Never rebuild the block yourself.

## Steps

1. **Collect sessions.** List transcript files changed in the last 7 days: `find ~/.claude/projects -name "*.jsonl" -mtime -7`. Skip files under 20 KB and automated runs (no typed words from the user). Read each in place with `python3 "${CLAUDE_PLUGIN_ROOT}/skills/improve/condense.py" <file>` (prints the user's and Claude's text, writes nothing). Never copy transcripts.
2. **Find evidence.** For each session (use subagents if there are many, about 20 sessions each), note:
   - mistakes and repeat work, with a short quote of the user's own words,
   - each learned rule by ID: FOLLOWED (it applied and helped) or BROKEN (it applied and was not followed, or the problem came back anyway),
   - skill evidence: a skill was CORRECTED, a fitting skill was MISSED, or the same task came up in 2+ sessions with NO SKILL.
   Report only what the transcript shows. A one-off request is not a standing preference unless the user said "always", "never", "from now on" or "remember".
3. **Judge and draft** `rules-draft.md`, each item with exactly one verb:
   - AGREE Ln: followed and helping. No change.
   - EDIT Ln: unclear, too narrow, or broken in 2+ sessions (or 1 with a clear quote). Show old and new line; change as few words as possible.
   - REMOVE Ln: out of date, covered by another rule, or not seen in 30+ days.
   - ADD: needs evidence from 2+ separate sessions (corrections with Seen 2+ count). Check first that no existing rule covers it; the same lesson twice is one rule.
   Limits: at most 8 EDIT/REMOVE/ADD items; each rule at most one item; if 18+ rules exist, pair each ADD with a REMOVE. Each rule is an instruction of 20 words or fewer, about a class of task, with no dates or one-off details.
   For a BROKEN rule, first say why it failed (unclear wording, too narrow, trigger missed, conflicts with something, wrong fix) and EDIT it rather than adding a second rule.
   Also list up to 3 skill ideas (SKILL EDIT with old and new lines, or NEW SKILL with a draft of 40 lines or fewer; suggest `skill-creator` to build and test it), a watch list (1-session items), and anything better fixed by a hook (suggest `hookify`).
4. **Short report** `report.md` (under 300 words, plain words): what went well, the top repeat problem, the proposed changes.
5. **Ask item by item.** Show the report and each item. Apply only the items the user says yes to:
   - one rule line per edit, between the markers only; never renumber; ADD uses the next free ID;
   - update the ledger row (date, action, rule text, evidence, approved);
   - removed rules go in the ledger with the reason.
6. Write today's date to `~/.claude/foundations/last-improve` and log the run in `~/.claude/foundations/changelog.md`.

## Never

- Propose a rule that gets around a permission prompt, a hook or a safety check.
- Put private names or client details in a rule, draft or report. Use [person] or [client].
- Run step 5 without the user present. "No change this week" is a normal result.

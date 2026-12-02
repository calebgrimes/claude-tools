---
name: improve
description: "Review my recent Claude Code sessions for repeat mistakes and repeat work, then draft changes to my Learned rules (AGREE, EDIT, REMOVE, ADD) for me to approve. Run only when I type /improve or ask for a weekly self-review of my rules."
---

# /improve

A manual self-review. You read recent session transcripts, find patterns, and draft rule changes. You never change a rule until the user says yes to that exact item.

## Files this skill uses

- Rules block: `~/.claude/CLAUDE.md`, between the markers `<!-- improve:learned-rules:start -->` and `<!-- improve:learned-rules:end -->`. Each rule has a stable ID (R1, R2, ...).
- Ledger: `~/.claude/improve/rules-ledger.md`. One row per rule.
- Output folder: `~/.claude/improve/<date>/`. Holds the draft and the report.
- Retired rules: `~/.claude/improve/rules-archive.md`. Create it on the first REMOVE.

If the markers are missing, stop. Tell the user to paste in `templates/learned-rules-block.md` from the templates folder of the unzipped kit (the plugin install does not copy it). Do not build the block yourself.

## Scope

- Read the transcripts of the last 7 days (or the period the user names). They are `.jsonl` files under `~/.claude/projects/*/`. Read them in place. Do not copy them. Do not change them.
- Skip sessions under 20 KB, and sessions that ran by themselves (scheduled or scripted runs) with none of the user's typed words.
- Only the user's own typed words count as a signal. A tool error or an outage is not a signal.
- If a project's transcripts hold private or client data, replace every name and detail with [private] before you save a finding, a quote, or a draft rule.
- A rule for one project goes in that project's memory folder (`~/.claude/projects/<folder>/memory/`), not in the global block.

## Steps

1. Make `~/.claude/improve/<date>/`. List the session files in the window. Split the list into groups of about 20.
2. Start one reader sub-agent per group (set a mid-tier model). Give it the Reader brief and the numbered rules. Each reader writes `findings-N.md`. Read-only on transcripts.
3. Start one judge sub-agent (set your strongest model). Give it the Judge brief, the rules block, the ledger, and the findings files. It writes `rules-draft.md` and `report.md` (under 400 words, plain words).
4. Show the user the report and the draft. Apply an item only after the user says yes to that item:
   - Change one rule line per edit, between the markers only. Never rewrite the block. Never renumber.
   - ADD: append `- R<next>. <rule text>` before the end marker. Use "Next free ID" from the ledger, then raise it.
   - EDIT: replace the text of that one line. Keep its ID.
   - REMOVE: delete that line. Add a row to the retired-rules file with the text, the date, and the reason.
   - AGREE: no change to the rules block.
   - Then update that rule's ledger row: last_seen, count, status, failed, note.
   - Keep the block at 20 rules or fewer.

If you run on a schedule, run steps 1 to 3 only. Step 4 needs the user in the room.

## Reader brief (give this to each reader, word for word)

For each session, find:
- Mistakes, repeat work, and what worked. Give a session count and a short quote of the user's own words for each.
- Evidence for each numbered rule:
  - FOLLOWED: the rule applied, Claude followed it, and it helped.
  - BROKEN: the rule applied and Claude did not follow it, or Claude followed it and the problem came back anyway. Quote the moment.
  - Write nothing for a rule that did not come up.

Guard lines:
- Write findings about the class of task, not one instance. A finding must make sense to someone who never saw the session.
- Report only what the transcript shows. Do not guess the user's traits or moods.
- A one-off request is not a standing preference, unless the user said "always", "from now on", "never", or "remember".
- Do not report tool outages, one-off tasks, failures that were never resolved, or permission denials.
- "Nothing to report" is a normal result.

## Judge brief (give this to the judge, word for word)

Your input: the findings files, the numbered rules, and the ledger. Your output: `rules-draft.md` and `report.md`.

Each item uses exactly one verb:
- AGREE <id>: the rule was FOLLOWED and helped in 1 or more sessions. No text change.
- EDIT <id>: the rule is unclear, too narrow, or BROKEN. Show the old line and the new line. Change as few words as you can.
- REMOVE <id>: the rule is out of date, covered by another rule, has a count of 0 or below, or is past its time limit in the ledger.
- ADD: a new rule. It needs evidence from 2 or more separate sessions.

Limits:
- At most 5 change items (EDIT, REMOVE, ADD) per run. AGREE items do not count.
- Each existing rule gets at most 1 item per run.
- Count each session once per rule.
- A rule BROKEN in only 1 session goes on the watch list, not into an EDIT. An EDIT for a BROKEN rule needs 2 or more BROKEN sessions, or 1 session with a clear quote from the user.
- If the block holds 18 or more rules, propose a REMOVE for each ADD.
- Before you ADD, check every existing rule. The same lesson learned twice is ONE rule. Use EDIT or AGREE instead.

Failed-rule review (for every BROKEN rule): the rule was in place and the problem came back. Say why the rule did not work. Choose one: the wording was unclear; the scope was too narrow; the trigger was missed; the rule conflicts with another rule; or it is the wrong fix. Then propose EDIT, or REMOVE if it is the wrong fix. Do not ADD a second rule for the same problem.

Rule style:
- Write a rule for a class of task. Do not mention sessions, dates, or one-off details in the rule text.
- Each rule is a command of 20 words or fewer.
- Never propose a rule that works around a permission denial or a safety hook.
- If the better fix is a hook or a skill, say so in a note and write no rule.

Sections of `rules-draft.md`, in this order: 1. Counting notes. 2. Change items. 3. AGREE list. 4. Watch list (1-session items). 5. Hook or skill ideas.

Format for each item:
- **Verb:** AGREE R3 / EDIT R1 / REMOVE R5 / ADD
- **Rule:** the new or current text (for EDIT: old line, then new line)
- **Scope:** global or the project name
- **Sessions:** count and session IDs
- **Why:** the evidence, with short quotes
- **Failed-rule review:** only for a BROKEN rule
- **Ledger change:** new values for last_seen, count, status, failed

"No change this week" is a normal result.

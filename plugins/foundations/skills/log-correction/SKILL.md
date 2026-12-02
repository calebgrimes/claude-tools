---
name: log-correction
description: Record a correction as a reusable pattern so Claude stops repeating the mistake. Use when the user says "log that correction", "remember not to do that", "you keep doing X", "that's wrong again", or after they rewrite something Claude produced and say what they changed.
---

# Log a correction

The goal is to capture the **pattern**, not the incident. "Wrote three paragraphs when I asked a yes/no question" becomes "Answer yes/no questions in one line first."

## Steps

1. Read `~/.claude/foundations/corrections.md` (run `onboard` first if it does not exist).
2. Work out, in one line each:
   - what Claude did,
   - what the user wanted,
   - the general pattern (applies to a class of tasks, not one task; 20 words or fewer, phrased as an instruction).
   If the user pasted an edited version of Claude's text, compare the two and name the kinds of changes (cut length, removed jargon, changed tone, reordered).
3. Check for an existing entry with the same pattern:
   - If found: increase **Seen** by one and add today's date. Do not add a duplicate.
   - If new: add a row with the next ID (C1, C2...), Seen = 1, Tested = 0, Verdict = open.
4. Show the user the row in one line and ask "Right?" Fix it if not.
5. If the same pattern has Seen 2 or more, say: "This one keeps coming up. It will be suggested as a learned rule in the next improve run." Do not edit CLAUDE.md here; `improve` does that with the user's yes.
6. Keep the file small: at most 15 open entries. If over, suggest retiring the oldest entries that have passed 5 tests or were promoted to a rule.

## Testing an entry

When Claude does the same kind of task later and gets it right, increase **Tested**. After 5 passes, set Verdict to retired (the habit has stuck) unless it became a learned rule.

## Never

- Write real client names, private details, passwords or keys into the log. Use [client] or [person].
- Store a one-off request as a pattern unless the user said "always", "never", "from now on" or "remember".

---
name: bug-trace
description: When something Claude built or did goes wrong, fix the result AND the instruction that allowed it, so the same kind of bug cannot happen again. Use when the user says "trace this bug", "why did this break", "this keeps breaking", "fix this properly" or reports that a skill, script or workflow failed.
---

# Bug trace

Most repeat bugs come from an instruction gap: a skill, rule or CLAUDE.md line that allowed the mistake. Fixing only the output means it happens again.

## Steps

1. **Describe it** in three lines: what happened, what should have happened, how to reproduce it.
2. **Prove it first.** If there is code, write a failing test or a check that shows the bug before fixing it. If it is not code (a wrong answer, a bad draft), write the example down as the "before".
3. **Fix the output** (the code, the file, the draft). Run the test or check again and show it passing.
4. **Trace the instruction.** Ask: which instruction did Claude follow, or which was missing, when this happened? Look in this order:
   - the skill that was running (`SKILL.md`),
   - project `CLAUDE.md` and `.claude/rules/`,
   - global `~/.claude/CLAUDE.md`,
   - a hook or setting.
   Name one of: missing instruction, unclear instruction, wrong instruction, two instructions that conflict, or no instruction can fix this (needs a test, hook or tool instead).
5. **Propose the smallest instruction fix**: show the old line and the new line (or the new check). Wait for the user's yes. Change as few words as possible. Do not add a rule that duplicates an existing one; edit the existing one instead. Learned rules in the global CLAUDE.md go through `improve`, not here.
6. **Log it** in `~/.claude/foundations/changelog.md`: date | file changed | trigger (this bug) | change | how it was verified.
7. If the bug was a Claude habit rather than a code bug, also run `log-correction`.

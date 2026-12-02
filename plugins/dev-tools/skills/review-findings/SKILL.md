---
name: review-findings
description: Weigh review findings before you act on them. Use when a reviewer returns a list of findings or fixes about code or a plan, from a code-review skill (if you have one), a judge panel, a sub-agent, or a GitHub review, and before you apply them. NOT for the review itself (use a code-review skill, if you have one), NOT for a worker's report of its own work, and NOT for copy scores from council.
---

# Review findings

A finding is a claim, not an order. Check each claim against the real code before you change anything.
A reviewer sees a part of the system. It can be wrong, and a wrong fix can break a part that works.

## Procedure

1. Read all the findings before you act on one.
2. Write each finding again as one plain requirement.
3. If a finding is not clear, stop. Ask about it before you apply any finding.
   Findings can depend on each other, so a partial start can go in the wrong direction.
4. Check each finding against the code:
   - Is the claim true in this repo? Open the named file and line.
   - Does the fix break a part that works now?
   - Is there a reason for the current form? Read the git history and the notes.
   - Does the reviewer have the full context?
5. Put each finding in one group:
   - ✔ APPLY: the claim is true and the fix is safe.
   - ✖ REJECT: the claim is false or the fix causes harm. Give the evidence in one line.
   - ◐ ASK: the finding conflicts with a decision the user made, or it changes the scope.
6. Apply the APPLY group in this sequence: faults that break or expose data, then simple fixes, then complex fixes.
7. Apply one fix at a time. Run the check after each fix.
8. Report the three groups with counts. Put each ASK item at the end of the reply, as a question for the user.

## Rules

- The user's decisions are more important than a reviewer's finding. Never change a user decision because a reviewer said so.
- If a finding asks for a new feature or a "more complete" build, find who uses that code first.
  If nothing uses it, propose its removal. Do not build more.
- If you cannot check a finding, say what you need to check it. Do not apply it blind.
- Do not write praise or thanks for a finding. State the fix, or state the evidence against it.
- If you rejected a finding and it was correct, say so in one sentence and fix it.

---
Adapted from the receiving-code-review skill of Superpowers v7.0.2 (github.com/obra/superpowers, commit 22f0b46).
MIT License, Copyright (c) 2025 Jesse Vincent. See LICENSE in this folder.

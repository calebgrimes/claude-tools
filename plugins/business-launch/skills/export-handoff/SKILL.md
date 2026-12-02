---
name: export-handoff
description: Compile the interview into the final launch brief (launch/brief.md and launch/brief.json), list gaps and open questions, score readiness, and package it for the helper. Use at the end of the interview, or when the owner says "wrap it up", "export my brief" or "send this to my helper".
---

# Export the launch brief

Before anything else, read `RULES.md` at this plugin's root (`${CLAUDE_PLUGIN_ROOT}/RULES.md`, two folders up from this skill). The short version: the owner does anything that costs money, files, signs, creates an account or changes DNS; never collect SSNs, EINs, bank or card numbers, passwords or a home street address; check current rules on official sites; save to `launch/` as you go.

This is not legal or tax advice. Check your state's rules and talk to a licensed professional for your situation.

## Steps

1. Read `launch/brief.md`, `launch/brief.json` and `launch/log.md`. If a section is empty, offer to run that interview skill now, or mark it skipped.
2. Make sure `launch/brief.json` matches `brief.schema.json` (beside this skill). Fill every field you have; use null for unknown. Never put ID numbers, account numbers, passwords or a home street address in either file. If you find one, remove it and tell the owner.
3. Rewrite `launch/brief.md` cleanly using `brief-template.md` (beside this skill): owner's words where possible, short, no filler.
4. Build the **Gaps** list: every `open_questions` item plus any blocking decision still open (buyer, price model, business name, state, budget). Put blockers first.
5. Score readiness, one line each, ready / partly / not yet:
   - Offer and buyer decided
   - Name decided and checked
   - Legal path clear (state, owners, agent, address)
   - Budget set
   - Online needs clear
6. Show the owner a 6 to 10 line summary and ask: "Anything wrong or missing before I package it?" Apply fixes.
7. Package: create `launch/handoff.zip` containing `brief.md`, `brief.json` and `log.md` (use `zip` if available; otherwise just leave the files). Tell the owner exactly where the files are and that they can send them to their helper by email or a shared Drive folder. Do not send anything yourself.
8. Offer to run `setup-plan` next.

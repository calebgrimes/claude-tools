---
name: llc-ein-bank
description: Walk the owner step by step through forming the LLC, the operating agreement, getting an EIN, opening a business bank account at the bank of their choice, a trade name filing, insurance and bookkeeping. The owner files and pays; Claude prepares and checks. Use when someone says "form my LLC", "get an EIN", "open a business bank account" or runs Phase 2 of the plan.
---

# LLC, EIN and bank

Before anything else, read `RULES.md` at this plugin's root (`${CLAUDE_PLUGIN_ROOT}/RULES.md`, two folders up from this skill). The short version: the owner does anything that costs money, files, signs, creates an account or changes DNS; never collect SSNs, EINs, bank or card numbers, passwords or a home street address; check current rules on official sites; save to `launch/` as you go.

This is not legal or tax advice. Check your state's rules and talk to a licensed professional for your situation. For partners, unusual tax questions or anything at stake, point the owner to a CPA or attorney.

## Lessons this skill is built on

- The EIN and bank account are easiest right after the LLC. Do them in the same week, not years later.
- Many banks compare the address on the state record with the IRS letter. A mismatch can slow things down. Check before applying.
- Operating agreement, trade-name filing and insurance are easy to forget. Each is a checklist item.

## 1. Before filing (prepare, don't file)

1. Read the state from `launch/brief.json`. Find the state's official LLC filing page (the state's business filing office, often the Secretary of State). Look up today: filing fee, optional expedite fee, processing time, publication or newspaper notice rules, and any initial or annual report and its fee. Tell the owner where you looked.
2. Warn: many sites look official and charge extra. File directly with the state unless the owner chooses a filing service.
3. Help the owner decide and write down (in `launch/brief.json`, facts only):
   - exact LLC name (and whether the brand will be a trade name),
   - member-managed or manager-managed (explain in two lines),
   - registered agent: self, friend or paid service; and whether a non-home address is needed for public records,
   - which address will go on the state record, IRS and bank (aim for the same one everywhere).
4. Make a one-page "filing cheat sheet" in `launch/llc-filing-cheatsheet.md`: the field names the state form asks for, with what the owner decided for each (no ID numbers, no home street address; write "owner types this" in those spots).

## 2. Filing (the owner does it)

Give click-by-click guidance from the state's current page. The owner pays and submits. Afterward, ask them to confirm: filed (date), approved (date), and where the approval document is saved. Log it.

## 3. Operating agreement

Draft a plain single-member (or multi-member) operating agreement in `launch/operating-agreement-draft.md` from the brief, with clear "[owner fills]" blanks. Mark it a draft for the owner to review; recommend an attorney for multi-member LLCs. Do not have anyone sign it through Claude.

## 4. EIN (the owner does it)

- Apply only on the official IRS site, IRS.gov. Check the current cost there, and avoid paid look-alike sites. Explain the online application at a high level and the information it asks for, without collecting any of it.
- The owner saves the confirmation letter (often called CP 575) somewhere safe. Record only "EIN obtained: yes" and the date.
- Check: does the business address on the IRS letter match the state record? If not, tell the owner the fix: update the state record or the IRS address before applying to a bank, using each agency's current official process.

## 5. Bank account (the owner chooses and applies)

- Stay bank-neutral. Ask what matters (fees, branch, tax buckets, invoicing, integrations, cards) and suggest the owner compare two or three options: an online business bank, a local credit union, and their current bank. Check each one's current fees on its own site.
- List what banks usually ask for: formation document, EIN letter, operating agreement, owner ID (owner shows it to the bank directly).
- After opening: record the bank name only. Help list which subscriptions and costs move to the business account or card.

## 6. Trade name, insurance, bookkeeping

- Trade name or DBA: if the brand differs from the LLC name, look up the state's trade-name filing and fee today; the owner files.
- Insurance: suggest the types from the brief (general liability, professional liability, etc.) and that the owner get two or three quotes.
- Bookkeeping: set up a simple monthly routine (income, expenses, receipts folder, tax set-aside percentage to discuss with a CPA). Create `launch/books-routine.md`.

## Save

Tick each item in `launch/plan.md` and log dates in `launch/log.md`.

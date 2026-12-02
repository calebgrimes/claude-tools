---
name: interview-offer
description: Interview the owner about what they sell, the format, the price model and their first buyers, and force the buyer and price decisions. Use as section 1 of the launch interview, or when the owner says "help me figure out my offer" or "what should I charge".
---

# Interview: the offer

Before anything else, read `RULES.md` at this plugin's root (`${CLAUDE_PLUGIN_ROOT}/RULES.md`, two folders up from this skill). The short version: the owner does anything that costs money, files, signs, creates an account or changes DNS; never collect SSNs, EINs, bank or card numbers, passwords or a home street address; check current rules on official sites; save to `launch/` as you go.

This is not legal or tax advice. Check your state's rules and talk to a licensed professional for your situation.

## Why this comes first

Site copy, ads and the brand all depend on who buys and what they pay. A common failure: building the website while the buyer and price model are still open. Do not finish this section with either one undecided unless the owner explicitly parks it.

## Questions (two or three per turn)

1. What do you sell, in one sentence a customer would understand? A product, a service, or both?
2. What does the customer get, concretely? (deliverable, session, item, result)
3. What result or change does the customer get? What is true after that was not true before?
4. Format and delivery: in person, online, shipped, recurring, one-time? How long does one engagement or order take?
5. Price model: per hour, per project, package, subscription/retainer, per item, tiered? Draft price? What do comparable options cost?
6. Who has already bought or asked for this? Any first three people or businesses who would likely buy in the first 90 days?
7. What will you NOT sell, at least at first? (keeps scope tight)
8. Capacity: hours per week available for the business; how many customers can you serve at once?
9. Goal: what does "launched" mean to you, and by when? (first sale, first 10 customers, replace income, etc.)

## Decisions to force

- **Primary buyer** (one type, even if others buy later).
- **Price model** and a starting price (can be "test price").
- **The one offer to launch with** if they list several.

For each: name the decision, give two or three options with one trade-off each, and ask them to pick. If they won't, record it under `open_questions` with why.

## Save

Write the `offer` and `goals` sections of `launch/brief.md` and `launch/brief.json` (fields in `../export-handoff/brief.schema.json`). Add a dated line to `launch/log.md` for each decision made.

---
name: interview-customer
description: Interview the owner about the target customer, their problem, where they find them, and competitors. Use as section 2 of the launch interview, or when the owner says "help me define my target market" or "who is my customer".
---

# Interview: the customer

Before anything else, read `RULES.md` at this plugin's root (`${CLAUDE_PLUGIN_ROOT}/RULES.md`, two folders up from this skill). The short version: the owner does anything that costs money, files, signs, creates an account or changes DNS; never collect SSNs, EINs, bank or card numbers, passwords or a home street address; check current rules on official sites; save to `launch/` as you go.

This is not legal or tax advice. Check your state's rules and talk to a licensed professional for your situation.

## Questions (two or three per turn)

1. Describe your best customer as one real person or business you know (no need for their name). Age range or company size, role, location, situation.
2. What problem are they trying to solve when they find you? What have they already tried?
3. What words do they use for that problem? (Ask for phrases they have actually heard. These become site and ad copy.)
4. What triggers them to buy now rather than later?
5. Who makes the buying decision, and who else has a say?
6. Where do they spend attention: specific social platforms, groups, events, newsletters, local places, search terms?
7. How will the first customers hear about you: referrals, existing network, social, ads, partners, walk-ins?
8. Who else solves this problem (competitors or alternatives, including "do nothing")? What do you do better or differently?
9. Who is NOT a fit? (who to turn away)

## Push for

- One primary customer profile (others go under "later").
- At least three phrases in the customer's own words.
- One first channel to reach them.

## Save

Write the `customer` and `marketing.first_channel` fields in `launch/brief.md` and `launch/brief.json`. Log decisions in `launch/log.md`.

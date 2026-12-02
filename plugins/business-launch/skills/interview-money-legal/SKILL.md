---
name: interview-money-legal
description: Interview the owner about state, ownership, LLC and trade-name status, address situation, banking preference, insurance, bookkeeping, and budget for startup costs, monthly tools and ads. Use as section 4 of the launch interview, or when the owner says "do I need an LLC" or "what will this cost".
---

# Interview: money and legal

Before anything else, read `RULES.md` at this plugin's root (`${CLAUDE_PLUGIN_ROOT}/RULES.md`, two folders up from this skill). The short version: the owner does anything that costs money, files, signs, creates an account or changes DNS; never collect SSNs, EINs, bank or card numbers, passwords or a home street address; check current rules on official sites; save to `launch/` as you go.

This is not legal or tax advice. Check your state's rules and talk to a licensed professional for your situation.

Do not collect any ID numbers, account numbers or street addresses. Ask only for the facts listed here.

## Questions (two or three per turn)

1. Which state will the business be based in? Is it formed yet (LLC, corporation, sole proprietor, nothing yet)?
2. Owners: just you, or partners? If partners, how is ownership split, and who makes decisions?
3. Who will be the registered agent (some states use another name for this role): you, a friend, or a paid agent service? Do you want your home address kept off public records? (If yes, note "needs a non-home address": a registered agent, virtual address or office.)
4. Address match: will the address you give the state be the same one you give the IRS and the bank? (Many banks compare them. A mismatch can slow account opening. Record yes/no/unsure only.)
5. Do you have an EIN for this business yet? (yes/no only, never the number)
6. Banking: any bank you already use or want to use? What matters most: no fees, local branch, separate buckets for taxes, easy invoicing, cards for others? (Stay bank-neutral. Do not recommend a specific bank from memory.)
7. Insurance: will you work with clients, on-site, with equipment, or give advice? (Suggests general liability and/or professional liability; owner should get quotes.)
8. Bookkeeping: spreadsheet, software, or an accountant? Do you have a CPA?
9. Budget, each as a range:
   - one-time startup (filing fees, domain, logo, equipment),
   - monthly tools (email, website, booking, software),
   - monthly ads or marketing (it is fine to say nothing to start),
   - how long you can run before the business has to pay for itself.
10. Business mailing address (opt-in): do you want a mailbox service address (a virtual mailbox or mail-scanning service) so your home address stays off email footers, the website and listings? US marketing email law (CAN-SPAM) generally requires a physical postal address in every marketing email, so this matters if you will send a newsletter. Check the current rule on the FTC's site. (yes/no/later)
11. Any contracts or agreements you will need (client agreement, NDA, partnership or operating agreement)?

## Save

Write the `legal` and `money` sections of `launch/brief.md` and `launch/brief.json`. Flag in `open_questions` anything that needs a CPA or attorney.

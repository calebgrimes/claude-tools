---
name: mailing-address
description: Optional. Set up a business mailing address (virtual mailbox or mail-scanning service) so the owner's home address stays off marketing emails and public listings. Useful for the physical postal address that US marketing email law (CAN-SPAM) generally requires in every marketing email footer. Use when the brief says the owner wants one, or they say "I need a business address" or "I don't want my home address on my emails".
---

# Business mailing address (opt-in)

Before anything else, read `RULES.md` at this plugin's root (`${CLAUDE_PLUGIN_ROOT}/RULES.md`, two folders up from this skill). The short version: the owner does anything that costs money, files, signs, creates an account or changes DNS; never collect SSNs, EINs, bank or card numbers, passwords or a home street address; check current rules on official sites; save to `launch/` as you go.

This is not legal or tax advice. Check your state's rules and talk to a licensed professional for your situation.

Who creates accounts: check `working_together` in `launch/brief.json`. If the owner said yes, the human helper (a person, never Claude) may create the account in the owner's name and email, with a temporary password that the human helper types and the owner changes right after, and two-factor on the owner's phone. Claude never types or sees that password. If "ask each time", ask the owner first. Otherwise the owner does it. Payment and bank details are always the owner's to enter.

Only run this if the owner opts in (`legal.mailing_address_opt_in` = yes in the brief), or asks.

## Why it matters

- US marketing email law (CAN-SPAM) generally requires a valid physical postal address in every commercial email. A private mailbox at a mail service can count when it is registered under postal rules; check the current rule on the FTC's site.
- It keeps the home address off email footers, the website and directory listings.
- It is NOT automatically a valid registered agent address for the LLC. A registered agent usually needs a physical address where someone accepts legal papers during business hours. Check the state's rule before using it there.
- Some banks and payment providers want a residential or physical address for the owner even if the business uses a mailbox. Ask the bank.

## Steps (the owner signs up and pays)

1. Compare two or three options (for example a virtual mailbox service, a mailbox at a local shipping store, or a post office box). Check today's price, included mail items, scan fees and whether the address is a real street address (needed for most email tools). Get a yes on cost.
2. The owner orders the plan in the service's portal.
3. USPS Form 1583 (authorizes the service to receive mail for the owner and the business). Services usually require it to be notarized or verified; check the current USPS and service rules. Many services offer online notarization. The owner does this; Claude only explains it.
4. When the mailbox is active, record in `launch/brief.json` only: service name, "active", and where the address will be used (email footer, website footer, directory listings). The owner pastes the address into those tools directly. Do not write the full address into project files unless the owner asks, since it is a business address they chose to publish.
5. Note how new mail is noticed (most services email an alert; few have an API). Add a monthly "check mailbox" line to `launch/books-routine.md`.

Tick `launch/plan.md` and log in `launch/log.md`.

---
name: booking-payments
description: Guide the owner through setting up booking (for example Calendly) and payments (for example Stripe payment links or invoices), and connecting them to the site. The owner creates the accounts and does identity checks. Use when someone says "set up booking", "how do I take payments" or runs Phase 6 of the plan.
---

# Booking and payments

Before anything else, read `RULES.md` at this plugin's root (`${CLAUDE_PLUGIN_ROOT}/RULES.md`, two folders up from this skill). The short version: the owner does anything that costs money, files, signs, creates an account or changes DNS; never collect SSNs, EINs, bank or card numbers, passwords or a home street address; check current rules on official sites; save to `launch/` as you go.

This is not legal or tax advice. Check your state's rules and talk to a licensed professional for your situation.

Who creates accounts: check `working_together` in `launch/brief.json`. If the owner said yes, the human helper (a person, never Claude) may create the account in the owner's name and email, with a temporary password that the human helper types and the owner changes right after, and two-factor on the owner's phone. Claude never types or sees that password. If "ask each time", ask the owner first. Otherwise the owner does it. Payment and bank details are always the owner's to enter.

The owner creates every account, verifies their own identity and enters bank details directly with the provider. Claude never sees or stores them.

## Booking

1. From the brief: free intro call, paid sessions, or both? Length, buffer, hours, time zone, where the meeting happens.
2. Suggest a booking tool that fits (Calendly is a common default; check today's free and paid tiers on its own site). Get a yes before any paid plan.
3. Guide: connect the owner's business calendar (not an employer's), create each event type, add intake questions from the brief, set the confirmation and reminder emails in the brand voice.
4. Add the booking link to the site's main call to action.

## Payments

1. From the brief: how do customers pay? Card online, invoice, subscription, in person?
2. Suggest the simplest fit and check current fees on the provider's own page:
   - payment links or checkout for fixed prices,
   - invoices for custom work,
   - paid booking (booking tool connected to the payment provider) for paid sessions.
3. The owner opens the payment account as the LLC, using the EIN and the business bank account, entering those themselves.
4. Draft the product or price names and descriptions from the offer; the owner creates them in the dashboard.
5. Test with the provider's test mode or a small real payment that the owner refunds.

## Save

Record tool names and public links (booking URL, payment link) in `launch/brief.json`; never account numbers or keys. Tick `launch/plan.md`, log in `launch/log.md`.

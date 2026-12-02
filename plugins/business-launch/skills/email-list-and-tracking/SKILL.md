---
name: email-list-and-tracking
description: Set up an email list (for example Kit, formerly ConvertKit), sign-up forms, tags, the physical address footer (check the current law), sender authentication, simple site analytics, and a UTM link convention with a log. Use when the owner wants a newsletter or lead magnet, or says "set up my email list", "set up Kit", "track my links" or "make UTM links".
---

# Email list and link tracking

Before anything else, read `RULES.md` at this plugin's root (`${CLAUDE_PLUGIN_ROOT}/RULES.md`, two folders up from this skill). The short version: the owner does anything that costs money, files, signs, creates an account or changes DNS; never collect SSNs, EINs, bank or card numbers, passwords or a home street address; check current rules on official sites; save to `launch/` as you go.

This is not legal or tax advice. Check your state's rules and talk to a licensed professional for your situation.

Who creates accounts: check `working_together` in `launch/brief.json`. If the owner said yes, the human helper (a person, never Claude) may create the account in the owner's name and email, with a temporary password that the human helper types and the owner changes right after, and two-factor on the owner's phone. Claude never types or sees that password. If "ask each time", ask the owner first. Otherwise the owner does it. Payment and bank details are always the owner's to enter.

## 1. Email list

1. From the brief (`online.email_list`): what will they send, how often, and what does someone get for signing up (a free guide, sample, checklist)?
2. Tool: Kit is a good default for creators and small service businesses. Check today on Kit's own site what the free plan includes (forms, tags, broadcasts) and what needs a paid plan (automated sequences usually do). Get a yes before any paid plan.
3. The owner creates the account with the business email address.
4. Sender setup:
   - physical mailing address in the footer (US marketing email law, CAN-SPAM, generally requires one; check the current rule on the FTC's site; see `mailing-address` if they want to keep their home address off it),
   - authenticate the sending domain: Kit gives DNS records (DKIM and others). The owner adds them in Cloudflare; update the single SPF record if Kit asks; verify with `dig`.
5. Forms: one form per offer or freebie. Tags by interest or source. Embed the form on the site (`site-build`), or link to Kit's hosted page.
6. Never send a broadcast through Claude. Claude drafts emails in the brand voice; the owner reviews and sends from Kit.
7. Do not import contacts who did not opt in.

## 2. Site analytics (simple)

Suggest one privacy-friendly option and check its current terms: Cloudflare Web Analytics (free, works well with Cloudflare Pages) or a paid tool like Plausible. Google Analytics 4 only if they want ad conversion tracking. The owner turns it on.

## 3. UTM links

Use one convention from day one so results stay readable:

- all lowercase, words joined by hyphens, no spaces;
- every link gets `utm_source` (where: instagram, newsletter, partner-name), `utm_medium` (how: social, email, referral, paid-social, cpc), `utm_campaign` (which promotion, the same exact string on every channel), and `utm_content` (which post, button or version);
- keep a small allowed-words list in `launch/utm-config.json` (sources, mediums) so names don't drift.

Build links on request, check them for typos and allowed words, and log each one in `launch/utm-log.csv` with columns: date, url, source, medium, campaign, content, where-used, notes. (A shared Google Sheet works too if the owner prefers; the owner creates it.)

Tick `launch/plan.md` and log in `launch/log.md`.

---
name: domain-and-email
description: Guide the owner through registering the domain, setting up Cloudflare DNS, business email (forwarding to Gmail with send-as, free today; check current terms; or a paid mailbox), and SPF, DKIM and DMARC records. Click-by-click guides; the owner clicks. Use when someone says "buy my domain", "set up Cloudflare", "set up my business email" or runs Phase 3 of the plan.
---

# Domain, DNS and email

Before anything else, read `RULES.md` at this plugin's root (`${CLAUDE_PLUGIN_ROOT}/RULES.md`, two folders up from this skill). The short version: the owner does anything that costs money, files, signs, creates an account or changes DNS; never collect SSNs, EINs, bank or card numbers, passwords or a home street address; check current rules on official sites; save to `launch/` as you go.

This is not legal or tax advice. Check your state's rules and talk to a licensed professional for your situation.

Who creates accounts: check `working_together` in `launch/brief.json`. If the owner said yes, the human helper (a person, never Claude) may create the account in the owner's name and email, with a temporary password that the human helper types and the owner changes right after, and two-factor on the owner's phone. Claude never types or sees that password. If "ask each time", ask the owner first. Otherwise the owner does it. Payment and bank details are always the owner's to enter.

The owner makes every purchase and every DNS change. Claude gives the exact clicks and values, then checks the result (for example with `dig` or `nslookup`, read only).

## 1. Domain

1. Confirm the main domain and any variants from `launch/brief.json` (`brand.domain_main`, `brand.domain_backups`). Re-check availability.
2. Registrar: Cloudflare Registrar is a simple default (DNS and email forwarding live in the same place). If the owner prefers another registrar, they can still point the domain's nameservers to Cloudflare.
3. Look up today's price on the registrar's own page. Tell the owner the yearly cost for each domain and the total, then get a yes before they buy.
4. Walk them through: create the Cloudflare account (the owner, or the human helper if `working_together` allows; always the owner's email, two-factor on the owner's phone), search the domain, buy. They should turn on auto-renew and keep WHOIS privacy on.
5. Variants: decide which redirect to the main site (permanent 301 redirect) and which are held. Set redirects after the site is live.

## 2. Business email

Ask which option from the brief:

**A. Free forward to Gmail, sending as the business address** (free today; check current terms)
1. Cloudflare dashboard, the domain, Email, Email Routing: enable it and let Cloudflare add its records. Add a custom address (for example hello@) that forwards to the owner's Gmail. The owner confirms the verification email.
2. Gmail, Settings, Accounts, "Send mail as", add the business address. For the outgoing server, Gmail's own SMTP with an app password is the usual route. The owner creates the app password in their Google account and types it into Gmail directly. Claude never sees it.
3. Check current setup steps in Cloudflare's and Google's own docs before guiding.

**B. Paid mailbox** (Google Workspace, Microsoft 365, or similar): check today's price, get a yes, then follow the provider's domain-verification steps, adding each DNS record in Cloudflare.

## 3. Deliverability records

- SPF: one TXT record that includes every service that sends mail as the domain (Gmail or Workspace, and later any newsletter tool). Only one SPF record per domain.
- DKIM: add the provider's DKIM record if offered.
- DMARC: start with a monitoring policy (p=none) and a reporting address, tighten later.
- Get exact values from each provider's current docs. After the owner saves them, verify with `dig TXT`.

## 4. Check and log

Send a test email in both directions. Record in `launch/brief.json` the addresses created (addresses are fine to store; passwords never). Tick `launch/plan.md`, log in `launch/log.md`.

# business-launch

This is not legal or tax advice. Check your state's rules and talk to a licensed professional for your situation.

This Claude Code plugin interviews a new business owner in depth, writes a launch brief, and then walks them through setup: LLC, EIN, bank, domain, Cloudflare, business email, website, booking and payments.

It has skills only: no hooks and no scripts. A skill runs only when you ask for it.

Built from a real small-business setup, so it puts the steps in the order that avoids the usual snags.

The kit has a second, optional plugin, `foundations`. It adds hooks and can change your Claude setup. Read the kit's top `README.md` (two folders up) before you install it.

## Install (Claude Code)

1. Unzip the kit somewhere you'll keep it, for example `~/business-launch`.
2. In a terminal:

```
claude plugin marketplace add ~/business-launch
claude plugin install business-launch@business-launch
```

   Or inside a Claude Code session: `/plugin marketplace add ~/business-launch`, then `/plugin install business-launch@business-launch`.
3. Make a project folder for your business, open Claude Code in it, and say: **start the business interview**.

## The skills

Interview (about 45 to 90 minutes, can be split up):

| Skill | What it does |
|---|---|
| start-here | Explains the process, runs the interview in order, resumes where you left off |
| interview-offer | What you sell, format, price model, first buyers; makes you pick a buyer and price |
| interview-customer | Target customer, their problem and words, where they are, competitors |
| interview-brand | Name options, voice, look, domain ideas, social handles |
| interview-money-legal | State, owners, LLC and trade name, address, bank preference, insurance, budgets |
| interview-online | Email, website pages, booking, payments, email list, launch style |
| export-handoff | Writes the final brief, lists gaps, scores readiness, packages it |

Setup (run by the owner or a human helper, from the brief):

| Skill | What it does |
|---|---|
| setup-plan | Ordered checklist with costs, who does what, approval points |
| brand-kit | Palette, fonts, simple logo and wordmark options, favicon, email signature, brand guide |
| name-check | State records, trademark, domain and handle checks (read only) |
| llc-ein-bank | LLC filing, operating agreement draft, EIN, any bank, trade name, insurance, books |
| domain-and-email | Domain, Cloudflare DNS, email forwarding or mailbox, SPF/DKIM/DMARC |
| site-build | Simple site from the brief, preview first, live only on your yes |
| booking-payments | Booking tool and payments setup |
| mailing-address | Optional: mailbox-service business address for email footers (keeps home address private) |
| email-list-and-tracking | Email list (e.g. Kit), sign-up forms, sender setup, analytics, UTM link convention and log |

## What it will never do

- Pay, file, register, sign or change DNS for you. You do those steps; Claude gives the clicks and checks the result.
- Ask for or save Social Security numbers, EINs, bank or card numbers, passwords or your home street address.
- Type a password, even a temporary one. If you say yes, a human helper (a person, not Claude) may create some accounts in your name.

All your answers are saved in a `launch/` folder in your project: `brief.md`, `brief.json`, `plan.md`, `log.md`.

This is not legal or tax advice. Check your state's rules and talk to a licensed professional for your situation.

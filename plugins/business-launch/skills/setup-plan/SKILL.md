---
name: setup-plan
description: Turn the launch brief into an ordered setup checklist with costs, owner of each step and approval points. Use after export-handoff, when a helper receives a brief, or when someone says "make the setup plan", "what do we do first" or "what's next".
---

# Setup plan

Before anything else, read `RULES.md` at this plugin's root (`${CLAUDE_PLUGIN_ROOT}/RULES.md`, two folders up from this skill). The short version: the owner does anything that costs money, files, signs, creates an account or changes DNS; never collect SSNs, EINs, bank or card numbers, passwords or a home street address; check current rules on official sites; save to `launch/` as you go.

This is not legal or tax advice. Check your state's rules and talk to a licensed professional for your situation.

## Steps

1. Read `launch/brief.json` (and `brief.md`). If it is missing, ask for it or offer `start-here`.
2. List blockers from `open_questions`. A step that depends on an open blocker is marked "waiting on: <decision>".
3. Write `launch/plan.md` as a checklist in this order. Each line: step, who does it (owner / helper / Claude prepares), cost (checked today on the official site, or "check"), approval needed (yes/no), status.

   **Phase 0: decisions**
   - Primary buyer, price model, launch offer (`interview-offer`)
   - Business name shortlist (`interview-brand`)

   **Phase 1: check the name** (`name-check`)
   - State business name search, trademark search, domain availability, social handles

   **Phase 2: legal and money** (`llc-ein-bank`), done together, the same week if possible
   - Decide registered agent and which address goes on public record
   - File the LLC with the state
   - Any state follow-ups (publication, initial or annual reports): check the state's site
   - Operating agreement (draft, owner reviews, CPA or attorney if partners)
   - EIN from IRS.gov (check the cost on IRS.gov; avoid paid look-alike sites)
   - Confirm the address on the state record matches the IRS letter before applying to a bank
   - Business bank account (owner's choice of bank)
   - Trade name or DBA filing if the brand differs from the LLC name
   - Business insurance quotes
   - Bookkeeping setup (spreadsheet or software), move business subscriptions to the business card
   - Optional: business mailing address (`mailing-address`) if the owner opted in; set it up before any marketing email goes out, since US marketing email law generally requires a physical address (check the current rule)

   **Phase 3: domain and email** (`domain-and-email`)
   - Register main domain (and chosen variants), Cloudflare DNS, email forwarding or mailbox, send-as, SPF/DMARC

   **Phase 4: brand basics**
   - Logo or wordmark, colors, fonts, email signature, profile photo (`brand-kit`)

   **Phase 5: website** (`site-build`)
   - Copy from the brief, build, preview link, owner review, go live, redirects for variant domains

   **Phase 6: booking and payments** (`booking-payments`)

   **Phase 6b: email list and tracking** (`email-list-and-tracking`), if the brief wants a list
   - List tool, sign-up form, mailing address in footer, domain authentication, analytics, UTM convention

   **Phase 7: first customers**
   - Tell the first-buyer list, first channel from the brief, ads only within the monthly ads budget and only after the site is live; every shared link tagged per `email-list-and-tracking`

4. Add a **Costs so far** table: one-time and monthly, compared to the brief's budgets. Flag anything over budget.
5. Show the owner or helper the first three steps and ask which to start.
6. Keep `plan.md` current: when a step is done, tick it and add a dated line to `launch/log.md`.

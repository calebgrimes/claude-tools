---
name: site-build
description: Build a simple, fast website from the launch brief, show a preview link first, and go live on Cloudflare Pages only on the owner's yes. Use when someone says "build my website", "make the site", "update the site" or runs Phase 5 of the plan.
---

# Site build

Before anything else, read `RULES.md` at this plugin's root (`${CLAUDE_PLUGIN_ROOT}/RULES.md`, two folders up from this skill). The short version: the owner does anything that costs money, files, signs, creates an account or changes DNS; never collect SSNs, EINs, bank or card numbers, passwords or a home street address; check current rules on official sites; save to `launch/` as you go.

This is not legal or tax advice. Check your state's rules and talk to a licensed professional for your situation.

## Before building

1. Confirm the offer, primary buyer and price model are decided (`readiness.offer_and_buyer` = ready). If not, stop and run `interview-offer` first. Copy written before those decisions gets thrown away.
2. Confirm the pages, visitor actions, assets and launch style from `online` in the brief.
3. Pick the simplest stack that fits who will maintain it:
   - owner maintains it alone and is not technical: suggest a hosted builder (they sign up and pay themselves) and write the copy for them;
   - helper or Claude maintains it: a plain static site (HTML and CSS, or Markdown turned into HTML) deployed to Cloudflare Pages.

## Build (static path)

1. Create `site/` in the project. Write the copy from the brief in the customer's own words (`customer.their_words`): a clear headline for the buyer, the result, the offer, how it works, proof if any, one main call to action (book, buy or contact).
2. Use `brand/tokens.css` from `brand-kit` if it exists (otherwise the colors and fonts in the brief); keep it light, mobile-first, accessible (contrast, alt text, real headings).
3. If launch style is quiet, add `<meta name="robots" content="noindex">` and a robots.txt that disallows crawling. Remove both only when the owner says go public.
4. If the brief wants a list, embed the sign-up form (`email-list-and-tracking`) and add the analytics snippet the owner chose.
5. Run it locally and show the owner screenshots or the local preview.

## Deploy (owner's yes at each step)

1. The owner creates or connects their Cloudflare account and logs in to Wrangler themselves (`npx wrangler login`).
2. First deploy to a preview: `npx wrangler pages deploy site --project-name <name> --branch preview`. Share the preview link. Get the owner's review.
3. Only on the owner's explicit yes, deploy to production (the main branch), then connect the custom domain in the Pages project. The owner approves the DNS change in Cloudflare.
4. After going live: set permanent (301) redirects for variant domains and any old URLs. Check that old preview links and old images are not still showing; purge cache if needed.

## Save

Log each deploy (date, preview or production, what changed) in `launch/log.md` and tick `launch/plan.md`. Never put API tokens in files.

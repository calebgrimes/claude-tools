---
name: interview-brand
description: Interview the owner about business name options, brand voice, colors, fonts, logo and domain ideas. Use as section 3 of the launch interview, or when the owner says "help me name my business" or "let's work on the brand".
---

# Interview: the brand

Before anything else, read `RULES.md` at this plugin's root (`${CLAUDE_PLUGIN_ROOT}/RULES.md`, two folders up from this skill). The short version: the owner does anything that costs money, files, signs, creates an account or changes DNS; never collect SSNs, EINs, bank or card numbers, passwords or a home street address; check current rules on official sites; save to `launch/` as you go.

This is not legal or tax advice. Check your state's rules and talk to a licensed professional for your situation.

## Questions (two or three per turn)

1. Name: do you have a name, or a shortlist? Say each one out loud: easy to spell after hearing it once?
2. Legal name vs. trading name: should the LLC have the same name as the brand, or will the brand be a trade name (DBA) under a plainer LLC name? (Explain: a trade name usually needs its own filing in many states; check the state's rules in `llc-ein-bank`.)
3. Three words you want customers to feel or say about the business. Three words you never want.
4. Voice: formal or casual? Short and plain or warm and story-driven? Any brands or people whose tone you like?
5. Look: colors you like or dislike, any existing logo, photos of yourself or the work, fonts you like. Fine to say "no idea".
6. Domain ideas: the exact .com you want, plus backups (shorter, with a word like "get" or "co", or a local word). Variants worth buying to redirect (common misspellings)?
7. Social handles to grab (same name everywhere if possible).
8. Anything about your past jobs, employers or clients that must stay off the brand and site?

## Help them choose

If the name is open, offer to brainstorm 10 options from their offer and customer words, then narrow to three. Do not pick for them. Run `name-check` on the shortlist before they fall in love with one.

## Save

Write the `brand` section (name options, chosen name if any, legal vs. trade name, voice words, look, domain wishes, handles, sensitivities) in `launch/brief.md` and `launch/brief.json`.

---
name: name-check
description: Check business name options for conflicts and availability: state business records, trademarks, domains and social handles. Read only. Use when the owner has a name shortlist, or says "is this name taken" or "check my business name".
---

# Name check (read only)

Before anything else, read `RULES.md` at this plugin's root (`${CLAUDE_PLUGIN_ROOT}/RULES.md`, two folders up from this skill). The short version: the owner does anything that costs money, files, signs, creates an account or changes DNS; never collect SSNs, EINs, bank or card numbers, passwords or a home street address; check current rules on official sites; save to `launch/` as you go.

This is not legal or tax advice. Check your state's rules and talk to a licensed professional for your situation.

This skill only looks things up. It never reserves a name, buys a domain or creates an account.

## Steps

For each name on the shortlist (up to five):

1. **State records:** find the official business entity search for the owner's state (on the site of the state's business filing office, often the Secretary of State). Search the exact name and close variants. Note: exact match, similar names, or clear. If you cannot run the search yourself, give the owner the official page and what to type.
2. **Trademarks:** the USPTO trademark search (from uspto.gov). Search the name in classes that fit the offer. Note any live marks in the same field. Say clearly that this is a first screen, not legal clearance.
3. **Domains:** check whether the .com and one or two backups are registered (use `whois` if available, or ask the owner to search in Cloudflare Registrar or their registrar). Note price only from the registrar's own page today.
4. **Social handles:** check the one or two platforms from the brief.
5. **Say-it test:** is it easy to spell after hearing it, and does it mean anything unwanted in slang or another language the customer uses?

## Output

A short table per name: state / trademark / .com / backups / handles / say-it, each "clear", "conflict" or "check". Then a one-line recommendation of which names are still viable, and ask the owner to pick. Save to `launch/brief.json` (`brand.name_chosen` only once they pick) and log it.

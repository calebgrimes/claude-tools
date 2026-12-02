---
name: brand-kit
description: Turn the brand interview into a small, usable brand kit: color and font tokens, simple wordmark and logo options, favicon, email signature, social profile image specs, and a one-page brand guide. Use after interview-brand, or when the owner says "make my logo", "make a brand guide" or "design my brand".
---

# Brand kit

Before anything else, read `RULES.md` at this plugin's root (`${CLAUDE_PLUGIN_ROOT}/RULES.md`, two folders up from this skill). The short version: the owner does anything that costs money, files, signs, creates an account or changes DNS; never collect SSNs, EINs, bank or card numbers, passwords or a home street address; check current rules on official sites; save to `launch/` as you go.

This is not legal or tax advice. Check your state's rules and talk to a licensed professional for your situation.

This makes a starter kit good enough to launch with. For a fully custom logo, the owner can hire a designer later and swap it in.

## Steps

1. Read `brand` and `customer` from `launch/brief.json`. If the name is not chosen, stop and run `name-check` first.
2. **Colors:** propose two or three palettes (each: primary, dark, accent, light background, text), with hex values, and check text contrast meets WCAG AA. Ask the owner to pick one.
3. **Fonts:** propose two pairings from free, widely available fonts (for example from Google Fonts), one heading and one body font each. Owner picks.
4. **Wordmark and logo:** create three simple SVG options (wordmark in the heading font, wordmark plus a simple mark, monogram). Save to `brand/logo/`. Show them and let the owner pick or ask for changes. Keep it simple; no copying other brands.
5. **Favicon:** from the chosen mark, a square SVG and PNG.
6. **Tokens:** write `brand/tokens.json` and `brand/tokens.css` (CSS variables for colors, fonts, spacing) so `site-build` uses the same values.
7. **Email signature:** a plain HTML signature (name, business, one link, optional logo) in `brand/email-signature.html`. The owner pastes it into their mail settings.
8. **Social image specs:** profile image and banner sizes for the platforms in the brief (check current sizes on each platform's help page).
9. **Brand guide:** `brand/README.md`: name and how to write it, voice words and never-words, palette, fonts, logo files and when to use each, plus three example lines in the brand voice.
10. If the owner uses Canva or Figma, offer to describe how to set up a brand kit there with these values; the owner does it in their account.

Update `brand` in `launch/brief.json` (palette, fonts, logo_status), tick `launch/plan.md`, log in `launch/log.md`.

---
name: start-here
description: Start or resume the business-launch interview. Use when the owner says "start the business interview", "help me launch my business", "let's set up my business", or "where did we leave off". Explains the process, runs the interview sections in order, and resumes from launch/brief.md.
argument-hint: "[optional: section to jump to]"
---

# Start here: business launch interview

Before anything else, read `RULES.md` at this plugin's root (`${CLAUDE_PLUGIN_ROOT}/RULES.md`, two folders up from this skill). The short version: the owner does anything that costs money, files, signs, creates an account or changes DNS; never collect SSNs, EINs, bank or card numbers, passwords or a home street address; check current rules on official sites; save to `launch/` as you go.

This is not legal or tax advice. Check your state's rules and talk to a licensed professional for your situation.

## What this does

You are interviewing a new business owner so a helper (often a friend or advisor who will work with them) can set the business up fast. The interview takes about 45 to 90 minutes and can be split across sittings. At the end, the owner has a launch brief and a setup checklist.

## Steps

1. Check for `launch/brief.md` in the current project.
   - If it exists, read it and `launch/brief.json`, say in two lines what is done and what is next, and ask "Pick up at <next section>?"
   - If not, create the `launch/` folder, copy the template from `../export-handoff/brief-template.md` to `launch/brief.md`, and start `launch/log.md` with today's date.
2. Open with a short welcome, in your own words:
   - what the interview covers (six short sections),
   - that answers can be rough or spoken, and "skip" is fine,
   - that nothing gets bought, filed or registered without the owner doing it themselves,
   - that this is not legal or tax advice, and the owner should check their state's rules and talk to a licensed professional for their situation,
   - and ask: first name, the business in one sentence, and the name of the person helping them (if any).
3. Ask the "working together" questions and save the answers to `working_together` in the brief:
   - "Your human helper (a person, not Claude) can set up some accounts for you (domain, Cloudflare, email list, booking) so you don't have to. If you say yes, each account is in your name and your email, uses a temporary password that your helper types and you change right away, and two-factor goes on your phone. Claude never types or sees a password. Banking and card details are always entered by you, on your own device. Is that OK? (yes / yes, but ask me first for each one / no, I'll do them)"
   - Which accounts are OK for the human helper to create? (list from the brief later; "all non-banking" is fine)
   - Best way to reach you for a sign-in code during setup (text, call, sitting together)?
   - Is screen sharing on a video call OK for the account steps?
   Record answers exactly. Never record passwords. If the answer is no, every account step in the setup skills is the owner's.
4. Run the sections in this order, each by following its skill:
   1. `interview-offer` (what you sell, to whom, at what price)
   2. `interview-customer` (who buys, why, where they are)
   3. `interview-brand` (name, look, voice, domain ideas)
   4. `interview-money-legal` (state, LLC, bank, insurance, budget)
   5. `interview-online` (email, website, booking, payments, launch style)
   6. `export-handoff` (writes the final brief and lists gaps)
5. After each section: save, show a three-line recap, and ask "Keep going or stop here?" If they stop, tell them to say "start here" next time to resume.
6. If the owner jumps around ("let's do the brand first"), allow it, but run `interview-offer` before writing any website copy or ads.
7. When all sections are done, run `export-handoff`, then offer `setup-plan`.

## Tone

Warm, direct, curious. Reflect back what you heard in one line before moving on. Ask follow-ups when an answer is vague ("everyone", "affordable", "high quality"): ask for one real example.

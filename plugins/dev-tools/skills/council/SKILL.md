---
name: council
description: "Score copy with a panel of blind judges, then rewrite until the average is 8 or more. Four Claude judges always run; two outside judges (ChatGPT and Gemini) are optional. Use when the user says council, run the council, LLM council, judge this copy, score this copy, or asks to make copy better for a landing page, email, post, video script, or ad. NOT for code review."
---

# Council

AI judges copy better than it writes copy. So the council scores the copy first. Each judge works alone and cannot see the other judges. If the average is under 8, Claude rewrites the copy from the fixes and the panel scores again. Stop at an average of 8.0 or higher, or after 5 rounds.

## Step 1: Get the inputs
Ask once for anything missing:
- The copy (pasted text or a file path).
- The type of copy (landing page, email, post, video script, ad).
- The target reader (who it is for).
- The one next step (book, reply, click).
- Any voice examples (optional).
- Outside judges: on or off. The default is off. See "Outside judges" below.

## Step 2: Run one round
Run all judges at the same time. Give every judge only the copy, the type, the reader, the next step, and its own lens. Never show one judge another judge's answer.

**Claude judges (always).** Use the Agent tool, 4 calls. Use the strongest model you have (for example `model: "opus"`).
1. Slop hunter: find signs of AI writing. Em-dashes, "it's not X, it's Y", lists of three, big claims about significance, synonym cycling, -ing analysis phrases, motivational-poster lines, mentions of research or of the writing itself.
2. Voice judge: does this sound like the writer? Use the voice examples the user gave. If the user named a voice or style guide file, read it. If there are no examples, judge for plain, direct, human writing.
3. Target reader: you are a busy member of the target audience who scrolls past most things. Would you stop and read? Where would you quit?
4. Conversion judge: does the copy make the reader take the one next step? Is the step clear, easy, and worth it?

End each Claude judge prompt with the JSON rule below.

**Outside judges (optional, off by default).** Run them only if the user turned them on.
They call two command-line tools on the user's own computer: the Codex CLI (`codex`, signed in to the user's ChatGPT account) and the Gemini CLI (`gemini`, signed in to the user's Google account). Tell the user this before the first round: the copy goes to OpenAI and Google, and each call can count against the user's plan limits or cost money on a paid plan.

If they are on: build one prompt file from the template below. Put it in a temporary folder. Run these two commands at the same time. `judge-outside.sh` is in this skill's folder, next to this SKILL.md.
- `bash <this skill's folder>/judge-outside.sh chatgpt <prompt-file>`
- `bash <this skill's folder>/judge-outside.sh gemini <prompt-file>`

If a command exits non-zero, skip that judge for this round and say why. Never stop the whole run for one judge. Exit 3 means the CLI is not installed. Exit 4 means the call failed or timed out (often: not signed in). Exit 5 means no valid JSON. Do not start a sign-in for the user.

**JSON rule (every judge).** Reply with JSON only: `{"score": <1-10 number>, "top_fixes": ["...", "...", "..."], "keep": ["..."]}`. If a Claude judge sends no valid JSON, count it as failed. You can check text with `judge-outside.sh extract`.

**Outside prompt template.**
```
You are a tough copy judge. Judge the copy below on four things together:
1. AI-writing signs (em-dashes, "it's not X, it's Y", lists of three, big significance claims, synonym cycling, -ing analysis, motivational-poster lines, mentions of research or writing).
2. Voice: plain, direct, warm, like one person who talks to one reader. Not corporate.
3. Target reader: {READER}. Would a busy one stop and read?
4. Conversion: does it make the reader take this one step: {NEXT_STEP}?
Type of copy: {TYPE}
Give ONE overall score from 1 to 10. Be strict. 8 means ready to publish.
Reply with JSON only, no other text, in this shape: {"score": NUMBER, "top_fixes": ["fix 1", "fix 2", "fix 3"], "keep": ["what works"]}

COPY:
{COPY}
```

## Step 3: Show the table
Show this table every round. Use words and shapes, not color alone.

| Judge | Score | Top fix |
|---|---|---|

Then show the average of the judges that answered, and list failed or skipped judges. Status: "✔ PASS" if the average is 8 or more, "✖ BELOW 8" if not.

## Step 4: Rewrite and repeat
If the status is "✖ BELOW 8" and fewer than 5 rounds are done:
- Rewrite in the writer's voice. Use the voice examples, if any.
- Fix the most-cited problems first. Keep what the judges said to keep.
- Never invent facts, stories, numbers, or quotes. Write `[INSERT: what is needed]` instead.
- Run a new round on the new copy.

## Step 5: Log and finish
Save every round (the copy and the scores) to a log file named `<input-name>.council.md` next to the input file. If the user pasted text, save the log in a temporary folder and give its path. Final report: the status word, the rounds used, the final average, the final copy, and any `[INSERT: ...]` gaps.

## Rules
- Never send, post, or publish anything.
- Do not change the input file.
- No API keys. The Claude panel runs inside Claude Code. The optional outside judges use only the user's own CLI sign-ins.
- Self-check of the JSON step: `bash judge-outside.sh selftest` (needs python3; makes no outside calls).

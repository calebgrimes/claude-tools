---
name: visual-qa
description: Run a visual QA pass on a web page. Screenshots a local HTML file or URL at desktop and phone width in light and dark, judges each shot against rules, fixes failures, and shows a contact sheet and pass/fail table. Use only when the user asks for visual QA, asks to screenshot every size or theme, or asks to check how a page looks. Not for 3D or interactive behavior tests. Not for reviewing charts.
---

# visual-qa

Input: a local HTML file or a URL. Optional: a `rules.md` beside it with page rules.
Output: PNGs in `qa/` beside the file, `qa/contact-sheet.png`, `qa/table.md`.

**Rule: never say the work is done without the table.** Show the user the table and the sheet first.

Helper script: `vqa.py`. It sits next to this SKILL.md, at `${CLAUDE_PLUGIN_ROOT}/skills/visual-qa/vqa.py` when the skill runs from a plugin. If that path does not exist, find the folder that holds this SKILL.md and use the `vqa.py` in it. Below, `VQA` means that path.

It needs Python 3 with Playwright and Pillow: `pip install playwright pillow` and `python -m playwright install chromium`. If the import fails, tell the user these two commands and stop.

## Steps

1. Run the self-test once if unsure: `python3 VQA selftest`. It must print `SELFTEST PASS`.
2. Shoot: `python3 VQA shoot <file-or-url> [extra-theme ...]`.
   - It takes desktop (1440 wide) and phone (390 wide), light and dark.
   - It also finds `data-theme="x"` names in the file and shoots each one. Name more themes as arguments.
   - Add `--out=DIR` to save the PNGs outside the page's folder (use it when you must not touch the site).
   - If `same_as_light` is true for a dark shot, the page has no dark theme. Say so in the reason and tell the user.
   - It prints metrics and saves `qa/metrics.json`. If `h_scroll` is true for a shot, that is a FAIL for the overflow rule.
3. Read every PNG with the Read tool. Look at each one yourself.
4. Start one judge sub-agent. Give it the PNG paths, the base rules below, `rules.md` if it exists, and `metrics.json`. Do not give it your opinion.
5. The judge returns a JSON list: `{"shot":"phone-dark.png","rule":"Contrast","result":"PASS|FAIL","reason":"..."}`. One row per rule per screenshot. Save it as `qa/verdicts.json`.
6. If any row is FAIL, list the fixes and ask the user before you edit the page. After a yes, fix, shoot again, and judge again. Maximum 5 rounds. If round 5 still fails, report NOT DONE and list the open FAILs.
7. Build the sheet and table: `python3 VQA sheet <qa-dir> <qa-dir>/verdicts.json`.
8. Show the user `qa/contact-sheet.png` and `qa/table.md`: view the image and print the table in your reply.

## Base rules (always apply)

- **Readable.** No clipped text. No overflow. No horizontal scroll at phone width.
- **Contrast.** Text is easy to read in every theme.
- **Colorblind-safe.** No red and green pair. Status needs a shape and a word, not color only. Charts use a colorblind-safe palette such as Okabe-Ito.
- **Restraint.** Brand colors and fonts on a plain page. No hero bands, heavy shadows, or decorative footers unless asked.
- **No slop.** No gradient blobs. No emoji as icons. No stock "AI" purple. No lorem ipsum or placeholder text. No centered walls of text. No more than 2 font families.

The user can change these by putting their own rules in `rules.md`.

## Notes

- The judge must give a reason for each FAIL that names the element and the screenshot.
- Judge each theme on its own. A glow or border that works on dark can vanish on light.
- Mark status in the table with a shape and a word: ✔ PASS, ✖ FAIL.
- Do not show the user test runs or throwaway pages.

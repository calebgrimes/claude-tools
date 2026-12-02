---
name: 3d-verify
description: Stage 4 of the 3d-explainer chain. Tests build/index.html in Claude in Chrome through window.__explainer and real clicks, takes screenshots, and writes verify/report.md with PASS or FAIL per check. Use when the user says "verify the 3D page", "test the model", "check the explainer", or when 3d-explainer reaches stage 4. NOT for judging teaching quality (use 3d-teach-review), NOT for editing the page (use 3d-build).
---

# 3d-verify: stage 4

Input: `build/index.html`, `spec/scene-spec.json`. Output: `verify/report.md` and screenshots in `verify/`.
Return a summary of 12 lines or fewer. Do not edit the build. Report only.

Requirement: this stage drives a real browser through the Claude in Chrome extension. If you do not have it, use headless Playwright (see Setup, step 6). Without either, mark the browser checks `◐ SKIPPED`.

## Setup

1. Load the Chrome tools in one call: `ToolSearch` with `select:mcp__claude-in-chrome__tabs_context_mcp,mcp__claude-in-chrome__navigate,mcp__claude-in-chrome__computer,mcp__claude-in-chrome__read_page,mcp__claude-in-chrome__tabs_create_mcp,mcp__claude-in-chrome__tabs_close_mcp,mcp__claude-in-chrome__javascript_tool,mcp__claude-in-chrome__read_console_messages,mcp__claude-in-chrome__resize_window,mcp__claude-in-chrome__find`.
2. If more than one browser is connected, select the one on your own computer.
3. Pick a free port from 8771 up. Never use a port that another local site of the user already uses. From the build folder, start the server in the background: `python3 -m http.server <port> --bind 127.0.0.1` (run with `cd` to the build directory, `run_in_background: true`). It serves only on this computer (127.0.0.1).
4. Create a NEW tab with `tabs_create_mcp`. Open `http://localhost:<port>/`. Never reuse or touch the user's tabs.
5. Wait for ready: poll `window.__explainer && window.__explainer.ready` with `javascript_tool`. Time limit 20 seconds. If it times out, read the console, record FAIL, and go to the report.
6. If Chrome is not connected, use headless Playwright if it is installed. Serve the same way and take the same screenshots.
7. Chrome will not size a window below 500 px. To test 390 px, load the page in a same-origin iframe of 390 px width and test inside it. Check `scrollWidth <= innerWidth` in the iframe.
8. Leave the user's own tabs alone. Open and close only your own tab.
9. At the end, close your tab. Stop the server (`kill` the background job). Do both even if a check failed.

If Write refuses to save the report, return the full report text. The conductor saves it.

If a Chrome call times out once, use `read_page`. If it fails twice, stop and report NOT DONE with the reason.

## Checklist

Drive each check through `window.__explainer` first. Then repeat the main ones with a real click on the real button.

| # | Check | How | Pass when |
|---|---|---|---|
| 1 | Page loads | ready flag | `ready === true` in 20 s |
| 2 | No console errors | `read_console_messages`; `__explainer.errors` | zero errors. Ignore "GPU stall due to ReadPixels". |
| 3 | WebGL context | `document.querySelector('canvas')` and `renderer` exists; `!!document.createElement('canvas').getContext('webgl2')` | true |
| 4 | Part ids match spec | compare `partIds` to spec | same set |
| 5 | Every part selectable | for each id: `select(id)`, then `state().selected === id` | all pass |
| 6 | Select by real click | click 3 parts by screen position; click the parts list rows | selected id matches |
| 7 | Clear selection | `clearSelection()`, Esc, click empty space | `selected` is null |
| 8 | Explode 0 and 1 | `explode(0)`, `explode(1)`; slider by real drag | `state().explode` is 0 and 1; screenshot differs |
| 9 | Every mode | for each mode: `setMode(id)` | `state().mode === id`, no new error |
| 10 | Every fault | `runFault(id)` (predict) then `revealFault()` then `clearFault()` | `state().fault` set then null; no error. Also test one fault with real clicks: pick a choice, press Reveal, press Restore. |
| 11 | Tour forward | `tour.start()` then `next()` until the end | `tourIndex` rises by 1 each time; reaches last step |
| 12 | Tour back | `prev()` to the start, then `stop()` | `tourIndex` falls; after stop it is -1 |
| 13 | Preset views | for each view button: `setView(name)` and real click | no error; camera changes |
| 14 | Reset | `reset()`, `R` key | explode 0, selection null, default view |
| 15 | Labels toggle | `toggleLabels(true)`; select a part with many neighbors | `visibleLabelCount <= 8` |
| 16 | Flows toggle | `toggleFlows(false)` then `true` | `particleCount` is 0 then more than 0 |
| 17 | Keyboard | press `E`, `R`, `L`, `F`, `Tab`, `Enter`, `Esc`, `Space`, `?` | each effect shows in `state()` or on screen |
| 18 | Narrow width | `resize_window` to 390 x 844 | `document.documentElement.scrollWidth <= innerWidth`; controls reachable |
| 19 | Frame rate | wait 3 s, `fps()`; again during explode | `>= 30` (note: software GL may be lower; say so) |
| 20 | Text fallback | the parts list exists and has one row per part | yes |
| 21 | Theme | toggle theme; read computed body background | background changes; no error |
| 22 | Reduced motion | `matchMedia('(prefers-reduced-motion: reduce)')` handler exists in source | present |

If a check cannot run, mark it `◐ SKIPPED` with the reason. A skip is not a pass.

## Flow tree stage (paths, not single controls)

Run this stage after the 22 checks above. The checks test one control at a time. This stage tests a path: one action, then the next. Bugs hide in paths, for example a fault while the model is exploded, or a reset after a fault.

The script `flow-tree.mjs` is in this skill's folder. It reads the spec and writes two files in your project. It does not use the network and deletes nothing.

1. Build the tree. From the project folder run:
   `node <this skill's folder>/flow-tree.mjs spec/scene-spec.json verify/flow-tree.md --json`
   This writes `verify/flow-tree.md` (the tree, one row per path) and `verify/flow-tree.json` (the same paths with the expected state after each step). Write the tree before you test.
2. The root is page load. The actions come from the spec: pick a mode, inject a fault, explode or collapse, start the tour, select a part, reset. The script uses the first and last mode, the first and last fault, and the first fault's cause part. It goes to depth 3. It drops repeated steps, no-op steps, and any step after a reset.
3. Walk every path in the page with `javascript_tool`. Serve the project folder (not `build/`) with the same python server and open `/build/`. The page then loads the tree with `fetch('/verify/flow-tree.json')`. Do not paste the JSON: it is about 40 KB. Run this one call. It took 0.5 s for 118 paths. Call `reset()` before each path.

```
const X = window.__explainer, out = [], T = await (await fetch('/verify/flow-tree.json')).json();
const act = a => { const [k, id] = a.split(':'); k==='mode' ? X.setMode(id) : k==='fault' ? X.runFault(id)
  : k==='explode' ? X.explode(X.state().explode > 0.5 ? 0 : 1) : k==='tour' ? X.tour.start()
  : k==='select' ? X.select(id) : X.reset(); };
for (const p of T) { X.reset(); X.errors.length = 0; let bad = '';
  for (const s of p.steps) { act(s.action); const st = X.state();
    for (const [k, v] of Object.entries(s.expect)) if (JSON.stringify(st[k]) !== JSON.stringify(v)) { bad = `${s.action}: ${k}=${JSON.stringify(st[k])}, wanted ${JSON.stringify(v)}`; break; }
    if (!bad && X.errors.length) bad = `${s.action}: console error ${X.errors[0]}`; if (bad) break; }
  out.push([p.id, bad || 'ok']); }
JSON.stringify(out)
```

4. Wait for animation. `explode()` and tour moves animate. If a path fails on `explode` only, wait 1 second after each step and test again before you record FAIL.
5. Real clicks. Pick 3 paths: one that ends in `reset`, one with a fault, one with the tour. Walk each with real clicks on the real buttons and compare `state()` after each step. Take a screenshot at the end of each: `07-flow-<id>.png`.
6. Report. Add one row per path to `verify/report.md` in a second table titled "Flow paths". Use the check number `F<id>`, for example `FP04`.
   - `✔ PASS`: every step matched. Evidence: the step count, for example "3 steps ok".
   - `✖ FAIL`: name the step, the key, the value you got, and the value you wanted.
   - `◐ SKIPPED`: give the reason, for example "tour cannot start: no tour in spec".
   Count these rows in the Result line.
7. Selection rule. The table in `flow-tree.mjs` (`RULES`) says what each action keeps or clears. Lines marked `observed` come from the page, not from the 3d-build contract. Say so in the report. Example: a fault clears the selection, a mode change keeps it. If the product rule is different on purpose, edit `RULES`. Do not edit the build.
8. Self-test the script: `node <this skill's folder>/flow-tree.test.mjs` must print PASS.

## Visual check (last step)

After the checks and the flow stage pass, look at the page at desktop width, at 390 px, and in the light and dark theme. Use the screenshots from the list below. Look at each one. Check alignment, clipping, title size, and contrast. Add one line to `verify/report.md` with the result. Do not return PASS if any screenshot shows clipped or overlapping text.

## Screenshots

Save these to `verify/`. Use the `computer` screenshot action. Then save with a file name:

1. `01-assembled.png`: after `reset()`.
2. `02-exploded.png`: after `explode(1)`.
3. `03-selected.png`: one part selected, panel open.
4. `04-fault-reveal.png`: one fault after the last ripple step.
5. `05-tour-step.png`: tour step 4 or 5.
6. `06-mobile.png`: 390 px wide.
7. `07-flow-<id>.png`: end of each real-click flow path (flow tree stage).

If the tool cannot save to disk, use JavaScript `canvas.toDataURL` for the canvas. Save the data with the Write tool, or with a node script that reads the data from a file. Never put the data into a shell command. Say in the report how you saved each file. Look at each image. If an image is blank or black, mark check 3 FAIL.

## Report format

Write `verify/report.md`:

```
# Verify report
Build: build/index.html  Date: <date>  Browser: <name>  Port: <n>
Result: <n> PASS, <n> FAIL, <n> SKIPPED

| # | Check | Result | Evidence |
|---|---|---|---|
| 1 | Page loads | ✔ PASS | ready in 2.1 s |
| 5 | Every part selectable | ✖ FAIL | select("coil_a") left selected=null |

## Failures
1. Check 5. Symptom: ... Likely area: ... (file area, for example "select() handler" or "picking: hit mesh layer")

## Screenshots
01-assembled.png ...
```

Rules:

1. Use "✔ PASS", "✖ FAIL", or "◐ SKIPPED". Shape, then word.
2. Do not use color as the only signal.
3. Each FAIL names the exact symptom (the call and the value you got) and the likely area of `build/index.html`.
4. Evidence is a number, a value, or a file name. Not "looks fine".
5. Log counts of console errors and their first 3 messages.

## Summary to return

- Counts of PASS, FAIL, SKIPPED.
- The FAIL list, one line each.
- Paths of the report and screenshots.
- Confirm the tab is closed and the server is stopped.

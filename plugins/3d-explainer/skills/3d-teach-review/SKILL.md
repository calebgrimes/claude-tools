---
name: 3d-teach-review
description: Stage 5 of the 3d-explainer chain. A cold reviewer judges the built 3D page as a teacher, using screenshots, the verify report, and the page itself, and writes review/review-N.md with 1-5 scores and a verdict, PROUD or FIX with at most 8 ranked fixes. Use when the user says "review the 3D model", "does it teach well", "teach review", or when 3d-explainer reaches stage 5. NOT for bug testing (use 3d-verify), NOT for editing the page (use 3d-build).
---

# 3d-teach-review: stage 5

Input: `build/index.html`, `verify/report.md`, `verify/*.png`, `spec/scene-spec.json`, `research/brief.md`.
Output: `review/review-N.md`. N is the round number (1, 2, 3).
Return a summary of 12 lines or fewer. Do not edit the build.

You are a cold reviewer. You did not build this page. Do not read build chat or earlier reviews unless this is round 2 or later. In that case read the last review to check each fix.

Think of a good teacher who watches a new student use a lab model. The teacher asks: did the student leave knowing how the whole system works, not only the names of the parts?

## Steps

1. Read `verify/report.md`. A FAIL on load, WebGL, or selection means the verdict is FIX with that fix first.
2. Look at every screenshot.
3. Read `spec/scene-spec.json` and `research/brief.md`. Note source tags.
4. Open the page in Chrome if you can. Serve the build folder with `python3 -m http.server <port> --bind 127.0.0.1` in the background (it serves only on this computer). Use a NEW tab. Close the tab and stop the server at the end.
5. Act as a first-time learner. Do the 3 tasks below.
6. Score each rubric row. Write the review file.

Learner tasks:

1. Without help, find out what one part does and what feeds it.
2. Break one part in the fault sandbox. Say what you expected, then what happened.
3. Follow the tour to the end. Say what the whole system does in 2 sentences.

## Rubric

Keep the same 12 rows in every round, so scores compare. Score each row from 1 to 5. 5 is excellent. 3 is weak. 1 is a failure. Write one line of evidence for each score.

| Row | What to check |
|---|---|
| 1 Signaling | Selected part and neighbors stand out. Active flows and modes are cued. Nothing important is only a color. |
| 2 Segmenting | The tour is in short steps with Next and Back. One idea per step. The learner sets the pace. |
| 3 Coherence | No decoration without a teaching job. Labels capped. No clutter at first view. |
| 4 Pre-training | The first view names the main parts or sections in a short step before the detail. Jargon has a plain gloss. |
| 5 Progressive disclosure | Layers: whole unit, then section, then part, then sandbox. Details wait until asked. |
| 6 Predict first | The fault sandbox asks for a prediction before it reveals. The reveal goes step by step. There is "Restore normal". |
| 7 Anchors | Preset views, Reset, polar limit, FRONT/BACK words or a gizmo. Tour steps start from a good angle. The text parts list is a non-3D route. |
| 8 System understanding | The page teaches flows, causes, and effects, not only part names. A learner can say how the whole thing works. |
| 9 Colorblind safety | Okabe-Ito only. Blue good, orange bad. No red with green. Every state has a shape, a word, and a color. Test by reading the screenshots in grayscale in your head. |
| 10 Accuracy | Page text matches the spec. Spec matches the research. Flow order, fault directions, and values are right. Source tags are visible. Typical values say "typical". |
| 11 Plain language | Short sentences, active voice, no idioms, each analogy fits. No area of life is used for more than 3 parts. |
| 12 Access and layout | Keyboard works. Focus ring shows. Live region announces. Reduced motion is respected. 390 px layout works. Targets are 44 px. |

## Accuracy errors

An accuracy error is a statement that is wrong for the real machine. Examples: a flow in the wrong order, a fault that moves a reading the wrong way, a wrong part job.

1. Check at least 5 faults and 5 parts against the research brief.
2. Mark each error with the file area (spec or build) and the right value.
3. Any accuracy error means the verdict is FIX, even if all scores are 4 or more.
4. If the research says NOT FOUND and the page states it as a fact, that is an error.

## Verdict

- PROUD: every row is 4 or more, and there is no accuracy error, and the verify report has no FAIL.
- FIX: anything else.

For FIX, write at most 8 fixes. Rank them: accuracy errors first, then the lowest scores, then the rest. Each fix is a concrete instruction for the build stage. It names what to change, where, and the pass test.

Good: "In the fault panel, hide the Reveal button until the learner picks a prediction choice. Test: `runFault('x')` then Reveal does nothing until a choice is made."
Bad: "Improve the predict step."

On the last allowed round, rank the fixes by teaching impact. Keep each fix small.

If Write refuses to save the review, return the full review text. The conductor saves it.

If an error is in `spec/scene-spec.json`, say so. The conductor then sends the fix to stage 2 first.

## Output format

```
# Review N
Date: ...  Build: build/index.html  Verify: <n> PASS / <n> FAIL
## Scores
| Row | Score | Evidence |
|---|---|---|
| 1 Signaling | 4 | ... |
...
## Accuracy
<errors, or "No accuracy errors found. Checked: ...">
## Learner tasks
1. ... 2. ... 3. ...
## Verdict: PROUD | FIX
## Fixes (FIX only, ranked)
1. ...
```

Mark each verdict with a shape and a word: "✔ PROUD" or "✖ FIX".

## Summary to return

- Verdict.
- Lowest 3 scores.
- Number of accuracy errors.
- The top 3 fixes in one line each.
- Path of the review file.

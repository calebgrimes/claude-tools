---
name: 3d-explainer
description: Chain entry point and conductor guide for building an interactive 3D teaching model of any machine or system (HVAC unit, engine, heart, plumbing, network). Runs 6 stages - research, scene spec, build, verify in Chrome, teach review, publish. Use when the user says "3D model", "explode view", "take apart", "interactive model of", "teaching model", "wireframe model", or "/3d-explainer". NOT for static charts, NOT for 2D diagrams, NOT for a game or a CAD file.
---

# 3d-explainer: the chain

You build a web page. A learner can take a machine apart on the page, read labels, watch flows, switch modes, break a part, and follow a guided tour.

Think of a good field guide. It has a map, a parts list, and a tour. This chain builds all three in one HTML file.

## The chain

| Stage | Skill | Writes | Suggested model |
|---|---|---|---|
| 1 research | (this file, brief template below) | `research/brief.md` | mid-size |
| 2 scene spec | `3d-scene-spec` | `spec/scene-spec.json` | strongest |
| 3 build | `3d-build` | `build/index.html` | strongest for the first build, mid-size for fix rounds |
| 4 verify | `3d-verify` | `verify/report.md` + screenshots | mid-size |
| 4b visual check | you, by eye | `qa/` (screenshots) | mid-size |
| 5 teach review | `3d-teach-review` | `review/review-N.md` | strongest |
| 6 publish | (this file, below) | the HTML file, hosted | you |

Stage 4b is a quick look. After stage 4 passes, take screenshots of `build/index.html` at a desktop width and a phone width (390 px), in the light and dark theme. Look at each one. Check alignment, clipping, and text size. Save them in `qa/`. Do this before stage 5 and before publish.

If review says FIX, go to stage 3 with the fix list. Then run stage 4 and stage 5 again.
Stop after 3 fix rounds, or at PROUD. After 3 rounds, report the open fixes to the user.

## Folder layout

```
<project>/
  research/brief.md
  spec/scene-spec.json
  spec/validate.mjs
  build/index.html        (local file:// copy)
  verify/report.md
  verify/*.png
  review/review-1.md, review-2.md, ...
```

## The handoff rule

1. Each stage reads only the files named for it.
2. Each stage writes one handoff file (stage 4 also writes screenshots).
3. Each stage returns a summary of 12 lines or fewer.
4. Do not pass long text in chat. Point to the file.

| Stage | Reads |
|---|---|
| 1 | The user request. Public sources. |
| 2 | `research/brief.md` |
| 3 | `spec/scene-spec.json`. In a fix round: also the latest `review/review-N.md`. |
| 4 | `build/index.html`, `spec/scene-spec.json` |
| 5 | `build/index.html`, `verify/report.md`, `verify/*.png`, `spec/scene-spec.json`, `research/brief.md` |

## Ports, write refusals, timing

1. Each stage uses its own local port, from 8771 up. Never use a port that another local site of the user already uses.
2. Verify and review workers can get a refusal from the Write tool. Put this in their brief: "If Write refuses, return the full report text." The conductor saves it to the named file.
3. Timing seen in the first real run (a rooftop HVAC unit): spec 20 min, first build 16 min, fix rounds 20 to 65 min, verify 6 to 90 min, review 8 to 10 min.

## Model tier

If your setup lets you pick a model for each worker, set it on every worker call. Use the strongest model where the table says so. Use a mid-size model for the rest.

- Stage 2 needs domain judgment.
- Stage 3: use the strongest model for the first build. A fix round with a clear fix list can use a mid-size model.
- Stage 5: use a fresh worker. It must not see the build chat.

## Run in conductor mode

1. Make the project folders.
2. For each stage, start one worker. Name the stage skill in its brief: "Use the 3d-scene-spec skill."
3. Give the worker the project path, the input files, and the output file.
4. Read the 12-line summary. Do not read the full handoff file unless a stage fails.
5. If stage 2 validation fails twice, read the validator output and fix the brief or the spec.
6. After stage 5, if FIX, start stage 3 with the review path. Count the round.
7. Publish (stage 6). Open the final `build/index.html` for the user.
8. End with one status line: DONE or NOT DONE, round count, last verdict.

## Stage 6: Publish

The result is one HTML file, `build/index.html`. It works from `file://`. It loads three.js from a CDN, so a viewer needs an internet connection.

1. To share it, put the file on any static web host. Check that your host allows scripts from `cdn.jsdelivr.net`.
2. Optional, only if your Claude setup can publish claude.ai artifacts: the pattern for `make-artifact.mjs` is in `3d-build/references/patterns.md`. Publish early, as soon as the builder's own smoke test passes. Later rounds republish to the same file path.
3. Keep `build/index.html` as the local copy. Give the file to the user.

## Stage 1: research brief

Start a worker. Use web search and fetch. Write `research/brief.md` from this template.

Mark every fact with one source tag:

- VERIFIED: read in a named source today. Give the source.
- INFERRED: the logic of the machine implies it.
- TYPICAL: a normal value for this class of machine.
- NOT FOUND: you looked and found nothing. Say so. Do not guess.

Template:

```
# Subject brief: <machine name and model>
## 1. Identity
Maker, model, size, capacity, dims with units. Source tag for each.
## 2. Layout
Axis convention (which way is front, up, left). Sections from end to end (name, x range).
## 3. Parts
Table: id, name, short name, section, circuit/group, shape, position, size, source tag.
Positions are relative to the unit. Use real units.
## 4. Connections
Table: from, to, kind (refrigerant|air|power|signal|condensate|...), label.
## 5. Flows
For each flow: kind, route as an ordered part list, state change along the route
(for example gas -> liquid), direction.
## 6. Modes
Each mode: which parts and flows are active. One sentence of narration.
## 7. Faults
For each fault (6-10): cause part, the readings that change (low|high|normal|zero),
the spread of effects in order (3-6 steps), the safety response, the lesson.
## 8. Typical values
Normal readings with units. Say they are examples.
## 9. Words
Plain-English gloss for each jargon term. One analogy per major part
(vary the areas of life, so that no one area dominates).
## 10. Open gaps
Everything marked NOT FOUND.
```

Rules for the researcher:

- Write short sentences. Give numbers with units.
- Find the real order of parts along each flow. Stage 2 depends on it.
- For each fault, write the direction of each reading (up or down), not only the name.
- Return 12 lines or fewer.

## After the chain

Add a short note in the project folder if the subject needs a later update. Do not edit the stage skills inside a project run.

## Credits

The built page loads three.js (MIT license, https://threejs.org) from the jsDelivr CDN.

---
name: 3d-scene-spec
description: Stage 2 of the 3d-explainer chain. Turns a subject research brief (research/brief.md) into spec/scene-spec.json, the one data file that drives a 3D teaching model (parts, positions, links, flows, modes, faults, tour), and checks it with spec/validate.mjs. Use when the user says "scene spec", "write the scene spec", "turn the brief into a spec", or when 3d-explainer reaches stage 2. NOT for building the page (use 3d-build), NOT for research (use 3d-explainer stage 1).
---

# 3d-scene-spec: stage 2

Input: `research/brief.md`. Output: `spec/scene-spec.json` and `spec/validate.mjs`.
Return a summary of 12 lines or fewer. Read no other file.

The spec is the single source of truth. Labels, the side panel, flows, faults, and the tour all read it. Think of it as the score for an orchestra. If the score is wrong, every player is wrong.

## Steps

1. Read the brief in full.
2. Choose the axis convention. Write it in `unit.axes`. Example: "x = length, left to right as seen from the front; y = up; z = depth, front is +z".
3. Define sections along x. Sections must not overlap.
4. Define parts. Follow the geometry rules.
5. Define links, flows, modes, faults, baseline, tour.
6. Copy `references/validate.mjs` to `spec/validate.mjs`. Adapt it only if you add a shape or key.
7. Run `node spec/validate.mjs spec/scene-spec.json`.
8. If it fails, fix the spec. Run again. Repeat until PASS.
9. Return the summary: part count, flow count, fault count, tour length, PASS.

## The JSON contract

Keep these key names exactly.

```
{
  "unit": { "name", "model", "size" or "size_<unit>", "dims_in", "axes", "note" (optional) },
  "sections": [ { "id", "name", "x0", "x1", "explode": [dx,dy,dz] } ],
  "parts": [ {
    "id", "name", "short",
    "section", "circuit",
    "shape", "pos": [x,y,z], "size": [sx,sy,sz], "rot": [deg],
    "explode": [dx,dy,dz], "explodeStage": 1,
    "source": "VERIFIED|INFERRED|TYPICAL",
    "what", "job", "inputs": [], "outputs": [],
    "analogy", "if_fails", "signs": []
  } ],
  "links": [ { "from", "to", "kind", "label" } ],
  "flows": [ {
    "id", "kind", "circuit", "name",
    "points": [[x,y,z]],
    "segments": [ { "from_t", "to_t", "state", "label" } ],
    "passes": [ "part ids" ]
  } ],
  "modes": [ { "id", "name", "active_parts": [], "active_flows": [], "narration" } ],
  "faults": [ {
    "id", "name", "cause_part",
    "readings": { "name": "low|high|normal|zero" },
    "ripple": [ { "part", "effect" } ],
    "safety_response", "lesson",
    "reading_words": { "reading": "OFF · not running" }   (optional)
  } ],
  "baseline": { "suction_pressure_psig", "discharge_pressure_psig", "superheat_F", "subcooling_F", "supply_air_F", "return_air_F", "outdoor_F", "note" },
  "tour": [ { "step", "title", "focus", "narration", "frame": [part ids] (optional) } ]
}
```

Field notes:

- `unit.size` or `unit.size_<unit>`: the unit needs one of these keys. Use `size_<unit>` to name the measure, for example `size_tons`.
- `unit.dims_in`: the size in inches, as an object `{L, W, H}`. Example: `{"L": 215.375, "W": 94, "H": 78.5}`.
- `unit.note`: optional. Round shapes (cylinder, fan_axial, motor) use `size` as [diameter, length, diameter]. `rot` turns the length axis.
- `parts[].short`: 3 words or fewer. The label in the scene uses it.
- `parts[].circuit`: `"A"`, `"B"`, or `null`. Example: a refrigerant circuit "A". Other subjects can use this field for any grouping.
- `flows[].circuit`: the same values as `parts[].circuit`.
- `parts[].shape`: one of `box`, `panel`, `coil`, `fan_axial`, `blower`, `motor`, `cylinder`, `valve`, `sensor`, `pipe_node`, `damper`, `filter_bank`, `heater`, `board`. Add new shapes for other subjects (for example `chamber`, `vessel`, `router`). Name each new shape in the spec `unit.note` and tell stage 3.
- `parts[].pos`: the center. `size` is the full extent on each axis.
- `parts[].rot`: optional, degrees `[rx,ry,rz]`.
- `parts[].explode`: the offset when fully exploded. `explodeStage`: 1 to 4. Stage 1 moves first (skin panels). Higher stages are deeper parts.
- `parts[].source`: copy the brief tag. If the brief says NOT FOUND, use TYPICAL and say so in `what`.
- `flows[].points`: 4 or more points. Order follows the real path. `segments` use t from 0 to 1 along the path.
- `flows[].segments[].state`: a word such as `gas`, `liquid`, `mix`, `air_in`, `air_out`, `condensate`, `power`. Stage 3 maps each state to a shape, word, and color.
- `baseline`: one flat object. Each reading key holds one typical value. Name baseline keys as `<reading>_<unit>`. Other subjects use their own flat reading keys plus `note`.
- `faults[].readings`: Fault readings use the bare `<reading>` name. A reading with no baseline number is allowed and shows as a word only. Values: `low`, `high`, `normal`, `zero`.
- `faults[].ripple`: 3 to 6 steps, in the order the effect spreads.
- `tour[].frame`: optional list of part ids. The camera must fit all of them in that step. Use it when the focus is one small part, or when the text names other parts. Example: focus `comp_A1`, frame `["comp_A1","comp_A2","contactors"]`. Without a frame, a step on one small part looks bad.
- `faults[].reading_words`: optional. A reading can have no meaning in a fault state (superheat with the compressors off). Map that reading to a word: `{"superheat": "OFF · not running"}`. Each key must be a `readings` key.
- `links[].kind`: per subject. Example: `refrigerant`, `air`, `power`, `signal`, `condensate`.

## Geometry rules

1. Use real units from the brief. Keep the model near 10 to 20 scene units long. Scale all parts by one factor.
2. Put the origin at the floor center of the unit. y = 0 is the floor.
3. A part must lie inside its section x range: `pos[0] - size[0]/2 >= x0` and `pos[0] + size[0]/2 <= x1`.
4. No two boxes may intersect, assembled or exploded. Exceptions: pipes and `pipe_node`; skin panels against internals.
5. Leave a gap of at least 0.02 units between neighbors.
6. Use axis-aligned offsets for `explode`. Lift skin up or out first. Move deep parts along a clear path that does not cross others.
7. Explode offsets grow with depth: stage 1 about 2 units, stage 4 about 5 units.
8. Flow points pass through the center or ports of every part in `passes`, in order.
9. Keep skin panels thin: size 0.05 to 0.1 on the thin axis.
10. Give each part a size that a learner can see at the default camera. Merge tiny parts (screws, wires) into one part or leave them out.
11. 20 to 40 parts is a good range. Over 60 parts, merge.

## Text rules

All learner-facing text uses plain English. This includes `what`, `job`, `analogy`, `if_fails`, `signs`, `narration`, `lesson`, `effect`, `label`.

1. Short sentences. Active voice. No idioms.
2. `what`: 1 sentence. `job`: 1 or 2 sentences about the role in the whole system.
3. `analogy`: one per part. Vary the areas of life: nature, sports, music, travel, building, gardening, medicine, body, weather, rivers. Count the areas of life across ALL parts. Use one area for at most 3 parts. A first real run found boats 6, body 6, hiking 5, farm 4, which is too many in each. Identical parts (for example 4 fan motors) may share one analogy.
4. `signs`: at most 3 items. Each says what a person can see, hear, or measure.
5. If a jargon word appears, give a plain gloss at first use: "expansion valve (it drops the pressure)".
6. Tour: 10 to 14 steps. Order: big picture, each loop or system in turn, control and safety parts, big picture again. Put one idea in each step. `focus` is a part id or a flow id. Narration is 1 to 3 short sentences.
7. Fault `ripple` effects say what changes and why: "Less air crosses the coil. The coil gets too cold."
8. Mark baseline values as typical examples.

## Validation script requirements

`spec/validate.mjs` runs on node. It reads the JSON path from argv. It checks:

1. JSON parses. All contract keys exist.
2. All ids are unique (sections, parts, flows, modes, faults).
3. Every reference resolves: `part.section`, `links.from/to`, `flows.passes`, `modes.active_parts/active_flows`, `faults.cause_part`, `ripple.part`, `tour.focus`.
4. Every part lies inside its section x range.
5. No box intersections, assembled and fully exploded. Skip pipes and `pipe_node`. Skip skin panels against internals (shape `panel`).
6. Flow segments cover t from 0 to 1 with no gap and no overlap.
7. `short` has 3 words or fewer. `signs` has 3 items or fewer. `explodeStage` is 1 to 4. `source` is one of the three tags.
8. Each fault `readings` key equals a `baseline` key, or equals a `baseline` key without its `_<unit>` suffix. A key with no match prints a warning. Ripple has 3 to 6 steps. Tour has 10 to 14 steps.
9. If present: `tour[].frame` ids are parts. `faults[].reading_words` keys are `readings` keys.
10. Print each warning and each failure on its own line. Print `PASS` and exit 0 only if there are no failures. Else exit 1.

A reference script is in `references/validate.mjs`. Copy it. Do not rewrite it from nothing. It only reads the spec file and prints to the terminal.

## Self-check before you return

- Does every flow pass through real parts in real order?
- Does every fault change the readings in the right direction?
- Does every part have all text fields?
- Does the tour end on the big picture?

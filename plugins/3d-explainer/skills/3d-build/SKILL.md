---
name: 3d-build
description: Stage 3 of the 3d-explainer chain. Builds ONE self-contained build/index.html (three.js 0.186.1, wireframe look, explode, labels, flows, modes, fault sandbox, guided tour, side panel, parts list) from spec/scene-spec.json. Also runs fix rounds from a review file. Use when the user says "build the 3D page", "build the explainer", "fix round", or when 3d-explainer reaches stage 3. NOT for writing the spec (use 3d-scene-spec), NOT for testing (use 3d-verify), NOT for a 2D chart.
---

# 3d-build: stage 3

Input: `spec/scene-spec.json`. In a fix round, also the latest `review/review-N.md`.
Output: `build/index.html`. Return a summary of 12 lines or fewer.

Read `references/patterns.md` before you write code. It holds the tested code for each pattern.

## Rules for the file

1. One file. No build step. The spec is embedded: `<script type="application/json" id="scene-spec">...</script>`. Read it with `JSON.parse(document.getElementById('scene-spec').textContent)`.
2. The file must work from `file://`. Load three.js only from the import map below. Load fonts and CSS inline. Use system fonts.
3. Put the import map BEFORE every module script.
4. Pin the version. Never use `latest`.
5. Build the scene from the spec. Do not hard-code part data in the JS. A new spec must give a new model with no JS change (except new shapes).
6. If the CDN fails or WebGL is missing, show a plain message and the text parts list. Never show a blank page.
7. While loading, show the line "Loading 3D model...".

Import map:

```html
<script type="importmap">
{ "imports": {
  "three": "https://cdn.jsdelivr.net/npm/three@0.186.1/build/three.module.js",
  "three/addons/": "https://cdn.jsdelivr.net/npm/three@0.186.1/examples/jsm/"
} }
</script>
```

Modules to import: `OrbitControls`, `CSS2DRenderer`, `CSS2DObject`, `LineSegments2`, `LineSegmentsGeometry`, `LineMaterial` (all under `three/addons/`).

three.js is MIT licensed. Add a line in the page footer: "Built with three.js (MIT)."

## Look

1. Build each part from primitives (Box, Cylinder, Torus). Choose the primitive from `shape`. Add a builder for each new shape.
2. Draw edges with `EdgesGeometry(geo, 25)`, then `LineSegments2` with `LineMaterial` at 1.5 to 2.5 px. Set `lm.resolution` and update it on resize.
3. Add a ghost face mesh under each part: opacity 0.06 to 0.15, `depthWrite:false`, `polygonOffset`, `FrontSide`.
4. Use a dark navy background `#0B1220` in dark theme and a light neutral in light theme. Add a `GridHelper` floor.
5. FOV 35 to 45.
6. Fade far parts by hand: opacity 0.35 to 1.0 by camera distance. `LineMaterial` does not use fog.
7. No bloom, glow, reflections, or shadows. They teach nothing.

## Colors: Okabe-Ito only

This is a colorblind-safe palette.

| Name | Hex | Use |
|---|---|---|
| Orange | `#E69F00` | bad, fault, warning, hot |
| Sky blue | `#56B4E9` | good, normal, cool, thin lines on dark |
| Bluish green | `#009E73` | second system, use sparingly |
| Yellow | `#F0E442` | selected, focus ring |
| Blue | `#0072B2` | good, normal, lines on light theme |
| Vermilion | `#D55E00` | strong fault |
| Reddish purple | `#CC79A7` | second flow type (for example air) |
| Black | `#000000` | text on light |
| Gray | `#9AA4B2` | neutral, dim |

1. Blue means good. Orange means bad.
2. Never pair red with green. Do not use pure red or pure green.
3. Every state has a shape, a word, and a color. Color is the third signal.

| State | Shape | Word | Color |
|---|---|---|---|
| Normal | solid line, "●" | NORMAL | blue |
| Selected | thick line, brackets "[ ]" | SELECTED | yellow |
| Fault | dashed outline, "▲" | FAULT | orange |
| Dim | thin line | none | gray |
| Gas | hollow ring particle "○" | GAS | sky blue |
| Liquid | solid large dot "●" | LIQUID | blue |
| Mix | alternating | MIX | purple |

Readings: `▲ HIGH`, `▼ LOW`, `● NORMAL`, `✖ ZERO`. High and low use orange. Normal uses blue. Zero uses vermilion with a bold border.

Map each flow `state` to a particle shape, a word, and a color. Show a legend with words and shapes. The legend is always visible.

## Features (all required)

### Selection and picking
1. Build an invisible hit mesh per part on layer 1. Use `userData.part`. Use pointer events, not mouse events.
2. A click is a pointer move under 5 px between down and up. A longer move is an orbit.
3. Hover works only for `pointerType === 'mouse'`. A tap selects.
4. Skip `dim` and `hidden` parts when picking.
5. Click on empty space clears the selection.
6. Selection highlights the part and its link neighbors. Dim the rest. One function `setState(part, 'normal'|'selected'|'neighbor'|'dim'|'hidden')` sets all looks.
7. Double-click flies the camera to fit the part. Keep the view direction. Time 700 ms.

### Camera framing for tour steps
1. Fit the step's `frame` list with one box per part (corners of each box). Do not use one union box.
2. Try 4 corner views. Keep the view with the fewest blockers in front of the focus.
3. Ghost the big blockers for that step.
4. A tour step on one small part looks bad without a `frame`.
5. Code: `fitPose`, `focusPose`, `blockersAt` in `references/patterns.md`.

### Labels
1. Use CSS2D labels. The overlay has `pointer-events:none`.
2. Show at most 8 labels at once. Default: none, or up to 5 key parts. Show a label on hover, on select, and for the neighbors of the selected part.
3. Label text is the `short` name. 14 px or larger. Solid background, 1 px border.
4. Fade by distance. Fade to 0.25 when a closer part hides the anchor.
5. `toggleLabels(bool)` and a Labels button.
6. Priority tags are: selected, cause, affected, tour focus. They never hide. If they overlap, they move down in 18 px steps (at most 6) and get a leader line.
7. Other tags hide on overlap. Clamp every tag inside the canvas.
8. Clear the selection when a fault starts.
9. A mode change or a fault ends the tour.
10. Starting the tour clears the mode, the fault, and the selection.
11. Selecting a part keeps the tour running.
12. A mode change keeps the selected part.
13. A fault keeps the current mode.
14. Reset clears the mode and the tour.

### Explode
1. One slider `t` from 0 to 1. Staged by `explodeStage`. Position = home + explode * ease(stage window of t).
2. Buttons "Explode" and "Assemble" tween `t` in 600 to 1000 ms. The slider sets `t` directly.
3. Per-part pull: the side panel has a "Pull out" button. It moves that part alone.
4. One dashed leader line per part from home to current spot. Use one `LineSegments`. Call `computeLineDistances()` after each update. Hide when `k < 0.02`.
5. Slider is an `<input type="range">` with a label and `aria-valuetext` ("Explode 40 percent").

### Camera
1. `OrbitControls`: damping on, `maxPolarAngle = Math.PI * 0.49`, `minPolarAngle = 0.15`, min and max distance, `touches` ONE = rotate, TWO = dolly+pan.
2. Preset view buttons: Front, Side, Top, 3/4. Each flies the camera. `setView(name)`.
3. Reset button and `R` key. Call `controls.saveState()` after setup.
4. Add words "FRONT" and "BACK" on the floor, or a small axis gizmo.
5. `canvas.style.touchAction = 'none'`.

### Flows
1. One `CatmullRomCurve3` per flow from `points`. One `InstancedMesh` per flow. Use `getPointAt`.
2. For each segment, set particle shape, size, spacing, color from `state`. Show the state word as a chip beside the flow. Add arrowhead cones for direction.
3. Show a strip of state chips: "Pressure HIGH / LOW", "Temperature HOT / COLD", as words with icons.
4. Particle speed ties to one "load" or "speed" slider where the subject has one.
5. A visible Pause/Play flow button. Respect reduced motion.
6. `toggleFlows(bool)` and a Flows button.

### Signal wires
1. Draw one thin dashed wire for each link of kind `signal`.
2. Put a word tag at the middle of each wire: SENSES (into the hub), COMMANDS (out of the hub), TRIPS (a safety switch to a contactor).
3. The hub is the part with the most signal links.
4. If more than 6 wires show, tag one wire of each kind.
5. The side panel lists "Hub senses: ..." and "Hub commands: ..." for the hub.

### Modes
1. A button row from `modes`. A mode dims inactive parts and hides inactive flows. It shows `narration` in the side panel.
2. Highlight active parts with state `neighbor`.

### Fault sandbox
1. A "What if" panel lists `faults`. Choose a fault, then PREDICT FIRST (one guess per gauge; Reveal stays locked until every gauge has a guess): ask "What do you expect?" with 3 choices (one correct, from `ripple`; two plausible wrong ones made from the spec). The learner picks one.
2. Then Reveal. Reveal runs the ripple step by step along the links. Use Next and Back buttons and a counter "effect 1 of 5". No auto-play, no timer. Each step sets the part to a fault look (orange dashed outline, "▲" badge, word) and shows the `effect`.
3. If the fault has `reading_words`, show that word for that reading, not a number or HIGH/LOW. Show readings: for each key in `readings`, show "▲ HIGH", "▼ LOW", "● NORMAL", or "✖ ZERO" next to the baseline value.
4. Flows change for affected loops (thin out, slow).
5. Show `safety_response` and `lesson` after the last step.
6. Always show "Restore normal". `clearFault()` resets all.
7. Use the cause-and-effect rows "What changed / What happens next / What that causes". Use BUT and THEREFORE between steps.

### Guided tour
1. Steps from `tour`. Next and Back buttons. Counter "3 of 12". Each step flies the camera (700 ms), sets the focus, and shows the narration.
2. Esc or a "Leave tour" button stops it. "Back to tour" resumes.
3. Start each step from a good angle.
4. Space key means Next.

### Side panel and parts list
1. Side panel for the selected part: what, job, inputs, outputs, analogy, if it fails, signs, and the source tag with a word (VERIFIED/INFERRED/TYPICAL).
2. A real parts list: `<ul>` of `<button>`. It is the text alternative to the 3D view. Group by section. Selecting a row selects in 3D, and the reverse. Scroll the row into view.
3. `aria-live="polite"` region announces: "Selected: Evaporator coil. Receives cold refrigerant. Gives cooled air."
4. Canvas has `role="img"` and an `aria-label`. A short text summary comes before it.
5. Layer 0 on load: the whole unit, no small labels, section names only.

### Keyboard
Arrows orbit or pan. `+` `-` zoom. `R` reset. `Tab` next part in the list. `Enter` select. `Esc` clear or leave tour. `E` explode toggle. `Space` tour next. `L` labels. `F` flows. `?` help overlay. Show the keys in a help overlay. Focus ring: `outline: 3px solid #F0E442`.

### Motion, layout, theme
1. `prefers-reduced-motion`: no camera fly (cut), no explode tween (jump), no particle motion until Play is pressed. Never flash more than 3 times per second.
2. Mobile: 16 px side gutter, no horizontal scroll at 390 px. The 3D view comes first. The bottom sheet starts collapsed. Buttons and list rows 44 px or taller. Text 16 px or larger. Wheel zoom works only after a click on the canvas, so the page can still scroll.
3. Light and dark theme with CSS tokens on `:root`. Dark under `@media (prefers-color-scheme: dark)` guarded by `:root:not([data-theme="light"])`, and under `:root[data-theme="dark"]`. Give `body` an explicit background. Add a theme toggle. Scene colors follow the theme.
4. Use `rem` units. The page works at 200 percent zoom.

## Publish copy (optional)

Only for a claude.ai artifact. Write `build/make-artifact.mjs`. It reads `index.html` and writes `artifact.html`. The pattern is in `references/patterns.md`. Run it after each build. Do not edit `artifact.html` by hand. For a normal web host, publish `index.html` as it is.

## UI text rule

All learner-facing text is plain, simple English. Short sentences. Active voice. No idioms. Explain jargon at first use. Buttons have words, not only icons.

## Required debug object

Keep these names exactly. Stage 4 depends on them. Set `ready = true` after the first frame renders.

```js
window.__explainer = {
  ready: false, version: '1',
  partIds: [],
  select(id){}, clearSelection(){}, explode(t){},          // t 0..1
  setMode(id){}, runFault(id){}, revealFault(){}, clearFault(){},
  tour: { start(){}, next(){}, prev(){}, stop(){}, index: -1 },
  setView(name){}, reset(){}, toggleLabels(bool){}, toggleFlows(bool){},
  state(){ return { selected, explode, mode, fault, tourIndex,
                    labelsVisible, visibleLabelCount, particleCount }; },
  fps(){ return 0; },
  errors: []
};
window.addEventListener('error', e => window.__explainer.errors.push(String(e.message)));
window.addEventListener('unhandledrejection', e => window.__explainer.errors.push(String(e.reason)));
```

Rules for the object:

- `select(id)`, `runFault(id)`, and `setMode(id)` call the same code as the buttons.
- `runFault` starts the PREDICT step. `revealFault` runs the ripple. In test mode `revealFault` may be called without a prediction.
- `state()` returns plain JSON.
- `fps()` is the mean frame rate over the last 2 seconds.
- `tour.index` is -1 when the tour is off.

## Gotchas

1. `Object3D.position`, `rotation`, `scale` are read-only. Use `obj.position.set(x,y,z)` or `.copy(v)`. `Object.assign(obj,{position})` throws.
2. Set `LineMaterial.resolution` at creation and on every resize. Without it raycast logs an error and lines look wrong.
3. Fat lines use `raycaster.params.Line2.threshold`, not `Line`. Use hit meshes instead.
4. Call `computeLineDistances()` on `LineSegments` that use `LineDashedMaterial`, and again after the geometry changes.
5. `LineBasicMaterial` lines are 1 px. Use `LineSegments2` for width.
6. The CSS2D overlay blocks clicks unless `pointer-events:none`.
7. CSS2D does not hide labels behind objects. Do it by hand.
8. `getPointAt` spaces particles evenly. `getPoint` does not.
9. Use `renderer.setAnimationLoop`. Do not use `THREE.Clock`. Use the time argument.
10. Use `MeshBasicMaterial` and `LineBasicMaterial`. Lights are not needed.
11. Tween one number (`t`), then derive all positions. Do not tween many parts.
12. The import map must come first. A late map is ignored.
13. `three@0.187.0` is too new. Use `0.186.1`. Fallback `0.184.0`.
14. Transparent parts can flicker. Set `renderOrder` by hand.
15. `instanceColor` needs `needsUpdate = true`. `instanceMatrix` too.
16. Do not call `getContext` with a different type on the canvas. Use `renderer.getContext()`.
17. Hover raycast once per frame at most.
18. Wrap renderer creation in try/catch. On failure show the fallback.

## Fix rounds

1. Read the latest `review/review-N.md`. Read `verify/report.md`.
2. Apply the ranked fixes in order. Do not make other changes.
3. Edit `build/index.html` in place. Keep the debug object names.
4. Return the list of fixes done and fixes not done, with a reason for each.

## Self-check before you return

- Does `node --check` pass on the module script (copy it to a temp file)?
- Does the file contain the import map before the first module script?
- Is the spec JSON embedded and valid?
- Is every name in the debug object present?
- Does any text name a color without a shape and a word?

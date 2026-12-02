# Tested code patterns for 3d-build

Source: three@0.186.1. Import map and fat lines were tested in headless Chromium. Other items are standard practice. Check them in the first build. three.js is MIT licensed (https://threejs.org).

## Ease and state

```js
const ease = x => x < .5 ? 4*x*x*x : 1 - Math.pow(-2*x + 2, 3) / 2;
const STATE = {
  normal:   { line: 0.85, width: 1.5, ghost: 0.08 },
  selected: { line: 1.00, width: 3.5, ghost: 0.22 },
  neighbor: { line: 0.95, width: 2.5, ghost: 0.14 },
  dim:      { line: 0.20, width: 1.0, ghost: 0.02 },
  hidden:   null
};
function setState(p, s) {
  const c = STATE[s]; p.visible = !!c; p.userData.state = s; if (!c) return;
  p.userData.lm.opacity = c.line; p.userData.lm.linewidth = c.width;
  p.userData.ghost.material.opacity = c.ghost;
}
```

## Wire part

```js
function wirePart(geometry, color, width = 2) {
  const edges = new THREE.EdgesGeometry(geometry, 25);
  const lg = new LineSegmentsGeometry().fromEdgesGeometry(edges);
  const lm = new LineMaterial({ color, linewidth: width, transparent: true });
  lm.resolution.set(innerWidth, innerHeight);          // update on resize
  const line = new LineSegments2(lg, lm);
  const ghost = new THREE.Mesh(geometry, new THREE.MeshBasicMaterial({
    color, transparent: true, opacity: 0.10, depthWrite: false,
    polygonOffset: true, polygonOffsetFactor: 1, polygonOffsetUnits: 1 }));
  const g = new THREE.Group(); g.add(ghost, line);
  g.userData = { line, ghost, lm };
  return g;
}
```

Cylinders: use `thresholdAngle` 20 to hide facets and keep the rims.

## Hit meshes and picking

```js
// per part: invisible box on layer 1
const hit = new THREE.Mesh(new THREE.BoxGeometry(...part.size), new THREE.MeshBasicMaterial({ visible: false }));
hit.layers.set(1); hit.userData.part = partRef; group.add(hit); hitMeshes.push(hit);

const rc = new THREE.Raycaster(); rc.layers.set(1);
const ndc = new THREE.Vector2();
function pick(ev) {
  const r = canvas.getBoundingClientRect();
  ndc.set(((ev.clientX - r.left) / r.width) * 2 - 1, -((ev.clientY - r.top) / r.height) * 2 + 1);
  rc.setFromCamera(ndc, camera);
  const h = rc.intersectObjects(hitMeshes, false)
              .find(h => !['dim','hidden'].includes(h.object.userData.part.state));
  return h ? h.object.userData.part : null;
}
// click vs drag
let down = null;
canvas.addEventListener('pointerdown', e => { down = { x: e.clientX, y: e.clientY }; });
canvas.addEventListener('pointerup', e => {
  if (down && Math.hypot(e.clientX - down.x, e.clientY - down.y) < 5) {
    const p = pick(e); p ? select(p.id) : clearSelection();
  } down = null;
});
```

The camera must be on layer 0 and layer 1 is only for the raycaster. A hit mesh with `visible:false` on the material is still hit by a ray. Set the world matrix before the first pick (`scene.updateMatrixWorld()`).

## Explode with stages and leaders

```js
const STAGES = 4;
function applyExplode(t) {
  for (const p of parts) {
    const { dir, stage } = p.userData.ex;               // dir = spec explode vector, stage 1..4
    const span = 1 / (STAGES + 1), start = (stage - 1) * span * 0.8;
    const k = ease(THREE.MathUtils.clamp((t - start) / (span * 1.6), 0, 1)) * (p.userData.pull ?? 1);
    p.group.position.copy(p.userData.home).addScaledVector(dir, k);   // dir is the full offset
    p.userData.k = k;
  }
  updateLeaders();
}
const lead = new THREE.LineSegments(
  new THREE.BufferGeometry().setAttribute('position', new THREE.BufferAttribute(new Float32Array(parts.length * 6), 3)),
  new THREE.LineDashedMaterial({ color: 0x9AA4B2, dashSize: .12, gapSize: .08, transparent: true, opacity: .6 }));
function updateLeaders() {
  const a = lead.geometry.attributes.position;
  parts.forEach((p, i) => {
    const on = p.userData.k > 0.02;
    a.setXYZ(i*2, ...p.userData.home.toArray());
    a.setXYZ(i*2+1, ...(on ? p.group.position : p.userData.home).toArray());
  });
  a.needsUpdate = true; lead.computeLineDistances();
}
```

Tween `t`: `x += (target - x) * (1 - Math.exp(-dt * 8))` or a timed ease of 600 to 1000 ms. If `REDUCED`, set `t` at once.

## Camera fly

```js
function flyTo(obj, ms = 700) {
  if (REDUCED) ms = 0;
  const box = new THREE.Box3().setFromObject(obj), c = box.getCenter(new THREE.Vector3());
  const size = box.getSize(new THREE.Vector3()).length();
  const dist = (size / 2) / Math.tan(THREE.MathUtils.degToRad(camera.fov / 2)) * 1.4;
  const dir = camera.position.clone().sub(controls.target).normalize();
  const toPos = c.clone().addScaledVector(dir, dist), fromPos = camera.position.clone(), fromT = controls.target.clone();
  const t0 = performance.now();
  (function step(now) {
    const k = ms ? ease(Math.min(1, (now - t0) / ms)) : 1;
    camera.position.lerpVectors(fromPos, toPos, k); controls.target.lerpVectors(fromT, c, k); controls.update();
    if (k < 1) requestAnimationFrame(step);
  })(t0);
}
```

For a preset view, fly to a stored position and target. For a tour step, fly to the focus part or flow center.

## OrbitControls

```js
controls.enableDamping = true;
controls.minDistance = 2; controls.maxDistance = 40;
controls.minPolarAngle = 0.15; controls.maxPolarAngle = Math.PI * 0.49;
controls.screenSpacePanning = true;
controls.listenToKeyEvents(window);
controls.touches = { ONE: THREE.TOUCH.ROTATE, TWO: THREE.TOUCH.DOLLY_PAN };
controls.saveState();            // after the first camera setup
```

## CSS2D labels

```js
const labelRenderer = new CSS2DRenderer();
labelRenderer.setSize(w, h);
labelRenderer.domElement.style.cssText = 'position:absolute;inset:0;pointer-events:none';
host.appendChild(labelRenderer.domElement);
const el = document.createElement('div'); el.className = 'tag'; el.textContent = part.short;
const label = new CSS2DObject(el); label.center.set(0, 1); label.visible = false;
group.add(label);
// each frame: render labelRenderer.render(scene, camera);
// choose up to 8: selected, its neighbors, hovered; sort by priority; hide the rest.
```

Hide-behind test: cast a ray from the camera to the label anchor on layer 1. If a closer hit exists, set opacity 0.25.

## Flows

```js
const curve = new THREE.CatmullRomCurve3(points.map(p => new THREE.Vector3(...p)), false, 'catmullrom', 0.5);
const N = 120;
const mesh = new THREE.InstancedMesh(new THREE.SphereGeometry(0.04, 6, 6), new THREE.MeshBasicMaterial({ color: 0xffffff }), N);
const m = new THREE.Matrix4(), v = new THREE.Vector3(), q = new THREE.Quaternion(), sc = new THREE.Vector3(), col = new THREE.Color();
function updateFlow(timeSec, speed = 0.08) {
  for (let i = 0; i < N; i++) {
    const u = ((i / N) + timeSec * speed) % 1;
    curve.getPointAt(u, v);
    const seg = segments.find(s => u >= s.from_t && u <= s.to_t) ?? segments.at(-1);
    const st = STYLE[seg.state];                 // { color, scale, shape }
    sc.setScalar(st.scale); m.compose(v, q, sc); mesh.setMatrixAt(i, m);
    mesh.setColorAt(i, col.set(st.color));
  }
  mesh.instanceMatrix.needsUpdate = true; mesh.instanceColor.needsUpdate = true;
}
```

Shape per state: a hollow ring (`RingGeometry` or `TorusGeometry`) for gas, a solid sphere for liquid. Use two instanced meshes per flow when shapes differ, and pick per particle by state. Add small `ConeGeometry` arrowheads along the path. Skip updates for hidden flows.

Dashed-line option: `LineMaterial` with `dashed:true`, `dashSize`, `gapSize`, then `material.dashOffset -= dt * speed`. Check that `dashOffset` exists in 0.186.1 before use.

## Fault reveal

```js
async function revealFault() {
  const f = FAULT; setFaultLook(partById[f.cause_part]);
  for (const r of f.ripple) {
    await sleep(REDUCED ? 0 : 400);
    setFaultLook(partById[r.part]); showEffect(r.effect);
  }
  showReadings(f.readings); showLesson(f);
}
const READ = { high: '▲ HIGH', low: '▼ LOW', normal: '● NORMAL', zero: '✖ ZERO' };
```

Guard the sleep loop with a token so `clearFault()` cancels a running reveal.

## Reduced motion and theme

```js
const reduce = matchMedia('(prefers-reduced-motion: reduce)');
let REDUCED = reduce.matches; reduce.addEventListener('change', e => REDUCED = e.matches);
```

Read theme colors from CSS custom properties with `getComputedStyle(document.documentElement).getPropertyValue('--line')`. Re-apply them when the theme changes.

## Page skeleton

```html
<!doctype html><html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Model name</title>
<style>/* tokens, layout, dark theme */</style>
<script type="importmap">…</script>
</head><body>
<main><p id="loading">Loading 3D model...</p>
<section id="summary">…short text summary…</section>
<div id="stage"><canvas role="img" aria-label="…"></canvas></div>
<aside id="panel">…</aside><nav id="parts">…</nav>
<div id="live" aria-live="polite" class="sr"></div></main>
<script type="application/json" id="scene-spec">…</script>
<script type="module">…</script>
</body></html>
```

Resize: set renderer, labelRenderer, camera aspect, and every `LineMaterial.resolution`.

## Publish copy: make-artifact.mjs

Optional. Use it only to publish as a claude.ai artifact. Run `node make-artifact.mjs` in `build/`. It strips the document wrapper that the platform adds.

```js
import { readFileSync, writeFileSync } from 'node:fs';
const dir = new URL('./', import.meta.url);
let h = readFileSync(new URL('index.html', dir), 'utf8');
const take = re => { const m = h.match(re); if (!m) throw new Error('not found: ' + re); h = h.replace(m[0], ''); return m[0]; };
const title = take(/<title>[\s\S]*?<\/title>\n?/);
let style = take(/<style>[\s\S]*?<\/style>\n?/);
// 100vh sizes need a full-height wrapper
if (h.includes('100vh') || style.includes('100vh')) style = style.replace('<style>', '<style>\nhtml, body { height: 100% }');
// Exact tags only: <header> must not match <head>.
h = h.replace(/<!doctype[^>]*>\n?/i, '').replace(/<html[^>]*>\n?/i, '').replace(/<\/html>\n?/i, '')
  .replace(/<head>\n?/i, '').replace(/<\/head>\n?/i, '').replace(/<body[^>]*>\n?/i, '').replace(/<\/body>\n?/i, '');
const out = title + style + h;
if (out.match(/<(!doctype|html|head|body)[\s>]|<\/(html|head|body)>/gi)) throw new Error('wrapper tags left');
const map = out.indexOf('<script type="importmap">'), mod = out.indexOf('<script type="module">');
if (map < 0 || mod < 0 || map > mod) throw new Error('import map must come before the module script');
if (!out.startsWith('<title>')) throw new Error('title must come first');
writeFileSync(new URL('artifact.html', dir), out);
```

## Tour camera framing

Fit each part's own box, not one union box. Keep the box list in `fitPose`.

```js
function fitPose(boxes, dir, margin = 1.15) {          // boxes: Box3[]
  const all = new THREE.Box3(); boxes.forEach(x => all.union(x));
  const c = all.getCenter(new THREE.Vector3()), f = dir.clone().normalize();
  const right = new THREE.Vector3().crossVectors(Y_UP, f).normalize();
  const up = new THREE.Vector3().crossVectors(f, right);
  const tv = Math.tan(THREE.MathUtils.degToRad(camera.fov / 2)), th = tv * camera.aspect;
  const pts = boxes.flatMap(b => [...Array(8)].map((_, i) =>
    new THREE.Vector3(i & 1 ? b.max.x : b.min.x, i & 2 ? b.max.y : b.min.y, i & 4 ? b.max.z : b.min.z)));
  // 1. center on the screen-plane extents of all corners (project onto right and up, take mid of min and max)
  // 2. d = max over corners of z + |x|*margin/th and z + |y|*margin/tv, where x,y,z = corner . right, up, f
  // 3. pos = center + f * clamp(d, minDistance, maxDistance)
}
```

Pick the view: try the four corner directions `(±0.55, 0.62, ±0.9)`. For each, call `blockersAt(id, box, pos, keepIds)`. It casts 9 rays from the camera spot to the focus box (centre and 8 inner corners) on the hit-mesh layer. Score = sum of hits weighted by blocker size over focus size. Skip skin panels. Keep the pose with the lowest score. Ghost blockers that are bigger than 1.2 times the focus size for that step. A small frame (diagonal under 4) uses margin 1.6, a big frame uses 1.1.

## Label placement

```js
// priority tags (selected, cause, affected, tour focus): move down, never hide
for (let k = 0; k <= 6; k++) {            // SHIFT = 18 px
  const r = { left, right, top: T0 + dy + k * SHIFT, bottom: T0 + dy + k * SHIFT + h };
  if (!overlap(r)) break;                 // else keep the k with the least overlap
}
// then setOffset(el, dx, dy + k*SHIFT) and draw a leader line back to the part
// other tags: if overlap(r) > 0, el.style.visibility = 'hidden'
// all tags: clamp left and top into the canvas box first (dx, dy)
placed.push(r);                            // each placed tag blocks the next
```

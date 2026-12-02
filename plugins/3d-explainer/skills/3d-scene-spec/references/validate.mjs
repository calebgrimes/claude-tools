// Usage: node spec/validate.mjs spec/scene-spec.json
import fs from 'node:fs';
const fails = [];
const F = m => fails.push(m);
let s;
try { s = JSON.parse(fs.readFileSync(process.argv[2] || 'spec/scene-spec.json', 'utf8')); }
catch (e) { console.log('FAIL JSON: ' + e.message); process.exit(1); }

for (const k of ['unit','sections','parts','links','flows','modes','faults','baseline','tour'])
  if (s[k] === undefined) F('missing key: ' + k);
if (fails.length) { fails.forEach(f => console.log('FAIL ' + f)); process.exit(1); }

const ids = (arr, label) => {
  const seen = new Set();
  for (const o of arr) { if (!o.id) F(label + ' without id'); else if (seen.has(o.id)) F(`duplicate ${label} id: ${o.id}`); seen.add(o.id); }
  return seen;
};
const secIds = ids(s.sections, 'section'), partIds = ids(s.parts, 'part');
const flowIds = ids(s.flows, 'flow'); ids(s.modes, 'mode'); ids(s.faults, 'fault');
const modeIds = new Set(s.modes.map(m => m.id));
for (const k of ['name','model','dims_in','axes']) if (!s.unit[k]) F('unit.' + k + ' missing');
if (!s.unit.size && !Object.keys(s.unit).some(k => /^size_/.test(k) && s.unit[k])) F('unit.size or unit.size_<unit> missing');

// references
const needPart = (id, where) => { if (!partIds.has(id)) F(`${where}: unknown part "${id}"`); };
for (const p of s.parts) if (!secIds.has(p.section)) F(`part ${p.id}: unknown section "${p.section}"`);
for (const l of s.links) { needPart(l.from, 'link.from'); needPart(l.to, 'link.to'); }
for (const f of s.flows) f.passes.forEach(id => needPart(id, `flow ${f.id}.passes`));
for (const m of s.modes) {
  m.active_parts.forEach(id => needPart(id, `mode ${m.id}`));
  m.active_flows.forEach(id => { if (!flowIds.has(id)) F(`mode ${m.id}: unknown flow "${id}"`); });
}
const { note, ...base } = s.baseline;
const baseKeys = Object.keys(base);
const warnKeys = new Set();
for (const f of s.faults) {
  needPart(f.cause_part, `fault ${f.id}.cause_part`);
  f.ripple.forEach(r => needPart(r.part, `fault ${f.id}.ripple`));
  if (f.ripple.length < 3 || f.ripple.length > 6) F(`fault ${f.id}: ripple must have 3 to 6 steps`);
  for (const k of Object.keys(f.reading_words || {}))   // optional: word for a reading that does not exist in this state
    if (!(k in f.readings)) F(`fault ${f.id}: reading_words key "${k}" is not a readings key`);
  for (const [k, v] of Object.entries(f.readings)) {
    if (!baseKeys.some(b => b === k || b.startsWith(k + '_'))) warnKeys.add(k);
    if (!['low','high','normal','zero'].includes(v)) F(`fault ${f.id}: bad reading value "${v}"`);
  }
}
for (const t of s.tour) {
  if (!partIds.has(t.focus) && !flowIds.has(t.focus)) F(`tour step ${t.step}: unknown focus "${t.focus}"`);
  if (t.frame !== undefined) {   // optional: part ids the camera must fit
    if (!Array.isArray(t.frame)) F(`tour step ${t.step}: frame must be a list`);
    else t.frame.forEach(id => { if (!partIds.has(id)) F(`tour step ${t.step}: frame has unknown part "${id}"`); });
  }
}
if (s.tour.length < 10 || s.tour.length > 14) F('tour must have 10 to 14 steps');

// field limits
for (const p of s.parts) {
  if (p.short.trim().split(/\s+/).length > 3) F(`part ${p.id}: short has more than 3 words`);
  if ((p.signs || []).length > 3) F(`part ${p.id}: more than 3 signs`);
  if (![1,2,3,4].includes(p.explodeStage)) F(`part ${p.id}: explodeStage must be 1 to 4`);
  if (!['VERIFIED','INFERRED','TYPICAL'].includes(p.source)) F(`part ${p.id}: bad source`);
  for (const k of ['what','job','analogy','if_fails']) if (!p[k]) F(`part ${p.id}: ${k} missing`);
}

// section x range
const sec = Object.fromEntries(s.sections.map(x => [x.id, x]));
for (const p of s.parts) {
  const x = sec[p.section]; if (!x) continue;
  if (p.pos[0] - p.size[0] / 2 < x.x0 - 1e-6 || p.pos[0] + p.size[0] / 2 > x.x1 + 1e-6)
    F(`part ${p.id}: outside x range of section ${x.id} [${x.x0}, ${x.x1}]`);
}

// box intersections, assembled and exploded
const skip = p => ['pipe', 'pipe_node'].includes(p.shape);
const hit = (a, b) => [0,1,2].every(i => Math.abs(a.c[i] - b.c[i]) < (a.s[i] + b.s[i]) / 2 - 1e-6);
for (const mode of ['assembled', 'exploded']) {
  const boxes = s.parts.filter(p => !skip(p)).map(p => ({
    id: p.id, panel: p.shape === 'panel', s: p.size,
    c: mode === 'assembled' ? p.pos : p.pos.map((v, i) => v + (p.explode?.[i] || 0)),
  }));
  for (let i = 0; i < boxes.length; i++) for (let j = i + 1; j < boxes.length; j++) {
    const a = boxes[i], b = boxes[j];
    if (a.panel !== b.panel) continue;          // skin panel against internals: skip
    if (hit(a, b)) F(`${mode}: ${a.id} intersects ${b.id}`);
  }
}

// flow segments cover 0..1
for (const f of s.flows) {
  if (f.points.length < 4) F(`flow ${f.id}: needs 4 or more points`);
  const seg = [...f.segments].sort((a, b) => a.from_t - b.from_t);
  let t = 0;
  for (const g of seg) {
    if (Math.abs(g.from_t - t) > 1e-6) F(`flow ${f.id}: gap or overlap at t=${t} (next starts ${g.from_t})`);
    t = g.to_t;
  }
  if (Math.abs(t - 1) > 1e-6) F(`flow ${f.id}: segments end at t=${t}, not 1`);
}

[...warnKeys].forEach(k => console.log(`WARN reading "${k}" has no baseline number. It shows as a word only.`));
if (fails.length) { fails.forEach(f => console.log('FAIL ' + f)); process.exit(1); }
console.log('PASS');

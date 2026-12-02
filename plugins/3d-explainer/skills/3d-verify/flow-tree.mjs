// Builds the flow tree from scene-spec.json. Usage: node flow-tree.mjs <spec.json> [out.md] [--json]
// shortcut: model rules below mirror 3d-build behavior; edit RULES if the product rule changes.
import fs from 'node:fs';
const BASE = { mode: null, fault: null, selected: null, explode: 0, tourIndex: -1 };
const RULES = { // action -> state change the page must show. Keys not listed must stay as they were.
  // Contract lines: 3d-build SKILL.md "Fault sandbox", "Selection", "Explode", "Camera", "Guided tour", "Keyboard".
  mode: (s, a) => ({ ...s, mode: a.id, // contract: setMode(id) sets mode
    tourIndex: -1 }), // in contract: a mode change ends the tour
  fault: (s, a) => ({ ...s, fault: a.id, selected: null, // contract: "Clear the selection when a fault starts"
    tourIndex: -1 }), // in contract: a fault ends the tour (mode kept: also observed)
  explode: (s) => ({ ...s, explode: s.explode > 0.5 ? 0 : 1 }), // contract: E key toggles explode
  tour: (s) => ({ ...s, tourIndex: 0, // contract: tour.start goes to step 0
    mode: null, fault: null, selected: null }), // in contract: starting the tour clears mode, fault, selection
  select: (s, a) => ({ ...s, selected: a.id }), // contract: select(id); tour kept: in contract
  reset: () => ({ mode: null, // in contract: reset clears the mode (contract: R resets view, explode, selection)
    fault: null, // contract: "clearFault() resets all"; reset clearing fault is observed
    selected: null, explode: 0, // contract (SKILL check 14)
    tourIndex: -1 }), // in contract: reset ends the tour
};
const label = a => (a.id ? `${a.kind}:${a.id}` : a.kind);
export function build(spec, depth = 3) {
  const first = x => x[0], last = x => x[x.length - 1];
  const modes = spec.modes.map(m => m.id), faults = spec.faults.map(f => f.id);
  const sel = spec.faults[0].cause_part;
  const A = (kind, id) => ({ kind, id });
  // Roots: a few real actions. Deeper steps add reset, select, explode, tour, and the other mode/fault.
  const roots = [...new Set([first(modes), last(modes)])].map(i => A('mode', i))
    .concat([...new Set([first(faults), last(faults)])].map(i => A('fault', i)), [A('explode'), A('tour'), A('select', sel)]);
  const next = [A('mode', last(modes)), A('mode', first(modes)), A('fault', first(faults)), A('fault', last(faults)),
    A('explode'), A('tour'), A('select', sel), A('reset')];
  const same = (a, b) => label(a) === label(b);
  const eq = (x, y) => JSON.stringify(x) === JSON.stringify(y);
  const paths = [];
  for (const r of roots) (function w(path, state, d) {
    let ext = false;
    if (d < depth) for (const a of (d === 1 ? next : next.filter(x => ['reset', 'select', 'explode'].includes(x.kind)))) {
      if (same(a, path[path.length - 1]) || path.some(p => p.kind === 'reset')) continue;
      const s2 = RULES[a.kind](state, a);
      if (eq(s2, state)) continue;
      ext = true; w([...path, a], s2, d + 1);
    }
    if (!ext && path.length > 1) paths.push({ steps: path, final: state });
  })([r], RULES[r.kind](BASE, r), 1);
  // expect per step, recomputed so the walker reads one table
  return paths.map((p, i) => {
    let s = BASE; const steps = p.steps.map(a => (s = RULES[a.kind](s, a), { action: label(a), expect: s }));
    return { id: 'P' + String(i + 1).padStart(2, '0'), steps };
  });
}
export function toMarkdown(paths) {
  const L = ['# Flow tree', '', 'Root = page load (state: ' + JSON.stringify(BASE) + ').',
    'Each path is walked step by step. After each step the page state must match `expect`. Keys not shown must not change.', '',
    `Paths: ${paths.length}. Steps: ${paths.reduce((n, p) => n + p.steps.length, 0)}.`, '', '| Path | Steps | Final expected state |', '|---|---|---|'];
  for (const p of paths) L.push(`| ${p.id} | ${p.steps.map(s => s.action).join(' > ')} | ${JSON.stringify(p.steps.at(-1).expect)} |`);
  return L.join('\n') + '\n';
}
if (process.argv[1] && process.argv[1].endsWith('flow-tree.mjs')) {
  const args = process.argv.slice(2), json = args.includes('--json');
  const [spec, out] = args.filter(a => a !== '--json'); // the flag may come anywhere, so it is never taken as a file name
  if (!spec) { console.error('usage: node flow-tree.mjs <spec.json> [out.md] [--json]'); process.exit(1); }
  if (json && !out) { console.error('--json needs an output path: node flow-tree.mjs <spec.json> <out.md> --json'); process.exit(1); }
  const paths = build(JSON.parse(fs.readFileSync(spec, 'utf8')));
  if (json) fs.writeFileSync(out.replace(/\.md$/, '') + '.json', JSON.stringify(paths, null, 1));
  const md = toMarkdown(paths);
  if (out) fs.writeFileSync(out, md); else process.stdout.write(md);
  console.error(`paths=${paths.length} steps=${paths.reduce((n, p) => n + p.steps.length, 0)}`);
}

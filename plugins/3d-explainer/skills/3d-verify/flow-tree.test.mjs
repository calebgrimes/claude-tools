// Self-test: node flow-tree.test.mjs  (prints PASS or throws)
import assert from 'node:assert';
import { build, toMarkdown } from './flow-tree.mjs';
const spec = { modes: [{ id: 'm1' }, { id: 'm2' }], faults: [{ id: 'f1', cause_part: 'p1' }, { id: 'f2', cause_part: 'p2' }] };
const paths = build(spec);
assert(paths.length > 5, 'has paths');
assert(new Set(paths.map(p => p.steps.map(s => s.action).join('>'))).size === paths.length, 'no duplicate paths');
for (const p of paths) {
  assert(p.steps.length >= 2 && p.steps.length <= 3, 'depth 2-3');
  const names = p.steps.map(s => s.action);
  assert(names.every((n, i) => n !== names[i - 1]), 'no adjacent repeat');
  assert(!names.slice(0, -1).includes('reset'), 'reset only last');
}
const r = paths.find(p => p.steps.at(-1).action === 'reset');
assert.deepStrictEqual(r.steps.at(-1).expect, { mode: null, fault: null, selected: null, explode: 0, tourIndex: -1 });
const f = paths.find(p => p.steps[0].action === 'mode:m2' && p.steps[1].action === 'fault:f1');
assert.equal(f.steps[1].expect.mode, 'm2', 'mode survives a fault');
assert(toMarkdown(paths).includes('| P01 |'));
console.log('PASS', paths.length, 'paths');

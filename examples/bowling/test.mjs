import assert from 'node:assert/strict';
import {hits, pins} from './rules.mjs';
assert.equal(pins.length, 10);
assert.equal(hits(0).length, 10, 'B1 strike');
assert.equal(hits(-3).length, 0, 'B2 gutter');
assert.equal(hits(.5).length, 6, 'B3 six pins');
for (let i = 0; i <= 30; i++) {
  let ids = hits(i / 10);
  assert.equal(ids.length, hits(-i / 10).length);
  assert.equal(new Set(ids).size, ids.length);
}
console.log('PASS strike, gutter, split, symmetry, unique hits');

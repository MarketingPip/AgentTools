// Node-only integration with real Three.js meshes, simulated input and clock.
// A draw-call recorder replaces WebGL. No browser or raster output is claimed.
import assert from 'node:assert/strict';
import {createRequire} from 'node:module';
import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
const bundle = process.argv[2] || './three.min.js';
const bytes = readFileSync(bundle);
assert.equal(createHash('sha256').update(bytes).digest('hex'),
  '170c6789f43217c96b3170f4b42fafe135de7f7cd48497a4218f9757ee1d49fa');
const three = createRequire(import.meta.url)(bundle);
let pins, callback;
const ui = {canvas:{clientWidth:390,clientHeight:330},input:{},'#reset':{},'#roll':{},strong:{}};
globalThis.document = {querySelector: key => ui[key]};
globalThis.window = {addEventListener(){}};
await import('./game.mjs?missing');
assert.match(ui.strong.textContent, /Missing three/);
window.THREE = {...three, WebGLRenderer:class {
  setSize(){}
  render(scene,camera) {
    assert.ok(camera.isPerspectiveCamera);
    pins = scene.children.filter(obj => obj.isGroup);
    assert.equal(pins.length,10);
    assert.ok(pins.every(p => p.children.length === 3 && p.children.every(m => m.isMesh)));
  }
}};
globalThis.requestAnimationFrame = fn => { callback = fn; return 1; };
globalThis.cancelAnimationFrame = () => { callback = null; };
await import('./game.mjs?scene');
for (const [x,score] of [[0,10],[-3,0],[.5,6]]) {
  ui['#reset'].onclick();
  assert.equal(ui.input.value,'0');
  assert.ok(pins.every(p => p.rotation.x === 0));
  ui.input.value = String(x);
  ui.input.oninput();
  ui['#roll'].onclick();
  assert.ok(ui['#roll'].disabled);
  callback(performance.now() + 1700);
  assert.equal(pins.filter(p => p.rotation.x < -1).length,score);
  assert.equal(ui.strong.textContent,(score === 10 ? 'Strike' : 'Score') + ' · ' + score + '/10');
}
ui['#reset'].onclick();
ui['#roll'].onclick();
ui['#reset'].onclick();
assert.equal(callback,null);
assert.equal(ui.strong.textContent,'Ready · 0/10');
console.log('PASS Three r' + three.REVISION + ' scene, scoring, reset, missing dependency. No WebGL.');

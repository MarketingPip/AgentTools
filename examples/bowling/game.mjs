import {pins, hits} from './rules.mjs';
const T = window.THREE;
const status = document.querySelector('strong');
if (!T) status.textContent = 'Missing three.min.js · see README';
else start();

function start() {
  const canvas = document.querySelector('canvas');
  const aim = document.querySelector('input');
  const roll = document.querySelector('#roll');
  const reset = document.querySelector('#reset');
  let renderer;
  try { renderer = new T.WebGLRenderer({canvas, antialias:true}); }
  catch { status.textContent = 'WebGL unavailable · use a WebGL browser'; return; }
  const scene = new T.Scene();
  scene.background = new T.Color(0x19223b);
  const camera = new T.PerspectiveCamera(42, 1, .1, 100);
  camera.position.set(0, 9, 14);
  camera.lookAt(0, 0, -1);
  scene.add(new T.HemisphereLight(0xfffaff, 0x485995, 1.6));
  const lamp = new T.DirectionalLight(0xfff7ec, 2);
  lamp.position.set(-4, 7, 3);
  scene.add(lamp);
  function mesh(shape, color, x, y, z, group = scene) {
    const obj = new T.Mesh(shape, new T.MeshStandardMaterial({color,roughness:.35}));
    obj.position.set(x,y,z);
    group.add(obj);
    return obj;
  }
  for (let i=0;i<10;i++)
    mesh(new T.BoxGeometry(.49,.2,16), i%2 ? 0xf2bd80 : 0xefae6c, i*.5-2.25,-.1,-1);
  for (const sign of [-1,1]) {
    mesh(new T.BoxGeometry(.8,.2,16), 0x364575, sign*2.9,-.22,-1);
    mesh(new T.BoxGeometry(.1,.2,16), 0x9aff62, sign*3.35,0,-1);
  }
  const rack = pins.map(({x,row}) => {
    const pin = new T.Group();
    pin.position.set(x,0,-4-row);
    scene.add(pin);
    mesh(new T.SphereGeometry(.23),0xffffff,0,.38,0,pin).scale.y = 1.7;
    mesh(new T.CylinderGeometry(.1,.14,.35),0xe8324d,0,.78,0,pin);
    mesh(new T.SphereGeometry(.16),0xffffff,0,1,0,pin);
    return pin;
  });
  const ball = mesh(new T.SphereGeometry(.38),0x6045ff,0,.38,5);
  mesh(new T.SphereGeometry(.06),0x14073c,0,.32,.18,ball);
  const draw = () => renderer.render(scene,camera);
  function resize() {
    renderer.setSize(canvas.clientWidth, canvas.clientHeight, false);
    camera.aspect = canvas.clientWidth / canvas.clientHeight;
    camera.updateProjectionMatrix();
    draw();
  }
  window.addEventListener('resize',resize);
  resize();
  aim.oninput = () => { ball.position.x = Number(aim.value); draw(); };
  let frame;
  reset.onclick = () => {
    cancelAnimationFrame(frame);
    aim.value = '0';
    aim.disabled = roll.disabled = reset.disabled = false;
    ball.position.z = 5;
    ball.rotation.x = 0;
    rack.forEach(pin => { pin.rotation.x = 0; });
    status.textContent = 'Ready · 0/10';
    aim.oninput();
  };
  roll.onclick = () => {
    roll.disabled = aim.disabled = true;
    status.textContent = 'Rolling…';
    const down = hits(Number(aim.value));
    const startTime = performance.now();
    function step(now) {
      const travel = Math.min(15, Math.max(0, now - startTime) / 100);
      ball.position.z = 5 - travel;
      ball.rotation.x = -travel / .38;
      for (const i of down)
        rack[i].rotation.x = -1.45 * Math.min(1, Math.max(0, travel - 8.5 - pins[i].row));
      draw();
      if (travel < 15) frame = requestAnimationFrame(step);
      else status.textContent = down.length === 10 ? 'Strike · 10/10' : 'Score · ' + down.length + '/10';
    }
    frame = requestAnimationFrame(step);
  };
  reset.onclick();
}

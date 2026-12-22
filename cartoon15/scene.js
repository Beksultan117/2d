// "Автобус" — a rainy night bus stop. 15 s, vertical. The bus never comes... until he walks away.
import {makeLook} from '/cartoon/look.js';

const L = makeLook({bg: '#18213f', fog: '#24305a', fogDensity: 0.035, exposure: 1.0, focus: 2.6, blur: 6.5,
                    bloom: [0.4, 0.5, 0.85], seed: 31});
const {THREE, scene, camera, rnd, tex, line, brush, shade, paint, add, box, INK, at, mix, smooth} = L;
const FONT = '900 {S}px "DejaVu Sans", sans-serif';
const font = s => FONT.replace('{S}', s);

// ---------- textures ----------
const asphalt = tex(1024, 1024, (g, w, h) => {
  g.fillStyle = '#3a3f52'; g.fillRect(0, 0, w, h);
  brush(g, w, h, '#454b60', 140, 60, 0.35); brush(g, w, h, '#2c3042', 90, 50, 0.3);
}, [6, 3]);
const pavement = tex(1024, 1024, (g, w, h) => {
  const n = 6, t = w / n;
  for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) { g.fillStyle = shade('#8a8fa0', (rnd() - 0.5) * 0.08); g.fillRect(i * t, j * t, t, t); }
  for (let i = 0; i <= n; i++) { line(g, i * t, 0, i * t, h, 5); line(g, 0, i * t, w, i * t, 5); }
}, [10, 3]);
const facade = (base, seedLit) => tex(1024, 1024, (g, w, h) => {
  g.fillStyle = base; g.fillRect(0, 0, w, h); brush(g, w, h, shade(base, 0.06), 60, 60, 0.3);
  for (let r = 0; r < 5; r++) for (let c = 0; c < 4; c++) {
    const x = 70 + c * 240, y = 60 + r * 190, lit = rnd() < seedLit;
    g.fillStyle = lit ? (rnd() < 0.5 ? '#ffd27a' : '#ffe9b0') : '#22294a'; g.fillRect(x, y, 130, 120);
    line(g, x, y, x + 130, y, 5); line(g, x + 130, y, x + 130, y + 120, 5); line(g, x + 130, y + 120, x, y + 120, 5); line(g, x, y + 120, x, y, 5);
    line(g, x + 65, y, x + 65, y + 120, 3);
  }
});
const board = tex(512, 768, (g, w, h) => {
  g.fillStyle = '#f4ecd6'; g.fillRect(0, 0, w, h);
  g.fillStyle = '#1f5a8a'; g.fillRect(0, 0, w, 170);
  g.textAlign = 'center'; g.textBaseline = 'middle';
  g.fillStyle = '#fff'; g.font = font(110); g.fillText('№ 32', w / 2, 90);
  g.fillStyle = '#2b211c'; g.font = font(54); g.fillText('Келесі', w / 2, 300); g.fillText('автобус:', w / 2, 370);
  g.fillStyle = '#c23b2f'; g.font = font(120); g.fillText('40 мин', w / 2, 520);
  line(g, 6, 6, w - 6, 6, 10); line(g, w - 6, 6, w - 6, h - 6, 12); line(g, w - 6, h - 6, 6, h - 6, 12); line(g, 6, h - 6, 6, 6, 10);
});
const busSide = tex(2048, 512, (g, w, h) => {
  g.fillStyle = '#f2b632'; g.fillRect(0, 0, w, h); brush(g, w, h, '#f7c650', 40, 80, 0.3);
  g.fillStyle = '#ffe9b0'; for (let i = 0; i < 7; i++) { g.fillRect(90 + i * 270, 70, 220, 190); }
  g.fillStyle = '#2f6b5a'; g.fillRect(0, 330, w, 60);
  for (let i = 0; i < 7; i++) { const x = 90 + i * 270; line(g, x, 70, x + 220, 70, 7); line(g, x + 220, 70, x + 220, 260, 7); line(g, x + 220, 260, x, 260, 7); line(g, x, 260, x, 70, 7); }
  g.fillStyle = '#2b211c'; g.font = font(110); g.textAlign = 'left'; g.textBaseline = 'middle'; g.fillText('32', 40, 450);
  line(g, 8, 8, w - 8, 8, 12); line(g, w - 8, 8, w - 8, h - 8, 14); line(g, w - 8, h - 8, 8, h - 8, 14); line(g, 8, h - 8, 8, 8, 12);
});

// ---------- materials ----------
const M = {
  road: paint({map: asphalt, roughness: 0.6}), walk: paint({map: pavement, roughness: 0.7}),
  kerb: paint({color: '#b9bccb'}), glass: new THREE.MeshStandardMaterial({color: '#9fc4e8', transparent: true, opacity: 0.25, roughness: 0.1}),
  frame: paint({color: '#3f4a63'}), roof: paint({color: '#2f6b5a'}), bench: paint({color: '#9a6a40'}),
  board: new THREE.MeshBasicMaterial({map: board, toneMapped: false}),
  bus: paint({map: busSide}), busEnd: paint({color: '#e0a42a'}), tyre: paint({color: '#1c1a1f'}),
  head: new THREE.MeshBasicMaterial({color: '#fff4c8', toneMapped: false}),
  tail: new THREE.MeshBasicMaterial({color: '#ff4a3a', toneMapped: false}),
  lampGlow: new THREE.MeshBasicMaterial({color: '#ffd59a', toneMapped: false}), pole: paint({color: '#2a3040'}),
  stripe: paint({color: '#e9e4d0'}),
};
M.board.color.multiplyScalar(0.95); M.head.color.multiplyScalar(2.2); M.tail.color.multiplyScalar(1.8); M.lampGlow.color.multiplyScalar(2);
L.wet(M.road, 0, {puddles: 0.55, size: 1.1, shine: 1.2}); L.wet(M.walk, 0.12, {puddles: 0.35, size: 0.8});

// ---------- set ----------
add(new THREE.PlaneGeometry(80, 9), M.road, [0, 0, -5.2], [-Math.PI / 2, 0, 0], false);
for (let i = -10; i < 10; i++) box(1.6, 0.01, 0.14, M.stripe, [i * 3.6, 0.006, -5.2], 0.003);
box(80, 0.12, 5.5, M.walk, [0, 0.06, 1.6], 0.01);                       // our pavement (front)
box(80, 0.16, 0.25, M.kerb, [0, 0.08, -1.1], 0.02);
box(80, 0.12, 3, M.walk, [0, 0.06, -11.2], 0.01);                       // far pavement
const fac = [facade('#6b4a5e', 0.55), facade('#4a5a7a', 0.45), facade('#7a5a3e', 0.5), facade('#3e5a5a', 0.4)];
for (let i = 0; i < 9; i++) box(7.6, 9 + (i % 3) * 2, 3, paint({map: fac[i % 4]}), [-30 + i * 7.8, 4.5 + (i % 3), -14.5], 0.03);

// the shelter
const SX = -0.3;
box(3.2, 0.1, 1.5, M.roof, [SX, 2.6, -0.3], 0.03);
for (const dx of [-1.5, 1.5]) for (const dz of [-0.95, 0.35]) box(0.08, 2.6, 0.08, M.frame, [SX + dx, 1.3, dz], 0.01);
add(new THREE.PlaneGeometry(3.0, 2.0), M.glass, [SX, 1.3, -0.97], [0, 0, 0], false);
box(1.8, 0.08, 0.4, M.bench, [SX - 0.2, 0.55, -0.7], 0.02);
for (const dx of [-0.7, 0.3]) box(0.06, 0.5, 0.3, M.frame, [SX - 0.2 + dx, 0.3, -0.7], 0.01);
box(0.7, 1.05, 0.06, M.frame, [SX + 1.15, 1.45, -0.93], 0.01);
add(new THREE.PlaneGeometry(0.62, 0.95), M.board, [SX + 1.15, 1.45, -0.89], [0, 0, 0], false);
// a street lamp
box(0.1, 4.2, 0.1, M.pole, [2.6, 2.1, -0.8], 0.02); box(0.9, 0.08, 0.1, M.pole, [2.2, 4.15, -0.8], 0.02);
add(new THREE.SphereGeometry(0.12, 12, 10), M.lampGlow, [1.8, 4.05, -0.8], [0, 0, 0], false);

// the bus: one group we slide along the road
const bus = new THREE.Group(); scene.add(bus);
const busPart = (geo, mat, p, r = [0, 0, 0]) => { const m = add(geo, mat, p, r); scene.remove(m); bus.add(m); return m; };
busPart(new THREE.BoxGeometry(9, 2.6, 2.5), [M.busEnd, M.busEnd, M.busEnd, M.busEnd, M.bus, M.bus], [0, 1.65, 0]);
for (const x of [-3, 3]) for (const z of [-1.2, 1.2]) busPart(new THREE.CylinderGeometry(0.45, 0.45, 0.3, 20), M.tyre, [x, 0.45, z], [Math.PI / 2, 0, 0]);
for (const z of [-0.8, 0.8]) { busPart(new THREE.SphereGeometry(0.16, 12, 10), M.head, [-4.52, 0.9, z]); busPart(new THREE.SphereGeometry(0.14, 12, 10), M.tail, [4.52, 0.9, z]); }
const busLight = new THREE.PointLight('#fff0c0', 0, 9, 1.6); busLight.position.set(-5.5, 1.2, 0); bus.add(busLight);
bus.position.set(-40, 0, -3.6);
// arrives 6.3 -> 7.6, waits, leaves 10.6 -> 12.8
const busX = t => t < 6.3 ? -40 : t < 7.6 ? -40 + 40 * (1 - Math.pow(1 - at(t, 6.3, 7.6), 2.2)) : t < 10.6 ? 0 : 42 * Math.pow(at(t, 10.6, 12.8), 2);

// ---------- light ----------
scene.add(new THREE.HemisphereLight('#6a80cc', '#2a2236', 1.35));
const moon = new THREE.DirectionalLight('#9fb4ff', 1.1); moon.position.set(-3, 6, 4); moon.castShadow = true; scene.add(moon);
const lamp = new THREE.PointLight('#ffcf8a', 6, 9, 1.6); lamp.position.set(1.8, 3.9, -0.4); lamp.castShadow = true; lamp.shadow.mapSize.set(1024, 1024); lamp.shadow.radius = 6; scene.add(lamp);
const shelterLight = new THREE.PointLight('#cfe6ff', 1.6, 3.5, 1.8); shelterLight.position.set(SX, 2.4, 0.2); scene.add(shelterLight);

// ---------- the man ----------
const man = L.person({seed: 9, hair: '#2b211c', top: '#3b8fd9', topShade: '#2a6aa8', apron: null, hat: false, buttons: false, zip: true,
                      face: 'tired', holding: 'phone', screen: '#bfe3ff'}, [0, 0.12, 0.3], 1.74, 0.42);
L.rain({count: 1400, from: [-7, 0, -8], to: [8, 5, 4], length: 0.32, speed: 10, opacity: 0.5});
const walkTo = (x) => man.position.x = x;

L.play({
  seconds: 15,
  captions: [[0.2, 2.1, 'Түн. Жаңбыр.'], [2.4, 4.1, 'Автобус жоқ.'], [4.5, 6.3, 'Жаяу барам!'],
             [7.0, 8.5, 'Әрине...'], [8.8, 10.3, 'НЕ?!'], [10.6, 12.7, 'Тоқта!'], [13.0, 15.0, 'Келесі: 40 мин']],
  shots: [
    {from: 0, to: 2.3, zoom: {punches: [[0, 0.2], [1.0, 0.1]]}, focusOn: () => man.position.toArray(),
     camera(t, k) {
       walkTo(0); camera.position.set(...mix([0.1, 1.35, 3.4], [0.05, 1.3, 3.0], smooth(k))); camera.lookAt(-0.25, 1.15, -1);
       L.face(man); L.act(man, {holding: 'phone', face: 'tired', tilt: -6 + 4 * k, blink: t > 1.3 && t < 1.38});
     }},
    {from: 2.3, to: 4.3, fade: 0, zoom: {start: 1.3, punches: [[2.3, 0.25, 0.4]]}, focusOn: () => man.position.toArray(),
     camera(t, k) {
       walkTo(0); camera.position.set(...mix([0.4, 1.4, 2.1], [0.38, 1.4, 1.85], smooth(k))); camera.lookAt(0, 1.32, 0);
       L.face(man); L.act(man, {holding: 'phone', face: k < 0.55 ? 'tired' : 'angry', tilt: 8 * smooth(at(t, 3.2, 3.6)), blink: t > 3.25 && t < 3.33});
     }},
    {from: 4.3, to: 6.5, zoom: {start: 1.0, creep: 0.12}, focusOn: () => man.position.toArray(),
     camera(t, k) {
       const x = 3.6 * smooth(at(t, 4.6, 6.5)); walkTo(x);
       camera.position.set(1.2 + x * 0.5, 1.6, 4.6); camera.lookAt(x * 0.7, 1.1, -1);
       L.face(man); L.act(man, {holding: 'none', face: 'smirk', walk: t > 4.6 ? t * 9.5 : 0, bob: t > 4.6 ? -Math.abs(Math.sin(t * 9.5)) * 16 : 0, lean: 4});
     }},
    {from: 6.5, to: 8.7, fade: 0, zoom: {start: 1.0, creep: 0.1}, focusOn: () => man.position.toArray(),
     camera(t, k) {                                                       // he walks toward us, the bus rolls in behind his back
       const x = 3.6 + 1.6 * k; walkTo(x); man.position.z = 0.3 + 0.9 * k;
       camera.position.set(6.4, 1.5, 4.4); camera.lookAt(1.5, 1.4, -2.5);
       L.face(man); L.act(man, {holding: 'none', face: 'happy', walk: t * 9.5, bob: -Math.abs(Math.sin(t * 9.5)) * 16});
     }},
    {from: 8.7, to: 10.5, fade: 0, zoom: {start: 1.35, punches: [[8.95, 0.45, 0.25]]}, focusOn: () => man.position.toArray(),
     camera(t, k) {
       walkTo(5.2); man.position.z = 1.2;
       camera.position.set(5.6, 1.4, 3.5); camera.lookAt(5.2, 1.3, 1.0);
       L.face(man); L.act(man, {holding: 'none', face: t < 8.95 ? 'happy' : 'shock', tilt: t < 8.95 ? 0 : -10, lean: t < 8.95 ? 0 : -6, bob: t < 8.95 ? 0 : -18});
     }},
    {from: 10.5, to: 12.9, fade: 0, zoom: {start: 1.0, creep: 0.1}, focusOn: () => man.position.toArray(),
     camera(t, k) {                                                       // he sprints back, the bus pulls away
       const x = 5.2 - 4.4 * smooth(at(t, 10.5, 12.4)); walkTo(x); man.position.z = 1.2 - 0.8 * k;
       camera.position.set(x + 1.0, 1.8, 5.8); camera.lookAt(x - 0.8, 1.2, -2.5);
       L.face(man); L.act(man, {holding: 'none', face: 'shock', walk: t * 15, bob: -Math.abs(Math.sin(t * 15)) * 22, lean: -10, wave: t < 12.4 ? 40 + 20 * Math.sin(t * 18) : undefined});
     }},
    {from: 12.9, to: 15, zoom: {start: 1.2, punches: [[13.0, 0.2, 0.5]]}, focusOn: () => man.position.toArray(),
     camera(t, k) {
       walkTo(0.8); man.position.z = 0.4;
       camera.position.set(...mix([1.6, 1.4, 2.9], [1.45, 1.38, 2.6], smooth(k))); camera.lookAt(0.6, 1.25, -0.6);
       L.face(man); L.act(man, {holding: 'none', face: 'down', tilt: 10, lean: -3, blink: t > 14.0 && t < 14.08});
     }},
  ],
  world(t) {
    bus.position.x = busX(t);
    busLight.intensity = bus.position.x > -30 && bus.position.x < 30 ? 3 : 0;
  },
});

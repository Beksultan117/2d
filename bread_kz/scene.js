// "The Bread Thief" — 31 s vertical Short synced to the voice-over (words.json).
// Three sets far apart in one world: hallway (x=0), rainy street (x=40), night bakery (x=80).
import {makeLook} from '/cartoon/look.js';

const L = makeLook({bg: '#1a2140', fog: '#222b50', fogDensity: 0.03, exposure: 1.0, focus: 2.4, blur: 6.5,
                    bloom: [0.35, 0.5, 0.88], seed: 41});
const {THREE, scene, camera, rnd, tex, line, brush, shade, paint, add, box, INK, at, mix, smooth} = L;
const font = s => `900 ${s}px "DejaVu Sans", sans-serif`;
const frame = (g, w, h, k = 8) => { line(g, k, k, w - k, k, 10); line(g, w - k, k, w - k, h - k, 12); line(g, w - k, h - k, k, h - k, 12); line(g, k, h - k, k, k, 10); };

// ================= textures =================
const wood = (base, n = 5) => tex(512, 512, (g, w, h) => {
  g.fillStyle = base; g.fillRect(0, 0, w, h); const p = h / n;
  for (let i = 0; i < n; i++) { g.fillStyle = shade(base, (rnd() - 0.5) * 0.08); g.fillRect(0, i * p, w, p);
    for (let k = 0; k < 4; k++) { const y = i * p + 8 + rnd() * (p - 16); line(g, rnd() * 60, y, w - rnd() * 60, y + (rnd() - .5) * 10, 2, 'rgba(67,41,28,0.4)'); }
    line(g, 0, i * p, w, i * p, 5); }
});
const wallpaper = tex(1024, 1024, (g, w, h) => {
  g.fillStyle = '#d9c7a0'; g.fillRect(0, 0, w, h); brush(g, w, h, '#e6d6b2', 120, 60, 0.3);
  g.fillStyle = 'rgba(150,90,60,0.25)'; for (let x = 40; x < w; x += 128) g.fillRect(x, 0, 18, h);
  g.fillStyle = '#7a4a36'; g.fillRect(0, h * 0.62, w, h * 0.38); brush(g, w, h * 0.38, '#865540', 40, 50, 0.3);
  line(g, 0, h * 0.62, w, h * 0.62, 6);
}, [3, 1]);
const doorTex = (col, num) => tex(512, 1024, (g, w, h) => {
  g.fillStyle = col; g.fillRect(0, 0, w, h); brush(g, w, h, shade(col, 0.05), 40, 60, 0.3);
  for (const [y, hh] of [[90, 360], [540, 400]]) { g.fillStyle = shade(col, -0.06); g.fillRect(70, y, w - 140, hh); line(g, 70, y, w - 70, y, 5); line(g, w - 70, y, w - 70, y + hh, 6); line(g, w - 70, y + hh, 70, y + hh, 6); line(g, 70, y + hh, 70, y, 5); }
  g.fillStyle = '#e8c35a'; g.font = font(80); g.textAlign = 'center'; g.fillText(num, w / 2, 70 + 20);
  frame(g, w, h);
});
const mat = tex(512, 320, (g, w, h) => {
  g.fillStyle = '#8a3a2a'; g.fillRect(0, 0, w, h); g.fillStyle = '#c9a04a'; g.font = font(70); g.textAlign = 'center'; g.textBaseline = 'middle';
  g.fillText('ҮЙ', w / 2, h / 2); frame(g, w, h, 12);
});
const winDay = tex(512, 768, (g, w, h) => { const gr = g.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, '#ffd9a0'); gr.addColorStop(1, '#ffeccc'); g.fillStyle = gr; g.fillRect(0, 0, w, h);
  g.fillStyle = '#e8b878'; g.beginPath(); g.arc(w * 0.3, h * 0.75, 70, 0, 7); g.fill(); g.fillStyle = '#c98a5a'; g.fillRect(0, h * 0.8, w, h * 0.2); });
const winNight = tex(512, 768, (g, w, h) => { const gr = g.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, '#0f1a44'); gr.addColorStop(1, '#2d4a8a'); g.fillStyle = gr; g.fillRect(0, 0, w, h);
  g.strokeStyle = 'rgba(200,220,255,0.5)'; g.lineWidth = 3; for (let i = 0; i < 60; i++) { const x = rnd() * w, y = rnd() * h; g.beginPath(); g.moveTo(x, y); g.lineTo(x - 6, y + 30); g.stroke(); }
  g.fillStyle = '#0b1230'; g.fillRect(0, h * 0.7, w, h * 0.3); g.fillStyle = '#ffcf7a'; g.fillRect(90, h * 0.76, 30, 36); g.fillRect(330, h * 0.8, 30, 36); });
const clockFace = tex(512, 512, (g) => { g.fillStyle = '#f3ead6'; g.beginPath(); g.arc(256, 256, 250, 0, 7); g.fill();
  for (let i = 0; i < 12; i++) { const a = i / 12 * Math.PI * 2; line(g, 256 + Math.sin(a) * 200, 256 - Math.cos(a) * 200, 256 + Math.sin(a) * 230, 256 - Math.cos(a) * 230, i % 3 ? 7 : 14); } });
const asphalt = tex(1024, 1024, (g, w, h) => { g.fillStyle = '#3a3f52'; g.fillRect(0, 0, w, h); brush(g, w, h, '#454b60', 140, 60, 0.35); brush(g, w, h, '#2c3042', 90, 50, 0.3); }, [6, 3]);
const pavement = tex(1024, 1024, (g, w, h) => { const n = 6, t = w / n;
  for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) { g.fillStyle = shade('#8a8fa0', (rnd() - .5) * .08); g.fillRect(i * t, j * t, t, t); }
  for (let i = 0; i <= n; i++) { line(g, i * t, 0, i * t, h, 5); line(g, 0, i * t, w, i * t, 5); } }, [10, 2]);
const facade = (base) => tex(1024, 1024, (g, w, h) => { g.fillStyle = base; g.fillRect(0, 0, w, h); brush(g, w, h, shade(base, .06), 60, 60, .3);
  for (let r = 0; r < 5; r++) for (let c = 0; c < 4; c++) { const x = 70 + c * 240, y = 60 + r * 190, lit = rnd() < .35;
    g.fillStyle = lit ? '#ffd27a' : '#22294a'; g.fillRect(x, y, 130, 120); line(g, x, y, x + 130, y, 5); line(g, x + 130, y, x + 130, y + 120, 5); line(g, x + 130, y + 120, x, y + 120, 5); line(g, x, y + 120, x, y, 5); } });
const shopFront = tex(1024, 1024, (g, w, h) => {
  g.fillStyle = '#2f4a3a'; g.fillRect(0, 0, w, h); brush(g, w, h, '#3c5a47', 40, 60, .4);
  g.fillStyle = '#ffd890'; g.fillRect(90, 330, 520, 520); g.fillRect(680, 330, 250, 690);
  g.fillStyle = '#c98a3f'; for (let i = 0; i < 9; i++) { g.beginPath(); g.ellipse(160 + (i % 3) * 160, 480 + (i / 3 | 0) * 130, 60, 32, 0, 0, 7); g.fill(); }
  for (const [x, y, ww, hh] of [[90, 330, 520, 520], [680, 330, 250, 690]]) { line(g, x, y, x + ww, y, 8); line(g, x + ww, y, x + ww, y + hh, 8); line(g, x + ww, y + hh, x, y + hh, 8); line(g, x, y + hh, x, y, 8); }
  g.fillStyle = '#f3e2b8'; g.font = font(112); g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('НАУБАЙХАНА', w / 2, 170);
  g.font = font(54); g.fillStyle = '#ffd84a'; g.fillText('ТӘУЛІК БОЙЫ', w / 2, 270); frame(g, w, h, 10);
});
const bricks = (base, mortar) => tex(1024, 1024, (g, w, h) => { g.fillStyle = mortar; g.fillRect(0, 0, w, h); const rows = 12, bh = h / rows, bw = w / 5;
  for (let r = 0; r < rows; r++) for (let k = -1; k < 6; k++) { const x = k * bw + (r % 2) * bw / 2, y = r * bh; g.fillStyle = shade(base, (rnd() - .5) * .08); g.fillRect(x + 5, y + 5, bw - 10, bh - 10); }
  for (let r = 0; r <= rows; r++) line(g, 0, r * bh, w, r * bh, 5); });
const fire = tex(512, 512, (g, w, h) => { const grd = g.createRadialGradient(w / 2, h * .8, 10, w / 2, h * .7, w * .7);
  grd.addColorStop(0, '#fff3b0'); grd.addColorStop(.35, '#ffb43a'); grd.addColorStop(.7, '#e0521c'); grd.addColorStop(1, '#3a0e08'); g.fillStyle = grd; g.fillRect(0, 0, w, h);
  for (let i = 0; i < 7; i++) { const x = 60 + i * 65, top = 140 + rnd() * 120; g.beginPath(); g.moveTo(x - 40, h); g.quadraticCurveTo(x - 30, top + 80, x, top); g.quadraticCurveTo(x + 30, top + 80, x + 40, h); g.fillStyle = i % 2 ? 'rgba(255,214,90,.75)' : 'rgba(255,140,40,.7)'; g.fill(); } });
const terminal = tex(256, 256, (g, w, h) => { g.fillStyle = '#bfe8c8'; g.fillRect(0, 0, w, h); g.fillStyle = '#1f3a2a'; g.font = font(54); g.textAlign = 'center'; g.textBaseline = 'middle';
  g.fillText('$4.99', w / 2, h * .38); g.font = font(34); g.fillText('ТӨЛЕНДІ ✓', w / 2, h * .72); frame(g, w, h, 6); });
const tiles = tex(1024, 1024, (g, w, h) => { const n = 6, t = w / n; for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) { g.fillStyle = shade((i + j) % 2 ? '#a24e34' : '#b9643f', (rnd() - .5) * .06); g.fillRect(i * t, j * t, t, t); }
  for (let i = 0; i <= n; i++) { line(g, i * t, 0, i * t, h, 6); line(g, 0, i * t, w, i * t, 6); } }, [5, 5]);
const menu = tex(1024, 400, (g, w, h) => { g.fillStyle = '#24302a'; g.fillRect(0, 0, w, h); g.fillStyle = '#f3e2b8'; g.font = font(64); g.textAlign = 'left';
  g.fillText('НАН ........ $4.99', 60, 120); g.fillText('БАТОН ..... $3.49', 60, 220); g.fillText('КРУАССАН . $2.99', 60, 320); frame(g, w, h, 10); });

// ================= materials =================
const glow = (map, k = 1) => { const m = new THREE.MeshBasicMaterial({map, toneMapped: false}); m.color.multiplyScalar(k); return m; };
const M = {
  floor: paint({map: wood('#8a5a38', 8)}), wall: paint({map: wallpaper}), frame: paint({color: '#5a3a28'}),
  door: paint({map: doorTex('#9b4a31', '12')}), door2: paint({map: doorTex('#3f6a5a', '11')}), door3: paint({map: doorTex('#5a4a7a', '14')}),
  mat: paint({map: mat}), brass: paint({color: '#d9a441', metalness: .35, roughness: .45}),
  winDay: glow(winDay, 1.0), winNight: glow(winNight, 0.9), clock: paint({map: clockFace}), ink: paint({color: INK}),
  bread: paint({color: '#c98a3f', roughness: .75}), breadTop: paint({color: '#e2ad5c', roughness: .7}), paper: paint({color: '#e9dcc0'}),
  road: paint({map: asphalt, roughness: .6}), walk: paint({map: pavement, roughness: .7}), kerb: paint({color: '#b9bccb'}),
  pole: paint({color: '#2a3040'}), bulb: glow(null, 2.0), shop: glow(shopFront, 0.95),
  oven: paint({map: bricks('#b5583a', '#7a4a36')}), fire: glow(fire, 2.2), tiles: paint({map: tiles}),
  counter: paint({map: wood('#9a6a40', 4)}), shelf: paint({map: wood('#7d5332', 3)}), term: glow(terminal, 0.95), termBody: paint({color: '#2a2a33'}),
  menu: glow(menu, 0.9), bakeWall: paint({color: '#e6d3b0'}), copper: paint({color: '#c4703f', metalness: .35, roughness: .5}),
};
M.bulb.color.set('#ffe2a8').multiplyScalar(2);
L.wet(M.road, 0, {puddles: .6, size: 1.1, shine: 1.2}); L.wet(M.walk, .12, {puddles: .35, size: .8});

const loaf = (p, r = [0, 0, 0], s = 1) => { const g = new THREE.CapsuleGeometry(.1 * s, .16 * s, 6, 16); g.rotateZ(Math.PI / 2); g.scale(1, .72, 1); return add(g, M.bread, p, r); };

// ================= SET A: hallway (x = 0) =================
add(new THREE.PlaneGeometry(10, 10), M.floor, [0, 0, 0], [-Math.PI / 2, 0, 0], false);
box(10, 3.2, .2, M.wall, [0, 1.6, -2.2], .01);
box(.2, 3.2, 8, M.wall, [-3.2, 1.6, 0], .01); box(.2, 3.2, 8, M.wall, [3.2, 1.6, 0], .01);
box(10, .2, 8, M.frame, [0, 3.2, 0], .01);
// our door (12), hinged on its left edge so it can swing open
const doorPivot = new THREE.Group(); doorPivot.position.set(-.5, 0, -2.06); scene.add(doorPivot);
const ourDoor = box(1.0, 2.1, .07, M.door, [.5, 1.05, 0], .01); scene.remove(ourDoor); doorPivot.add(ourDoor);
const knob = add(new THREE.SphereGeometry(.04, 12, 10), M.brass, [.88, 1.0, .06]); scene.remove(knob); doorPivot.add(knob);
box(.1, 2.2, .12, M.frame, [-.56, 1.1, -2.06], .01); box(.1, 2.2, .12, M.frame, [.56, 1.1, -2.06], .01); box(1.22, .1, .12, M.frame, [0, 2.2, -2.06], .01);
box(1.0, 2.1, .02, M.ink, [0, 1.05, -2.12], .002);                                       // the dark flat behind the door
box(1.0, 2.1, .07, M.door2, [-2.1, 1.05, -2.08], .01); box(1.0, 2.1, .07, M.door3, [2.1, 1.05, -2.08], .01);
add(new THREE.PlaneGeometry(.9, .55), M.mat, [0, .012, -1.5], [-Math.PI / 2, 0, 0], false);
// the bread on the mat: paper bag + two loaves; steam rises over it
add(new THREE.BoxGeometry(.28, .34, .18), M.paper, [-.08, .18, -1.5]);
loaf([-.08, .37, -1.5], [0, .3, .5], 0.9); loaf([.2, .07, -1.42], [0, -.4, 0], 1.2);
const steam = L.dust(40, [-.25, .3, -1.6], [.35, 1.1, -1.35], '#ffffff', .05, .7);
// the hallway window (day / night swap) + the wall clock with turning hands
const win = add(new THREE.PlaneGeometry(.9, 1.3), M.winDay, [3.09, 1.7, -.3], [0, -Math.PI / 2, 0], false);
box(.12, 1.4, 1.0, M.frame, [3.12, 1.7, -.3], .01);
add(new THREE.CircleGeometry(.24, 40), M.clock, [-1.05, 2.45, -2.09], [0, 0, 0], false);
add(new THREE.TorusGeometry(.25, .03, 10, 40), M.brass, [-1.05, 2.45, -2.07]);
const hour = new THREE.Group(), minute = new THREE.Group(); hour.position.set(-1.05, 2.45, -2.06); minute.position.copy(hour.position); scene.add(hour, minute);
const hh = box(.03, .13, .01, M.ink, [0, .06, 0], .005); scene.remove(hh); hour.add(hh);
const mh = box(.02, .19, .01, M.ink, [0, .09, .005], .005); scene.remove(mh); minute.add(mh);
box(.5, .05, .25, M.frame, [1.25, 1.0, -2.0], .01); add(new THREE.CylinderGeometry(.09, .07, .18, 16), paint({color: '#c7553e'}), [1.25, 1.12, -1.98]);
add(new THREE.SphereGeometry(.15, 12, 10), paint({color: '#4e7d3f'}), [1.25, 1.3, -1.98]);
const hallLamp = new THREE.PointLight('#ffd59a', 3, 6, 1.6); hallLamp.position.set(0, 2.8, -.6); hallLamp.castShadow = true; hallLamp.shadow.mapSize.set(1024, 1024); scene.add(hallLamp);
add(new THREE.SphereGeometry(.1, 12, 10), M.bulb, [0, 2.95, -.6], [0, 0, 0], false);
const dayLight = new THREE.PointLight('#ffcf9a', 4, 8, 1.4); dayLight.position.set(2.6, 1.8, -.3); scene.add(dayLight);

// ================= SET B: rainy street (x = 40) =================
const SX = 40;
add(new THREE.PlaneGeometry(60, 9), M.road, [SX, 0, -4.2], [-Math.PI / 2, 0, 0], false);
box(60, .12, 4, M.walk, [SX, .06, 1.0], .01); box(60, .16, .25, M.kerb, [SX, .08, -1.05], .02);
const fc = ['#6b4a5e', '#4a5a7a', '#7a5a3e', '#3e5a5a'].map(facade);
for (let i = 0; i < 8; i++) box(7.6, 9 + (i % 3) * 2, 3, paint({map: fc[i % 4]}), [SX - 28 + i * 7.8, 4.5 + (i % 3), -11], .03);
box(.3, 3.4, 4, M.frame, [SX + 9.2, 1.7, .6], .02);
add(new THREE.PlaneGeometry(3.6, 3.2), M.shop, [SX + 9.0, 1.75, .6], [0, -Math.PI / 2, 0], false);   // bakery front, faces back toward the street
for (const dx of [-4, 3]) { box(.1, 4, .1, M.pole, [SX + dx, 2, -.8], .02); add(new THREE.SphereGeometry(.13, 12, 10), M.bulb, [SX + dx, 3.95, -.6], [0, 0, 0], false);
  const p = new THREE.PointLight('#ffcf8a', 5, 9, 1.6); p.position.set(SX + dx, 3.8, -.4); scene.add(p); }
const shopLight = new THREE.PointLight('#ffc070', 4, 6, 1.6); shopLight.position.set(SX + 8.2, 1.6, .6); scene.add(shopLight);
L.rain({count: 1500, from: [SX - 8, 0, -7], to: [SX + 10, 5, 5], length: .32, speed: 10, opacity: .5});

// ================= SET C: night bakery (x = 80) =================
const BX = 80;
add(new THREE.PlaneGeometry(12, 12), M.tiles, [BX, 0, 0], [-Math.PI / 2, 0, 0], false);
box(8, 3.4, .2, M.bakeWall, [BX, 1.7, -3], .01); box(.2, 3.4, 8, M.bakeWall, [BX - 3, 1.7, 0], .01); box(.2, 3.4, 8, M.bakeWall, [BX + 3, 1.7, 0], .01);
box(8, .2, 8, M.shelf, [BX, 3.4, 0], .01);
box(1.9, 1.9, 1.1, M.oven, [BX + 1.6, .95, -2.4], .04);
const arch = new THREE.Shape(); arch.moveTo(-.42, 0); arch.lineTo(-.42, .38); arch.absarc(0, .38, .42, Math.PI, 0, true); arch.lineTo(.42, 0); arch.lineTo(-.42, 0);
add(new THREE.ShapeGeometry(arch, 24), M.fire, [BX + 1.5, .55, -1.84], [0, 0, 0], false);
const hood = new THREE.CylinderGeometry(.28, .95, .7, 4, 1, true); hood.rotateY(Math.PI / 4); add(hood, M.copper, [BX + 1.6, 2.3, -2.35]);
for (const y of [1.2, 1.75, 2.3]) { box(2.2, .05, .32, M.shelf, [BX - 1.4, y, -2.8], .01); for (let i = 0; i < 6; i++) loaf([BX - 2.3 + i * .36, y + .09, -2.78], [0, (rnd() - .5) * .5, 0]); }
box(1.6, .5, .04, M.menu, [BX - .1, 2.6, -2.88], .01);
box(2.6, 1.0, .7, M.counter, [BX, .5, -.6], .03);
for (let i = 0; i < 5; i++) loaf([BX - .9 + i * .3, 1.08, -.75], [0, (rnd() - .5) * .6, 0]);
box(.16, .06, .22, M.termBody, [BX + .8, 1.03, -.45], .01);
add(new THREE.PlaneGeometry(.13, .13), M.term, [BX + .8, 1.08, -.4], [-1.0, 0, 0], false);
const ovenLight = new THREE.PointLight('#ff8a3c', 7, 6, 1.8); ovenLight.position.set(BX + 1.4, .9, -1.2); ovenLight.castShadow = true; ovenLight.shadow.mapSize.set(1024, 1024); scene.add(ovenLight);
const bakeLamp = new THREE.PointLight('#ffd59a', 3, 6, 1.6); bakeLamp.position.set(BX - .3, 2.6, .2); scene.add(bakeLamp);
const flour = L.dust(40, [BX - 1.5, .9, -1.2], [BX + 1.8, 2.2, .5], '#fff2d8', .022, .55);

// ================= global light =================
const hemi = new THREE.HemisphereLight('#6a80cc', '#2a2236', 1.2); scene.add(hemi);
const moon = new THREE.DirectionalLight('#9fb4ff', 1.0); moon.position.set(SX - 3, 6, 4); moon.target.position.set(SX, 0, 0); moon.castShadow = true; scene.add(moon, moon.target);

// ================= people =================
const PJ = {seed: 9, hair: '#2b211c', top: '#8fb7e8', topShade: '#6a92c8', apron: null, hat: false, buttons: true, zip: false, collar: true};
const me = L.person({...PJ, face: 'smirk', holding: 'none'}, [0, 0, -1.1], 1.74, 0.42);
const baker = L.person({seed: 5, face: 'happy', holding: 'none'}, [BX + .2, 0, -1.3], 1.8, 0.4);

// ================= day / night per shot =================
function mood(night) {
  win.material = night ? M.winNight : M.winDay;
  dayLight.intensity = night ? 0 : 4.5; hallLamp.intensity = night ? 1.4 : 2.2;
  hallLamp.color.set(night ? '#9fb0ff' : '#ffd59a');
  hemi.intensity = night ? 1.0 : 1.5; hemi.color.set(night ? '#6a80cc' : '#ffe6c4');
}
const setClock = (h) => { hour.rotation.z = -h / 12 * Math.PI * 2; minute.rotation.z = -(h % 1) * Math.PI * 2; };
const place = (p, x, z) => { p.position.x = x; p.position.z = z; };
const sleepwalk = (t, extra = {}) => ({face: 'tired', blink: true, walk: t * 6, bob: -Math.abs(Math.sin(t * 6)) * 10, armL: -90, ...extra});

L.play({
  seconds: 48.5,
  fade: 0.18,
  captions: [
    [0.1, 1.3, 'Күн сайын'], [1.3, 2.3, 'таңертең'], [2.3, 3.6, 'жап-жаңа нан!'],
    [3.75, 5.3, 'Бірақ оны кім'], [5.3, 7.3, 'әкеледі?'],
    [7.6, 9.4, 'Өткен түні'], [9.4, 10.6, 'ұйықтамай'], [10.6, 12.2, 'аңдуға бел будым!'],
    [12.3, 13.4, 'Түнгі сағат 2'], [13.7, 14.9, 'Жым-жырт.'],
    [15.15, 16.1, 'Сағат 3...'], [16.28, 17.9, 'Аяқ дыбысы!'],
    [18.15, 19.2, 'Камераның'], [19.2, 20.3, 'жазбасы...'],
    [20.45, 22.0, 'Өз көзіме'], [22.0, 23.8, 'сенбедім!'],
    [23.97, 24.6, 'Ол...'], [24.66, 26.0, 'МЕН!'],
    [26.03, 27.8, 'Ұйықтап жүріп'], [27.9, 29.2, 'жаңбырда'], [29.2, 30.9, 'пижамамен!'],
    [31.0, 32.4, 'Наубайханаға'], [32.4, 34.0, 'дейін барыппын!'],
    [34.15, 36.5, 'Наубайшы жымиып:'], [36.87, 37.9, 'Әдеттегідей ме?'], [38.0, 39.0, 'Картаңыздан'], [39.0, 39.95, 'шешілді'],
    [40.05, 41.6, 'Сонда түсіндім...'], [41.75, 42.9, 'Алты ай бойы'], [42.9, 44.4, 'ешкім тонамаған'],
    [44.52, 46.4, 'Өзімді өзім!'], [46.6, 47.5, 'Күн сайын!'], [47.5, 48.5, 'Таң сайын!'],
  ],
  shots: [
    // 1. HOOK: steaming bread on the doormat (morning)
    {from: 0, to: 3.73, zoom: {punches: [[0, .2], [2.3, .15]]}, focusOn: () => [0, .25, -1.5],
     camera(t, k) { mood(false); setClock(7.5); doorPivot.rotation.y = 0; place(me, 0, -6);
       camera.position.set(...mix([.5, .75, .9], [.15, .55, -.35], smooth(k))); camera.lookAt(0, .25, -1.5); }},
    // 2. he opens the door, confused
    {from: 3.73, to: 7.57, zoom: {start: 1.1, punches: [[3.9, .25, .4], [5.3, .15, .4]]}, focusOn: () => me.position.toArray(),
     camera(t, k) { mood(false); setClock(7.6); doorPivot.rotation.y = 1.7 * smooth(at(t, 3.73, 4.3)); place(me, .05, -1.85);
       camera.position.set(...mix([.6, 1.25, 1.5], [.5, 1.25, 1.1], smooth(k))); camera.lookAt(0, 1.0, -1.8);
       L.face(me); L.act(me, {face: t < 4.7 ? 'smirk' : 'shock', tilt: t < 4.7 ? 0 : -8 + 4 * Math.sin(t * 2), lean: -3 * smooth(at(t, 4.5, 5)), blink: (t > 6.0 && t < 6.08)}); }},
    // 3. that night: waiting by the door with the phone, determined
    {from: 7.57, to: 12.29, zoom: {start: 1.0, creep: .2, punches: [[10.6, .15, .4]]}, focusOn: () => me.position.toArray(),
     camera(t, k) { mood(true); setClock(1.0 + k * .8); doorPivot.rotation.y = 0; place(me, .9, -1.5);
       camera.position.set(...mix([-.8, 1.4, 2.6], [-.55, 1.35, 1.9], smooth(k))); camera.lookAt(.5, 1.25, -1.8);
       L.face(me); L.act(me, {holding: 'phone', screen: '#bfe3ff', face: t < 10.4 ? 'smirk' : 'angry', tilt: 4, lean: -2, blink: t > 9.0 && t < 9.08}); }},
    // 4. 2 A.M. — the clock, then his tired face
    {from: 12.29, to: 15.14, fade: 0, zoom: {start: 1.2, creep: .1}, focusOn: () => me.position.toArray(),
     camera(t, k) { mood(true); setClock(2.0); place(me, -.5, -1.4);
       camera.position.set(...mix([-.3, 1.95, .6], [-.35, 1.7, .5], smooth(k))); camera.lookAt(-.8, mix([2.4], [1.5], smooth(at(t, 13.4, 14.1)))[0], -1.9);
       L.face(me); L.act(me, {holding: 'phone', screen: '#bfe3ff', face: 'tired', tilt: 10 * smooth(at(t, 14.0, 14.6)), blink: t > 14.5 && t < 14.6}); }},
    // 5. 3 A.M. — footsteps: eyes snap open
    {from: 15.14, to: 18.14, fade: 0, zoom: {start: 1.3, punches: [[16.28, .45, .2]]}, focusOn: () => me.position.toArray(),
     camera(t, k) { mood(true); setClock(3.0); place(me, -.5, -1.4); hallLamp.intensity = t > 16.28 && Math.sin(t * 40) > .3 ? .5 : 1.4;
       camera.position.set(.15, 1.45, .3); camera.lookAt(-.5, 1.32, -1.4);
       L.face(me); L.act(me, {holding: 'none', face: t < 16.28 ? 'tired' : 'shock', tilt: t < 16.28 ? 8 : -6, bob: t < 16.28 ? 0 : -12, lean: t < 16.28 ? 0 : 5}); }},
    // 6. he checks the camera on his phone
    {from: 18.14, to: 20.44, fade: 0, zoom: {start: 1.1, creep: .15}, focusOn: () => me.position.toArray(),
     camera(t, k) { mood(true); setClock(3.1); place(me, -.5, -1.4); hallLamp.intensity = 1.0;
       camera.position.set(...mix([.6, 1.35, .9], [.5, 1.35, .65], smooth(k))); camera.lookAt(-.5, 1.2, -1.4);
       L.face(me); L.act(me, {holding: 'phone', screen: '#e9f6ff', face: 'smirk', tilt: 6}); }},
    // 7. close-up: he can't believe his eyes
    {from: 20.44, to: 23.97, fade: 0, zoom: {start: 1.25, punches: [[20.5, .4, .25], [22.0, .2, .3]]}, focusOn: () => me.position.toArray(),
     camera(t, k) { mood(true); setClock(3.1); place(me, -.5, -1.4); hallLamp.intensity = 1.0;
       camera.position.set(...mix([-.1, 1.42, .1], [-.2, 1.4, -.1], smooth(k))); camera.lookAt(-.5, 1.32, -1.4);
       L.face(me); L.act(me, {holding: 'phone', screen: '#e9f6ff', face: 'shock', tilt: -8 + 5 * Math.sin(t * 3), lean: 4 * Math.sin(t * 2.2), bob: -8}); }},
    // 8. CCTV angle: it was HIM, sleepwalking out of his own door
    {from: 23.97, to: 26.03, fade: 0, zoom: {start: 1.0, punches: [[24.66, .35, .3]]}, focusOn: () => me.position.toArray(),
     camera(t, k) { mood(true); setClock(3.0); doorPivot.rotation.y = 1.5; hallLamp.intensity = .9;
       place(me, 1.6 * k, -1.7 + .9 * k);
       camera.position.set(2.7, 2.9, 1.6); camera.lookAt(.5, .9, -1.4);
       L.face(me); L.act(me, sleepwalk(t)); }},
    // 9. the rain: he sleepwalks down the street
    {from: 26.03, to: 28.6, zoom: {start: 1.0, creep: .14}, focusOn: () => me.position.toArray(),
     camera(t, k) { const x = SX - 2 + 2.5 * k; place(me, x, .8);
       camera.position.set(x - 3.0, 1.5, 1.5); camera.lookAt(x + 5, 1.15, .55);
       L.face(me); L.act(me, sleepwalk(t)); }},
    // 10. close on his sleeping face in the rain, pajamas soaked
    {from: 28.6, to: 30.97, fade: 0, zoom: {start: 1.2, creep: .12}, focusOn: () => me.position.toArray(),
     camera(t, k) { const x = SX + .5 + 1.5 * k; place(me, x, .8);
       camera.position.set(x + 1.6, 1.3, 2.4); camera.lookAt(x, 1.25, .8);
       L.face(me); L.act(me, sleepwalk(t)); }},
    // 11. he reaches the glowing bakery
    {from: 30.97, to: 34.13, zoom: {start: 1.0, creep: .16}, focusOn: () => me.position.toArray(),
     camera(t, k) { const x = SX + 2.5 + 4 * k; place(me, x, .8);
       camera.position.set(x - 3.0, 1.5, 1.5); camera.lookAt(x + 5, 1.15, .55);
       L.face(me); L.act(me, sleepwalk(t)); }},
    // 12. the bakery: the baker smiles, "same as always?"
    {from: 34.13, to: 38.0, zoom: {start: 1.1, creep: .12, punches: [[36.87, .15, .4]]}, focusOn: () => baker.position.toArray(),
     camera(t, k) { place(me, BX - .15, 1.0); place(baker, BX + .55, -1.3);
       camera.position.set(...mix([BX + .2, 1.7, 3.6], [BX + .15, 1.65, 3.2], smooth(k))); camera.lookAt(BX, 1.2, -.8);
       L.face(me); L.face(baker);
       L.act(me, {face: 'tired', blink: true, armL: -90, lean: 2});
       L.act(baker, {face: 'happy', wave: t > 36.8 ? 30 + 14 * Math.sin(t * 12) : undefined, tilt: 6 * Math.sin(t * 2), blink: t > 35.2 && t < 35.28}); }},
    // 13. "charged to your card": the terminal
    {from: 38.0, to: 40.05, fade: 0, zoom: {start: 1.3, punches: [[38.9, .3, .3]]}, focusOn: () => [BX + .8, 1.08, -.4],
     camera(t, k) { place(me, BX - 6, 3);
       camera.position.set(BX + 1.35, 1.35, .75); camera.lookAt(BX + .75, 1.1, -.4); }},
    // 14. home, awake: the realization
    {from: 40.05, to: 44.51, zoom: {start: 1.1, creep: .15, punches: [[41.75, .2, .4]]}, focusOn: () => me.position.toArray(),
     camera(t, k) { mood(false); setClock(8.0); doorPivot.rotation.y = 0; place(me, .5, -1.3); dayLight.intensity = 3.5;
       camera.position.set(...mix([1.2, 1.4, 1.5], [1.0, 1.38, 1.0], smooth(k))); camera.lookAt(.4, 1.25, -1.4);
       L.face(me); L.act(me, {holding: 'phone', screen: '#ff8f8f', face: t < 41.75 ? 'shock' : 'down', tilt: t < 41.75 ? -6 : 10, lean: -2, blink: t > 43.0 && t < 43.08}); }},
    // 15. "I've been robbing myself!" — angry close-up
    {from: 44.51, to: 46.59, fade: 0, zoom: {start: 1.35, punches: [[44.55, .4, .25]]}, focusOn: () => me.position.toArray(),
     camera(t, k) { mood(false); setClock(8.0); doorPivot.rotation.y = 0; place(me, .5, -1.3); dayLight.intensity = 3.5;
       camera.position.set(.8, 1.4, .25); camera.lookAt(.5, 1.28, -1.3);
       L.face(me); L.act(me, {holding: 'phone', screen: '#ff8f8f', face: 'angry', tilt: 6 * Math.sin(t * 6), bob: -10 * Math.abs(Math.sin(t * 5))}); }},
    // 16. LOOP: the bread is back on the mat
    {from: 46.59, to: 48.5, zoom: {start: 1.0, punches: [[46.6, .2], [47.5, .15]]}, focusOn: () => [0, .25, -1.5],
     camera(t, k) { mood(false); setClock(7.5); doorPivot.rotation.y = 0; place(me, 0, -6);
       camera.position.set(...mix([.5, .75, .9], [.4, .7, .6], smooth(k))); camera.lookAt(0, .25, -1.5); }},
  ],
  world(t) {
    steam.position.y = (t * .12) % .5; steam.rotation.y = t * .2;
    flour.position.y = t * .03; flour.rotation.y = t * .02;
  },
});

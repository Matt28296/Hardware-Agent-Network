// Renders one Hardline concept view per page load: ?view=hero|views6|parts|exploded|step1..step6|lineup
import * as THREE from 'three';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';
import { makeMaterials, buildDevice, buildChip, chipPose, T1, T2, T3 } from './model.js';
import { matTexture } from './textures.js';

const q = new URLSearchParams(location.search);
const VIEW = q.get('view') || 'hero';
const W = +(q.get('w') || 1600), H = +(q.get('h') || 1000);
const FONT = 'Inter, "DejaVu Sans", sans-serif';
const INK = '#1b1f24', MUTED = '#575e68', LINE = '#3c424b', LIME = '#a8de2c', GREEN = '#2f7a12';

const renderer = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true });
renderer.setPixelRatio(1);
renderer.setSize(W, H);
renderer.toneMapping = THREE.ACESFilmicToneMapping;
renderer.toneMappingExposure = 1.0;
renderer.shadowMap.enabled = true;
renderer.shadowMap.type = THREE.PCFSoftShadowMap;
document.body.appendChild(renderer.domElement);
const overlay = document.createElement('canvas');
overlay.width = W; overlay.height = H;
overlay.style.cssText = 'position:absolute;left:0;top:0';
document.body.appendChild(overlay);
const g2 = overlay.getContext('2d');

const scene = new THREE.Scene();
scene.background = new THREE.Color('#eef0f3');
const pm = new THREE.PMREMGenerator(renderer);
scene.environment = pm.fromScene(new RoomEnvironment(), 0.04).texture;
scene.environmentIntensity = 0.9;
const key = new THREE.DirectionalLight('#ffffff', 2.1);
key.position.set(-170, 380, 240);
key.castShadow = true;
key.shadow.mapSize.set(4096, 4096);
Object.assign(key.shadow.camera, { left: -320, right: 320, top: 320, bottom: -320, near: 10, far: 1600 });
key.shadow.bias = -0.0002; key.shadow.normalBias = 0.25; key.shadow.radius = 5;
scene.add(key, key.target);
const fill = new THREE.DirectionalLight('#e3ebff', 0.55);
fill.position.set(260, 140, 180);
scene.add(fill);
const M = makeMaterials();
let camera;

// ------------------------------------------------------------ helpers
const shown = (o) => { for (let p = o; p; p = p.parent) if (!p.visible) return false; return true; };
function boxOf(objs) {
  const b = new THREE.Box3();
  for (const o of objs) { o.updateMatrixWorld(true); o.traverse((c) => { if (c.isMesh && shown(c)) b.expandByObject(c); }); }
  return b;
}
// Perspective camera that fits the objects' bounds inside an NDC margin box, centred on an NDC offset.
function cornersOf(objs) {
  const pts = [];
  for (const o of objs) {
    o.updateMatrixWorld(true);
    o.traverse((c) => {
      if (!c.isMesh || !shown(c)) return;
      if (!c.geometry.boundingBox) c.geometry.computeBoundingBox();
      const b = c.geometry.boundingBox;
      for (const x of [b.min.x, b.max.x]) for (const y of [b.min.y, b.max.y]) for (const z of [b.min.z, b.max.z]) pts.push(new THREE.Vector3(x, y, z).applyMatrix4(c.matrixWorld));
    });
  }
  return pts;
}
function fit(objs, dir, fov, mx = 0.86, my = 0.86, shift = [0, 0]) {
  const box = boxOf(objs);
  const corners = cornersOf(objs);
  const cam = new THREE.PerspectiveCamera(fov, W / H, 1, 9000);
  const u = dir.clone().normalize();
  const c = box.getCenter(new THREE.Vector3());
  const place = (d) => { cam.position.copy(c).addScaledVector(u, d); cam.lookAt(c); cam.updateMatrixWorld(true); };
  const ext = () => {
    const e = { x0: 1e9, x1: -1e9, y0: 1e9, y1: -1e9 };
    for (const k of corners) { const p = k.clone().project(cam); e.x0 = Math.min(e.x0, p.x); e.x1 = Math.max(e.x1, p.x); e.y0 = Math.min(e.y0, p.y); e.y1 = Math.max(e.y1, p.y); }
    return e;
  };
  const tight = () => {
    let lo = 1, hi = 9000;
    for (let i = 0; i < 40; i++) {
      const mid = (lo + hi) / 2; place(mid); const e = ext();
      const ok = (e.x1 - e.x0) / 2 <= mx && (e.y1 - e.y0) / 2 <= my;
      if (ok) hi = mid; else lo = mid;
    }
    place(hi);
  };
  for (let r = 0; r < 3; r++) {
    tight();
    const e = ext();
    const dx = (e.x0 + e.x1) / 2 - shift[0], dy = (e.y0 + e.y1) / 2 - shift[1];
    const dist = cam.position.distanceTo(c);
    const hh = Math.tan(THREE.MathUtils.degToRad(fov) / 2) * dist, hw = hh * W / H;
    const right = new THREE.Vector3().setFromMatrixColumn(cam.matrixWorld, 0);
    const up = new THREE.Vector3().setFromMatrixColumn(cam.matrixWorld, 1);
    c.addScaledVector(right, dx * hw).addScaledVector(up, dy * hh);
  }
  place(cam.position.distanceTo(c));
  tight();
  return cam;
}
function stand(obj) { obj.updateMatrixWorld(true); const b = boxOf([obj]); obj.position.y -= b.min.y; obj.updateMatrixWorld(true); }
function ground(opacity = 0.2) {
  const g = new THREE.Mesh(new THREE.PlaneGeometry(6000, 6000), new THREE.ShadowMaterial({ opacity }));
  g.rotation.x = -Math.PI / 2; g.receiveShadow = true; scene.add(g); return g;
}
function proj(v, cam = camera, vp = null) {
  const p = v.clone().project(cam);
  if (vp) return { x: vp.x + (p.x + 1) / 2 * vp.w, y: vp.y + (1 - p.y) / 2 * vp.h };
  return { x: (p.x + 1) / 2 * W, y: (1 - p.y) / 2 * H };
}
function text(str, x, y, o = {}) {
  g2.save();
  g2.font = `${o.weight || 600} ${o.size || 20}px ${FONT}`;
  g2.fillStyle = o.color || INK; g2.textAlign = o.align || 'left'; g2.textBaseline = o.base || 'alphabetic';
  if (o.rot) { g2.translate(x, y); g2.rotate(o.rot); g2.fillText(str, 0, 0); } else g2.fillText(str, x, y);
  g2.restore();
}
function dot(x, y, r = 5, c = INK) { g2.beginPath(); g2.arc(x, y, r, 0, Math.PI * 2); g2.fillStyle = c; g2.fill(); g2.lineWidth = 2.2; g2.strokeStyle = '#ffffff'; g2.stroke(); }
function line(pts, o = {}) {
  g2.beginPath(); g2.moveTo(pts[0].x, pts[0].y); for (const p of pts.slice(1)) g2.lineTo(p.x, p.y);
  g2.lineWidth = o.w || 1.6; g2.strokeStyle = o.c || LINE; g2.setLineDash(o.dash || []); g2.stroke(); g2.setLineDash([]);
}
function arrow(a, b, o = {}) {
  const ang = Math.atan2(b.y - a.y, b.x - a.x), s = o.head || 16;
  const bb = { x: b.x - Math.cos(ang) * s * 0.6, y: b.y - Math.sin(ang) * s * 0.6 };
  line([a, bb], { w: o.w || 3.2, c: o.c || GREEN, dash: o.dash || [9, 7] });
  g2.beginPath(); g2.moveTo(b.x, b.y);
  g2.lineTo(b.x - s * Math.cos(ang - 0.45), b.y - s * Math.sin(ang - 0.45));
  g2.lineTo(b.x - s * Math.cos(ang + 0.45), b.y - s * Math.sin(ang + 0.45));
  g2.closePath(); g2.fillStyle = o.c || GREEN; g2.fill();
}
function wrap(str, maxW, font) {
  g2.font = font; const words = str.split(' '); const out = []; let cur = '';
  for (const w of words) { const t = cur ? cur + ' ' + w : w; if (g2.measureText(t).width > maxW && cur) { out.push(cur); cur = w; } else cur = t; }
  if (cur) out.push(cur); return out;
}
function columnLabels(items, side, colX, top, bottom, gap = 66) {
  items.sort((a, b) => a.pt.y - b.pt.y);
  const ys = items.map((it) => it.pt.y + 8);
  for (let k = 0; k < 3; k++) {
    for (let i = 0; i < ys.length; i++) ys[i] = Math.max(ys[i], i ? ys[i - 1] + gap : top);
    for (let i = ys.length - 1; i >= 0; i--) ys[i] = Math.min(ys[i], i < ys.length - 1 ? ys[i + 1] - gap : bottom);
  }
  items.forEach((it, i) => {
    const y = ys[i], L = side === 'L';
    line([{ x: L ? colX + 12 : colX - 12, y: y - 9 }, { x: L ? colX + 40 : colX - 40, y: y - 9 }, it.pt], { w: 1.5 });
    dot(it.pt.x, it.pt.y);
    text(it.title, colX, y, { align: L ? 'right' : 'left', size: 27, weight: 650 });
    if (it.sub) text(it.sub, colX, y + 25, { align: L ? 'right' : 'left', size: 19, weight: 450, color: MUTED });
  });
}
function badge(n, x, y, r = 18) {
  g2.beginPath(); g2.arc(x, y, r, 0, Math.PI * 2); g2.fillStyle = LIME; g2.fill();
  g2.lineWidth = 2; g2.strokeStyle = '#ffffff'; g2.stroke();
  text(String(n), x, y + 1, { align: 'center', base: 'middle', size: r * 1.1, weight: 800, color: '#14181d' });
}
const partByKey = (D, k) => D.parts.find((p) => p.key === k);
const worldOf = (D, p, extra = null) => { const v = p.anchor.clone(); if (extra) v.add(extra); return D.group.localToWorld(v); };
function addChip(D, kind, pull, extra = null) {
  const c = buildChip(M, kind); c.position.copy(chipPose(D.spec, pull)); if (extra) c.position.add(extra);
  D.group.add(c); return c;
}

// ------------------------------------------------------------ views
const views = {
  hero() {
    ground(0.2);
    const A = buildDevice(T1, M);
    addChip(A, 'tool', 9);
    A.group.rotation.y = -0.55; A.group.position.set(-46, 0, 8); scene.add(A.group); stand(A.group);
    const Bk = buildDevice(T1, M);
    Bk.group.rotation.y = Math.PI - 0.62; Bk.group.position.set(52, 0, -18); scene.add(Bk.group); stand(Bk.group);
    const c1 = buildChip(M, 'profile'); c1.rotation.set(-Math.PI / 2, 0, 0.32); c1.position.set(8, 1.35, 42); scene.add(c1);
    const c2 = buildChip(M, 'ability'); c2.rotation.set(-Math.PI / 2, 0, -0.22); c2.position.set(-14, 1.35, 64); scene.add(c2);
    key.position.set(-210, 420, 300);
    camera = fit([A.group, Bk.group, c1, c2], new THREE.Vector3(0.1, 0.36, 1), 24, 0.88, 0.8, [0, -0.02]);
    renderer.render(scene, camera);
  },

  lineup() {
    ground(0.2);
    key.position.set(-150, 460, 300);
    const specs = [[T1, -122, 'T1 Tools'], [T2, -6, 'T2 Partner'], [T3, 122, 'T3 Full']];
    const devs = specs.map(([S, x]) => {
      const D = buildDevice(S, M);
      D.group.rotation.y = -0.6; D.group.position.set(x, 0, 0); scene.add(D.group); stand(D.group); return D;
    });
    camera = fit(devs.map((d) => d.group), new THREE.Vector3(0.12, 0.34, 1), 22, 0.9, 0.7, [0, 0.12]);
    renderer.render(scene, camera);
    specs.forEach(([S, , name], i) => {
      const b = boxOf([devs[i].group]);
      const p = proj(new THREE.Vector3((b.min.x + b.max.x) / 2, 0, b.max.z));
      text(name, p.x, p.y + 50, { align: 'center', size: 32, weight: 700 });
      text(`${S.H} × ${S.W} × ${S.T} mm`, p.x, p.y + 84, { align: 'center', size: 22, weight: 500, color: MUTED });
    });
  },

  exploded() {
    const D = buildDevice(T1, M);
    for (const p of D.parts) p.obj.position.copy(p.explode);
    const chipOff = new THREE.Vector3(40, 0, -106);
    addChip(D, 'tool', 0, chipOff);
    const holder = new THREE.Group();
    D.group.rotation.x = -Math.PI / 2;
    holder.add(D.group); holder.rotation.y = 0.55; scene.add(holder);
    holder.updateMatrixWorld(true);
    key.position.set(-180, 520, 260);
    camera = fit([holder], new THREE.Vector3(0.62, 0.34, 0.95), 20, 0.4, 0.94, [0, 0]);
    renderer.render(scene, camera);
    const ex = cornersOf([holder]).map((v) => proj(v));
    const sx0 = Math.min(...ex.map((p) => p.x)), sx1 = Math.max(...ex.map((p) => p.x));
    const keys = ['guard', 'lens', 'dpad', 'confirm', 'backBtn', 'frontShell', 'irWindow', 'power', 'inserts', 'display', 'pcb', 'ports', 'battery', 'foam', 'ferrite', 'flex', 'band', 'backShell', 'screws'];
    const items = keys.map((k) => { const p = partByKey(D, k); return { pt: proj(worldOf(D, p, p.explode)), title: p.label, sub: p.sub }; });
    items.push({ pt: proj(D.group.localToWorld(chipPose(T1, 0).add(chipOff).add(new THREE.Vector3(8, 0, 1.3)))), title: 'Battle chip', sub: 'NFC tag in a printed shell' });
    const mid = (sx0 + sx1) / 2;
    columnLabels(items.filter((i) => i.pt.x < mid), 'L', sx0 - 90, 70, H - 60, 62);
    columnLabels(items.filter((i) => i.pt.x >= mid), 'R', sx1 + 90, 70, H - 60, 62);
  },

  parts() {
    const s = 4.6;
    const mw = W / s, mh = H / s;
    scene.background = new THREE.Color('#aab0b8');
    scene.environmentIntensity = 0.75;
    const mat = new THREE.Mesh(new THREE.PlaneGeometry(mw, mh), new THREE.MeshStandardMaterial({ map: matTexture(mw, mh, '#aab0b8'), roughness: 0.92 }));
    mat.rotation.x = -Math.PI / 2; mat.receiveShadow = true; scene.add(mat);
    camera = new THREE.OrthographicCamera(-mw / 2, mw / 2, mh / 2, -mh / 2, 1, 3000);
    camera.position.set(0, 1000, 0); camera.up.set(0, 0, -1); camera.lookAt(0, 0, 0);
    key.position.set(-140, 520, -200); key.intensity = 1.8;
    const D = buildDevice(T1, M);
    const placed = [];
    const place = (obj, x, zTop, title, sub, o = {}) => {
      const w = new THREE.Group(); w.add(obj);
      obj.rotation.set(o.rx !== undefined ? o.rx : -Math.PI / 2, 0, o.rz || 0);
      w.updateMatrixWorld(true);
      const b = boxOf([w]);
      obj.position.x -= (b.min.x + b.max.x) / 2; obj.position.z -= b.min.z; obj.position.y -= b.min.y;
      w.position.set(x, 0, zTop); scene.add(w); w.updateMatrixWorld(true);
      placed.push({ bb: boxOf([w]), title, sub, maxW: o.maxW || 230 });
    };
    const P = (k) => { const p = partByKey(D, k); D.group.remove(p.obj); p.obj.position.set(0, 0, 0); return p.obj; };
    // row 1
    place(P('frontShell'), -134, -124, 'Front shell', 'printed PETG or ASA');
    place(P('band'), -61.5, -124, 'Bumper band', 'TPU');
    place(P('backShell'), 11, -124, 'Back shell', 'inside: chip pocket, standoffs');
    place(P('pcb'), 80.6, -124, 'Main PCB', '4-layer, JLCPCB assembly');
    place(P('battery'), 142, -124, 'Battery', 'protected Li-ion', { maxW: 200 });
    place(P('flex'), 142, -58, 'Antenna flex', 'NFC + 125 kHz', { maxW: 170 });
    // row 2
    place(P('display'), -137, 8, 'Colour display', '2.0 in IPS');
    place(P('lens'), -79, 6, 'Cover lens', 'tinted acrylic');
    place(P('dpad'), -26.5, 20, 'D-pad', '5-way', { maxW: 150 });
    place(P('guard'), 14.5, 24, 'Guard', 'TPU', { maxW: 120 });
    ['tool', 'profile', 'ability'].forEach((k, i) => place(buildChip(M, k), 55 + i * 44, 14, ['Tool chip', 'Profile chip', 'Ability chip'][i], '', { maxW: 140 }));
    // row 3
    place(P('backBtn'), -152, 92, 'Back', '', { maxW: 100 });
    place(P('confirm'), -124, 90, 'Confirm', '', { maxW: 100 });
    place(P('power'), -96, 93, 'Power', '', { maxW: 100 });
    place(P('irWindow'), -66, 93, 'IR window', '', { maxW: 120 });
    const ins = new THREE.Group();
    [[-3.2, -3.2], [3.2, -3.2], [-3.2, 3.2], [3.2, 3.2]].forEach(([x, z]) => { const m = new THREE.Mesh(new THREE.CylinderGeometry(1.6, 1.6, 4, 12), M.brass); m.position.set(x, 2, z); m.castShadow = true; ins.add(m); });
    place(ins, -34, 90, 'Inserts ×4', 'M2 brass', { rx: 0, maxW: 120 });
    const scw = new THREE.Group();
    for (let i = 0; i < 4; i++) {
      const h = new THREE.Mesh(new THREE.CylinderGeometry(1.9, 1.9, 1.3, 32), M.screw); h.rotation.z = Math.PI / 2; h.position.set(-10, 1.9, i * 5.4); h.castShadow = true;
      const sh = new THREE.Mesh(new THREE.CylinderGeometry(1.0, 1.0, 20, 20), M.screw); sh.rotation.z = Math.PI / 2; sh.position.set(0.65, 1.9, i * 5.4); sh.castShadow = true;
      scw.add(h, sh);
    }
    place(scw, 4, 88, 'Screws ×4', 'M2 × 20', { rx: 0, maxW: 120 });
    place(P('foam'), 62, 86, 'Foam pad', 'under the battery', { rz: Math.PI / 2, maxW: 150 });
    place(P('ferrite'), 122, 86, 'Ferrite sheet', 'over the chip pocket', { maxW: 150 });
    renderer.render(scene, camera);
    for (const it of placed) {
      const p = proj(new THREE.Vector3((it.bb.min.x + it.bb.max.x) / 2, 0, it.bb.max.z));
      text(it.title, p.x, p.y + 32, { align: 'center', size: 25, weight: 650 });
      if (it.sub) wrap(it.sub, it.maxW, `450 19px ${FONT}`).forEach((l, i) => text(l, p.x, p.y + 57 + i * 22, { align: 'center', size: 19, weight: 450, color: '#3f4650' }));
    }
    text('Every part of one T1 on a 10 mm grid', 40, H - 28, { size: 21, weight: 600, color: '#2c323a' });
  },

  tiersBack() {
    ground(0.2);
    key.position.set(-120, 460, 320);
    const specs = [[T2, -62, 'T2 Partner'], [T3, 70, 'T3 Full']];
    const devs = specs.map(([S, x]) => {
      const D = buildDevice(S, M);
      D.group.rotation.y = Math.PI - 0.62; D.group.position.set(x, 0, 0); scene.add(D.group); stand(D.group); return D;
    });
    camera = fit(devs.map((d) => d.group), new THREE.Vector3(-0.05, 0.3, 1), 22, 0.5, 0.8, [0, 0.04]);
    renderer.render(scene, camera);
    const L = [], R = [];
    const lab = (D, k, title, sub, side) => { const p = partByKey(D, k); if (p) (side === 'L' ? L : R).push({ pt: proj(worldOf(D, p)), title, sub }); };
    const [d2, d3] = devs;
    lab(d2, 'ptt', 'Push-to-talk', 'lime, left side (REQ-252)', 'L');
    lab(d2, 'micMute', 'Mic mute switch', 'cuts the mics (REQ-453)', 'L');
    lab(d2, 'backShell', 'NFC tap zone', 'and four M2 screws', 'L');
    lab(d3, 'heatsink', 'Passive heatsink', 'aluminium, no fan (REQ-358)', 'R');
    const m2 = d3.group.localToWorld(new THREE.Vector3(T3.m2.x, T3.m2.y, -T3.T / 2));
    R.push({ pt: proj(m2), title: 'M.2 service cover', sub: 'one screw (REQ-355)' });
    const sim = d3.group.localToWorld(new THREE.Vector3(-T3.W / 2, T3.sim.y, T3.sim.z));
    R.push({ pt: proj(sim), title: 'Nano-SIM tray', sub: 'left side (REQ-110)' });
    lab(d3, 'ptt', 'Push-to-talk', 'and mic mute below it', 'R');
    const b2 = boxOf([d2.group]), b3 = boxOf([d3.group]);
    const xs = [b2, b3].map((b) => proj(new THREE.Vector3((b.min.x + b.max.x) / 2, 0, b.max.z)));
    const ex = cornersOf(devs.map((d) => d.group)).map((v) => proj(v));
    const sx0 = Math.min(...ex.map((p) => p.x)), sx1 = Math.max(...ex.map((p) => p.x));
    columnLabels(L, 'L', sx0 - 70, 90, H - 120, 66);
    columnLabels(R, 'R', sx1 + 70, 90, H - 120, 66);
    text('T2 Partner', xs[0].x, xs[0].y + 50, { align: 'center', size: 30, weight: 700 });
    text('T3 Full', xs[1].x, xs[1].y + 50, { align: 'center', size: 30, weight: 700 });
  },

  views6() {
    scene.background = null;
    renderer.setClearColor('#f5f6f8', 1);
    renderer.clear();
    key.castShadow = false;
    const D = buildDevice(T1, M);
    scene.add(D.group);
    const s = 5.0, Wd = T1.W, Hd = T1.H, Td = T1.T;
    const V = {
      left: { rot: [0, Math.PI / 2, 0], w: Td, h: Hd, cx: 175, cy: 436, cap: 'Left' },
      front: { rot: [0, 0, 0], w: Wd, h: Hd, cx: 470, cy: 436, cap: 'Front' },
      right: { rot: [0, -Math.PI / 2, 0], w: Td, h: Hd, cx: 765, cy: 436, cap: 'Right' },
      back: { rot: [0, Math.PI, 0], w: Wd, h: Hd, cx: 1040, cy: 436, cap: 'Back' },
      top: { rot: [Math.PI / 2, 0, 0], w: Wd, h: Td, cx: 1370, cy: 320, cap: 'Top' },
      bottom: { rot: [-Math.PI / 2, 0, 0], w: Wd, h: Td, cx: 1370, cy: 565, cap: 'Bottom' },
    };
    const cams = {};
    renderer.setScissorTest(true);
    for (const [k, v] of Object.entries(V)) {
      const pw = (v.w + 10) * s, ph = (v.h + 10) * s;
      const vp = { x: v.cx - pw / 2, y: v.cy - ph / 2, w: pw, h: ph };
      D.group.rotation.set(...v.rot); D.group.updateMatrixWorld(true);
      const cam = new THREE.OrthographicCamera(-pw / s / 2, pw / s / 2, ph / s / 2, -ph / s / 2, 1, 2000);
      cam.position.set(0, 0, 600); cam.lookAt(0, 0, 0);
      key.position.set(-220, 300, 600); fill.position.set(320, -120, 420);
      renderer.setViewport(vp.x, H - vp.y - vp.h, vp.w, vp.h);
      renderer.setScissor(vp.x, H - vp.y - vp.h, vp.w, vp.h);
      renderer.render(scene, cam);
      cams[k] = { cam, vp, rot: v.rot };
      text(v.cap, v.cx, v.cy - (v.h / 2) * s - 22, { align: 'center', size: 24, weight: 700 });
    }
    renderer.setScissorTest(false);
    text('Hardline T1 concept: six views', 40, 52, { size: 32, weight: 750 });
    text('108 × 50 × 24 mm, inside the 110 × 50 × 28 mm target (REQ-351)', 40, 84, { size: 20, weight: 500, color: MUTED });
    const pt = (view, x, y, z) => {
      const c = cams[view]; D.group.rotation.set(...c.rot); D.group.updateMatrixWorld(true);
      return proj(D.group.localToWorld(new THREE.Vector3(x, y, z)), c.cam, c.vp);
    };
    const CO = [
      [1, 'front', [0, 31, 12], [-1.4, 0], 'Colour display, 2.0 in'],
      [2, 'front', [-13, 48.6, 12], [-1, -0.8], 'Status and transmit LEDs'],
      [3, 'front', [-16, -26, 12.9], [-1, 0], '5-way D-pad'],
      [4, 'front', [13.5, -14, 12.7], [1, -0.4], 'Back button'],
      [5, 'front', [13.5, -31, 13], [1, 0.3], 'Confirm, inside its guard'],
      [6, 'front', [0, -44, 12], [0.6, 1], 'Speaker'],
      [7, 'top', [19, 48, 6.5], [1, -0.6], 'IR window on the corner'],
      [8, 'right', [25.7, 30, 6.5], [1, 0], 'Power button'],
      [9, 'right', [25.4, -26, -8.7], [1, 0], 'Battle-chip slot'],
      [10, 'left', [-25, -14, 5.85], [-1, 0], 'GPIO header, 18 pins'],
      [11, 'bottom', [0, -54, 3.8], [0, 1], 'USB-C: charge, data, BadUSB'],
      [12, 'bottom', [-11, -54, 2.3], [-0.8, 1], 'microSD'],
      [13, 'bottom', [15, -54, -5.5], [0.8, 1], 'iButton contact'],
      [14, 'back', [11, -26, -12], [-1, 0.3], 'NFC and 125 kHz tap zone'],
      [15, 'back', [-20.5, 44, -12], [1, -0.6], 'M2 screws ×4'],
      [16, 'left', [-25.4, 24, 0], [-1, 0], 'TPU bumper band'],
    ];
    for (const [n, view, a, dir] of CO) {
      const p = pt(view, ...a);
      const len = 52, L = Math.hypot(dir[0], dir[1]);
      const b = { x: p.x + dir[0] / L * len, y: p.y + dir[1] / L * len };
      line([p, b], { w: 1.6 });
      dot(p.x, p.y, 4);
      badge(n, b.x, b.y, 18);
    }
    // legend, 4 columns x 4 rows
    CO.forEach(([n, , , , label], i) => {
      const col = Math.floor(i / 4), row = i % 4;
      const x = 60 + col * 385, y = 828 + row * 52;
      badge(n, x, y - 8, 17); text(label, x + 30, y, { size: 22, weight: 500 });
    });
    // dimensions
    const fx0 = 470 - (Wd / 2) * s, fx1 = 470 + (Wd / 2) * s, fy0 = 436 - (Hd / 2) * s, fy1 = 436 + (Hd / 2) * s;
    const dim = (a, b, label, vert = false) => {
      line([a, b], { w: 1.4, c: MUTED });
      const tk = (p) => line([{ x: p.x - (vert ? 7 : 0), y: p.y - (vert ? 0 : 7) }, { x: p.x + (vert ? 7 : 0), y: p.y + (vert ? 0 : 7) }], { w: 1.4, c: MUTED });
      tk(a); tk(b);
      if (vert) text(label, a.x - 10, (a.y + b.y) / 2, { align: 'center', size: 19, weight: 650, color: MUTED, rot: -Math.PI / 2 });
      else text(label, (a.x + b.x) / 2, a.y + 26, { align: 'center', size: 19, weight: 650, color: MUTED });
    };
    dim({ x: fx0, y: fy1 + 30 }, { x: fx1, y: fy1 + 30 }, '50 mm');
    dim({ x: fx0 - 54, y: fy0 }, { x: fx0 - 54, y: fy1 }, '108 mm', true);
    dim({ x: 765 - (Td / 2) * s, y: fy1 + 30 }, { x: 765 + (Td / 2) * s, y: fy1 + 30 }, '24 mm');
  },
};

// ------------------------------------------------------------ assembly steps
const BASE = ['frontShell', 'inserts', 'lens', 'guard', 'power', 'irWindow'];
const STEPS = {
  1: { show: ['frontShell'], move: { inserts: [0, 0, -16] }, cap: ['Press four M2 heat-set inserts', 'into the front-shell bosses'] },
  2: { show: BASE, move: { display: [0, 0, -18], dpad: [0, 0, -12], backBtn: [0, 0, -12], confirm: [0, 0, -12] }, cap: ['Drop in the button caps and display;', 'lens and guard fit from the front'] },
  3: { show: [...BASE, 'display', 'dpad', 'backBtn', 'confirm'], move: { pcb: [0, 0, -20], ports: [0, 0, -20] }, cap: ['Lay the main PCB on the bosses', 'and plug in the display ribbon'] },
  4: { show: [...BASE, 'display', 'dpad', 'backBtn', 'confirm', 'pcb', 'ports'], move: { battery: [0, 0, -20] }, cap: ['Plug in the battery', 'and seat it in its bay'] },
  5: { show: [...BASE, 'display', 'dpad', 'backBtn', 'confirm', 'pcb', 'ports', 'battery'], move: { band: [0, 0, -12], backShell: [0, 0, -30], flex: [0, 0, -30], ferrite: [0, 0, -30], foam: [0, 0, -30] }, cap: ['Fit the bumper band, then close the', 'back shell with flex, ferrite and foam pad'] },
  6: { show: [...BASE, 'display', 'dpad', 'backBtn', 'confirm', 'pcb', 'ports', 'battery', 'band', 'backShell', 'flex', 'ferrite', 'foam'], move: { screws: [0, 0, -22] }, chip: true, cap: ['Drive four M2 screws, then', 'slide a battle chip into the slot'] },
};
function stepView(n) {
  const st = STEPS[n];
  ground(0.2);
  const D = buildDevice(T1, M);
  const moving = [];
  for (const p of D.parts) {
    if (st.show.includes(p.key)) continue;
    if (st.move[p.key]) { p.obj.position.set(...st.move[p.key]); moving.push(p); continue; }
    p.obj.visible = false;
  }
  let chipFrom = null, chipTo = null;
  if (st.chip) {
    addChip(D, 'tool', 24);
    chipFrom = chipPose(T1, 24).add(new THREE.Vector3(13, 0, 0)); chipTo = chipPose(T1, 3).add(new THREE.Vector3(13, 0, 0));
  }
  const holder = new THREE.Group();
  D.group.rotation.x = Math.PI / 2;
  holder.add(D.group); holder.rotation.y = -0.55; scene.add(holder);
  stand(holder);
  key.position.set(-170, 460, 170);
  camera = fit([holder], new THREE.Vector3(0.42, 0.78, 0.75), 24, 0.84, 0.6, [0, -0.16]);
  renderer.render(scene, camera);
  for (const p of moving) {
    const a = proj(worldOf(D, p, p.obj.position.clone()));
    const b = proj(worldOf(D, p, new THREE.Vector3(0, 0, -1.5)));
    if (Math.hypot(a.x - b.x, a.y - b.y) > 24) arrow(a, b);
  }
  if (chipFrom) arrow(proj(D.group.localToWorld(chipFrom)), proj(D.group.localToWorld(chipTo)));
  badge(n, 50, 52, 30);
  st.cap.forEach((l, i) => text(l, 96, 46 + i * 34, { size: 29, weight: i === 0 ? 650 : 500, color: i === 0 ? INK : '#3b424b' }));
}

// ------------------------------------------------------------ metrics: closed-mesh volumes per part (mm^3)
views.metrics = () => {
  const D = buildDevice(T1, M);
  D.group.updateMatrixWorld(true);
  const vol = (mesh) => {
    const g = mesh.geometry, t = g.type;
    if (t === 'PlaneGeometry' || t === 'TubeGeometry') return 0;
    const pos = g.attributes.position, idx = g.index, m = mesh.matrixWorld;
    const a = new THREE.Vector3(), b = new THREE.Vector3(), c = new THREE.Vector3();
    let v = 0; const n = idx ? idx.count : pos.count;
    for (let i = 0; i < n; i += 3) {
      const i0 = idx ? idx.getX(i) : i, i1 = idx ? idx.getX(i + 1) : i + 1, i2 = idx ? idx.getX(i + 2) : i + 2;
      a.fromBufferAttribute(pos, i0).applyMatrix4(m); b.fromBufferAttribute(pos, i1).applyMatrix4(m); c.fromBufferAttribute(pos, i2).applyMatrix4(m);
      v += a.dot(b.clone().cross(c)) / 6;
    }
    return Math.abs(v);
  };
  const out = {};
  for (const p of D.parts) { let v = 0; p.obj.traverse((o) => { if (o.isMesh) v += vol(o); }); out[p.key] = Math.round(v); }
  const fs = D.parts.find((p) => p.key === 'frontShell').obj.children[0];
  const bs = D.parts.find((p) => p.key === 'backShell').obj.children[0];
  out.frontShellOnly = Math.round(vol(fs)); out.backShellOnly = Math.round(vol(bs));
  window.__metrics = out;
};
const t0 = performance.now();
if (VIEW.startsWith('step')) stepView(+VIEW.slice(4)); else views[VIEW]();
window.__done = `${VIEW} ${Math.round(performance.now() - t0)} ms`;

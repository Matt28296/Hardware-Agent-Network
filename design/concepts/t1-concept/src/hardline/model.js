// Hardline concept model (units: mm). Device frame: X = width, Y = height, Z = thickness (front face at +Z).
// Original industrial design: asymmetric 45-degree chamfers ("hard lines"), graphite shells, lime TPU bumper band.
import * as THREE from 'three';
import { Brush, Evaluator, SUBTRACTION, ADDITION } from 'three-bvh-csg';
import * as TX from './textures.js';

const ev = new Evaluator();
ev.attributes = ['position', 'normal'];
ev.useGroups = false;

// ------------------------------------------------------------------ 2D helpers
export function chamferPoly(w, h, c, cx = 0, cy = 0) {
  const x0 = cx - w / 2, x1 = cx + w / 2, y0 = cy - h / 2, y1 = cy + h / 2;
  const p = [];
  const push = (x, y) => { const l = p[p.length - 1]; if (!l || Math.hypot(l[0] - x, l[1] - y) > 1e-6) p.push([x, y]); };
  push(x0 + c.bl, y0); push(x1 - c.br, y0); push(x1, y0 + c.br); push(x1, y1 - c.tr);
  push(x1 - c.tr, y1); push(x0 + c.tl, y1); push(x0, y1 - c.tl); push(x0, y0 + c.bl);
  const a = p[0], b = p[p.length - 1];
  if (Math.hypot(a[0] - b[0], a[1] - b[1]) < 1e-6) p.pop();
  return p;
}
// Offset a convex CCW polygon: d > 0 moves inward.
export function offsetPoly(pts, d) {
  const n = pts.length, L = [];
  for (let i = 0; i < n; i++) {
    const [x1, y1] = pts[i], [x2, y2] = pts[(i + 1) % n];
    const dx = x2 - x1, dy = y2 - y1, len = Math.hypot(dx, dy);
    L.push({ px: x1 - (dy / len) * d, py: y1 + (dx / len) * d, dx, dy });
  }
  const out = [];
  for (let i = 0; i < n; i++) {
    const a = L[(i - 1 + n) % n], b = L[i];
    const den = a.dx * b.dy - a.dy * b.dx;
    const t = ((b.px - a.px) * b.dy - (b.py - a.py) * b.dx) / den;
    out.push([a.px + a.dx * t, a.py + a.dy * t]);
  }
  return out;
}
const v2 = (p) => new THREE.Vector2(p[0], p[1]);
function polyShape(pts, holes = []) { const s = new THREE.Shape(pts.map(v2)); for (const h of holes) s.holes.push(h); return s; }
function polyPath(pts) { const q = new THREE.Path(pts.map(v2)); q.closePath(); return q; }
function circleShape(x, y, r) { const s = new THREE.Shape(); s.absarc(x, y, r, 0, Math.PI * 2, false); return s; }
function circlePath(x, y, r) { const s = new THREE.Path(); s.absarc(x, y, r, 0, Math.PI * 2, true); return s; }
function ringShape(x, y, ro, ri) { const s = circleShape(x, y, ro); s.holes.push(circlePath(x, y, ri)); return s; }
function rrShape(w, h, r, cx = 0, cy = 0, asPath = false) {
  const s = asPath ? new THREE.Path() : new THREE.Shape();
  r = Math.min(r, w / 2 - 1e-4, h / 2 - 1e-4);
  const x0 = cx - w / 2, x1 = cx + w / 2, y0 = cy - h / 2, y1 = cy + h / 2;
  s.moveTo(x0 + r, y0); s.lineTo(x1 - r, y0); s.absarc(x1 - r, y0 + r, r, -Math.PI / 2, 0, false);
  s.lineTo(x1, y1 - r); s.absarc(x1 - r, y1 - r, r, 0, Math.PI / 2, false);
  s.lineTo(x0 + r, y1); s.absarc(x0 + r, y1 - r, r, Math.PI / 2, Math.PI, false);
  s.lineTo(x0, y0 + r); s.absarc(x0 + r, y0 + r, r, Math.PI, Math.PI * 1.5, false);
  return s;
}

// ------------------------------------------------------------------ 3D helpers
function extrude(shape, z0, z1, bevel = 0, segs = 1, cs = 48) {
  const depth = Math.max(0.02, z1 - z0 - 2 * bevel);
  const g = new THREE.ExtrudeGeometry(shape, {
    depth, bevelEnabled: bevel > 0, bevelThickness: bevel, bevelSize: bevel, bevelOffset: -bevel, bevelSegments: segs, curveSegments: cs,
  });
  g.translate(0, 0, z0 + bevel);
  return g;
}
const MXm = new THREE.Matrix4().set(0, 0, 1, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1); // shape (y,z), extrude along x
const MYm = new THREE.Matrix4().set(0, 1, 0, 0, 0, 0, 1, 0, 1, 0, 0, 0, 0, 0, 0, 1); // shape (z,x), extrude along y
function extrudeX(shapeYZ, x0, x1, bevel = 0, segs = 1) { const g = extrude(shapeYZ, x0, x1, bevel, segs); g.applyMatrix4(MXm); return g; }
function extrudeY(shapeZX, y0, y1, bevel = 0, segs = 1) { const g = extrude(shapeZX, y0, y1, bevel, segs); g.applyMatrix4(MYm); return g; }
function cylZ(r, z0, z1, x = 0, y = 0, seg = 48) { const g = new THREE.CylinderGeometry(r, r, z1 - z0, seg); g.rotateX(Math.PI / 2); g.translate(x, y, (z0 + z1) / 2); return g; }
function cylY(r, y0, y1, x = 0, z = 0, seg = 40) { const g = new THREE.CylinderGeometry(r, r, y1 - y0, seg); g.translate(x, (y0 + y1) / 2, z); return g; }
function boxG(w, h, d, x = 0, y = 0, z = 0, rz = 0) { const g = new THREE.BoxGeometry(w, h, d); if (rz) g.rotateZ(rz); g.translate(x, y, z); return g; }

function B(g) {
  let gg = g.index ? g.toNonIndexed() : g;
  for (const k of Object.keys(gg.attributes)) if (k !== 'position' && k !== 'normal') gg.deleteAttribute(k);
  const b = new Brush(gg); b.updateMatrixWorld(true); return b;
}
function csg(a, op, list) { let r = a; for (const g of list) { r = ev.evaluate(r, B(g), op); r.updateMatrixWorld(true); } return r; }
const cut = (a, list) => csg(a, SUBTRACTION, list);
const join = (a, list) => csg(a, ADDITION, list);
function mesh(geom, mat, opts = {}) {
  const m = new THREE.Mesh(geom, mat);
  m.castShadow = opts.shadow !== false; m.receiveShadow = opts.shadow !== false;
  return m;
}

// ------------------------------------------------------------------ materials
export function makeMaterials() {
  const P = (o) => new THREE.MeshPhysicalMaterial(o);
  const S = (o) => new THREE.MeshStandardMaterial(o);
  return {
    shell: P({ color: '#2b2f36', roughness: 0.6, clearcoat: 0.12, clearcoatRoughness: 0.55 }),
    shellBack: P({ color: '#353a44', roughness: 0.66, clearcoat: 0.08, clearcoatRoughness: 0.6 }),
    accent: P({ color: '#a8de2c', roughness: 0.7, sheen: 0.3, sheenColor: new THREE.Color('#e8ffb0') }),
    button: P({ color: '#1c1f25', roughness: 0.48, clearcoat: 0.25, clearcoatRoughness: 0.4 }),
    buttonLight: P({ color: '#4b515c', roughness: 0.5, clearcoat: 0.2 }),
    lens: P({ color: '#0a0d12', roughness: 0.04, clearcoat: 1, clearcoatRoughness: 0.03, transparent: true, opacity: 0.42, depthWrite: false }),
    ir: P({ color: '#3a0d16', roughness: 0.32, clearcoat: 0.3, clearcoatRoughness: 0.4, transparent: true, opacity: 0.94 }),
    pcbSide: S({ color: '#1a1c1f', roughness: 0.55 }),
    ic: S({ color: '#26282c', roughness: 0.42 }),
    metal: S({ color: '#c9cdd3', metalness: 1, roughness: 0.3 }),
    brass: S({ color: '#c9a35a', metalness: 1, roughness: 0.33 }),
    copper: S({ color: '#d08a4a', metalness: 1, roughness: 0.35 }),
    screw: S({ color: '#2c2d31', metalness: 0.85, roughness: 0.36 }),
    dark: S({ color: '#0d0e10', roughness: 0.7 }),
    black: S({ color: '#16181b', roughness: 0.55 }),
    white: S({ color: '#e7e4dc', roughness: 0.55 }),
    pouch: P({ color: '#cfd3d9', metalness: 0.6, roughness: 0.3, clearcoat: 0.35 }),
    flex: S({ color: '#bf7d24', roughness: 0.4, metalness: 0.15 }),
    dispEdge: S({ color: '#0b0c0e', roughness: 0.3 }),
    dispBack: S({ color: '#cfd2d6', metalness: 0.85, roughness: 0.38 }),
    ledOn: new THREE.MeshBasicMaterial({ color: '#d4ff6a' }),
    ledOff: S({ color: '#4a1014', roughness: 0.3 }),
    irLed: P({ color: '#5a5f9e', roughness: 0.1, transmission: 0, clearcoat: 1 }),
    red: S({ color: '#c8322d', roughness: 0.5 }),
    rj45: S({ color: '#121417', roughness: 0.6 }),
    usb3: S({ color: '#2f63c7', roughness: 0.5 }),
    alu: S({ color: '#9aa1aa', metalness: 1, roughness: 0.42 }),
    ferrite: S({ color: '#2b2c30', roughness: 0.85 }),
    foam: S({ color: '#c3c7cd', roughness: 0.95 }),
  };
}

// ------------------------------------------------------------------ specs
export const T1 = {
  key: 'T1', W: 50, H: 108, T: 24, ch: { tl: 5, tr: 12, br: 5, bl: 5 }, e: 1.2, wall: 1.8, fw: 1.6, bw: 1.6, band: 1.1,
  lens: { w: 40, h: 54, cx: 0, cy: 24, ch: { tl: 3, tr: 8, br: 3, bl: 3 } },
  win: { w: 32, h: 42.4, cx: 0, cy: 25 }, active: { w: 30.6, h: 40.8, cx: 0, cy: 25 },
  leds: [[-15, 48.6], [-11, 48.6]],
  dpad: { x: -10.5, y: -26, r: 11 }, back: { x: 13.5, y: -14, r: 3.4 }, confirm: { x: 13.5, y: -31, r: 4.9, g: 8.3 },
  slots: { y: -44, xs: [-6, -3, 0, 3, 6], w: 1.2, h: 5 },
  ir: { a: [13, 54], b: [25, 42], len: 11, z: 6.5, h: 4.4 },
  power: { y: 30, z: 6.5, len: 9.2 },
  chip: { y: -26, len: 31, z: -8.7 },
  gpio: { y: -14, pins: 18, z: 5.85 },
  usb: { x: 0, z: 3.8 }, sd: { x: -11, z: 2.3 }, ibutton: { x: 15, z: -5.5 },
  screws: [[-20.5, 44], [20.5, 38], [-20.5, -46], [20.5, -47]],
  tap: { x: 11, y: -26 },
  screen: 'T1',
};
export const T2 = {
  key: 'T2', W: 66, H: 134, T: 28, ch: { tl: 6, tr: 15, br: 6, bl: 6 }, e: 1.4, wall: 2, fw: 1.6, bw: 1.6, band: 1.0, solid: true,
  lens: { w: 56, h: 80, cx: 0, cy: 24, ch: { tl: 3, tr: 10, br: 3, bl: 3 } },
  win: { w: 50.5, h: 75, cx: 0, cy: 23 }, active: { w: 48.96, h: 73.44, cx: 0, cy: 23 },
  leds: [[-21, 62], [-16.5, 62], [-12, 62]],
  ptt: { y: 24, z: 7.5, len: 16 }, micMute: { y: 4, z: 7.5 },
  dpad: { x: -14, y: -36, r: 13.5 }, back: { x: 17.5, y: -22, r: 4.2 }, confirm: { x: 17.5, y: -42.5, r: 5.8, g: 9.8 },
  slots: { y: -59, xs: [-7.5, -4.5, -1.5, 1.5, 4.5, 7.5], w: 1.3, h: 5.5 },
  ir: { a: [18, 67], b: [33, 52], len: 13, z: 7.5, h: 5 },
  power: { y: 36, z: 7.5, len: 10.5 },
  chip: { y: -36, len: 31, z: -10.2 },
  mics: [[-8, 0.4], [8, 0.4]],
  usb: { x: 0, z: 4.2 }, sd: { x: -13, z: 2.6 },
  screws: [[-27, 60], [27, 48], [-27, -60], [27, -60]],
  tap: { x: 13, y: -36 },
  screen: 'T2',
};
export const T3 = {
  key: 'T3', W: 74, H: 156, T: 38, ch: { tl: 7, tr: 17, br: 7, bl: 7 }, e: 1.6, wall: 2.2, fw: 1.6, bw: 1.6, band: 1.1, solid: true,
  lens: { w: 64, h: 96, cx: 0, cy: 27, ch: { tl: 3, tr: 12, br: 3, bl: 3 } },
  win: { w: 56, h: 84, cx: 0, cy: 28 }, active: { w: 54, h: 82, cx: 0, cy: 28 },
  leds: [[-24, 72], [-19.5, 72], [-15, 72]],
  ptt: { y: 30, z: 9, len: 18 }, micMute: { y: 8, z: 9 }, sim: { y: -30, z: 4 }, jack: { x: 14, z: 5 },
  m2: { x: -15, y: -40, w: 34, h: 48 }, heatsink: { x: -2, y: 32, w: 46, h: 44 },
  dpad: { x: -16, y: -45, r: 15 }, back: { x: 19.5, y: -30, r: 4.8 }, confirm: { x: 19.5, y: -52, r: 6.4, g: 10.5 },
  slots: { y: -70, xs: [-9, -6, -3, 0, 3, 6, 9], w: 1.4, h: 6 },
  ir: { a: [20, 78], b: [37, 61], len: 14, z: 9, h: 5.5 },
  power: { y: -10, z: 9, len: 12 },
  chip: { y: -45, len: 31, z: -14.5 },
  mics: [[-6, 0.4], [-2, 0.4]],
  usb: { x: 0, z: 5 }, sd: { x: -14, z: 3 },
  rj45: [{ y: 52 }, { y: 32 }],
  topPorts: [{ type: 'hdmi', x: -18, w: 15.2, h: 6.2 }, { type: 'usba', x: 2, w: 13.4, h: 6 }],
  screws: [[-31, 70], [31, 54], [-31, -70], [31, -70]],
  tap: { x: 15, y: -45 },
  screen: 'T3',
};

// ------------------------------------------------------------------ device builder
// Returns { group, parts: [{ key, label, sub, obj, explode: [x,y,z], step, anchor: Vector3 }] }
export function buildDevice(S, M, opts = {}) {
  const T2h = S.T / 2;
  const outline = chamferPoly(S.W, S.H, S.ch);
  const group = new THREE.Group();
  const parts = [];
  const addPart = (key, label, sub, obj, explode, step, anchor) => {
    obj.name = key; group.add(obj);
    parts.push({ key, label, sub, obj, explode: new THREE.Vector3(...explode), step, anchor: new THREE.Vector3(...anchor) });
  };
  const big = 1000;
  const bodyG = extrude(polyShape(outline), -T2h, T2h, S.e, 1);
  const zf = T2h - S.fw; // front wall inner face
  const zb = -T2h + S.bw; // back wall inner face
  const ir = S.ir;
  const irMid = [(ir.a[0] + ir.b[0]) / 2, (ir.a[1] + ir.b[1]) / 2];

  // ---------------- front shell
  let F = B(bodyG);
  F = cut(F, [boxG(big, big, big, 0, 0, S.band - big / 2)]);
  if (!S.solid) F = cut(F, [extrude(polyShape(offsetPoly(outline, S.wall)), -T2h - 1, zf)]);
  if (!S.solid) F = join(F, S.screws.map(([x, y]) => cylZ(2.4, 4.6, zf + 0.25, x, y)));
  const fc = [];
  if (!S.solid) for (const [x, y] of S.screws) fc.push(cylZ(1.6, 4.4, 10.0, x, y, 24));
  fc.push(extrude(polyShape(chamferPoly(S.lens.w, S.lens.h, S.lens.ch, S.lens.cx, S.lens.cy)), T2h - 1.0, T2h + 1));
  fc.push(boxG(S.win.w, S.win.h, S.fw + 4, S.win.cx, S.win.cy, T2h - S.fw / 2 + 1.5));
  for (const [x, y] of S.leds) fc.push(cylZ(0.9, zf - 1, T2h + 1, x, y, 20));
  fc.push(cylZ(S.dpad.r + 0.6, zf - 2, T2h + 1, S.dpad.x, S.dpad.y));
  fc.push(cylZ(S.back.r + 0.4, zf - 2, T2h + 1, S.back.x, S.back.y));
  fc.push(cylZ(S.confirm.r + 0.5, zf - 2, T2h + 1, S.confirm.x, S.confirm.y));
  for (const x of S.slots.xs) fc.push(boxG(S.slots.w, S.slots.h, 8, x, S.slots.y, T2h));
  fc.push(boxG(ir.len, 8, ir.h, irMid[0], irMid[1], ir.z, -Math.PI / 4));
  fc.push(boxG(8, S.power.len + 0.8, 3.4, S.W / 2, S.power.y, S.power.z));
  if (S.gpio) fc.push(boxG(8, S.gpio.pins * 2.54 + 2, 3.2, -S.W / 2, S.gpio.y, S.gpio.z));
  fc.push(extrudeY(rrShape(3.7, 9.5, 1.85, S.usb.z, S.usb.x), -S.H / 2 - 2, -S.H / 2 + 5));
  fc.push(boxG(12.2, 10, 1.6, S.sd.x, -S.H / 2, S.sd.z));
  if (S.mics) for (const [x] of S.mics) fc.push(cylY(0.6, S.H / 2 - 4, S.H / 2 + 2, x, 4, 16));
  if (S.ptt) fc.push(boxG(8, S.ptt.len + 0.8, 3.4, -S.W / 2, S.ptt.y, S.ptt.z));
  if (S.micMute) fc.push(boxG(8, 9, 2.8, -S.W / 2, S.micMute.y, S.micMute.z));
  if (S.sim) fc.push(boxG(8, 16, 2.0, -S.W / 2, S.sim.y, S.sim.z));
  if (S.jack) fc.push(cylY(3.0, S.H / 2 - 9, S.H / 2 + 2, S.jack.x, S.jack.z, 32));
  if (S.topPorts) for (const p of S.topPorts) fc.push(boxG(p.w, 16, p.h, p.x, S.H / 2, 5));
  if (S.rj45) for (const p of S.rj45) fc.push(boxG(22, 16.4, 14, S.W / 2, p.y, 0));
  F = cut(F, fc);
  const frontMesh = mesh(F.geometry, M.shell);
  const frontGroup = new THREE.Group(); frontGroup.add(frontMesh);
  // light pipes
  S.leds.forEach(([x, y], i) => frontGroup.add(mesh(cylZ(0.85, zf - 0.2, T2h - 1.05, x, y, 20), i === 0 ? M.ledOn : M.ledOff, { shadow: false })));
  addPart('frontShell', 'Front shell', 'PETG or ASA, printed on the MK3', frontGroup, [0, 0, 80], 1, [-S.W / 2 + 4, 0, T2h]);

  // ---------------- back shell
  let K = B(bodyG);
  K = cut(K, [boxG(big, big, big, 0, 0, -S.band + big / 2)]);
  if (!S.solid) K = cut(K, [extrude(polyShape(offsetPoly(outline, S.wall)), zb, T2h + 1)]);
  if (!S.solid) K = join(K, S.screws.map(([x, y]) => cylZ(2.4, zb - 0.25, 3.0, x, y)));
  if (!S.solid) K = join(K, [
    boxG(20.6, 32, 1.0, 13.3, S.chip.y, -6.0), // shelf over the chip pocket (carries the ferrite sheet)
    boxG(1.6, 32, 4.9, 3.2, S.chip.y, -7.95), // chip end stop
    boxG(1.2, 34, 6.4, -18.4, 17, -7.2), boxG(1.2, 34, 6.4, 18.4, 17, -7.2), // battery side ribs
    boxG(16, 1.2, 5.4, 0, 45.4, -7.7), // battery top rib
  ]);
  const kc = [];
  for (const [x, y] of S.screws) { kc.push(cylZ(1.1, -T2h - 1, 3.2, x, y, 24)); kc.push(cylZ(2.1, -T2h - 1, -T2h + 1.4, x, y, 32)); }
  kc.push(boxG(8, S.chip.len, 3.2, S.W / 2, S.chip.y, S.chip.z));
  if (S.ibutton) kc.push(cylY(2.8, -S.H / 2 - 2, -S.H / 2 + 2, S.ibutton.x, S.ibutton.z));
  kc.push(extrude(ringShape(S.tap.x, S.tap.y, 9, 8), -T2h - 1, -T2h + 0.4));
  kc.push(extrude(ringShape(S.tap.x, S.tap.y, 5, 4), -T2h - 1, -T2h + 0.4));
  if (S.rj45) for (const p of S.rj45) kc.push(boxG(22, 16.4, 14, S.W / 2, p.y, 0));
  if (S.m2) { const g = rrShape(S.m2.w, S.m2.h, 2, S.m2.x, S.m2.y); g.holes.push(rrShape(S.m2.w - 1.2, S.m2.h - 1.2, 1.4, S.m2.x, S.m2.y, true)); kc.push(extrude(g, -T2h - 1, -T2h + 0.5)); }
  K = cut(K, kc);
  const backGroup = new THREE.Group(); backGroup.add(mesh(K.geometry, M.shellBack));
  const lipShape = rrShape(35, 6.6, 1.4, S.chip.y, S.chip.z);
  lipShape.holes.push(rrShape(31.2, 3.4, 0.6, S.chip.y, S.chip.z, true));
  backGroup.add(mesh(extrudeX(lipShape, S.W / 2 - 0.3, S.W / 2 + 0.5, 0.15), M.accent));
  if (S.ibutton) {
    backGroup.add(mesh(extrudeY(circleShape(S.ibutton.z, S.ibutton.x, 2.3), -S.H / 2 + 1.0, -S.H / 2 + 1.5), M.brass));
    backGroup.add(mesh(cylY(0.7, -S.H / 2 + 0.3, -S.H / 2 + 1.6, S.ibutton.x, S.ibutton.z, 16), M.brass));
  }
  if (S.m2) {
    const sx = S.m2.x + S.m2.w / 2 - 4, sy = S.m2.y + S.m2.h / 2 - 4;
    backGroup.add(mesh(cylZ(1.9, -T2h - 0.05, -T2h + 1.0, sx, sy, 32), M.screw));
    backGroup.add(mesh(cylZ(0.8, -T2h - 0.1, -T2h, sx, sy, 6), M.dark, { shadow: false }));
  }
  addPart('backShell', 'Back shell', 'PETG or ASA; chip slot with lime lip', backGroup, [0, 0, -106], 5, [-S.W / 2 + 5, -10, zb]);
  if (S.heatsink) {
    const h = S.heatsink, g = new THREE.Group();
    g.add(mesh(extrude(rrShape(h.w, h.h, 2.5, h.x, h.y), -T2h - 0.4, -T2h + 0.2, 0.15), M.alu));
    const n = Math.floor((h.w - 6) / 4) + 1;
    for (let i = 0; i < n; i++) g.add(mesh(boxG(1.2, h.h - 6, 1.8, h.x - (h.w - 6) / 2 + i * 4, h.y, -T2h - 1.3), M.alu));
    addPart('heatsink', 'Passive heatsink', 'aluminium, no fan (REQ-358)', g, [0, 0, -40], 5, [h.x - h.w / 2, h.y, -T2h - 2.2]);
  }

  // ---------------- bumper band
  const bandShape = polyShape(offsetPoly(outline, -0.45), [polyPath(offsetPoly(outline, 1.2))]);
  let bandG = extrude(bandShape, -S.band, S.band, 0.3, 2);
  if (S.rj45) { let BB = B(bandG); BB = cut(BB, S.rj45.map((p) => boxG(22, 16.4, 14, S.W / 2, p.y, 0))); bandG = BB.geometry; }
  addPart('band', 'Bumper band', 'TPU; takes the knocks', mesh(bandG, M.accent), [0, 0, -84], 5, [-S.W / 2 - 0.4, 10, 0]);

  // ---------------- lens + screen
  const lens = mesh(extrude(polyShape(chamferPoly(S.lens.w, S.lens.h, S.lens.ch, S.lens.cx, S.lens.cy)), T2h - 1.0, T2h - 0.1, 0.25), M.lens, { shadow: false });
  lens.renderOrder = 2;
  addPart('lens', 'Cover lens', 'tinted acrylic, laser-cut', lens, [0, 0, 116], 2, [-S.lens.w / 2 + 2, S.lens.cy + 16, T2h - 0.1]);

  const scr = new THREE.Group();
  const stex = TX.screenTexture(S.screen, S.active.w / S.active.h);
  const plane = new THREE.Mesh(new THREE.PlaneGeometry(S.active.w, S.active.h), new THREE.MeshBasicMaterial({ map: stex, toneMapped: false }));
  plane.position.set(S.active.cx, S.active.cy, zf + 0.03);
  scr.add(plane);
  if (!S.solid) {
    scr.add(mesh(boxG(36, 50, 2.5, 0, 23.5, zf - 1.25), M.dispEdge));
    scr.add(mesh(boxG(35, 49, 0.3, 0, 23.5, zf - 2.6), M.dispBack));
    scr.add(mesh(boxG(13, 7, 0.15, 0, -4.6, zf - 2.4), M.flex));
  }
  addPart('display', 'Colour display', '2.0 in IPS, SPI (size is open question Q5)', scr, [0, 0, 36], 2, [-17.5, 8, zf]);

  // ---------------- buttons
  const btn = new THREE.Group();
  const d = S.dpad;
  btn.add(mesh(extrude(ringShape(d.x, d.y, d.r, 4.6), T2h - 0.8, T2h + 0.9, 0.35, 2), M.button));
  btn.add(mesh(extrude(ringShape(d.x, d.y, d.r + 0.3, 4.6), zf - 0.2, T2h - 0.7), M.button));
  btn.add(mesh(extrude(ringShape(d.x, d.y, d.r + 1.6, 4.6), zf - 0.8, zf - 0.15), M.button));
  for (let k = 0; k < 4; k++) {
    const a = k * Math.PI / 2, rr0 = d.r * 0.72;
    const tri = new THREE.Shape([
      v2([d.x + Math.cos(a) * (rr0 + 1.2), d.y + Math.sin(a) * (rr0 + 1.2)]),
      v2([d.x + Math.cos(a) * (rr0 - 0.6) - Math.sin(a) * 1.4, d.y + Math.sin(a) * (rr0 - 0.6) + Math.cos(a) * 1.4]),
      v2([d.x + Math.cos(a) * (rr0 - 0.6) + Math.sin(a) * 1.4, d.y + Math.sin(a) * (rr0 - 0.6) - Math.cos(a) * 1.4]),
    ]);
    btn.add(mesh(extrude(tri, T2h + 0.85, T2h + 1.15), M.buttonLight));
  }
  btn.add(mesh(extrude(circleShape(d.x, d.y, 4.1), T2h - 0.9, T2h + 0.7, 0.3, 2), M.buttonLight));
  btn.add(mesh(cylZ(5.4, zf - 1.6, zf - 0.9, d.x, d.y), M.buttonLight));
  addPart('dpad', '5-way D-pad', 'printed caps on tact switches', btn, [0, 0, 102], 2, [d.x - d.r * 0.7, d.y + d.r * 0.7, T2h + 0.9]);

  const bk = new THREE.Group();
  bk.add(mesh(extrude(circleShape(S.back.x, S.back.y, S.back.r), T2h - 0.9, T2h + 0.75, 0.3, 2), M.buttonLight));
  bk.add(mesh(cylZ(S.back.r + 1, zf - 0.8, zf - 0.1, S.back.x, S.back.y), M.buttonLight));
  addPart('backBtn', 'Back button', 'printed cap', bk, [0, 0, 102], 2, [S.back.x, S.back.y + S.back.r, T2h + 0.75]);

  const cf = new THREE.Group();
  cf.add(mesh(extrude(circleShape(S.confirm.x, S.confirm.y, S.confirm.r), T2h - 0.9, T2h + 0.7, 0.3, 2), M.accent));
  cf.add(mesh(cylZ(S.confirm.r + 1.3, zf - 0.8, zf - 0.1, S.confirm.x, S.confirm.y), M.accent));
  addPart('confirm', 'Confirm button', 'sits below its guard ring', cf, [0, 0, 102], 2, [S.confirm.x, S.confirm.y - S.confirm.r * 0.5, T2h + 0.7]);
  const guard = mesh(extrude(ringShape(S.confirm.x, S.confirm.y, S.confirm.g, S.confirm.r + 1.0), T2h - 0.05, T2h + 1.3, 0.35, 2), M.accent);
  addPart('guard', 'Confirm guard', 'TPU ring against accidental presses', guard, [0, 0, 126], 2, [S.confirm.x + S.confirm.g * 0.8, S.confirm.y, T2h + 1.3]);

  const pw = new THREE.Group();
  pw.add(mesh(extrudeX(rrShape(S.power.len, 3.0, 1.5, S.power.y, S.power.z), S.W / 2 - 2.2, S.W / 2 + 0.7, 0.2), M.buttonLight));
  if (!S.solid) pw.add(mesh(extrudeX(rrShape(S.power.len + 2, 4.6, 2.3, S.power.y, S.power.z), S.W / 2 - 2.6, S.W / 2 - 1.9), M.buttonLight));
  addPart('power', 'Power button', 'right side', pw, [16, 0, 80], 2, [S.W / 2 + 0.7, S.power.y, S.power.z]);
  if (S.ptt) {
    const g = new THREE.Group();
    g.add(mesh(extrudeX(rrShape(S.ptt.len, 3.0, 1.5, S.ptt.y, S.ptt.z), -S.W / 2 - 0.7, -S.W / 2 + 2.2, 0.2), M.accent));
    addPart('ptt', 'Push-to-talk', 'left side', g, [-16, 0, 80], 2, [-S.W / 2 - 0.7, S.ptt.y, S.ptt.z]);
  }
  if (S.micMute) {
    const g = new THREE.Group();
    g.add(mesh(boxG(1.6, 3.2, 1.9, -S.W / 2 + 0.6, S.micMute.y + 2, S.micMute.z), M.red));
    addPart('micMute', 'Mic mute switch', 'cuts the microphones', g, [-16, 0, 80], 2, [-S.W / 2, S.micMute.y, S.micMute.z]);
  }

  const irw = mesh(boxG(ir.len - 0.4, 1.2, ir.h - 0.2, irMid[0] - 0.5, irMid[1] - 0.5, ir.z, -Math.PI / 4), M.ir);
  addPart('irWindow', 'IR window', 'IR-clear acrylic on the corner', irw, [10, 10, 80], 2, [irMid[0], irMid[1], ir.z]);

  // ---------------- ports (exterior bodies)
  const ports = new THREE.Group();
  const tubeY = (w, h, r, t, cz, cx, y0, y1, mat) => {
    const s = rrShape(w, h, r, cz, cx); s.holes.push(rrShape(w - 2 * t, h - 2 * t, Math.max(0.1, r - t), cz, cx, true));
    ports.add(mesh(extrudeY(s, y0, y1), mat));
  };
  // USB-C at the bottom edge
  tubeY(3.26, 8.94, 1.6, 0.3, S.usb.z, S.usb.x, -S.H / 2 + 0.4, -S.H / 2 + 7.75, M.metal);
  ports.add(mesh(boxG(8.3, 0.4, 2.6, S.usb.x, -S.H / 2 + 7.4, S.usb.z), M.dark));
  ports.add(mesh(boxG(6.6, 6.0, 0.7, S.usb.x, -S.H / 2 + 4.3, S.usb.z), M.black));
  // microSD
  ports.add(mesh(boxG(11.5, 12, 1.4, S.sd.x, -S.H / 2 + 7.4, S.sd.z), M.metal));
  ports.add(mesh(boxG(11.6, 0.3, 1.2, S.sd.x, -S.H / 2 + 1.3, S.sd.z), M.dark));
  if (S.gpio) {
    ports.add(mesh(boxG(3, S.gpio.pins * 2.54, 2.5, -S.W / 2 + 1.9, S.gpio.y, S.gpio.z), M.black));
    for (let i = 0; i < S.gpio.pins; i++) ports.add(mesh(boxG(0.12, 1.0, 1.0, -S.W / 2 + 0.36, S.gpio.y + (i - (S.gpio.pins - 1) / 2) * 2.54, S.gpio.z), M.dark, { shadow: false }));
  }
  if (S.rj45) for (const p of S.rj45) {
    ports.add(mesh(boxG(16, 15.6, 13.2, S.W / 2 - 8.6, p.y, 0), M.rj45));
    ports.add(mesh(boxG(0.2, 11.8, 8.2, S.W / 2 - 0.5, p.y, 0.4), M.dark, { shadow: false }));
    ports.add(mesh(boxG(0.2, 6, 2.6, S.W / 2 - 0.5, p.y, -4.6), M.dark, { shadow: false }));
    for (let i = 0; i < 8; i++) ports.add(mesh(boxG(0.1, 0.5, 1.8, S.W / 2 - 0.42, p.y - 4.2 + i * 1.2, 3.2), M.brass, { shadow: false }));
  }
  if (S.sim) {
    ports.add(mesh(boxG(0.4, 15.2, 1.6, -S.W / 2 + 0.25, S.sim.y, S.sim.z), M.metal));
    ports.add(mesh(extrudeX(circleShape(S.sim.y + 9.5, S.sim.z, 0.45), -S.W / 2 - 0.1, -S.W / 2 + 3), M.dark, { shadow: false }));
  }
  if (S.jack) ports.add(mesh(cylY(2.6, S.H / 2 - 8.5, S.H / 2 - 0.8, S.jack.x, S.jack.z, 32), M.black));
  if (S.topPorts) for (const p of S.topPorts) {
    const s = rrShape(p.h - 0.6, p.w - 0.6, 0.6, 5, p.x); s.holes.push(rrShape(p.h - 1.4, p.w - 1.4, 0.3, 5, p.x, true));
    ports.add(mesh(extrudeY(s, S.H / 2 - 10.6, S.H / 2 - 0.6), M.metal));
    ports.add(mesh(boxG(p.w - 1.4, 0.4, p.h - 1.4, p.x, S.H / 2 - 10, 5), M.dark));
    ports.add(mesh(boxG(p.w - 4, 8, p.type === 'usba' ? 1.8 : 1.2, p.x, S.H / 2 - 6, p.type === 'usba' ? 4.0 : 5.3), p.type === 'usba' ? M.usb3 : M.black));
  }
  addPart('ports', 'Ports on the PCB', 'USB-C, microSD, 18-pin GPIO', ports, [0, 0, 0], 3, [S.usb.x, -S.H / 2, S.usb.z]);

  if (S.solid) return { group, parts, spec: S, outline };

  // ================= T1 internals =================
  // main PCB
  const pcbPts = offsetPoly(outline, 2.4);
  const xs = pcbPts.map((p) => p[0]), ys = pcbPts.map((p) => p[1]);
  const PW = Math.max(...xs) - Math.min(...xs), PH = Math.max(...ys) - Math.min(...ys);
  const comps = [
    { x: -4, y: 8, w: 8, h: 8, pads: 'qfn', label: 'MCU' },
    { x: 0, y: -3.5, w: 14, h: 3.2, label: 'DISPLAY', ly: -3.4 },
    { x: -10.5, y: -26, w: 4.4, h: 4.4, pads: 'two' }, { x: -10.5, y: -19.2, w: 4.4, h: 4.4, pads: 'two' }, { x: -10.5, y: -32.8, w: 4.4, h: 4.4, pads: 'two' },
    { x: -17.3, y: -26, w: 4.4, h: 4.4, pads: 'two' }, { x: -3.7, y: -26, w: 4.4, h: 4.4, pads: 'two' },
    { x: 13.5, y: -14, w: 4.4, h: 4.4, pads: 'two', label: 'BACK' }, { x: 13.5, y: -31, w: 4.4, h: 4.4, pads: 'two', label: 'OK' },
    { x: -10, y: -6, w: 8, h: 8, label: 'VIB' }, { x: 0, y: -41.5, w: 15, h: 9, label: 'SPK' },
    { x: -23.1 + 1.0, y: -14, w: 1.2, h: 45.7, label: 'GPIO 1-18', lx: 4.5, ly: 24.5 },
    { x: 16, y: 45, w: 3, h: 3, label: 'IR', lx: -4, ly: 0 },
  ];
  const ptex = TX.pcbTexture(PW, PH, comps);
  ptex.repeat.set(1 / PW, 1 / PH); ptex.offset.set(0.5, 0.5);
  const pcbTop = new THREE.MeshStandardMaterial({ map: ptex, roughness: 0.5, metalness: 0.05 });
  const pcb = new THREE.Group();
  pcb.add(mesh(extrude(polyShape(pcbPts, S.screws.map(([x, y]) => circlePath(x, y, 1.2))), 3.0, 4.6), [pcbTop, M.pcbSide]));
  const sw = (x, y) => { pcb.add(mesh(boxG(4.2, 4.2, 1.0, x, y, 5.1), M.metal)); pcb.add(mesh(cylZ(1.2, 5.6, 6.1, x, y, 20), M.black)); };
  [[-10.5, -26], [-10.5, -19.2], [-10.5, -32.8], [-17.3, -26], [-3.7, -26], [13.5, -14], [13.5, -31]].forEach(([x, y]) => sw(x, y));
  pcb.add(mesh(boxG(8, 8, 0.9, -4, 8, 5.05), M.ic));
  pcb.add(mesh(boxG(14, 3.2, 1.2, 0, -3.5, 5.2), M.white));
  for (const [x, y] of S.leds) pcb.add(mesh(boxG(1.6, 0.8, 0.6, x, y, 4.9), M.white));
  const irl = mesh(cylY(1.5, -2.3, 2.3, 0, 0, 20), M.irLed); irl.position.set(16, 45, 6.0); irl.rotation.z = -Math.PI / 4; pcb.add(irl);
  pcb.add(mesh(boxG(4, 3, 3, 12, 47.6, 6.1, -Math.PI / 4), M.black));
  pcb.add(mesh(cylZ(4, 4.6, 7.1, -10, -6, 32), M.metal));
  pcb.add(mesh(boxG(15, 9, 2.8, 0, -41.5, 6.0), M.black));
  pcb.add(mesh(cylZ(3.2, 7.4, 7.45, 0, -41.5, 32), M.brass));
  // back side
  pcb.add(mesh(boxG(14, 9, 2.0, -10, 46, 2.0), M.metal));
  const helix = [];
  for (let i = 0; i <= 140; i++) { const t = i / 140; helix.push(new THREE.Vector3(-1 + t * 12, 50.2 + 1.1 * Math.cos(t * Math.PI * 2 * 9), 1.9 + 1.1 * Math.sin(t * Math.PI * 2 * 9))); }
  pcb.add(mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(helix), 400, 0.22, 6), M.copper));
  pcb.add(mesh(boxG(5, 5, 0.9, 12, -6, 2.55), M.ic));
  pcb.add(mesh(boxG(4, 4, 0.9, -6, -8, 2.55), M.ic));
  pcb.add(mesh(boxG(2, 2, 0.6, -6, -13, 2.7), M.ic));
  pcb.add(mesh(boxG(6, 4.5, 3.0, 14, 2, 1.5), M.white));
  pcb.add(mesh(boxG(6, 3, 1.2, -1, -10, 2.4), M.black));
  addPart('pcb', 'Main PCB', '4-layer, assembled by JLCPCB', pcb, [0, 0, 0], 3, [-PW / 2 + 1, 22, 4.6]);

  // battery
  const bat = new THREE.Group();
  bat.add(mesh(extrude(polyShape(chamferPoly(34, 46, { tl: 1.5, tr: 1.5, br: 1.5, bl: 1.5 }, 0, 21)), -8.4, -0.4, 0.9, 3), M.pouch));
  const bl = new THREE.Mesh(new THREE.PlaneGeometry(30, 38), new THREE.MeshStandardMaterial({ map: TX.batteryTexture(30, 38), roughness: 0.6 }));
  bl.position.set(0, 23, -0.39); bat.add(bl);
  bat.add(mesh(boxG(26, 4, 1.6, 0, -4.2, -4.4), M.black));
  const wire = (dx, mat) => {
    const c = new THREE.CatmullRomCurve3([new THREE.Vector3(6 + dx, -4.2, -3.6), new THREE.Vector3(8 + dx, -2, -1.2), new THREE.Vector3(12 + dx, 1, 0.4), new THREE.Vector3(13 + dx, 2, 0.6)]);
    bat.add(mesh(new THREE.TubeGeometry(c, 40, 0.45, 8), mat));
  };
  wire(0, M.red); wire(1.2, M.black);
  addPart('battery', 'Li-ion pouch cell', 'protected; charging stops if too hot or cold', bat, [0, 0, -36], 4, [-17, 30, -0.4]);

  // antenna flex
  const fx = new THREE.Group();
  fx.add(mesh(extrude(rrShape(30, 30, 1.5, S.tap.x, S.tap.y), zb, zb + 0.18), M.flex));
  const cpl = new THREE.Mesh(new THREE.PlaneGeometry(30, 30), new THREE.MeshStandardMaterial({ map: TX.coilTexture(30, 30), roughness: 0.4, metalness: 0.2 }));
  cpl.position.set(S.tap.x, S.tap.y, zb + 0.19); fx.add(cpl);
  fx.add(mesh(boxG(6, 0.25, 12, -1, -11.2, zb + 6.0), M.flex));
  addPart('flex', 'NFC + 125 kHz antenna', 'flex coils on the back-shell floor', fx, [0, 0, -66], 5, [S.tap.x - 15, S.tap.y - 8, zb + 0.2]);
  addPart('ferrite', 'Ferrite sheet', 'shields the coils from the PCB copper', mesh(boxG(20, 30, 0.3, 13.2, S.chip.y, -5.35), M.ferrite), [0, 0, -54], 5, [3.4, S.chip.y + 12, -5.2]);
  addPart('foam', 'Foam pad', 'holds the cell, leaves room to swell', mesh(boxG(30, 40, 1.6, 0, 21, -9.6), M.foam), [0, 0, -46], 5, [-15, 34, -8.8]);

  // heat-set inserts
  const ins = new THREE.Group();
  for (const [x, y] of S.screws) ins.add(mesh(cylZ(1.6, 6.0, 10.0, x, y, 12), M.brass));
  addPart('inserts', 'Heat-set inserts ×4', 'M2 brass, pressed in with the iron', ins, [0, 0, 62], 1, [S.screws[0][0], S.screws[0][1], 10]);

  // screws
  const scw = new THREE.Group();
  for (const [x, y] of S.screws) {
    scw.add(mesh(cylZ(1.9, -T2h + 0.1, -T2h + 1.4, x, y, 32), M.screw));
    scw.add(mesh(cylZ(0.8, -T2h + 0.02, -T2h + 0.12, x, y, 6), M.dark, { shadow: false }));
    scw.add(mesh(cylZ(1.0, -T2h + 1.4, 9.4, x, y, 20), M.screw));
  }
  addPart('screws', 'M2 screws ×4', 'from the back, into the inserts', scw, [0, 0, -144], 6, [S.screws[2][0], S.screws[2][1], -T2h + 0.1]);

  return { group, parts, spec: S, outline };
}

// ------------------------------------------------------------------ battle chip (local frame: insertion along -X, label on +Z)
export function buildChip(M, kind = 'tool') {
  const g = new THREE.Group();
  const tex = TX.chipTexture(kind);
  tex.repeat.set(1 / 24, 1 / 30); tex.offset.set(0.5, 0.5);
  const top = new THREE.MeshPhysicalMaterial({ map: tex, roughness: 0.68 });
  const side = new THREE.MeshStandardMaterial({ color: '#23272e', roughness: 0.55 });
  g.add(mesh(extrude(polyShape(chamferPoly(24, 30, { tl: 6, tr: 1.2, br: 1.2, bl: 1.2 })), -1.3, 1.3, 0.35, 2), [top, side]));
  g.add(mesh(boxG(2, 26, 3.0, 11, 0, 0), new THREE.MeshPhysicalMaterial({ color: TX.CHIP_KINDS[kind].color, roughness: 0.6 })));
  return g;
}
// Inserted chip pose in the device frame; pull > 0 slides it partly out.
export function chipPose(S, pull = 0) {
  return new THREE.Vector3(S.W / 2 - 12 + 3 + pull, S.chip.y, S.chip.z);
}

// Canvas textures for the Hardline concept renders. All artwork is original.
import * as THREE from 'three';

const FONT = 'Inter, "DejaVu Sans", sans-serif';
export const LIME = '#b4ee3c';

function finish(c) {
  const t = new THREE.CanvasTexture(c);
  t.colorSpace = THREE.SRGBColorSpace;
  t.anisotropy = 8;
  return t;
}

// Canvas whose drawing units are millimetres, origin at the centre, +y up.
function mmCanvas(wmm, hmm, ppm) {
  const c = document.createElement('canvas');
  c.width = Math.round(wmm * ppm);
  c.height = Math.round(hmm * ppm);
  const ctx = c.getContext('2d');
  const base = () => ctx.setTransform(ppm, 0, 0, -ppm, (wmm / 2) * ppm, (hmm / 2) * ppm);
  base();
  const text = (str, x, y, sizeMm, o = {}) => {
    ctx.save();
    ctx.setTransform(1, 0, 0, 1, (x + wmm / 2) * ppm, (hmm / 2 - y) * ppm);
    if (o.rot) ctx.rotate(o.rot);
    ctx.font = `${o.weight || 600} ${sizeMm * ppm}px ${FONT}`;
    ctx.fillStyle = o.color || '#e9ecef';
    ctx.textAlign = o.align || 'center';
    ctx.textBaseline = o.baseline || 'middle';
    if (o.spacing) ctx.letterSpacing = `${o.spacing * ppm}px`;
    ctx.fillText(str, 0, 0);
    ctx.restore();
  };
  return { c, ctx, text, base, ppm };
}

function rr(ctx, x, y, w, h, r) {
  ctx.beginPath();
  ctx.moveTo(x + r, y);
  ctx.lineTo(x + w - r, y);
  ctx.arcTo(x + w, y, x + w, y + r, r);
  ctx.lineTo(x + w, y + h - r);
  ctx.arcTo(x + w, y + h, x + w - r, y + h, r);
  ctx.lineTo(x + r, y + h);
  ctx.arcTo(x, y + h, x, y + h - r, r);
  ctx.lineTo(x, y + r);
  ctx.arcTo(x, y, x + r, y, r);
  ctx.closePath();
}

// ---------------------------------------------------------------- screen
// The Navi's on-screen look: an original geometric sprite, not any existing character.
export function screenTexture(variant = 'T1', aspect = 30.6 / 40.8) {
  const w = 720, h = Math.round(w / aspect);
  const c = document.createElement('canvas');
  c.width = w; c.height = h;
  const g = c.getContext('2d');
  const u = w / 100;
  const bg = g.createLinearGradient(0, 0, 0, h);
  bg.addColorStop(0, '#0a1714');
  bg.addColorStop(1, '#03070a');
  g.fillStyle = bg; g.fillRect(0, 0, w, h);
  g.strokeStyle = 'rgba(180,238,60,0.06)'; g.lineWidth = 1;
  for (let x = 0; x < w; x += 4 * u) { g.beginPath(); g.moveTo(x, 0); g.lineTo(x, h); g.stroke(); }
  for (let y = 0; y < h; y += 4 * u) { g.beginPath(); g.moveTo(0, y); g.lineTo(w, y); g.stroke(); }

  // status bar
  g.font = `600 ${4.6 * u}px ${FONT}`; g.fillStyle = 'rgba(235,240,232,0.85)'; g.textBaseline = 'middle';
  g.fillText('12:41', 5 * u, 6 * u);
  g.strokeStyle = LIME; g.lineWidth = 0.5 * u; rr(g, 63 * u, 3.4 * u, 12 * u, 5.2 * u, 1.2 * u); g.stroke();
  g.fillStyle = LIME; g.font = `700 ${3.4 * u}px ${FONT}`; g.textAlign = 'center';
  g.fillText('CA', 69 * u, 6.1 * u);
  g.strokeStyle = 'rgba(235,240,232,0.85)'; g.lineWidth = 0.45 * u; rr(g, 79 * u, 3.6 * u, 12 * u, 4.8 * u, 0.8 * u); g.stroke();
  g.fillStyle = 'rgba(235,240,232,0.85)'; g.fillRect(80.2 * u, 4.8 * u, 8.2 * u, 2.4 * u); g.fillRect(91.3 * u, 5.2 * u, 0.9 * u, 1.6 * u);
  g.textAlign = 'left';

  // Navi sprite: chamfered hex head, visor, two eye bars, side fins
  const cx = 50 * u, cy = (variant === 'T1' ? 33 : 26) * u * (aspect < 0.7 ? 1.05 : 1), R = 15 * u;
  const glow = g.createRadialGradient(cx, cy + 4 * u, 2 * u, cx, cy + 4 * u, 30 * u);
  glow.addColorStop(0, 'rgba(180,238,60,0.20)'); glow.addColorStop(1, 'rgba(180,238,60,0)');
  g.fillStyle = glow; g.fillRect(cx - 32 * u, cy - 30 * u, 64 * u, 64 * u);
  const hex = (r) => {
    g.beginPath();
    for (let i = 0; i < 6; i++) {
      const a = Math.PI / 6 + i * Math.PI / 3;
      const px = cx + r * Math.cos(a), py = cy + r * Math.sin(a) * 1.04;
      if (i === 0) g.moveTo(px, py); else g.lineTo(px, py);
    }
    g.closePath();
  };
  hex(R); g.fillStyle = '#0d2219'; g.fill();
  g.lineWidth = 1.4 * u; g.strokeStyle = LIME; g.stroke();
  // fins
  g.fillStyle = LIME;
  for (const s of [-1, 1]) {
    g.beginPath();
    g.moveTo(cx + s * (R + 1.5 * u), cy - 5 * u);
    g.lineTo(cx + s * (R + 6.5 * u), cy - 1 * u);
    g.lineTo(cx + s * (R + 1.5 * u), cy + 3 * u);
    g.closePath(); g.fill();
  }
  // visor
  g.fillStyle = '#041008'; rr(g, cx - 10.5 * u, cy - 4.2 * u, 21 * u, 8 * u, 2.6 * u); g.fill();
  g.shadowColor = LIME; g.shadowBlur = 3 * u; g.fillStyle = '#d6ff7a';
  rr(g, cx - 7.5 * u, cy - 1.9 * u, 5 * u, 3.4 * u, 1.2 * u); g.fill();
  rr(g, cx + 2.5 * u, cy - 1.9 * u, 5 * u, 3.4 * u, 1.2 * u); g.fill();
  g.shadowBlur = 0;
  // mouth line
  g.strokeStyle = 'rgba(180,238,60,0.7)'; g.lineWidth = 0.7 * u;
  g.beginPath(); g.moveTo(cx - 3 * u, cy + 8 * u); g.lineTo(cx + 3 * u, cy + 8 * u); g.stroke();

  // speech bubble
  const lines = {
    T1: ['Ready. Pick a tool', 'or slot a chip.'],
    T2: ['Wi-Fi is up and', 'nothing leaves the device.', 'What do you need?'],
    T3: ['Bridge eth0 ↔ eth1 up.', 'Want a speed test?'],
  }[variant];
  const by = cy + R + 7 * u, bh = (lines.length * 5.6 + 3.4) * u;
  g.fillStyle = 'rgba(180,238,60,0.10)'; g.strokeStyle = 'rgba(180,238,60,0.55)'; g.lineWidth = 0.45 * u;
  rr(g, 8 * u, by, 84 * u, bh, 2.4 * u); g.fill(); g.stroke();
  g.fillStyle = '#eef3e6'; g.font = `500 ${4.3 * u}px ${FONT}`; g.textAlign = 'center';
  lines.forEach((l, i) => g.fillText(l, 50 * u, by + (4.6 + i * 5.6) * u));

  // tiles
  const tiles = { T1: ['Sub-GHz', 'NFC', 'IR'], T2: ['Talk', 'Tools', 'Chips'], T3: ['Network', 'Tools', 'Linux'] }[variant];
  const ty = by + bh + 5 * u, tw = 26 * u, th = 20 * u;
  tiles.forEach((t, i) => {
    const tx = (8 + i * 29) * u;
    g.fillStyle = i === 0 ? 'rgba(180,238,60,0.16)' : 'rgba(255,255,255,0.05)';
    g.strokeStyle = i === 0 ? LIME : 'rgba(255,255,255,0.18)'; g.lineWidth = (i === 0 ? 0.7 : 0.4) * u;
    rr(g, tx, ty, tw, th, 2 * u); g.fill(); g.stroke();
    // icon
    g.strokeStyle = i === 0 ? LIME : 'rgba(235,240,232,0.8)'; g.lineWidth = 0.7 * u;
    const ix = tx + tw / 2, iy = ty + 7.5 * u;
    g.beginPath();
    if (i === 0) { for (let k = 1; k <= 3; k++) { g.beginPath(); g.arc(ix - 4 * u, iy + 2 * u, k * 2.2 * u, -0.9, 0.9); g.stroke(); } }
    else if (i === 1) { rr(g, ix - 4 * u, iy - 3.5 * u, 8 * u, 7 * u, 1.4 * u); g.stroke(); g.beginPath(); g.arc(ix, iy, 1.6 * u, 0, Math.PI * 2); g.stroke(); }
    else { g.moveTo(ix - 5 * u, iy - 3 * u); g.lineTo(ix, iy + 2.5 * u); g.lineTo(ix + 5 * u, iy - 3 * u); g.stroke(); }
    g.fillStyle = '#eef3e6'; g.font = `600 ${3.7 * u}px ${FONT}`;
    g.fillText(t, ix, ty + 15.8 * u);
  });
  // hint bar
  g.fillStyle = 'rgba(235,240,232,0.55)'; g.font = `500 ${3.4 * u}px ${FONT}`;
  g.fillText('●  confirm      ◂  back', 50 * u, h - 5 * u);
  return finish(c);
}

// ---------------------------------------------------------------- PCB
export function pcbTexture(W, H, comps) {
  const { c, ctx, text } = mmCanvas(W, H, 14);
  ctx.fillStyle = '#0e1012'; ctx.fillRect(-W / 2, -H / 2, W, H);
  // copper pour texture under mask
  let s = 11;
  const rnd = () => (s = (s * 16807) % 2147483647) / 2147483647;
  ctx.lineCap = 'round'; ctx.lineJoin = 'round';
  for (let i = 0; i < 170; i++) {
    let x = (rnd() - 0.5) * W * 0.92, y = (rnd() - 0.5) * H * 0.95;
    ctx.strokeStyle = rnd() < 0.7 ? '#1a2025' : '#21282e';
    ctx.lineWidth = 0.18 + rnd() * 0.22;
    ctx.beginPath(); ctx.moveTo(x, y);
    const n = 2 + Math.floor(rnd() * 4);
    for (let k = 0; k < n; k++) {
      const d = 3 + rnd() * 14, dir = Math.floor(rnd() * 4);
      if (dir === 0) x += d; else if (dir === 1) x -= d; else if (dir === 2) y += d; else y -= d;
      if (rnd() < 0.35) { const dd = 1 + rnd() * 3; x += (rnd() < 0.5 ? -dd : dd); y += dd; }
      x = Math.max(-W / 2 + 1, Math.min(W / 2 - 1, x)); y = Math.max(-H / 2 + 1, Math.min(H / 2 - 1, y));
      ctx.lineTo(x, y);
    }
    ctx.stroke();
  }
  // vias
  ctx.fillStyle = '#2a3036';
  for (let i = 0; i < 120; i++) { ctx.beginPath(); ctx.arc((rnd() - 0.5) * W * 0.9, (rnd() - 0.5) * H * 0.94, 0.28, 0, Math.PI * 2); ctx.fill(); }
  // antenna keep-out (top right) hatch
  ctx.save();
  ctx.beginPath(); ctx.moveTo(4, H / 2 - 0.5); ctx.lineTo(W / 2 - 0.5, H / 2 - 0.5); ctx.lineTo(W / 2 - 0.5, 36); ctx.closePath();
  ctx.clip();
  ctx.strokeStyle = 'rgba(230,230,230,0.35)'; ctx.lineWidth = 0.2;
  for (let k = -60; k < 60; k += 1.6) { ctx.beginPath(); ctx.moveTo(k, 20); ctx.lineTo(k + 40, 60); ctx.stroke(); }
  ctx.restore();
  text('ANT KEEP-OUT', 13, 44.6, 1.25, { color: 'rgba(235,235,235,0.75)', rot: Math.PI / 4 });

  // component footprints: gold pads + white silkscreen
  ctx.lineWidth = 0.22;
  for (const k of comps) {
    const { x, y, w, h } = k;
    ctx.strokeStyle = 'rgba(236,236,236,0.85)';
    ctx.strokeRect(x - w / 2 - 0.6, y - h / 2 - 0.6, w + 1.2, h + 1.2);
    ctx.fillStyle = '#caa24c';
    if (k.pads === 'qfn') {
      const n = Math.max(4, Math.round(w / 0.8));
      for (let i = 0; i < n; i++) {
        const t = -w / 2 + (i + 0.5) * (w / n);
        ctx.fillRect(x + t - 0.15, y - h / 2 - 0.5, 0.3, 0.7); ctx.fillRect(x + t - 0.15, y + h / 2 - 0.2, 0.3, 0.7);
        ctx.fillRect(x - w / 2 - 0.5, y + t - 0.15, 0.7, 0.3); ctx.fillRect(x + w / 2 - 0.2, y + t - 0.15, 0.7, 0.3);
      }
    } else if (k.pads === 'two') {
      ctx.fillRect(x - w / 2 - 0.3, y - h / 2, 0.9, h); ctx.fillRect(x + w / 2 - 0.6, y - h / 2, 0.9, h);
    }
    if (k.label) text(k.label, x + (k.lx || 0), y + (k.ly !== undefined ? k.ly : -h / 2 - 1.8), k.ls || 1.5, { color: 'rgba(240,240,240,0.92)', weight: 700 });
  }
  // test points and debug pads (design for debug)
  const tps = [[-17, 18, 'TP1 3V3'], [-17, 12, 'TP2 VBAT'], [-17, 6, 'TP3 GND'], [17, 18, 'TP4 VSYS'], [17, 12, 'TP5 CHG'],
    [-18, 38, 'TP6 SDA'], [-18, 34, 'TP7 SCL'], [-18, 30, 'TP8 SCK'], [-18, 26, 'TP9 MOSI'], [17, 36, 'TP10 MISO'], [17, 32, 'TP11 TX'], [17, 28, 'TP12 RX']];
  for (const [x, y, l] of tps) {
    ctx.fillStyle = '#d4ad55'; ctx.beginPath(); ctx.arc(x, y, 0.75, 0, Math.PI * 2); ctx.fill();
    text(l, x + (x < 0 ? 2 : -2), y, 1.05, { align: x < 0 ? 'left' : 'right', color: 'rgba(240,240,240,0.85)' });
  }
  for (let i = 0; i < 5; i++) { ctx.fillStyle = '#d4ad55'; ctx.fillRect(-6 + i * 2.54 - 0.6, -18.6, 1.2, 1.6); }
  text('SWD', -0.9, -15.6, 1.25, { color: 'rgba(240,240,240,0.9)', weight: 700 });
  for (let i = 0; i < 3; i++) { ctx.fillStyle = '#d4ad55'; ctx.fillRect(6 + i * 2.54 - 0.6, -18.6, 1.2, 1.6); }
  text('UART', 8.5, -15.6, 1.25, { color: 'rgba(240,240,240,0.9)', weight: 700 });
  text('T1 CORE · REV A · CONCEPT', 0, -21.5, 1.6, { color: 'rgba(240,240,240,0.92)', weight: 700 });
  return finish(c);
}

// ---------------------------------------------------------------- antenna coils
export function coilTexture(w, h) {
  const { c, ctx, text } = mmCanvas(w, h, 24);
  ctx.fillStyle = '#b8761f'; ctx.fillRect(-w / 2, -h / 2, w, h);
  ctx.strokeStyle = '#f0b25a'; ctx.lineWidth = 0.22;
  for (let i = 0; i < 9; i++) { const d = 1.2 + i * 0.42; rr(ctx, -w / 2 + d, -h / 2 + d, w - 2 * d, h - 2 * d, 2.2); ctx.stroke(); }
  ctx.strokeStyle = '#ffd08a'; ctx.lineWidth = 0.5;
  for (let i = 0; i < 4; i++) { const d = 7.4 + i * 1.0; rr(ctx, -w / 2 + d, -h / 2 + d, w - 2 * d, h - 2 * d, 1.6); ctx.stroke(); }
  text('125 kHz', 0, h / 2 - 6.2, 1.5, { color: 'rgba(255,255,255,0.9)', weight: 700 });
  text('13.56 MHz NFC', 0, 0, 1.6, { color: 'rgba(255,255,255,0.92)', weight: 700 });
  return finish(c);
}

// ---------------------------------------------------------------- battery label
export function batteryTexture(w, h) {
  const { c, ctx, text } = mmCanvas(w, h, 16);
  ctx.fillStyle = '#e8eaee'; ctx.fillRect(-w / 2, -h / 2, w, h);
  ctx.fillStyle = '#1d2228'; ctx.fillRect(-w / 2, h / 2 - 9, w, 9);
  text('Li-ion polymer', 0, h / 2 - 4.5, 3.0, { color: '#ffffff', weight: 700 });
  text('3.7 V nominal', 0, 6, 2.6, { color: '#1d2228', weight: 600 });
  text('with protection PCB', 0, 1.6, 2.1, { color: '#3d444d', weight: 500 });
  text('thermistor for charge cutoff', 0, -2.2, 2.0, { color: '#3d444d', weight: 500 });
  ctx.strokeStyle = '#c9302c'; ctx.lineWidth = 0.5;
  ctx.beginPath(); ctx.moveTo(0, -8); ctx.lineTo(4, -15); ctx.lineTo(-4, -15); ctx.closePath(); ctx.stroke();
  text('!', 0, -12.6, 3.4, { color: '#c9302c', weight: 800 });
  text('do not puncture · no unattended charging', 0, -18, 1.7, { color: '#3d444d', weight: 500 });
  return finish(c);
}

// ---------------------------------------------------------------- battle chip faces
export const CHIP_KINDS = {
  tool: { color: '#a6dc2a', label: 'TV REMOTE', kind: 'TOOL' },
  profile: { color: '#39c5d8', label: 'HOME LAB', kind: 'PROFILE' },
  ability: { color: '#d45bd0', label: 'SCAN ASSIST', kind: 'ABILITY' },
};
export function chipTexture(kindKey) {
  const k = CHIP_KINDS[kindKey];
  const w = 24, h = 30;
  const { c, ctx, text } = mmCanvas(w, h, 24);
  ctx.fillStyle = '#23272e'; ctx.fillRect(-w / 2, -h / 2, w, h);
  // kind band at the grip end (+x)
  ctx.fillStyle = k.color; ctx.fillRect(w / 2 - 5, -h / 2, 5, h);
  text(k.kind, w / 2 - 2.5, 0, 2.0, { color: '#11151a', weight: 800, rot: -Math.PI / 2, spacing: 0.3 });
  // tag window with coil glyph
  ctx.strokeStyle = 'rgba(255,255,255,0.22)'; ctx.lineWidth = 0.35;
  ctx.beginPath(); ctx.arc(-3, 4, 7.4, 0, Math.PI * 2); ctx.stroke();
  ctx.strokeStyle = k.color; ctx.lineWidth = 0.4;
  for (let i = 0; i < 4; i++) { ctx.beginPath(); ctx.arc(-3, 4, 3 + i * 1.0, 0, Math.PI * 2); ctx.stroke(); }
  text(k.label, -2.5, -8.2, 2.5, { color: '#f0f2f4', weight: 700 });
  text('NFC · signed', -2.5, -11.6, 1.6, { color: 'rgba(240,242,244,0.6)', weight: 500 });
  return finish(c);
}

// ---------------------------------------------------------------- knolling mat
export function matTexture(wmm, hmm, fill = '#dfe2e6') {
  const ppm = 4;
  const { c, ctx, text } = mmCanvas(wmm, hmm, ppm);
  ctx.fillStyle = fill; ctx.fillRect(-wmm / 2, -hmm / 2, wmm, hmm);
  for (let x = -wmm / 2; x <= wmm / 2 + 0.01; x += 10) {
    const major = Math.abs(Math.round(x) % 50) === 0;
    ctx.strokeStyle = major ? 'rgba(40,46,54,0.34)' : 'rgba(40,46,54,0.17)'; ctx.lineWidth = major ? 0.45 : 0.25;
    ctx.beginPath(); ctx.moveTo(x, -hmm / 2); ctx.lineTo(x, hmm / 2); ctx.stroke();
  }
  for (let y = -hmm / 2; y <= hmm / 2 + 0.01; y += 10) {
    const major = Math.abs(Math.round(y) % 50) === 0;
    ctx.strokeStyle = major ? 'rgba(40,46,54,0.34)' : 'rgba(40,46,54,0.17)'; ctx.lineWidth = major ? 0.45 : 0.25;
    ctx.beginPath(); ctx.moveTo(-wmm / 2, y); ctx.lineTo(wmm / 2, y); ctx.stroke();
  }
  return finish(c);
}

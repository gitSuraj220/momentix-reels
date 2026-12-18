// Momentix test · Chalkboard style · CBSE Class 12 Maths 2026 Q7: least value of x^3 - 12x on [0, 3].
// Write the wrong answer (end points only), one wipe, rewrite the right one in the same place.
import { clamp, lerp, eio } from '/core/lib.js';
import { Stroke, catmull } from './chalk.js';
import { writeLatin, latinWidth } from './hand.js';
import { PW } from './stage.js';

export const G1 = { x: -9000, y: 0, size: 10 }, G2 = { x: -9000, y: 0, size: 10 };   // no painted grids
export const SMALL = [];

export function build(W = 1920, H = 1080) {
  const S = [], TX = [], EV = [], SUBS = [], T = {};
  const add = (arr, layer = 'FL', phase = 'pre') => { arr.forEach(s => { s.layer = layer; s.phase = phase; S.push(s); }); return arr; };
  const text = (id, txt, st, t1 = 1e9) => { let x0 = 1e9, y0 = 1e9, x1 = -1e9, y1 = -1e9; for (const s of st) for (const [x, y] of s.pts) { x0 = Math.min(x0, x); y0 = Math.min(y0, y); x1 = Math.max(x1, x); y1 = Math.max(y1, y); } TX.push({ id, text: txt, layer: 'FL', box: [x0, y0, x1, y1], t0: st[0].t0, t1 }); };
  const line = (pts, o, t0, dur) => { const s = new Stroke(o.smooth ? catmull(pts, 10) : pts, { kind: 'write', taper: .2, taperLen: .2, land: .6, skip: .14, endSpecks: true, specks: .6, ...o }); s.t0 = t0; s.t1 = t0 + dur; return s; };
  const L = (txt, x, by, cap, t, o = {}) => add(writeLatin(txt, x, by, cap, t, { lspeed: 140, ...o }), 'FL', o.phase || 'pre');

  // title + the question (left half of the front panel)
  const ti = L('Q7 . Least value on [0, 3]', 820, 330, 64, .15, { seed: 3, lspeed: 260 }); text('title', 'Q7', ti);
  const fx = L('f(x) = x^3 - 12x', 820, 520, 96, ti.end + .15, { seed: 4, lspeed: 170 }); text('fx', 'f(x)', fx);
  // the pupil's guess, in the second (yellow) hand: end points only
  let t = fx.end + .4;
  const g1 = L('f(0) = 0', 860, 720, 78, t, { seed: 6, hand: 'child', lspeed: 150 });
  const g2 = L('f(3) = -9', 1460, 720, 78, g1.end + .15, { seed: 7, hand: 'child', lspeed: 150 });
  const g3 = L('min = -9 ?', 860, 900, 96, g2.end + .25, { seed: 8, hand: 'child', lspeed: 150 });
  text('g', 'guess', [...g1, ...g2, ...g3]);
  // orange ring around the wrong answer = the thing the lesson tracks
  t = g3.end + .35; const cx = 860 + latinWidth('min = -9 ?', 96, 'child') / 2, cy = 862;
  const ring = []; for (let k = 0; k <= 40; k++) { const a = -2.2 + k / 40 * Math.PI * 2.08; ring.push([cx + Math.cos(a) * 330, cy + Math.sin(a) * 92]); }
  const r = add([line(ring, { w: 10, color: 'orange', smooth: true, taper: .05 }, t, .55)]);
  T.wipe0 = r[0].t1 + .9; T.wipe1 = T.wipe0 + .7;
  [g3, r].forEach(a => a.forEach(s => s.wiped = true));
  EV.push({ t: T.wipe0, type: 'wipe', d: .7 });
  const WP = [[640, 900], [1200, 880], [1700, 900], [2100, 880]];
  const wipe = { t0: T.wipe0, t1: T.wipe1, w: 260, path: catmull(WP, 12) };
  // the right method, written in the same place after the wipe
  t = T.wipe1 + .15;
  const d1 = L('df/dx = 3x^2 - 12 = 0', 860, 900, 80, t, { seed: 11, lspeed: 170, phase: 'post' });
  const d2 = L('=>  x = 2', d1.x + 50, 900, 82, d1.end + .1, { seed: 12, lspeed: 150, color: 'orange', phase: 'post' });
  const d3 = L('f(2) = -16', 860, 1080, 96, d2.end + .2, { seed: 13, lspeed: 150, color: 'orange', phase: 'post' });
  const d4 = L('min = -16', 860, 1290, 120, d3.end + .35, { seed: 14, lspeed: 150, phase: 'post' });
  const tx = 860 + latinWidth('min = -16', 120) + 70;
  const tick = add([line([[tx, 1230], [tx + 40, 1280], [tx + 130, 1150]], { w: 12, color: 'green', taper: .08 }, d4.end + .1, .3)], 'FL', 'post');
  text('d', 'right', [...d1, ...d2, ...d3, ...d4]);
  EV.push({ t: tick[0].t1, type: 'tap', big: 1 });
  T.DUR = +(tick[0].t1 + 1.6).toFixed(2); T.back0 = 1e9; T.back1 = 1e9 + 1; T.slide0 = 1e9; T.slide1 = 1e9 + 1;
  const wet = { x0: 0, y0: 0, y1: 1, xEnd: 1, t0: -9, t1: -8, bx0: 0 };   // no drying streak in this test
  const slideX = () => 0;
  const shots = [{ t0: 0, keys: [[0, 1380, 560, 1.25], [fx.end, 1380, 640, 1.05], [g3.end, 1560, 820, .66], [T.DUR, 1560, 830, .64]] }];
  shots.forEach((s, i) => s.t1 = 1e9);
  const camAt = tt => { const K = shots[0].keys; let k = 0; while (k + 1 < K.length - 1 && tt > K[k + 1][0]) k++; const a = K[k], b = K[k + 1], u = eio(clamp((tt - a[0]) / (b[0] - a[0]))); return { cx: lerp(a[1], b[1], u), cy: lerp(a[2], b[2], u), s: lerp(a[3], b[3], u), shot: 0 }; };
  for (const st of S) EV.push({ t: +st.t0.toFixed(3), type: 'chalk', d: +(st.t1 - st.t0).toFixed(3), len: Math.round(st.len), color: st.color, pan: 0, big: 0 });
  EV.sort((a, b) => a.t - b.t);
  return { S, TX, EV, SUBS, T, wet, wipe, slideX, camAt, shots, DUR: T.DUR, G1, G2, SMALL, FX: [], FY: 0 };
}

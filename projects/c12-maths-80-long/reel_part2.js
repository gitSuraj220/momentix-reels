// chapter template helpers
const chHead = (a, title, marks, endT) => el(`<div style="display:flex;align-items:center;gap:26px"><div class="ttl" style="font-size:80px">${title}</div><div class="tag" style="font-size:44px">${marks}</div></div>`, a, endT, 110, 110, { slide: -200, nopop: 1 });
const topics = (id, list, endT, x = 110, y0 = 250, gap = 100) => list.forEach(([s, w, n, cls], i) => el(`<div class="chip ${cls || ''}" style="font-size:36px">${s}</div>`, c(id, w, n || 1), endT, x, y0 + i * gap, { slide: -140, snd: 'chip' }));
const crops = (list, b, x = 1020, y0 = 250, w = 820, gap = 330) => list.forEach(([src, tag, cls, at], i) => { item(`<div class="L" style="width:${w}px"><div class="paper"><img src="assets/paper/${src}.png"></div><div class="tag ${cls}" style="position:absolute;left:-16px;top:-24px">${tag}</div></div>`,
  (e, t) => { const k = eo(lin(t, at, at + .5)); S_(e, { o: win(t, at, b, .25), x: x + (1 - k) * 900, y: y0 + i * gap, s: 1 }) }); ev(at, i ? 'paper2' : 'paper') });
const trick = (txt, a, b, x = 1040, y = 800, w = 800) => el(`<div class="card" style="width:${w}px;border-color:var(--y)"><div class="tag" style="display:inline-block;margin-bottom:12px">💡 TRICK</div><div class="h2" style="white-space:normal;font-size:40px">${txt}</div></div>`, a, b, x, y, { snd: 'trick', slide: 160 });
const CLIPS = [];
function clip(name, n, a, b, rate = 1, fade = .35) {
  const fr = [];
  const cv = item(`<canvas class="clip" width="1920" height="1080"></canvas>`, (e, t) => {
    if (t > a - .1 && t < b + .5) { const k = Math.max(0, Math.min(n - 1, Math.floor((t - a) * 30 * rate))); const im = fr[k]; if (im && im.complete && im.naturalWidth) e.getContext('2d').drawImage(im, 0, 0) }
    S_(e, { o: win(t, a, b, fade), x: 0, y: 0 }) });
  for (let k = 0; k < n; k++) { fr[k] = new Image(); fr[k].src = `assets/clips/${name}/f${String(k + 1).padStart(4, '0')}.jpg` }
  CLIPS.push(...fr); ev(a + .05, 'clipin'); return cv }
const over = (html, a, b, x, y, snd, o = {}) => el(html, a, b, x, y, Object.assign({ snd: snd || 'pop' }, o));
const fx = s => `<span style="font-family:'Times New Roman',serif;font-style:italic;font-weight:700">${s}</span>`;
// ---------------- m09 R&F + ITF
{ const id = 'm09', E = se(id) + .2, IT = c(id, 'inverse');
  chHead(ss(id), 'RELATIONS & FUNCTIONS', '5 MARKS', IT - .1);
  topics(id, [['Reflexive', 'reflexive', 1, 'g'], ['Symmetric', 'symmetric', 1, 'y'], ['Transitive', 'transitive', 1, 'pk'], ['Equivalence relation', 'equivalence'], ['One-one · Onto', 'one', 1]], IT - .1, 110, 240);
  item(`<svg class="L" width="760" height="620" viewBox="0 0 760 620"><defs><marker id="ah" markerWidth="10" markerHeight="10" refX="8" refY="5" orient="auto"><path d="M0 0 L10 5 L0 10z" fill="#fff"/></marker></defs>
   <g font-family="A" font-size="64" fill="#fff" text-anchor="middle">${[[160, 470, 1], [380, 150, 2], [600, 470, 3]].map(([x, y, n]) => `<circle cx="${x}" cy="${y}" r="56" fill="#0d1d44" stroke="#3ff0ff" stroke-width="5"/><text x="${x}" y="${y + 22}">${n}</text>`).join('')}</g>
   <g class="lp" fill="none" stroke="#3ee07a" stroke-width="6">${[[160, 470], [380, 150], [600, 470]].map(([x, y]) => `<path pathLength="1" d="M${x - 30} ${y - 50} C ${x - 90} ${y - 170}, ${x + 90} ${y - 170}, ${x + 30} ${y - 50}"/>`).join('')}</g>
   <g class="sy" fill="none" stroke="#ffd23f" stroke-width="6" marker-end="url(#ah)"><path pathLength="1" d="M200 420 Q 250 280 330 195"/><path pathLength="1" d="M350 205 Q 300 330 225 440"/></g>
   <g class="tr" fill="none" stroke="#ff6fae" stroke-width="6" marker-end="url(#ah)"><path pathLength="1" d="M430 195 Q 520 300 565 415"/><path pathLength="1" d="M220 500 Q 380 580 540 500"/></g></svg>`,
    (e, t) => { const d = (g, a) => e.querySelectorAll(g + ' path').forEach((p, i) => { p.style.strokeDasharray = '1 1'; p.style.strokeDashoffset = 1 - eo(lin(t, a + i * .2, a + i * .2 + .5)) }); d('.lp', c(id, 'reflexive')); d('.sy', c(id, 'symmetric')); d('.tr', c(id, 'transitive'));
      S_(e, { o: win(t, c(id, 'reflexive') - .3, IT - .1, .25), x: 1060, y: 230, s: 1 }) });
  ev(c(id, 'reflexive'), 'draw'); ev(c(id, 'symmetric'), 'draw2'); ev(c(id, 'transitive'), 'draw3');
  over(`<div class="chip y" style="font-size:38px">5 mein se 3 papers · 5 MARKS ka</div>`, c(id, 'ye'), IT - .1, 110, 790, 'chip');
  chHead(IT, 'INVERSE TRIG', '3 MARKS', E);
  topics(id, [['Principal value nikalna', 'principal', 1, 'y']], E, 110, 250);
  [['2023', c(id, 'twenty', 1)], ['2025', c(id, 'twenty', 3)], ['2026', c(id, 'twenty', 5)]].forEach(([y, a], i) => over(`<div class="chip g" style="font-size:36px">${y} ✓ 2 marks</div>`, a, E, 110 + i * 300, 370, 'tick'));
  // unit circle with sin^-1 / cos^-1 ranges
  item(`<svg class="L" width="720" height="720" viewBox="-360 -360 720 720"><circle r="250" fill="none" stroke="rgba(255,255,255,.18)" stroke-width="4"/><line x1="-330" y1="0" x2="330" y2="0" stroke="#8fa3cf" stroke-width="3"/><line x1="0" y1="-330" x2="0" y2="330" stroke="#8fa3cf" stroke-width="3"/>
    <path class="as" pathLength="1" d="M0 250 A250 250 0 0 0 0 -250" fill="none" stroke="#3ee07a" stroke-width="16" stroke-linecap="round" style="filter:drop-shadow(0 0 12px #3ee07a)"/>
    <path class="ac" pathLength="1" d="M250 0 A250 250 0 0 0 -250 0" fill="none" stroke="#ffd23f" stroke-width="16" stroke-linecap="round" transform="scale(1.12)" style="filter:drop-shadow(0 0 12px #ffd23f)"/>
    <g font-family="P" font-weight="800" font-size="34"><text class="ts" x="40" y="300" fill="#3ee07a">−π/2</text><text class="ts" x="40" y="-275" fill="#3ee07a">π/2</text><text class="tc" x="300" y="-14" fill="#ffd23f">0</text><text class="tc" x="-340" y="-14" fill="#ffd23f">π</text></g></svg>`,
    (e, t) => { const a1 = c(id, 'sin'), a2 = c(id, 'cos'); const s = e.querySelector('.as'), k = e.querySelector('.ac'); s.style.strokeDasharray = '1 1'; s.style.strokeDashoffset = 1 - eo(lin(t, a1, a1 + .9)); k.style.strokeDasharray = '1 1'; k.style.strokeDashoffset = 1 - eo(lin(t, a2, a2 + .9));
      e.querySelectorAll('.ts').forEach(x => x.style.opacity = lin(t, a1 + .6, a1 + .9)); e.querySelectorAll('.tc').forEach(x => x.style.opacity = lin(t, a2 + .6, a2 + .9));
      S_(e, { o: win(t, c(id, 'trick') - .2, E, .25), x: 1120, y: 230, s: 1 }) });
  ev(c(id, 'sin'), 'draw'); ev(c(id, 'cos'), 'draw2');
  over(`<div class="card"><div class="h2 g">sin⁻¹ : [−π/2, π/2]</div><div class="h2 y" style="margin-top:14px">cos⁻¹ : [0, π]</div></div>`, c(id, 'sin'), E, 110, 520, 'pop');
  over(`<div class="stamp r" style="font-size:70px">RANGE KE BAHAR = GALAT ✗</div>`, c(id, 'bahar'), E, 110, 820, 'buzz', { shake: 1 });
}
// ---------------- m10 Matrices + Determinants
{ const id = 'm10', E = se(id) + .2;
  chHead(ss(id), 'MATRICES + DETERMINANTS', '10 MARKS', E);
  topics(id, [['Transpose', 'transpose'], ['Symmetric · Skew symmetric', 'symmetric'], ['→ MCQ mein', 'mcq', 1, 'pk']], c(id, 'par') - .1, 110, 250);
  const ST = [['1  adj A nikalo', 'adjoint'], ['2  ÷ |A|  →  A⁻¹', 'divide'], ['3  X = A⁻¹B', 'x']];
  ST.forEach(([s, w], i) => over(`<div class="chip y" style="font-size:42px">${s}</div>`, c(id, w), c(id, 'trick') - .1, 110, 250 + i * 120, 'step'));
  over(`<div class="h2" style="font-size:50px">Asli marks: <span class="y">A⁻¹</span></div>`, c(id, 'asli'), c(id, 'trick') - .1, 1060, 250, 'pop');
  crops([['q24_32', '2024 · Q32', '', c(id, 'paanchon')], ['q26_33', '2026 · Q33', 'pk', c(id, 'paanchon') + .35]], c(id, 'trick') - .1, 1020, 380, 820, 300);
  // A x A^-1 = I check
  const M = (rows, col, cls) => `<div style="display:inline-grid;grid-template-columns:repeat(3,74px);gap:6px 6px;padding:10px 18px;border-left:5px solid ${col};border-right:5px solid ${col};border-radius:14px;font:800 40px/60px P;color:#fff;text-align:center" class="${cls}">${rows.flat().map(v => `<div>${v}</div>`).join('')}</div>`;
  const I0 = c(id, 'trick');
  item(`<div class="L" style="display:flex;align-items:center;gap:28px">${M([[1, -2, 0], [2, -1, -1], [0, -2, 1]], '#5cc8ff', 'mA')}<span class="big" style="font-size:80px">×</span>${M([['−3', '2', '2'], ['−2', '1', '1'], ['−4', '2', '3']], '#ffd23f', 'mB')}<span class="big" style="font-size:80px">=</span>${M([[1, 0, 0], [0, 1, 0], [0, 0, 1]], '#3ee07a', 'mI')}</div>`,
    (e, t) => { const k = lin(t, c(id, 'identity') - .2, c(id, 'identity') + .3); e.querySelector('.mI').style.opacity = k; e.querySelector('.mI').style.transform = `scale(${pop(t, c(id, 'identity') - .2, .4)})`; e.querySelector('.mI').style.color = '#3ee07a';
      S_(e, { o: win(t, c(id, 'a', 3) - .2, E, .25), x: 110, y: 470, s: 1 }) });
  ev(c(id, 'identity') - .2, 'success');
  over(`<div class="chip g" style="font-size:42px">✓ Identity aaya = A⁻¹ sahi</div>`, c(id, 'sahi'), E, 110, 760, 'chip');
  over(`<div class="stamp y" style="font-size:66px">30 SEC → 5 MARKS SAFE</div>`, c(id, 'thirty'), E, 1060, 760, 'stamp', { r: -3, punch: 1 });
}
// ---------------- m11 Continuity & Diff (Manim CD clip from "repeat")
{ const id = 'm11', E = se(id) + .2, R = c(id, 'repeat');
  chHead(ss(id), 'CONTINUITY & DIFFERENTIABILITY', '7–9 MARKS', R - .1);
  topics(id, [['Continuity check', 'continuity', 2], ['Implicit', 'implicit'], ['Parametric', 'parametric'], ['Logarithmic', 'logarithmic'], ['2nd derivative "prove that"', 'second', 1, 'y']], R - .1, 110, 240);
  clip('cd', 324, R, E, 1.0);
  crops([['q24_27', '2024 · 3 MARKS', '', c(id, 'twenty', 1)], ['q25_32', '2025 · 5 MARKS', 'pk', c(id, 'twenty', 3)]], c(id, 'trick') + .2, 1120, 260, 760, 230);
  over(`<div class="stamp g" style="font-size:72px">SAME SAWAAL</div>`, c(id, 'five', 1), c(id, 'trick') + .2, 1300, 760, 'stamp', { r: -5, punch: 1 });
  trick(`x = sin A, y = sin B rakho → <span class="y">3 line mein khatam</span>`, c(id, 'trick'), E, 1120, 780, 740);
}
// ---------------- m12 AOD
{ const id = 'm12', E = se(id) + .2, T = c(id, 'trick');
  chHead(ss(id), 'APPLICATION OF DERIVATIVES', '2025: 15 MARKS', T - .1);
  topics(id, [['Rate of change', 'rate'], ['Increasing · Decreasing', 'increasing'], ['Maxima · Minima', 'maxima', 1, 'y']], T - .1, 110, 250);
  over(`<div class="h2" style="font-size:50px">Case study <span class="y">har paper mein</span></div>`, c(id, 'repeat'), T - .1, 1000, 250, 'pop');
  const CS = [['🛢️ Tank', '2023', 'rate', 'tank'], ['📷 Camera', '2024', 'rate', 'camera'], ['☀️ Solar panel', '2025', 'max', 'solar'], ['🛵 Delivery company', '2026', 'max', 'delivery'], ['🌊 River WQI', 'SQP', 'max', 'delivery']];
  CS.forEach(([s, y, k, w], i) => over(`<div class="card" style="width:820px;display:flex;justify-content:space-between;padding:16px 28px"><span class="h2" style="font-size:38px">${s}</span><span class="h2 ${k === 'rate' ? 'c' : 'y'}" style="font-size:34px">${y} · ${k === 'rate' ? 'rate of change' : 'max / min'}</span></div>`, i < 4 ? c(id, w) : c(id, w) + .35, T - .1, 1000, 350 + i * 108, 'card'));
  clip('aod', 357, T - 1.2, E, 1.25);
}
// ---------------- m13 Integrals
{ const id = 'm13', E = se(id) + .2, T = c(id, 'trick');
  chHead(ss(id), 'INTEGRALS', '5–11 MARKS', T - .1);
  topics(id, [['Partial fractions', 'partial'], ['By parts', 'by'], ['Definite integral properties', 'definite']], c(id, 'repeat') - .1, 110, 250);
  over(`<div class="card"><span class="h2" style="font-size:52px">∫ x² / (x²+a²)(x²+b²) dx</span></div>`, c(id, 'repeat'), T - .1, 110, 280, 'pop');
  crops([['q24_28', '2024 · a²=4, b²=9', '', c(id, 'twenty', 1)], ['q26_27b', '2026 · a²=9, b²=16', 'pk', c(id, 'twenty', 3)]], T - .1, 1000, 260, 860, 300);
  over(`<div class="stamp g" style="font-size:80px">SAME SAWAAL</div>`, c(id, 'same'), T - .1, 300, 620, 'stamp', { r: -5, punch: 1, shake: 1 });
  clip('int', 426, T, E, 1.3);
}
// ---------------- m14 Application of Integrals
{ const id = 'm14', E = se(id) + .2, CL = c(id, 'integration');
  chHead(ss(id), 'APPLICATION OF INTEGRALS', '4–5 MARKS', CL - .1);
  clip('area', 297, CL, E, .95);
  [['2023 · parabola + line', 'parabola'], ['2024 · ellipse', 'ellipse'], ['2026 · circle', 'circle'], ['2025 · mod function', 'mod']].forEach(([s, w], i) => over(`<div class="chip" style="font-size:32px">${s}</div>`, c(id, w), c(id, 'trick') - .1, 1240, 330 + i * 96, 'chip'));
  trick(`Pehle <span class="y">graph banao + shade karo</span>. Graph ke bhi marks!`, c(id, 'trick'), E, 1240, 760, 640);
}
// ---------------- m15 Differential Equations (doors)
{ const id = 'm15', E = se(id) + .2, T = c(id, 'trick');
  chHead(ss(id), 'DIFFERENTIAL EQUATIONS', '2–5 MARKS', E);
  topics(id, [['Order · Degree → MCQ', 'order'], ['3-mark particular solution', 'particular', 1, 'y']], T - .1, 110, 250);
  [['2023', c(id, 'twenty', 1)], ['2024', c(id, 'twenty', 3)], ['2026', c(id, 'twenty', 5)], ['SQP', c(id, 'sample')]].forEach(([y, a], i) => over(`<div class="chip g" style="font-size:34px">${y} ✓</div>`, a, T - .1, 110 + i * 210, 470, 'tick'));
  const DR = [['LINEAR', 'linear', '#ffd23f'], ['HOMOGENEOUS', 'homogeneous', '#5cc8ff'], ['SEPARABLE', 'variable', '#ff6fae']];
  DR.forEach(([s, w, col], i) => item(`<div class="L" style="width:380px;height:470px;border-radius:24px 24px 8px 8px;border:5px solid ${col};background:linear-gradient(180deg,${col}22,rgba(8,20,48,.9));box-shadow:0 0 34px ${col}55"><div style="position:absolute;top:30px;width:100%;text-align:center;font:400 46px A;color:${col}">${s}</div><div class="knob" style="position:absolute;right:30px;top:240px;width:30px;height:30px;border-radius:50%;background:${col}"></div><div class="glow" style="position:absolute;inset:0;border-radius:20px;background:${col};opacity:0"></div></div>`,
    (e, t) => { const lit = i === 0 && t > c(id, 'integrating') - .2; e.querySelector('.glow').style.opacity = lit ? .25 + .15 * Math.sin(t * 8) : 0;
      S_(e, { o: win(t, c(id, w), E, .25), x: 760 + i * 400, y: 340, s: pop(t, c(id, w), .35) * (lit ? 1.06 : 1) }) }));
  DR.forEach(d => ev(c(id, d[1]), 'door'));
  over(`<div class="card" style="border-color:var(--y)"><span class="h2" style="font-size:46px">dy/dx + P·y = Q &nbsp;→&nbsp; <span class="y">I.F. = e<sup>∫P dx</sup></span></span></div>`, c(id, 'dy'), E, 760, 850, 'trick');
  over(`<div class="stamp g" style="font-size:66px">TYPE SAHI = AADHA SAWAAL ✓</div>`, c(id, 'type', 2), E, 110, 640, 'stamp', { r: -3, punch: 1 });
}
// ---------------- m16 Vectors (r3f)
{ const id = 'm16', E = se(id) + .2, T = c(id, 'trick');
  chHead(ss(id), 'VECTORS', '6–7 MARKS', T - .1);
  topics(id, [['Angle', 'angle'], ['Projection', 'projection'], ['Unit vector', 'unit'], ['Parallelogram area', 'parallelogram', 1, 'y']], c(id, 'repeat') - .1, 110, 250);
  crops([['q25_23', '2025 · Q23', '', c(id, 'twenty', 1)], ['q26_24', '2026 · Q24', 'pk', c(id, 'twenty', 3)]], T - .1, 900, 260, 960, 300);
  clip('vec', 285, T - .3, E, 1.0);
  over(`<div class="card"><span class="h2" style="font-size:46px">Sides do: Area = <span class="c">|a × b|</span></span></div>`, c(id, 'sides'), E, 1160, 640, 'pop');
  over(`<div class="card" style="border-color:var(--y)"><span class="h2" style="font-size:46px">Diagonals do: Area = <span class="y">½ |d₁ × d₂|</span></span></div>`, c(id, 'diagonals', 2), E, 1080, 800, 'trick');
  over(`<div class="stamp r" style="font-size:60px">½ BHOOLNA MAT!</div>`, c(id, 'half'), E, 1260, 160, 'buzz', { r: 4, shake: 1 });
}
// ---------------- m17 3D (r3f)
{ const id = 'm17', E = se(id) + .2, T = c(id, 'trick');
  chHead(ss(id), '3D GEOMETRY', '5 MARKS PAKKA', T - .8);
  topics(id, [['Image of a point in a line', 'image', 1, 'y'], ['Parallel / skew lines + distance', 'parallel']], T - .8, 110, 250, 110);
  crops([['q24_35', '2024 · image of P', '', c(id, 'twenty', 1)], ['q25_34', '2025 · image of A', 'pk', c(id, 'twenty', 3)]], T - .8, 900, 250, 960, 290);
  [['2023 · distance', c(id, 'twenty', 5)], ['2026 · parallel?', c(id, 'twenty', 7)]].forEach(([s, a], i) => over(`<div class="chip g" style="font-size:34px">${s} ✓</div>`, a, T - .8, 110 + i * 380, 520, 'tick'));
  clip('img', 300, T - 1.6, E, 1.0);
  over(`<div class="card" style="border-color:var(--y)"><span class="h2" style="font-size:42px">Pehle <span class="y">foot M</span> → M = midpoint of A, A′</span></div>`, c(id, 'foot'), E, 110, 880, 'trick');
}
// ---------------- m18 LPP
{ const id = 'm18', E = se(id) + .2, G = c(id, 'graph');
  chHead(ss(id), 'LINEAR PROGRAMMING', '5 MARKS · SCORING', G - .1);
  clip('lpp', 323, G, E, 1.05);
  over(`<div class="chip g" style="font-size:34px">2023 · 2024 · 2025 · 2026 · SQP ✓</div>`, c(id, 'paanchon'), c(id, 'trick') - .1, 1180, 880, 'tick');
  over(`<div class="stamp r" style="font-size:52px">UNBOUNDED? EXTRA LINE LIKHO</div>`, c(id, 'unbounded'), E, 1020, 930, 'buzz', { r: -2 });
}
// ---------------- m19 Probability (tree)
{ const id = 'm19', E = se(id) + .2, T = c(id, 'trick');
  chHead(ss(id), 'PROBABILITY', '8 MARKS', E);
  const SC = [['✈️ Turbulence', '2024', 'turbulence'], ['🏦 Bank loan', '2025', 'bank'], ['🎒 Do bag', '2026', 'do', 1], ['⌚ Smartwatch', 'SQP', 'smartwatch']];
  SC.forEach(([s, y, w, n], i) => over(`<div class="chip ${i % 2 ? 'pk' : ''}" style="font-size:34px">${s} · ${y}</div>`, c(id, w, n || 1) + (w === 'do' ? 0 : 0), T - .1, 110, 250 + i * 100, 'chip'));
  over(`<div class="stamp g" style="font-size:66px">SCENE NAYA, SAWAAL SAME</div>`, c(id, 'sawaal', 2), T - .1, 110, 680, 'stamp', { r: -3, punch: 1 });
  [['Distribution + mean', 'distribution']].forEach(([s, w]) => over(`<div class="chip y" style="font-size:34px">${s} · 2023 · 2025 · 2026</div>`, c(id, w), T - .1, 110, 860, 'chip'));
  // tree diagram
  item(`<svg class="L" width="980" height="720" viewBox="0 0 980 720"><g stroke-width="7" fill="none" stroke-linecap="round">
    <path class="b1" pathLength="1" d="M90 360 L380 160" stroke="#5cc8ff"/><path class="b2" pathLength="1" d="M90 360 L380 560" stroke="#ff6fae"/>
    <path class="b3" pathLength="1" d="M440 160 L760 80" stroke="#3ee07a"/><path class="b4" pathLength="1" d="M440 160 L760 240" stroke="rgba(255,255,255,.35)"/>
    <path class="b5" pathLength="1" d="M440 560 L760 480" stroke="#3ee07a"/><path class="b6" pathLength="1" d="M440 560 L760 640" stroke="rgba(255,255,255,.35)"/></g>
    <g font-family="P" font-weight="800" font-size="34" fill="#fff"><text x="20" y="372" class="n0">●</text><text x="390" y="172" class="n1">Bag I</text><text x="390" y="572" class="n2">Bag II</text><text x="770" y="92" class="n3" fill="#3ee07a">Red</text><text x="770" y="252" class="n4">White</text><text x="770" y="492" class="n5" fill="#3ee07a">Red</text><text x="770" y="652" class="n6">White</text>
    <text x="170" y="240" fill="#5cc8ff" class="p1">1/3</text><text x="170" y="510" fill="#ff6fae" class="p2">2/3</text><text x="560" y="105" fill="#3ee07a" class="p3">3/7</text><text x="560" y="505" fill="#3ee07a" class="p5">8/14</text></g></svg>`,
    (e, t) => { const a = c(id, 'tree'); for (let k = 1; k <= 6; k++) { const p = e.querySelector('.b' + k); const st = a + (k <= 2 ? 0 : .5) + (k % 2 ? 0 : .1); p.style.strokeDasharray = '1 1'; p.style.strokeDashoffset = 1 - eo(lin(t, st, st + .5)) }
      e.querySelectorAll('text').forEach((x, i) => x.style.opacity = lin(t, a + .3 + i * .05, a + .6 + i * .05));
      const hl = t > c(id, 'tree', 2); ['.b1', '.b3'].forEach(s => e.querySelector(s).style.filter = hl ? 'drop-shadow(0 0 14px #ffd23f)' : 'none');
      S_(e, { o: win(t, a - .2, E, .25), x: 900, y: 230, s: 1 }) });
  ev(c(id, 'tree'), 'draw'); ev(c(id, 'tree') + .5, 'draw2');
  over(`<div class="card" style="border-color:var(--y)"><span class="h2" style="font-size:42px">P(Red) = <span class="c">⅓·³⁄₇</span> + <span class="pk">⅔·⁸⁄₁₄</span> = <span class="y">11/21</span></span></div>`, c(id, 'tree', 2), E, 960, 900, 'trick');
}
// ---------------- m20 exam tips
{ const id = 'm20', E = se(id) + .2;
  el(`<div class="ttl">EXAM HALL <span class="y">TIPS</span></div>`, ss(id), E, 110, 120, { slide: -200, nopop: 1 });
  const TP = [['1', 'Har step likho', 'Marks steps ke hain, answer ke nahi. Galat answer pe bhi aadhe marks.', 'pehla', '#3ee07a'], ['2', 'OR: dono padho', '30 second mein decide karo, phir badlo mat.', 'doosra', '#5cc8ff'], ['3', 'Last 15 min → Section A', '20 MCQ + assertion-reason dobara check.', 'teesra', '#ffd23f']];
  TP.forEach(([n, h, p, w, col], i) => el(`<div class="card" style="width:540px;height:560px;border-color:${col};box-shadow:0 0 40px ${col}44"><div style="font:400 150px/1 A;color:${col}">${n}</div><div class="h2" style="white-space:normal;font-size:50px;margin-top:20px">${h}</div><div class="sub" style="white-space:normal;margin-top:24px;font-size:34px;line-height:1.35">${p}</div></div>`, c(id, w), E, 110 + i * 590, 300, { snd: 'card', dy: 200 }));
  // ticking clock on tip 3
  item(`<svg class="L" width="160" height="160" viewBox="-80 -80 160 160"><circle r="70" fill="#0d1d44" stroke="#ffd23f" stroke-width="6"/><line class="hand" x1="0" y1="0" x2="0" y2="-52" stroke="#fff" stroke-width="7" stroke-linecap="round"/></svg>`,
    (e, t) => { e.querySelector('.hand').setAttribute('transform', `rotate(${(t * 140) % 360})`); S_(e, { o: win(t, c(id, 'fifteen'), E, .25), x: 1620, y: 320, s: pop(t, c(id, 'fifteen')) }) });
  ev(c(id, 'fifteen'), 'tick2');
}
// ---------------- outro
{ const a = ss('m21'), E = END - .1;
  el(`<div class="stamp y" style="font-size:200px">80/80</div>`, c('m21', 'eighty'), E, 1300, 380, { cx: 1, cy: 1, r: -6, snd: 'stamp2', punch: 1 });
  item(`<img class="L" src="assets/site/cover.jpg" style="width:360px;border-radius:14px;box-shadow:0 0 0 4px #ffd23f,0 0 50px rgba(255,210,63,.4)">`, (e, t) => S_(e, { o: win(t, c('m21', 'crash'), E, .25), x: 1120, y: 560 + (1 - eo(lin(t, c('m21', 'crash'), c('m21', 'crash') + .5))) * 500, r: -3, s: .85 })); ev(c('m21', 'crash'), 'whoosh');
  el(`<div class="chip y" style="font-size:40px">🔗 Link description mein</div>`, c('m21', 'link'), E, 1500, 760, { snd: 'chip' });
  el(`<div class="chip pk" style="font-size:40px">📤 Maths wale doston ko bhejo</div>`, c('m21', 'share'), E, 1450, 880, { snd: 'chip' });
}
// ---------------- camera + render loop
const camAt = t => { let s = 1, x = 0, y = 0;
  for (const a of PUNCH) { const q = lin(t, a, a + .5); if (q > 0 && q < 1) s += .045 * Math.sin(q * Math.PI) }
  for (const a of SHAKE) { const q = lin(t, a, a + .35); if (q > 0 && q < 1) { x += Math.sin(t * 91) * 10 * (1 - q); y += Math.cos(t * 73) * 8 * (1 - q) } }
  s += .008 * Math.sin(t * .6); return `translate(${x}px,${y}px) scale(${s})` };
await document.fonts.ready;
await Promise.all([...document.querySelectorAll('img')].map(i => i.complete ? 0 : new Promise(r => { i.onload = r; i.onerror = r })));
for (const it of items) { const e = it.e; const d = e.style.display; e.style.display = ''; e._w = e.offsetWidth || e.getBoundingClientRect().width; e._h = e.offsetHeight || e.getBoundingClientRect().height; e.style.display = d }
window.renderAt = async t => {
  for (const it of items) it.upd(it.e, t);
  document.getElementById('cam').style.transform = camAt(t);
  document.getElementById('grid').style.transform = `translate(${(t * 9) % 90}px,${(t * 14) % 90}px)`;
  for (const [d, x, y, sp] of syms) d.style.transform = `translate(${x + Math.sin(t * sp + x) * 40}px,${y + Math.cos(t * sp * .8 + y) * 30}px) rotate(${Math.sin(t * sp) * 8}deg)`;
  document.getElementById('wipe').style.opacity = lin(t, END - .6, END - .05);
  const need = [...document.querySelectorAll('canvas.clip')].filter(cv => cv.style.display !== 'none');
  await new Promise(r => setTimeout(r, need.length ? 30 : 0));
  for (const it of items) if (it.e.tagName === 'CANVAS' && it.e.style.display !== 'none') it.upd(it.e, t);
};
window.END = END; window.MISS = MISS; await renderAt(0); window.READY = true;

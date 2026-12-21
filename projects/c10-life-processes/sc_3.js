// ===== s14 tail: glucose in blood, needs O2 =====
{ const a = CP1 - .3, E = LV[1].a - .1, G = c('s14', 'glucose'), OX = c('s14', 'oxygen');
  svgEl(`<svg width="1400" height="520" viewBox="0 0 1400 520"><path d="M0 300 C 300 220 600 380 900 300 C 1100 250 1250 300 1400 280" fill="none" stroke="#ff5a6e" stroke-width="120" opacity=".3" stroke-linecap="round"/>
    ${[...Array(8)].map(() => `<ellipse rx="26" ry="16" fill="url(#rbc)"/>`).join('')}<g class="g">${GLU(60)}</g><g class="o">${O2C(56)}</g></svg>`, a, E, 260, 300, {
    upd: (e, t) => { [...e.querySelectorAll('ellipse')].forEach((p, i) => { const x = ((t * 120 + i * 180) % 1400); p.setAttribute('cx', x); p.setAttribute('cy', 300 + Math.sin(x / 200 + i) * 40) });
      e.querySelector('.g').setAttribute('transform', `translate(${500 + Math.sin(t * 2) * 20},${290 + Math.sin(t * 3) * 10}) scale(${t < G ? 0 : pop(t, G, .4)})`);
      const q = eo(lin(t, OX, OX + .8)); e.querySelector('.o').setAttribute('transform', `translate(${mix(1500, 820, q)},${mix(40, 160, q)}) scale(${t < OX ? 0 : 1})`) } });
  ev(G, 'pop'); ev(OX, 'whoosh');
  el(`<div class="h2" style="font-size:58px">Glucose khoon mein... par <span class="y">energy nahi</span></div>`, c('s14', 'par'), E, 960, 180, { cx: 1, snd: 'chip' });
  el(`<div class="chip" style="font-size:48px">chahiye: <span class="c">OXYGEN</span></div>`, OX, E, 960, 860, { cx: 1, snd: 'chip2' });
}
// ===== LEVEL 2: s15 glucose -> pyruvate =====
{ const A = LV[1].a + 2.2, E = nx('s15'), GL = c('s15', 'glucose'), TT = c('s15', 'toot'), SIX = c('s15', 'six'), TH = c('s15', 'three');
  el(`<div class="chip" style="font-size:42px">Pehla step: <span class="c">har jagah same</span></div>`, c('s15', 'pehla'), E, 960, 200, { cx: 1, snd: 'chip' });
  el(`<div style="width:1400px;height:560px;border-radius:60px;border:5px dashed rgba(63,240,255,.45);background:rgba(63,240,255,.05)"></div>`, c('s15', 'cytoplasm') - .1, E, 260, 330, { nopop: 1 });
  el(`<div class="tag c" style="font-size:40px">CYTOPLASM</div>`, c('s15', 'cytoplasm'), E, 300, 300, { snd: 'chip2' });
  const BEAD = i => `<g class="b${i}"><circle r="44" fill="${i < 3 ? '#ffd23f' : '#ffb14d'}" stroke="#fff3c4" stroke-width="5"/><text y="14" text-anchor="middle" font-family="A" font-size="40" fill="#5a3a00">C</text></g>`;
  svgEl(`<svg width="1300" height="460" viewBox="-650 -230 1300 460"><line class="bond" x1="-275" y1="0" x2="275" y2="0" stroke="#fff3c4" stroke-width="8"/>${[...Array(6)].map((_, i) => BEAD(i)).join('')}<g class="cut"><path d="M0 -120 L0 120" stroke="#ff5a6e" stroke-width="8" stroke-dasharray="16 12"/></g></svg>`, GL, E, 310, 380, {
    upd: (e, t) => { const sp = eio(lin(t, TT, TT + .9)); for (let i = 0; i < 6; i++) { const k = t < GL + i * .08 ? 0 : pop(t, GL + i * .08, .3); const side = i < 3 ? -1 : 1; e.querySelector('.b' + i).setAttribute('transform', `translate(${-275 + i * 110 + side * sp * 130},${0}) scale(${k})`) }
      const bd = e.querySelector('.bond'); bd.setAttribute('stroke-dasharray', sp > .05 ? `${275 - 0} ${sp * 260} 400` : 'none'); bd.setAttribute('x1', -275 - sp * 130); bd.setAttribute('x2', 275 + sp * 130);
      e.querySelector('.cut').style.opacity = t > TT - .3 && t < TT + .4 ? 1 : 0 } });
  for (let i = 0; i < 6; i++) ev(GL + i * .08, i % 2 ? 'bead2' : 'bead'); ev(TT, 'split');
  el(`<div class="chip y" style="font-size:44px">GLUCOSE · 6C</div>`, SIX, TT, 960, 790, { cx: 1, snd: 'chip' });
  el(`<div class="chip o" style="font-size:44px">PYRUVATE · 3C</div>`, c('s15', 'pyruvate'), E, 560, 790, { cx: 1, snd: 'chip' });
  el(`<div class="chip o" style="font-size:44px">PYRUVATE · 3C</div>`, TH, E, 1360, 790, { cx: 1, snd: 'chip2' });
  trick('6 ka aadha 3', c('s15', 'trick'), E, 960, 920);
}
// ===== s16 three roads + ATP =====
{ const A = ss('s16'), AT = c('s16', 'a', 1) - .1, E = nx('s16');
  const YE = c('s16', 'yeast', 1), MU = c('s16', 'muscles'), MI = c('s16', 'mitochondria', 1), LA = c('s16', 'lactic', 1), CR = c('s16', 'cramps');
  const R = [`M300 540 C 520 540 560 260 820 260 L 1180 260`, `M300 540 L 1180 540`, `M300 540 C 520 540 560 820 820 820 L 1180 820`];
  const RC = ['#b18cff', '#ff6fae', '#3ee07a'];
  svgEl(`<svg width="1920" height="1080" viewBox="0 0 1920 1080">${R.map((d, i) => `<path class="d" data-t="${[YE, MU, MI][i] - .1}" data-dur=".8" d="${d}" fill="none" stroke="${RC[i]}" stroke-width="14" stroke-linecap="round" filter="url(#gl)"/>`).join('')}
    <g transform="translate(250,540)"><circle r="70" fill="#0a1734" stroke="#ffb14d" stroke-width="7"/><text y="-8" text-anchor="middle" font-family="A" font-size="34" fill="#ffb14d">PYRUVATE</text><text y="30" text-anchor="middle" font-family="A" font-size="30" fill="#fff">3C</text></g>
    ${R.map((d, i) => `<circle class="bl${i}" r="16" fill="${RC[i]}"/>`).join('')}
    <g class="burst" transform="translate(1310,820)">${[...Array(12)].map((_, i) => `<line x1="0" y1="0" x2="${Math.cos(i * .5236) * 110}" y2="${Math.sin(i * .5236) * 110}" stroke="#3ee07a" stroke-width="8" stroke-linecap="round"/>`).join('')}</g></svg>`, A, AT, 0, 0, {
    upd: (e, t) => { R.forEach((d, i) => { const a = [YE, MU, MI][i] + .4; const q = ((t - a) * .5) % 1; const p = e.querySelector('.bl' + i); if (!e['_f' + i]) e['_f' + i] = pathOf(d); const [x, y] = e['_f' + i](q); p.setAttribute('cx', x); p.setAttribute('cy', y); p.style.opacity = t > a ? 1 : 0 });
      const b = e.querySelector('.burst'); const k = t > c('s16', 'zyada') ? .6 + .4 * Math.sin(t * 8) : 0; b.setAttribute('transform', `translate(1310,820) scale(${k})`); b.style.opacity = k ? 1 : 0 } });
  const card = (h, sub, a, y, col) => el(`<div class="card" style="width:620px;padding:16px 26px;border-color:${col}"><div class="h2" style="font-size:40px">${h}</div><div class="sub" style="font-size:32px;white-space:normal">${sub}</div></div>`, a, AT, 1200, y, { snd: 'card', slide: 150 });
  el(`<div class="chip v" style="font-size:32px">Oxygen NAHI · Yeast</div>`, YE, AT, 450, 300, { snd: 'chip' });
  card('<span class="v">Ethanol + CO₂</span>', 'anaerobic', c('s16', 'ethanol', 1), 190, '#b18cff');
  el(`<div class="chip pk" style="font-size:32px">O₂ KAM · Muscles</div>`, MU, AT, 520, 460, { snd: 'chip' });
  card('<span class="pk">Lactic acid</span>', 'fast run ke baad → <span class="pk">CRAMPS</span>', LA, 470, '#ff6fae'); ev(CR, 'cramp'); SHAKE.push(CR);
  el(`<div class="chip g" style="font-size:32px">O₂ HAI · Mitochondria</div>`, MI, AT, 450, 760, { snd: 'chip' });
  card('<span class="g">CO₂ + H₂O + MAX energy</span>', 'aerobic', c('s16', 'paani'), 750, '#3ee07a');
  el(`<div class="stamp g" style="font-size:64px">HIGHKEY OP</div>`, c('s16', 'highkey'), AT, 1490, 980, { cx: 1, cy: 1, r: -5, snd: 'stamp2', punch: 1 });
  // ATP wallet
  const CA = c('s16', 'cash'), JA = c('s16', 'jahan'), TK = c('s16', 'trick');
  el(`<div class="ttl" style="font-size:96px">ENERGY = <span class="y">ATP</span></div>`, AT, E, 960, 150, { cx: 1, snd: 'bigpop', punch: 1 });
  svgEl(`<svg width="520" height="420" viewBox="-260 -210 520 420"><rect x="-200" y="-60" width="400" height="240" rx="40" fill="#5a3a1a" stroke="#ffd23f" stroke-width="7"/><rect x="-200" y="-60" width="400" height="70" rx="30" fill="#7a4f22" stroke="#ffd23f" stroke-width="7"/><text y="120" text-anchor="middle" font-family="A" font-size="56" fill="#ffd23f">CELL WALLET</text>
    ${[...Array(7)].map(() => `<g class="cn"><circle r="34" fill="#ffd23f" stroke="#fff3c4" stroke-width="4"/><text y="10" text-anchor="middle" font-family="A" font-size="26" fill="#7a5a00">ATP</text></g>`).join('')}</svg>`, AT + .3, E, 270, 330, {
    upd: (e, t) => [...e.querySelectorAll('.cn')].forEach((g, i) => { const a = AT + .5 + i * .22, q = eo(lin(t, a, a + .5)); const out = eio(lin(t, JA + i * .12, JA + i * .12 + .9)); g.setAttribute('transform', `translate(${-120 + i * 40 + out * (900 + i * 20)},${mix(-260, -20, q) - out * 120 + Math.sin(out * Math.PI) * -80})`); g.style.opacity = t < a ? 0 : 1 - lin(out, .85, 1) }) });
  for (let i = 0; i < 7; i++) ev(AT + .5 + i * .22, 'coin');
  el(`<div class="chip y" style="font-size:46px">ATP = cell ka <span class="y">CASH</span></div>`, CA, E, 1100, 380, { snd: 'chip' });
  svgEl(`<svg width="300" height="300" viewBox="-150 -150 300 300"><path d="M-90 60 C -120 -40 -40 -110 20 -80 C 80 -110 130 -20 100 50 C 70 110 -60 120 -90 60Z" fill="#ff6fae" opacity=".8" stroke="#ffd0e3" stroke-width="5"/><text y="18" text-anchor="middle" font-family="A" font-size="46" fill="#4a0a2a">MUSCLE</text></svg>`, JA, E, 1300, 470, { snd: 'pop', zoom: t => 1 + (t > JA + .6 ? .05 * Math.sin(t * 10) : 0) });
  el(`<div class="sub" style="font-size:40px">Jahan kaam, wahan <span class="y">ATP kharch</span></div>`, JA + .3, E, 1000, 800, { snd: 'chip2' }); ev(JA + .2, 'spend');
  trick('Yeast → Ethanol · Muscle → Lactic · Mitochondria → MAX', TK, E, 960, 920, { s: .86 });
}
// ===== s17-s18 SAANS KA SAFAR =====
var RESP = (T) => { const d = (k, dur = .7) => T ? `class="d" data-t="${T[k]}" data-dur="${dur}"` : ''; return `
  <path d="M330 30 C 220 40 200 160 230 240" fill="none" stroke="rgba(63,240,255,.3)" stroke-width="4"/>
  <path ${d('nose')} d="M300 110 C 260 130 250 160 290 170 M300 140 C 340 130 380 150 370 200 C 365 230 352 250 352 270" fill="none" stroke="#5cc8ff" stroke-width="10" stroke-linecap="round"/>
  <path ${d('lar', .4)} d="M330 270 H 374 V 320 H 330 Z" fill="rgba(177,140,255,.3)" stroke="#b18cff" stroke-width="5"/>
  <path ${d('tra', .6)} d="M352 320 V 520" fill="none" stroke="#3ff0ff" stroke-width="26" stroke-linecap="round" opacity=".8"/>
  <g class="rings">${[...Array(8)].map((_, i) => `<path d="M336 ${336 + i * 22} Q352 ${330 + i * 22} 368 ${336 + i * 22}" stroke="#fff" stroke-width="5" fill="none"/>`).join('')}</g>
  <path ${d('bro', .6)} d="M352 520 C 330 560 290 580 250 600 M352 520 C 374 560 414 580 454 600" fill="none" stroke="#3ff0ff" stroke-width="18" stroke-linecap="round"/>
  <path ${d('lng', .9)} d="M330 430 C 230 400 150 520 150 680 C 150 800 300 830 330 760 Z M374 430 C 474 400 554 520 554 680 C 554 800 404 830 374 760 Z" fill="rgba(63,240,255,.08)" stroke="#5cc8ff" stroke-width="6"/>
  <path ${d('brl', .9)} d="M250 600 L 210 650 M250 600 L 260 680 M210 650 L 190 700 M210 650 L 230 720 M260 680 L 250 740 M260 680 L 290 730 M454 600 L 494 650 M454 600 L 444 680 M494 650 L 514 700 M494 650 L 474 720 M444 680 L 454 740 M444 680 L 414 730" fill="none" stroke="#3ff0ff" stroke-width="7" stroke-linecap="round"/>
  <g class="alv">${[[190, 700], [230, 720], [250, 740], [290, 730], [514, 700], [474, 720], [454, 740], [414, 730]].map(([x, y]) => `<circle cx="${x}" cy="${y}" r="13" fill="rgba(255,111,174,.6)" stroke="#ff9bc6" stroke-width="3"/>`).join('')}</g>` };
{ const A = ss('s17'), E = c('s18', 'saare') - .1;
  const T0 = c('s17', 'naak'), PH = c('s17', 'pharynx'), LR = c('s17', 'larynx'), TR = c('s17', 'trachea', 1), RG = c('s17', 'rings'), BR = c('s18', 'bronchi'), BL = c('s18', 'bronchioles'), AV = c('s18', 'alveoli', 1);
  const fO = pathOf('M300 120 C 340 130 380 150 370 200 C 365 230 352 250 352 270 L 352 520 C 330 560 290 580 250 600 L 210 650 L 190 700');
  const KQ = [[A, 0], [T0 + .6, 0], [PH + .2, .2], [LR + .2, .28], [TR + .3, .4], [BR, .62], [BL, .8], [AV + .4, 1]];
  const qAt = t => { if (t <= KQ[0][0]) return 0; for (let i = 1; i < KQ.length; i++) if (t < KQ[i][0]) { const [a, qa] = KQ[i - 1], [b, qb] = KQ[i]; return mix(qa, qb, eio(lin(t, a, b))) } return 1 };
  el(`<div class="ttl" style="font-size:72px">EK <span class="c">SAANS</span> KA SAFAR</div>`, A + .1, c('s18', 'saare') - .1, 60, 150, { slide: -200 });
  svgEl(`<svg width="700" height="860" viewBox="0 0 700 860">${RESP(null)}<g class="dust">${[...Array(6)].map(() => `<circle r="7" fill="#8fa3cf"/>`).join('')}</g><g class="ob">${O2C(30)}</g></svg>`, A, E, 80, 230, {
    s: .95, upd: (e, t) => { const q = qAt(t); const [x, y] = fO(q); e.querySelector('.ob').setAttribute('transform', `translate(${x},${y}) scale(${t < c('s17', 'bubble') ? 0 : pop(t, c('s17', 'bubble'), .4) * mix(1, .55, q)})`);
      const B = c('s17', 'baal'); [...e.querySelectorAll('.dust circle')].forEach((d, i) => { const ph = lin(t, B + i * .12, B + i * .12 + .7); d.setAttribute('cx', mix(200, 286, ph) + (ph >= 1 ? Math.sin(t * 9 + i) * 3 : 0)); d.setAttribute('cy', 100 + i * 9 + ph * 20); d.style.opacity = t > B + i * .12 ? 1 - lin(t, B + 2.5, B + 3) : 0 });
      e.querySelector('.rings').style.filter = t > RG ? `drop-shadow(0 0 ${6 + 6 * Math.sin(t * 6)}px #fff)` : '' } });
  ev(c('s17', 'bubble'), 'char');
  el(`<div class="card" style="width:900px;padding:20px 30px;border-color:var(--b)"><div class="h2" style="font-size:46px">NAAK: baal + mucus</div><div class="sub">dhool ruk gayi → <span class="y">SECURITY CHECK</span></div></div>`, c('s17', 'baal'), c('s17', 'phir') - .05, 860, 300, { snd: 'card', slide: 200 }); ev(c('s17', 'security'), 'block');
  [['Pharynx', PH], ['Larynx', LR], ['Trachea (windpipe)', TR]].forEach(([n, a], i) => el(`<div class="chip" style="font-size:44px">${i + 1} · ${n}</div>`, a, BR - .1, 880, 320 + i * 110, { snd: 'chip', slide: 150 }));
  el(`<div class="card" style="width:900px;padding:18px 30px;border-color:#fff"><div class="h2" style="font-size:44px">Cartilage ke <span class="y">RINGS</span></div><div class="sub">taaki nali kabhi <span class="g">pichke nahi</span></div></div>`, RG, BR - .1, 880, 660, { snd: 'card', dy: 60 }); ev(RG + .2, 'ring');
  // s18
  const S18 = ss('s18');
  [['Bronchi', BR, 'b'], ['Bronchioles', BL, 'c'], ['Alveoli = balloons', AV, 'pk']].forEach(([n, a, cl], i) => el(`<div class="chip ${cl}" style="font-size:42px">${n}</div>`, a, c('s18', 'saare') - .1, 880, 320 + i * 110, { snd: 'chip2', slide: 150 }));
  // alveolus zoom
  const OX = c('s18', 'oxygen'), BA = c('s18', 'bahar');
  svgEl(`<svg width="520" height="380" viewBox="-260 -190 520 380"><circle r="150" fill="rgba(255,111,174,.15)" stroke="#ff9bc6" stroke-width="6"/><path d="M-200 -120 C -100 -200 100 -200 200 -120 M-220 0 C -120 60 120 60 220 0 M-200 120 C -100 200 100 200 200 120 M-120 -170 C -170 -40 -170 40 -120 170 M120 -170 C 170 -40 170 40 120 170" fill="none" stroke="#ff5a6e" stroke-width="6" opacity=".8"/>
    ${[...Array(5)].map(() => `<g class="oi"><circle r="16" fill="url(#o2g)"/></g>`).join('')}${[...Array(4)].map(() => `<g class="co"><circle r="15" fill="#6b6f86"/><text y="6" text-anchor="middle" font-family="A" font-size="14" fill="#fff">CO₂</text></g>`).join('')}</svg>`, c('s18', 'charon') - .2, c('s18', 'saare') - .1, 1390, 300, {
    upd: (e, t) => { [...e.querySelectorAll('.oi')].forEach((g, i) => { const ph = ((t - OX) * .7 + i * .2) % 1; g.setAttribute('transform', `translate(${Math.cos(i * 1.3) * mix(40, 200, ph)},${Math.sin(i * 1.3) * mix(40, 160, ph)})`); g.style.opacity = t > OX ? Math.sin(ph * Math.PI) : 0 });
      [...e.querySelectorAll('.co')].forEach((g, i) => { const ph = ((t - BA) * .7 + i * .25) % 1; g.setAttribute('transform', `translate(${Math.cos(i * 1.7 + 2) * mix(200, 40, ph)},${Math.sin(i * 1.7 + 2) * mix(160, 40, ph)})`); g.style.opacity = t > BA ? Math.sin(ph * Math.PI) : 0 }) } });
  el(`<div class="chip r" style="font-size:36px">blood vessels ka jaal</div>`, c('s18', 'jaal'), c('s18', 'saare') - .1, 880, 700, { snd: 'chip' });
  el(`<div class="chip" style="font-size:36px">O₂ → khoon · CO₂ → bahar</div>`, OX, c('s18', 'saare') - .1, 880, 800, { snd: 'chip2' }); ev(OX, 'exchange');
}
// ===== s18 badminton court =====
{ const A = c('s18', 'saare'), E = nx('s18'), BC = c('s18', 'badminton'), EI = c('s18', 'eighty');
  el(`<div class="h2" style="font-size:56px">Saare alveoli khol ke bichha do...</div>`, A, E, 960, 170, { cx: 1, dy: -30 });
  svgEl(`<svg width="1100" height="560" viewBox="0 0 1100 560"><g class="al">${[...Array(60)].map((_, i) => `<circle r="22" fill="rgba(255,111,174,.55)" stroke="#ff9bc6" stroke-width="3"/>`).join('')}</g>
    <g class="ct"><rect x="80" y="60" width="940" height="430" fill="rgba(62,224,122,.18)" stroke="#fff" stroke-width="6"/><line x1="550" y1="60" x2="550" y2="490" stroke="#fff" stroke-width="8"/><line x1="80" y1="95" x2="1020" y2="95" stroke="#fff" stroke-width="4"/><line x1="80" y1="455" x2="1020" y2="455" stroke="#fff" stroke-width="4"/><line x1="410" y1="60" x2="410" y2="490" stroke="#fff" stroke-width="4"/><line x1="690" y1="60" x2="690" y2="490" stroke="#fff" stroke-width="4"/><line x1="80" y1="275" x2="410" y2="275" stroke="#fff" stroke-width="4"/><line x1="690" y1="275" x2="1020" y2="275" stroke="#fff" stroke-width="4"/></g></svg>`, A, E, 410, 280, {
    upd: (e, t) => { const sp = eio(lin(t, A + .3, BC)); [...e.querySelectorAll('.al circle')].forEach((p, i) => { const tx = 110 + (i % 12) * 80, ty = 90 + Math.floor(i / 12) * 85; const th = i * 2.4, r0 = 40 + (i % 7) * 10; p.setAttribute('cx', mix(550 + Math.cos(th) * r0, tx, sp)); p.setAttribute('cy', mix(275 + Math.sin(th) * r0, ty, sp)); p.style.opacity = 1 - .6 * lin(t, BC, BC + .5) });
      e.querySelector('.ct').style.opacity = lin(t, BC, BC + .5) } });
  ev(A + .3, 'spread'); ev(BC, 'court');
  el(`<div class="stamp y" style="font-size:96px">≈ 80 m²</div>`, EI, E, 960, 590, { cx: 1, cy: 1, r: -4, snd: 'stamp', punch: 1 });
  el(`<div class="chip g" style="font-size:46px">lagbhag ek BADMINTON COURT</div>`, BC, E, 960, 890, { cx: 1, snd: 'chip' });
  el(`<div class="sub" style="font-size:40px">isliye exchange itna <span class="g">FAST</span></div>`, c('s18', 'isliye'), E, 960, 990, { cx: 1, snd: 'chip2' });
}
// ===== s19 breathing mechanism + haemoglobin =====
{ const A = ss('s19'), E = nx('s19'), RB = c('s19', 'ribs'), DI = c('s19', 'diaphragm'), CA = c('s19', 'cavity'), HA = c('s19', 'hawa', 1), TH = c('s19', 'thodi'), HB = c('s19', 'haemoglobin'), GH = c('s19', 'ghul');
  el(`<div class="ttl" style="font-size:80px">SAANS ANDAR <span class="c">KAISE?</span></div>`, A, HB - .1, 960, 130, { cx: 1, dy: -40 });
  svgEl(`<svg width="760" height="700" viewBox="-380 -350 760 700"><g class="lungs"><path d="M-20 -240 C -170 -260 -250 -60 -240 120 C -232 220 -60 230 -20 160 Z M20 -240 C 170 -260 250 -60 240 120 C 232 220 60 230 20 160 Z" fill="rgba(63,240,255,.15)" stroke="#5cc8ff" stroke-width="6"/></g>
    <g class="ribs">${[...Array(6)].map((_, i) => `<path class="rb" d="M0 ${-230 + i * 60} C -140 ${-250 + i * 60} -300 ${-180 + i * 60} -310 ${-120 + i * 60} M0 ${-230 + i * 60} C 140 ${-250 + i * 60} 300 ${-180 + i * 60} 310 ${-120 + i * 60}" fill="none" stroke="#f4eadb" stroke-width="12" stroke-linecap="round"/>`).join('')}</g>
    <path class="dia" fill="none" stroke="#ff6fae" stroke-width="16" stroke-linecap="round"/><g class="air">${[0, 1, 2].map(i => `<path d="M${-30 + i * 30} -340 v 50 l -12 -12 m 12 12 l 12 -12" stroke="#7ff6ff" stroke-width="7" fill="none" stroke-linecap="round"/>`).join('')}</g></svg>`, A, HB - .1, 120, 250, {
    upd: (e, t) => { const inh = t < A + .5 ? 0 : .5 - .5 * Math.cos((t - A - .5) * 1.4); const k = Math.max(inh, lin(t, RB, RB + .6) * (t < HA + 1 ? 1 : 0));
      e.querySelector('.ribs').setAttribute('transform', `translate(0,${-k * 22}) scale(${1 + k * .07},1)`); e.querySelector('.lungs').setAttribute('transform', `scale(${1 + k * .08})`);
      const dy = mix(-40, 30, k); e.querySelector('.dia').setAttribute('d', `M-300 200 C -150 ${200 + dy * 2 - 120 + k * 120} 150 ${200 + dy * 2 - 120 + k * 120} 300 200`);
      [...e.querySelectorAll('.air path')].forEach((a, i) => { a.setAttribute('transform', `translate(0,${((t * 120 + i * 40) % 160)})`); a.style.opacity = t > HA - .2 && t < TH ? .9 : 0 }) } });
  [['Ribs UPAR', RB, 'y'], ['Diaphragm FLAT', DI, 'pk'], ['Chest cavity BADI', CA, 'c'], ['Hawa ANDAR', HA, 'g']].forEach(([s, a, cl], i) => el(`<div class="chip ${cl}" style="font-size:46px">${i + 1} · ${s}</div>`, a, HB - .1, 1000, 290 + i * 120, { snd: 'step', slide: 150 }));
  el(`<div class="card" style="width:800px;padding:18px 30px;border-color:var(--b)"><div class="h2" style="font-size:40px">Lungs kabhi <span class="b">poore khaali nahi</span></div><div class="sub" style="font-size:32px">thodi hawa bachi → exchange chalta rahe</div></div>`, TH, HB - .1, 1000, 790, { snd: 'card', dy: 60 });
  // haemoglobin
  el(`<div class="ttl" style="font-size:80px">KHOON MEIN <span class="r">TRANSPORT</span></div>`, HB, E, 960, 130, { cx: 1, dy: -40 });
  svgEl(`<svg width="700" height="500" viewBox="-350 -250 700 500"><ellipse rx="230" ry="150" fill="url(#rbc)" stroke="#ffc0c8" stroke-width="6"/><ellipse rx="110" ry="60" fill="rgba(120,0,20,.35)"/>${[...Array(4)].map((_, i) => `<g class="s${i}"><circle r="34" fill="url(#o2g)"/><text y="10" text-anchor="middle" font-family="A" font-size="26" fill="#05324a">O₂</text></g>`).join('')}<text y="215" text-anchor="middle" font-family="A" font-size="46" fill="#ff9bc6">HAEMOGLOBIN</text></svg>`, HB, E, 160, 300, {
    upd: (e, t) => [0, 1, 2, 3].forEach(i => { const a = HB + .4 + i * .2, q = eo(lin(t, a, a + .5)); const ang = i * 1.57 + .78; e.querySelector('.s' + i).setAttribute('transform', `translate(${Math.cos(ang) * mix(400, 150, q)},${Math.sin(ang) * mix(300, 85, q)})`); e.querySelector('.s' + i).style.opacity = t > a ? 1 : 0 }) });
  [0, 1, 2, 3].forEach(i => ev(HB + .4 + i * .2, 'seat'));
  el(`<div class="card" style="width:820px;padding:20px 30px;border-color:var(--r)"><div class="h2" style="font-size:44px">O₂ → <span class="r">Haemoglobin</span> le jaata</div></div>`, HB + .3, E, 960, 380, { snd: 'card', slide: 150 });
  el(`<div class="card" style="width:820px;padding:20px 30px;border-color:var(--v)"><div class="h2" style="font-size:44px">CO₂ → zyada tar <span class="v">khoon mein ghul ke</span></div></div>`, GH - .4, E, 960, 560, { snd: 'card', slide: 150 });
}
// ===== s20 checkpoint transition handled in HUD; s21 PITCH =====
{ const A = ss('s21'), PK = c('s21', 'science'), E = c('s21', 'ab') - .1, AB = c('s21', 'ab'), E2 = nx('s21');
  el(`<div class="chip g" style="font-size:44px">HALFWAY · 50% done</div>`, A, PK - .3, 960, 200, { cx: 1, snd: 'chip' });
  el(`<div class="h2" style="font-size:52px;text-align:center;line-height:1.3">Diagrams + tricks + enzymes<br><span class="y">ek jagah</span> revision ke liye?</div>`, c('s21', 'ye'), PK - .3, 960, 470, { cx: 1, cy: 1 });
  const PAGES = ['p25', 'p29', 'p41', 'p46'];
  PAGES.forEach((pg, i) => item(`<img class="L" src="assets/pack/${pg}.jpg" style="width:380px;border-radius:14px;box-shadow:0 20px 60px rgba(0,0,0,.7)">`, (e, t) => { const a = PK + .4 + i * .15, q = eo(lin(t, a, a + .5)); S_(e, { o: win(t, a, E, .2), x: 420 + mix(0, (i - 1.5) * 120, q), y: 380 + mix(0, Math.abs(i - 1.5) * 30, q), r: mix(0, (i - 1.5) * 8, q), s: .9 }) }));
  PAGES.forEach((p, i) => ev(PK + .4 + i * .15, 'page'));
  item(`<img class="L" src="assets/pack/p1.jpg" style="width:470px;border-radius:18px;border:6px solid var(--y);box-shadow:0 0 70px rgba(255,210,63,.45),0 30px 80px rgba(0,0,0,.7)">`, (e, t) => S_(e, { o: win(t, PK, E), x: 140, y: 200 + (1 - eo(lin(t, PK, PK + .5))) * 900, r: -3 + Math.sin(t * 1.5) * 1.5, s: .92 }));
  ev(PK, 'whoosh');
  el(`<div class="ttl" style="font-size:84px">CLASS 10 <span class="y">SCIENCE PACK</span></div>`, PK, E, 1500, 190, { cx: 1, snd: 'bigpop', punch: 1 });
  [['Saare chapters', c('s21', 'chapters')], ['Diagrams + examiner wale labels', c('s21', 'examiner')], ['Balanced equations', c('s21', 'balanced')], ['Board-style sawaal, step by step', c('s21', 'board')]].forEach(([s, a], i) => el(`<div class="chip y" style="font-size:38px">✓ ${s}</div>`, a, E, 1060, 330 + i * 120, { snd: 'tick', slide: 160 }));
  el(`<div class="stamp y" style="font-size:56px">LINK DESCRIPTION MEIN</div>`, c('s21', 'link'), E, 1500, 900, { cx: 1, cy: 1, r: -3, snd: 'stamp2' });
  // transition: glucose + O2 riding a blood drop
  svgEl(`<svg width="700" height="500" viewBox="-350 -250 700 500"><path d="M-400 120 C -100 60 100 180 400 100" fill="none" stroke="#ff5a6e" stroke-width="60" opacity=".35" stroke-linecap="round"/><g class="dr"><g transform="scale(2)">${DROP(44)}</g><g transform="translate(-60,-150)">${GLU(34)}</g><g transform="translate(60,-150)">${O2C(34)}</g></g></svg>`, AB, E2, 610, 300, {
    upd: (e, t) => e.querySelector('.dr').setAttribute('transform', `translate(${Math.sin(t * 2) * 30},${Math.sin(t * 4) * 8})`) });
  el(`<div class="h2" style="font-size:62px">Par inko <span class="r">har cell</span> tak pahunchayega kaun?</div>`, c('s21', 'par'), E2, 960, 860, { cx: 1, snd: 'pop' });
}

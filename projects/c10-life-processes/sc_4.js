// ===== LEVEL 3: s22 blood team =====
{ const A = LV[2].a + 2.2, E = nx('s22'), PL = c('s22', 'plasma'), RB = c('s22', 'r'), WB = c('s22', 'w'), PT = c('s22', 'platelets');
  el(`<div class="ttl" style="font-size:80px">KHOON = <span class="r">FLUID TISSUE</span></div>`, c('s22', 'khoon') - .1, E, 960, 130, { cx: 1, dy: -40 });
  svgEl(`<svg width="760" height="760" viewBox="-380 -380 760 760"><defs><clipPath id="bc"><circle r="330"/></clipPath></defs><circle r="340" fill="#3a0a14" stroke="#ff5a6e" stroke-width="10" filter="url(#gl)"/>
    <g clip-path="url(#bc)"><rect x="-340" y="-340" width="680" height="680" fill="rgba(255,210,63,.12)"/>
      <g class="rb">${[...Array(14)].map(() => `<g><ellipse rx="44" ry="30" fill="url(#rbc)" stroke="#ffc0c8" stroke-width="3"/><ellipse rx="20" ry="11" fill="rgba(120,0,20,.4)"/></g>`).join('')}</g>
      <g class="wb">${[...Array(3)].map(() => `<g><circle r="46" fill="rgba(240,240,255,.9)" stroke="#fff" stroke-width="4"/><path d="M-18 -10 C -30 10 -6 26 6 10 C 22 -8 4 -22 -18 -10Z" fill="#b18cff"/></g>`).join('')}</g>
      <g class="pt">${[...Array(10)].map(() => `<path d="M-12 -6 L 8 -10 L 14 6 L -4 12 Z" fill="#ffd23f"/>`).join('')}</g></g>
    <path class="cut" d="M-120 300 L 120 300" stroke="#fff" stroke-width="0"/></svg>`, c('s22', 'khoon') + .2, E, 110, 240, {
    s: .95, upd: (e, t) => { const flow = t * 70;
      [...e.querySelectorAll('.rb > g')].forEach((g, i) => { const x = ((i * 97 + flow) % 760) - 380, y = -250 + (i * 71) % 500; g.setAttribute('transform', `translate(${x},${y}) rotate(${i * 30 + t * 20})`); g.style.opacity = t > RB ? 1 : .35 });
      [...e.querySelectorAll('.wb > g')].forEach((g, i) => { const x = ((i * 250 + flow * .6) % 760) - 380, y = -120 + i * 120 + Math.sin(t + i) * 20; g.setAttribute('transform', `translate(${x},${y}) scale(${t > WB ? 1 + .08 * Math.sin(t * 5) : 0})`) });
      [...e.querySelectorAll('.pt path')].forEach((p, i) => { const tg = t > PT + .5; const x = tg ? -60 + (i % 5) * 30 : ((i * 77 + flow * .8) % 760) - 380, y = tg ? 230 + Math.floor(i / 5) * 25 : -300 + (i * 61) % 600; const q = eio(lin(t, PT + .3, PT + 1.1)); const fx = ((i * 77 + flow * .8) % 760) - 380, fy = -300 + (i * 61) % 600; p.setAttribute('transform', `translate(${mix(fx, -60 + (i % 5) * 30, q)},${mix(fy, 230 + Math.floor(i / 5) * 25, q)})`); p.style.opacity = t > PT ? 1 : 0 }) } });
  [['PLASMA', 'liquid · food, CO₂, waste', PL, 'y'], ['RBCs', 'oxygen le jaate', RB, 'r'], ['WBCs', 'infection se ladte', WB, 'v'], ['PLATELETS', 'chot pe khoon jamaate', PT, 'o']].forEach(([h, s, a, cl], i) =>
    el(`<div class="card" style="width:760px;padding:18px 28px;border-color:var(--${cl})"><div class="h2 ${cl}" style="font-size:46px">${h}</div><div class="sub" style="font-size:32px">${s}</div></div>`, a, E, 1000, 250 + i * 190, { snd: 'card', slide: 160 }));
  ev(PT + .4, 'seal');
}
// ===== s23-s24 HEART ROUND TRIP =====
{ const A = ss('s23'), E = c('s24', 'trick') - .1;
  const BL = 'M450 780 L 170 780 L 170 375 L 330 375 L 330 560 L 450 560 L 450 105';
  const RD = 'M450 105 L 610 105 L 610 375 L 570 375 L 570 560 L 750 560 L 750 780 L 450 780';
  const fB = pathOf(BL), fR = pathOf(RD);
  const VC = c('s23', 'vena'), RA = c('s23', 'right', 1), RV = c('s23', 'right', 2) - .3, PA = c('s23', 'pulmonary', 1), LU = c('s23', 'lungs', 2), PV = c('s23', 'pulmonary', 2), LA = c('s23', 'left', 1), LVv = c('s23', 'left', 2), AO = c('s23', 'aorta'), BO = c('s23', 'body', 2);
  const KQ = [[A, 0], [VC - .2, 0], [RA + .3, .42], [RV + .8, .62], [PA + .6, 1], [LU + .3, 1.0], [PV + .5, 1.25], [LA + .3, 1.45], [LVv + .6, 1.6], [AO + .6, 1.85], [BO + .5, 2]];
  const qAt = t => { if (t <= KQ[0][0]) return 0; for (let i = 1; i < KQ.length; i++) if (t < KQ[i][0]) { const [a, qa] = KQ[i - 1], [b, qb] = KQ[i]; return mix(qa, qb, eio(lin(t, a, b))) } return 2 + ((t - KQ[KQ.length - 1][0]) * .25) % 2 };
  const box = (x, y, w, h, col, t1) => `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="26" fill="${col}22" stroke="${col}" stroke-width="6"/><text x="${x + w / 2}" y="${y + h / 2 + 16}" text-anchor="middle" font-family="A" font-size="44" fill="#fff">${t1}</text>`;
  svgEl(`<svg width="920" height="860" viewBox="0 0 920 860">
    <path d="${BL}" fill="none" stroke="#3b7bff" stroke-width="22" stroke-linejoin="round" opacity=".55"/><path d="${RD}" fill="none" stroke="#ff3b55" stroke-width="22" stroke-linejoin="round" opacity=".55"/>
    ${box(300, 40, 360, 120, '#5cc8ff', 'LUNGS')}${box(260, 730, 400, 110, '#b18cff', 'BODY')}
    ${box(230, 300, 200, 150, '#3b7bff', 'RA')}${box(230, 470, 200, 180, '#3b7bff', 'RV')}${box(490, 300, 200, 150, '#ff3b55', 'LA')}${box(490, 470, 200, 180, '#ff3b55', 'LV')}
    <g class="vl"><rect class="v1" x="300" y="452" width="60" height="14" rx="6" fill="#fff"/><rect class="v2" x="560" y="452" width="60" height="14" rx="6" fill="#fff"/></g>
    <g class="dr">${DROP(30)}</g></svg>`, A, E, 500, 190, {
    upd: (e, t) => { const q = qAt(t) % 2; const [x, y] = q < 1 ? fB(q) : fR(q - 1); const d = e.querySelector('.dr'); d.setAttribute('transform', `translate(${x},${y}) scale(${t < A + .2 ? 0 : pop(t, A + .2, .4)})`);
      const p = d.querySelector('path'); p.setAttribute('fill', q < 1 ? '#3b7bff' : 'url(#rbc)');
      const vo = t > c('s24', 'valves') ? Math.abs(Math.sin(t * 3)) : 0; e.querySelector('.v1').setAttribute('transform', `rotate(${vo * 60} 300 459)`); e.querySelector('.v2').setAttribute('transform', `rotate(${vo * 60} 560 459)`) } });
  const LE = ss('s24') + .4; const LB = [['Vena cava', VC, 330, 860, 670, 860, '#5cc8ff'], ['Right atrium', RA, 330, 565, 760, 565, '#5cc8ff'], ['Right ventricle', RV, 330, 740, 760, 740, '#5cc8ff'], ['Pulmonary artery', PA, 560, 230, 950, 300, '#5cc8ff'], ['Pulmonary vein', PV, 1600, 330, 1110, 330, '#ff5a6e'], ['Left atrium', LA, 1600, 565, 1160, 565, '#ff5a6e'], ['Left ventricle', LVv, 1600, 740, 1160, 740, '#ff5a6e'], ['Aorta', AO, 1600, 900, 1250, 900, '#ff5a6e']];
  LB.forEach(([n, a, x, y, px, py, col], i) => lab(`${i + 1}. ${n}`, a, LE, x, y, px, py, col, ['lab', 'lab2', 'lab3'][i % 3]));
  el(`<div class="chip b" style="font-size:36px">bina O₂ (blue)</div>`, c('s23', 'bina'), c('s24', 'ek') - .1, 330, 420, { cx: 1, snd: 'chip' });
  el(`<div class="chip r" style="font-size:36px">O₂ wala (red)</div>`, c('s23', 'oxygen'), c('s24', 'ek') - .1, 1600, 220, { cx: 1, snd: 'chip2' });
  el(`<div class="card" style="border-color:var(--r);padding:14px 22px"><span class="h2" style="font-size:34px">LV = <span class="r">sabse mazboot pump</span></span></div>`, c('s23', 'mazboot'), c('s24', 'ek') - .1, 1560, 1000, { cx: 1, snd: 'card' });
  // s24 lap counter + double circulation
  const DO = c('s24', 'do'), DC = c('s24', 'double');
  item(`<div class="L card" style="padding:16px 30px;border-color:var(--y);text-align:center"><div class="sub" style="font-size:28px">HEART SE GUZRA</div><div class="big y" style="font-size:110px">0×</div></div>`, (e, t) => { const n = t < DO ? 1 : 2; e.querySelector('.big').textContent = n + '×'; e.querySelector('.big').style.transform = `scale(${t > DO ? pop(t, DO, .4) : 1})`; S_(e, { o: win(t, ss('s24'), E, .25), x: 120, y: 240 }) });
  ev(DO, 'lap');
  el(`<div class="stamp y" style="font-size:74px">DOUBLE CIRCULATION</div>`, DC, E, 960, 990, { cx: 1, cy: 1, r: -3, snd: 'stamp', punch: 1 });
  el(`<div class="chip g" style="font-size:36px">dono kabhi MIX nahi</div>`, c('s24', 'mix'), E, 120, 470, { snd: 'chip' });
  el(`<div class="card" style="width:430px;padding:16px 24px;border-color:var(--o)"><div class="h2" style="font-size:34px;white-space:normal">Birds + mammals: body temperature ke liye <span class="o">zyada energy</span></div></div>`, c('s24', 'birds'), E, 1440, 640, { snd: 'card' });
  el(`<div class="chip" style="font-size:36px">VALVES · ek hi taraf</div>`, c('s24', 'valves'), E, 120, 600, { snd: 'chip2' }); ev(c('s24', 'valves') + .3, 'valve');
  el(`<div class="chip pk" style="font-size:34px">ventricles ki deewar MOTI</div>`, c('s24', 'ventricles'), E, 120, 720, { snd: 'chip' });
  // tricks
  const TK = c('s24', 'trick'), AR = c('s24', 'artery'), E2 = nx('s24');
  el(`<div class="ttl" style="font-size:84px">HEART <span class="y">TRICKS</span></div>`, TK, E2, 960, 150, { cx: 1, dy: -40 });
  el(`<div class="card" style="width:760px;height:360px;border-color:#3b7bff;text-align:center"><div class="big" style="font-size:130px;color:#5cc8ff">RIGHT = RAW</div><div class="sub" style="font-size:40px">bina oxygen</div></div>`, TK + .2, E2, 140, 300, { snd: 'card', slide: -200 });
  el(`<div class="card" style="width:760px;height:360px;border-color:var(--r);text-align:center"><div class="big r" style="font-size:130px">LEFT = LIFE</div><div class="sub" style="font-size:40px">oxygen wala</div></div>`, c('s24', 'left', 2), E2, 1020, 300, { snd: 'card', slide: 200 });
  trick('ARTERY = Away from heart · VEIN = Vapas', AR, E2, 960, 760);
}
// ===== s25 HEART BOARD DIAGRAM =====
{ const A = ss('s25'), E = nx('s25');
  BOARD(A, E, 'HUMAN HEART', '#ff5a6e');
  const CH = c('s25', 'chaar'), RA = c('s25', 'right', 1), LA = c('s25', 'left', 1), RV = c('s25', 'right', 2), LVv = c('s25', 'left', 2), AO = c('s25', 'aorta'), PA = c('s25', 'pulmonary', 1), VC = c('s25', 'vena'), PV = c('s25', 'pulmonary', 2), ARW = c('s25', 'arrows', 1);
  const OUT = 'M400 760 C 260 680 120 560 130 380 C 135 250 230 200 300 230 C 340 205 380 210 400 236 C 430 206 520 196 580 230 C 680 270 690 420 650 520 C 610 620 500 700 400 760 Z';
  const BLU = ['M250 70 L 250 260', 'M230 330 L 260 460', 'M280 520 L 330 600', 'M360 250 C 360 150 300 110 220 140'], RED = ['M720 280 L 600 300', 'M560 340 L 540 460', 'M520 520 L 470 610', 'M470 250 C 460 120 560 70 630 130 L 640 200'];
  svgEl(`<svg width="800" height="800" viewBox="0 0 800 800">
    <path class="f" data-t="${CH + .6}" d="${OUT}" fill="rgba(255,90,110,.12)"/><path class="d" data-t="${CH}" data-dur="1" d="${OUT}" fill="none" stroke="#ff8a9a" stroke-width="8" filter="url(#gl)"/>
    <path class="d" data-t="${CH + .5}" data-dur=".6" d="M400 250 C 410 400 400 560 400 740" fill="none" stroke="#ff8a9a" stroke-width="7"/>
    <path class="d" data-t="${RA}" data-dur=".5" d="M150 430 C 250 450 330 440 400 430" fill="none" stroke="#ff8a9a" stroke-width="6"/><path class="d" data-t="${LA}" data-dur=".5" d="M400 430 C 480 440 580 450 660 420" fill="none" stroke="#ff8a9a" stroke-width="6"/>
    <path class="d" data-t="${AO}" data-dur=".7" d="M470 250 C 460 120 560 70 630 130 L 640 200" fill="none" stroke="#ff3b55" stroke-width="30" stroke-linecap="round"/>
    <path class="d" data-t="${PA}" data-dur=".6" d="M360 250 C 360 150 300 110 220 140" fill="none" stroke="#3b7bff" stroke-width="26" stroke-linecap="round"/>
    <path class="d" data-t="${VC}" data-dur=".5" d="M250 60 L 250 250 M200 560 L 150 720" fill="none" stroke="#3b7bff" stroke-width="26" stroke-linecap="round"/>
    <path class="d" data-t="${PV}" data-dur=".5" d="M600 300 L 740 270 M610 350 L 750 370" fill="none" stroke="#ff3b55" stroke-width="20" stroke-linecap="round"/>
    <text class="f" data-t="${RA + .2}" x="270" y="370" text-anchor="middle" font-family="A" font-size="40" fill="#5cc8ff">RA</text><text class="f" data-t="${LA + .2}" x="530" y="370" text-anchor="middle" font-family="A" font-size="40" fill="#ff8a9a">LA</text>
    <text class="f" data-t="${RV + .2}" x="290" y="560" text-anchor="middle" font-family="A" font-size="40" fill="#5cc8ff">RV</text><text class="f" data-t="${LVv + .2}" x="510" y="560" text-anchor="middle" font-family="A" font-size="40" fill="#ff8a9a">LV</text>
    <g class="ab">${BLU.map(() => `<path d="M0 -14 L 22 0 L 0 14 Z" fill="#5cc8ff"/>`).join('')}</g><g class="ar">${RED.map(() => `<path d="M0 -14 L 22 0 L 0 14 Z" fill="#ff5a6e"/>`).join('')}</g></svg>`, A + .2, E, 560, 170, {
    s: .98, upd: (e, t) => { if (!e._pb) { e._pb = BLU.map(pathOf); e._pr = RED.map(pathOf) }
      const mv = (g, fs, a) => [...g.children].forEach((p, i) => { const f = fs[i]; const q = ((t - a) * .6 + i * .2) % 1; const [x, y] = f(q), [x2, y2] = f(Math.min(1, q + .02)); p.setAttribute('transform', `translate(${x},${y}) rotate(${Math.atan2(y2 - y, x2 - x) * 57.3})`); p.style.opacity = t > a ? 1 : 0 });
      mv(e.querySelector('.ab'), e._pb, ARW + .2); mv(e.querySelector('.ar'), e._pr, c('s25', 'red') - .1) } });
  ev(CH, 'draw'); ev(AO, 'draw2'); ev(PA, 'draw3'); ev(VC, 'draw'); ev(PV, 'draw2'); ev(ARW + .2, 'arrow'); ev(c('s25', 'red') - .1, 'arrow2');
  const X0 = 560 + 400 * (1 - .98), Y0 = 170 + 400 * (1 - .98), P = (x, y) => [X0 + x * .98, Y0 + y * .98];
  [['Right atrium', RA, 360, 380, 270, 360, '#5cc8ff'], ['Left atrium', LA, 1560, 380, 530, 360, '#ff8a9a'], ['Right ventricle', RV, 360, 600, 290, 560, '#5cc8ff'], ['Left ventricle', LVv, 1560, 600, 510, 560, '#ff8a9a'], ['Aorta', AO, 1560, 250, 600, 100, '#ff3b55'], ['Pulmonary artery', PA, 360, 250, 250, 140, '#3b7bff'], ['Vena cava', VC, 360, 820, 160, 700, '#3b7bff'], ['Pulmonary veins', PV, 1560, 820, 740, 360, '#ff3b55']].forEach(([n, a, lx, ly, px, py, col], i) => { const [qx, qy] = P(px, py); lab(n, a + .2, E, lx, ly, qx, qy, col, ['lab', 'lab2', 'lab3'][i % 3]) });
  el(`<div class="stamp r" style="font-size:56px">NO ARROWS = RED FLAG</div>`, c('s25', 'flag'), E, 960, 960, { cx: 1, cy: 1, r: -3, snd: 'stamp' });
}
// ===== s26 vessels + lymph + BP =====
{ const A = ss('s26'), E = nx('s26'), AR = c('s26', 'arteries'), VE = c('s26', 'veins'), CA = c('s26', 'capillaries'), LY = c('s26', 'lymph'), BP = c('s26', 'blood');
  const V = [['ARTERY', 'moti + elastic deewar', 'pressure zyada', AR, 70, 30, '#ff5a6e'], ['VEIN', 'patli deewar + valves', '', VE, 80, 12, '#5cc8ff'], ['CAPILLARY', 'sirf 1 cell moti', 'easy exchange', CA, 40, 4, '#ff9bc6']];
  V.forEach(([n, s1, s2, a, r, w, col], i) => { svgEl(`<svg width="300" height="300" viewBox="-150 -150 300 300"><circle r="${r + w / 2}" fill="none" stroke="${col}" stroke-width="${w}" filter="url(#gl)"/><circle r="${r - w / 2 - 2}" fill="rgba(195,16,46,.35)"/>${i === 1 ? `<path d="M-40 -30 Q0 10 40 -30" stroke="#fff" stroke-width="6" fill="none"/>` : ''}</svg>`, a, LY - .1, 140 + i * 580, 220, { snd: 'pop', zoom: t => 1 + .04 * Math.sin(t * 6) });
    el(`<div style="text-align:center;width:500px"><div class="h2" style="font-size:52px;color:${col}">${n}</div><div class="sub" style="font-size:34px">${s1}</div><div class="sub" style="font-size:30px;color:#9fb3d9">${s2}</div></div>`, a + .2, LY - .1, 40 + i * 580, 540, { dy: 40 }) });
  el(`<div class="ttl" style="font-size:72px">SIDE CHARACTER: <span class="y">LYMPH</span></div>`, LY, BP - .1, 960, 140, { cx: 1, dy: -40 });
  svgEl(`<svg width="1500" height="420" viewBox="0 0 1500 420"><path d="M0 300 C 300 260 500 340 800 300 C 1100 260 1300 320 1500 300" fill="none" stroke="#ff5a6e" stroke-width="60" opacity=".5"/><path class="d" data-t="${LY + .4}" data-dur="1.2" d="M100 80 C 300 60 450 140 650 140 C 820 140 880 220 900 290" fill="none" stroke="#fff3c4" stroke-width="28" opacity=".7"/>
    <g class="lp">${[...Array(8)].map(() => `<circle r="10" fill="#ffd23f"/>`).join('')}</g></svg>`, LY, BP - .1, 210, 300, {
    upd: (e, t) => { if (!e._f) e._f = pathOf('M100 80 C 300 60 450 140 650 140 C 820 140 880 220 900 290'); [...e.querySelectorAll('.lp circle')].forEach((p, i) => { const q = ((t - LY) * .4 + i / 8) % 1; const [x, y] = e._f(q); p.setAttribute('cx', x); p.setAttribute('cy', y); p.style.opacity = t > c('s26', 'fat') ? 1 : 0 }) } });
  [['tissues ke beech se banta', c('s26', 'tissues')], ['absorbed FAT le jaata', c('s26', 'fat')], ['extra fluid → wapas khoon', c('s26', 'extra')]].forEach(([s, a], i) => el(`<div class="chip y" style="font-size:38px">${i + 1} · ${s}</div>`, a, BP - .1, 300 + i * 0, 720 + i * 100, { snd: 'chip' }));
  ev(LY + .4, 'flow');
  // BP gauge
  const ON = c('s26', 'one'), SP = c('s26', 'sphygmomanometer');
  svgEl(`<svg width="520" height="520" viewBox="-260 -260 520 520"><circle r="220" fill="#0a1734" stroke="#fff" stroke-width="10"/>${[...Array(13)].map((_, i) => { const a = (-210 + i * 20) * Math.PI / 180; return `<line x1="${Math.cos(a) * 180}" y1="${Math.sin(a) * 180}" x2="${Math.cos(a) * 205}" y2="${Math.sin(a) * 205}" stroke="#fff" stroke-width="6"/>` }).join('')}<line class="nd" x1="0" y1="0" x2="0" y2="-170" stroke="#ff5a6e" stroke-width="10" stroke-linecap="round"/><circle r="18" fill="#ff5a6e"/><text y="110" text-anchor="middle" font-family="A" font-size="44" fill="#fff">mm Hg</text></svg>`, BP, E, 1150, 260, {
    upd: (e, t) => { const v = t < ON ? 0 : (t < c('s26', 'eighty') ? 120 * eo(lin(t, ON, ON + .6)) : mix(120, 80, eo(lin(t, c('s26', 'eighty'), c('s26', 'eighty') + .6)))); e.querySelector('.nd').setAttribute('transform', `rotate(${-120 + v * 2})`) } });
  el(`<div class="ttl" style="font-size:72px">BLOOD PRESSURE</div>`, BP, E, 120, 220, { slide: -200 });
  el(`<div class="big y" style="font-size:180px">120/80</div>`, ON, E, 120, 340, { snd: 'bigpop', punch: 1 });
  el(`<div class="sub" style="font-size:40px">normal · mm Hg</div>`, ON + .4, E, 130, 560, {});
  el(`<div class="chip g" style="font-size:42px">Naapte hain: SPHYGMOMANOMETER</div>`, SP, E, 120, 720, { snd: 'chip' });
}
// ===== s27 PLANT TRANSPORT =====
{ const A = ss('s27'), E = nx('s27'), XY = c('s27', 'xylem', 1), RT = c('s27', 'root', 2), TR = c('s27', 'transpiration'), PH = c('s27', 'phloem', 1), TL = c('s27', 'translocation'), TK = c('s27', 'trick');
  el(`<div class="h2" style="font-size:56px">Plants ke paas heart nahi... <span class="g">do pipes!</span></div>`, A, E, 960, 140, { cx: 1, dy: -30 });
  svgEl(`<svg width="700" height="880" viewBox="-350 -440 700 880"><path d="M-60 -300 C -260 -380 -300 -200 -80 -220 Z" fill="url(#leafg)"/><path d="M60 -300 C 260 -380 300 -200 80 -220 Z" fill="url(#leafg)"/><path d="M-40 -60 C -240 -120 -280 40 -60 0 Z" fill="url(#leafg)"/>
    <rect x="-60" y="-320" width="120" height="640" rx="30" fill="rgba(62,224,122,.15)" stroke="#3ee07a" stroke-width="5"/><rect x="-44" y="-310" width="36" height="620" rx="16" fill="rgba(63,240,255,.2)" stroke="#3ff0ff" stroke-width="4"/><rect x="8" y="-310" width="36" height="620" rx="16" fill="rgba(255,154,77,.2)" stroke="#ff9a4d" stroke-width="4"/>
    <path d="M0 320 C -60 360 -140 380 -200 430 M0 320 C 40 370 100 390 180 430 M0 330 L 0 430" stroke="#c79a4a" stroke-width="12" fill="none" stroke-linecap="round"/>
    <g class="wb">${[...Array(10)].map(() => `<circle r="10" fill="#3ff0ff"/>`).join('')}</g><g class="sb">${[...Array(10)].map(() => `<rect x="-9" y="-9" width="18" height="18" rx="4" fill="#ffb14d"/>`).join('')}</g><g class="vp">${[...Array(6)].map(() => `<circle r="14" fill="rgba(200,240,255,.5)"/>`).join('')}</g>
    <g class="io">${[...Array(5)].map(() => `<text font-family="A" font-size="26" fill="#ffd23f">ion</text>`).join('')}</g></svg>`, A + .2, E, 180, 180, {
    s: .92, upd: (e, t) => { [...e.querySelectorAll('.wb circle')].forEach((p, i) => { const ph = ((t - XY) * .35 + i / 10) % 1; p.setAttribute('cx', -26); p.setAttribute('cy', 300 - ph * 600); p.style.opacity = t > XY ? 1 : 0 });
      [...e.querySelectorAll('.sb rect')].forEach((p, i) => { const up = i % 2 === 0; const ph = ((t - PH) * .3 + i / 10) % 1; p.setAttribute('transform', `translate(26,${up ? 300 - ph * 600 : -300 + ph * 600})`); p.style.opacity = t > PH ? 1 : 0 });
      [...e.querySelectorAll('.vp circle')].forEach((p, i) => { const ph = ((t - TR) * .5 + i / 6) % 1; p.setAttribute('cx', (i % 2 ? 1 : -1) * (160 + ph * 80)); p.setAttribute('cy', -300 - ph * 100); p.style.opacity = t > TR ? Math.sin(ph * Math.PI) : 0 });
      [...e.querySelectorAll('.io text')].forEach((p, i) => { const ph = ((t - RT) * .5 + i / 5) % 1; p.setAttribute('x', (i % 2 ? 1 : -1) * mix(220, 20, ph)); p.setAttribute('y', 420 - ph * 70); p.style.opacity = t > RT ? Math.sin(ph * Math.PI) : 0 }) } });
  el(`<div class="card" style="width:900px;padding:18px 30px;border-color:var(--c)"><div class="h2 c" style="font-size:50px">XYLEM</div><div class="sub" style="font-size:34px">paani + minerals · root → leaf · <span class="c">sirf UPAR</span></div></div>`, XY, E, 900, 230, { snd: 'card', slide: 160 });
  el(`<div class="chip y" style="font-size:36px">Root cells ions lete → paani andar khinchta</div>`, RT, E, 900, 420, { snd: 'chip' });
  el(`<div class="chip b" style="font-size:36px">TRANSPIRATION → upar se SUCTION</div>`, TR, E, 900, 510, { snd: 'chip2' }); ev(TR + .3, 'steam');
  el(`<div class="card" style="width:900px;padding:18px 30px;border-color:var(--o)"><div class="h2 o" style="font-size:50px">PHLOEM</div><div class="sub" style="font-size:34px">bana hua khaana (sucrose) · <span class="o">upar + neeche</span></div></div>`, PH, E, 900, 610, { snd: 'card', slide: 160 });
  el(`<div class="chip o" style="font-size:36px">TRANSLOCATION · ATP energy lagti</div>`, TL, E, 900, 800, { snd: 'chip' });
  trick('Xylem = paani, one-way ↑ · Phloem = food, dono taraf ↕', TK, E, 960, 930, { s: .82 });
}
// ===== s28 tail: waste from cells =====
{ const a = c('s28', 'cells'), E = nx('s28');
  svgEl(`<svg width="700" height="500" viewBox="-350 -250 700 500"><circle r="170" fill="rgba(63,240,255,.12)" stroke="#3ff0ff" stroke-width="7" filter="url(#gl)"/><circle cx="-40" cy="-20" r="50" fill="#b18cff" opacity=".7"/>${[...Array(8)].map(() => `<line class="sp" stroke="#ffd23f" stroke-width="7" stroke-linecap="round"/>`).join('')}${[...Array(6)].map(() => `<circle class="ws" r="16" fill="#8fa3cf"/>`).join('')}</svg>`, a, E, 610, 260, {
    upd: (e, t) => { [...e.querySelectorAll('.sp')].forEach((l, i) => { const th = i * .785 + t; const k = .5 + .5 * Math.sin(t * 6 + i); l.setAttribute('x1', Math.cos(th) * 180); l.setAttribute('y1', Math.sin(th) * 180); l.setAttribute('x2', Math.cos(th) * (200 + 40 * k)); l.setAttribute('y2', Math.sin(th) * (200 + 40 * k)) });
      const W0 = c('s28', 'waste'); [...e.querySelectorAll('.ws')].forEach((w, i) => { const q = eo(lin(t, W0 + i * .15, W0 + i * .15 + 1)); w.setAttribute('cx', Math.cos(i) * mix(40, 300, q)); w.setAttribute('cy', Math.sin(i) * mix(40, 220, q)); w.style.opacity = t > W0 + i * .15 ? 1 : 0 }) } });
  el(`<div class="chip y" style="font-size:42px">glucose jala → ENERGY</div>`, a + .3, E, 960, 820, { cx: 1, snd: 'chip' });
  el(`<div class="h2" style="font-size:58px">Par <span class="m">WASTE</span> bhi banta hai... bahar kaise?</div>`, c('s28', 'waste'), E, 960, 920, { cx: 1, snd: 'pop' });
}
// ===== LEVEL 4: s29 excretory system + nephron intro =====
{ const A = LV[3].a + 2.2, E = nx('s29'), KI = c('s29', 'kidneys'), UR = c('s29', 'ureters'), BL = c('s29', 'bladder'), UT = c('s29', 'urethra'), NE = c('s29', 'nephrons'), BC = c('s29', "bowman's"), GM = c('s29', 'glomerulus');
  el(`<div class="ttl" style="font-size:74px">EXCRETORY <span class="y">SYSTEM</span></div>`, c('s29', 'excretory') - .1, NE - .1, 120, 150, { slide: -200 });
  const KID = 'M-10 -110 C -120 -110 -130 110 -10 110 C 30 110 30 50 10 30 C 30 10 30 -110 -10 -110 Z';
  svgEl(`<svg width="700" height="840" viewBox="-350 -420 700 840">
    <path d="M-60 -420 L -60 300 M60 -420 L 60 300" stroke="rgba(255,90,110,.35)" stroke-width="22"/>
    <g transform="translate(-160,-200) scale(-1,1)"><path class="f" data-t="${KI + .5}" d="${KID}" fill="rgba(255,210,63,.3)"/><path class="d" data-t="${KI}" data-dur=".7" d="${KID}" fill="none" stroke="#ffd23f" stroke-width="7" filter="url(#gl)"/></g>
    <g transform="translate(160,-200)"><path class="f" data-t="${KI + .7}" d="${KID}" fill="rgba(255,210,63,.3)"/><path class="d" data-t="${KI + .2}" data-dur=".7" d="${KID}" fill="none" stroke="#ffd23f" stroke-width="7" filter="url(#gl)"/></g>
    <path class="d" data-t="${UR}" data-dur=".7" d="M-170 -180 C -150 0 -80 100 -40 180 M170 -180 C 150 0 80 100 40 180" fill="none" stroke="#ff9a4d" stroke-width="12" stroke-linecap="round"/>
    <path class="f" data-t="${BL + .4}" d="M-80 180 C -90 300 90 300 80 180 C 60 150 -60 150 -80 180 Z" fill="rgba(177,140,255,.3)"/><path class="d" data-t="${BL}" data-dur=".6" d="M-80 180 C -90 300 90 300 80 180 C 60 150 -60 150 -80 180 Z" fill="none" stroke="#b18cff" stroke-width="7"/>
    <path class="d" data-t="${UT}" data-dur=".4" d="M0 275 L 0 380" fill="none" stroke="#b18cff" stroke-width="12" stroke-linecap="round"/></svg>`, c('s29', 'excretory'), NE - .1, 160, 210, { s: .95 });
  ev(KI, 'draw'); ev(UR, 'draw2'); ev(BL, 'draw3'); ev(UT, 'draw');
  [['2 Kidneys', KI, 'y'], ['2 Ureters', UR, 'o'], ['1 Urinary bladder', BL, 'v'], ['Urethra', UT, 'v']].forEach(([s, a, cl], i) => el(`<div class="chip ${cl}" style="font-size:46px">${s}</div>`, a + .2, NE - .1, 1000, 280 + i * 130, { snd: 'chip', slide: 160 }));
  // nephron zoom
  svgEl(`<svg width="700" height="700" viewBox="-350 -350 700 700"><circle r="320" fill="rgba(255,210,63,.06)" stroke="#ffd23f" stroke-width="5" stroke-dasharray="14 10"/>
    <path class="d" data-t="${BC}" data-dur=".7" d="M-60 -200 C -170 -200 -170 -40 -60 -40 M-60 -200 C 40 -200 60 -120 20 -100 M-60 -40 C 40 -40 60 -120 20 -100" fill="none" stroke="#3ff0ff" stroke-width="10"/>
    <g class="gl">${[...Array(7)].map((_, i) => `<circle cx="${-60 + Math.cos(i) * 34}" cy="${-120 + Math.sin(i * 1.7) * 34}" r="20" fill="none" stroke="#ff5a6e" stroke-width="7"/>`).join('')}</g>
    <path d="M-30 -40 C 40 20 -120 60 -40 110 C 40 160 -120 200 -40 240 L 120 240 L 120 -260" fill="none" stroke="#3ff0ff" stroke-width="10" opacity=".5"/></svg>`, NE, E, 1060, 260, { snd: 'zoom' });
  el(`<div class="ttl" style="font-size:72px">NEPHRON = <span class="y">filter unit</span></div>`, NE, E, 120, 170, { slide: -200 });
  el(`<div class="chip y" style="font-size:40px">har kidney mein laakhon!</div>`, c('s29', 'laakhon'), E, 120, 330, { snd: 'chip' });
  el(`<div class="card" style="width:820px;padding:18px 28px;border-color:var(--c)"><div class="h2 c" style="font-size:46px">BOWMAN'S CAPSULE</div><div class="sub">cup jaisa hissa</div></div>`, BC, E, 120, 450, { snd: 'card', slide: -160 });
  el(`<div class="card" style="width:820px;padding:18px 28px;border-color:var(--r)"><div class="h2 r" style="font-size:46px">GLOMERULUS</div><div class="sub">andar capillaries ka gucha</div></div>`, GM, E, 120, 640, { snd: 'card', slide: -160 });
}
// ===== s30 F-R-U process =====
{ const A = ss('s30'), E = nx('s30'), F = c('s30', 'filtration', 1), R = c('s30', 'reabsorption', 1), U = c('s30', 'urine', 1), TK = c('s30', 'trick');
  const NP = 'M180 300 C 250 360 100 400 180 450 C 260 500 100 540 180 580 L 520 580 L 520 180';
  svgEl(`<svg width="900" height="760" viewBox="0 0 900 760"><path d="M120 120 C 0 120 0 300 120 300 M120 120 C 240 120 260 220 210 240 M120 300 C 240 300 260 220 210 240" fill="rgba(63,240,255,.08)" stroke="#3ff0ff" stroke-width="10"/>
    <g>${[...Array(7)].map((_, i) => `<circle cx="${130 + Math.cos(i) * 30}" cy="${210 + Math.sin(i * 1.7) * 30}" r="18" fill="none" stroke="#ff5a6e" stroke-width="6"/>`).join('')}</g>
    <path d="${NP}" fill="none" stroke="#3ff0ff" stroke-width="22" stroke-linejoin="round" opacity=".6"/><path d="M80 650 C 300 690 600 640 820 680" fill="none" stroke="#ff5a6e" stroke-width="26" opacity=".5"/><text x="820" y="640" text-anchor="end" font-family="A" font-size="30" fill="#ff9bc6">blood vessel</text>
    <path d="M520 180 L 520 60 L 820 60 L 820 120" fill="none" stroke="#b18cff" stroke-width="22" opacity=".6"/><text x="830" y="160" text-anchor="end" font-family="A" font-size="30" fill="#d9c8ff">→ ureter</text>
    <g class="pf">${[...Array(10)].map((_, i) => `<g><circle r="13" fill="${['#3ff0ff', '#ffd23f', '#fff', '#8fa3cf'][i % 4]}"/></g>`).join('')}</g>
    <g class="ra">${[...Array(6)].map((_, i) => `<path d="M0 0 L 0 70" stroke="${['#ffd23f', '#3ff0ff', '#fff'][i % 3]}" stroke-width="7" marker-end="" stroke-linecap="round"/>`).join('')}</g></svg>`, A, TK - .1, 80, 200, {
    upd: (e, t) => { if (!e._f) e._f = pathOf(NP); [...e.querySelectorAll('.pf g')].forEach((g, i) => { const ph = ((t - F) * .3 + i / 10) % 1; const keep = i % 4 === 3; let [x, y] = e._f(ph); if (ph < .05) [x, y] = [mix(140, 180, ph / .05), mix(220, 300, ph / .05)]; const gone = !keep && t > R && ph > .45; g.setAttribute('transform', `translate(${x},${y})`); g.style.opacity = t > F ? (gone ? 0 : 1) : 0 });
      [...e.querySelectorAll('.ra path')].forEach((p, i) => { const ph = ((t - R) * .8 + i / 6) % 1; p.setAttribute('transform', `translate(${200 + i * 50},${590 + ph * 40})`); p.style.opacity = t > R ? Math.sin(ph * Math.PI) : 0 }) } });
  const ST = [['F', 'FILTRATION', 'glomerulus mein khoon chhanta · paani, glucose, salts, urea → capsule', F, 'c'], ['R', 'REABSORPTION', 'tubule: glucose, amino acids, salts, zyada tar paani → wapas khoon', R, 'g'], ['U', 'URINE', 'bacha → collecting duct → ureter → bladder', U, 'v']];
  ST.forEach(([k, h, s, a, cl], i) => el(`<div class="card" style="display:flex;gap:24px;align-items:center;width:900px;padding:18px 28px;border-color:var(--${cl})"><div class="big ${cl}" style="font-size:110px">${k}</div><div><div class="h2 ${cl}" style="font-size:44px">${h}</div><div class="sub" style="font-size:28px;white-space:normal;width:680px">${s}</div></div></div>`, a, TK - .1, 960, 200 + i * 240, { snd: 'step', slide: 200 }));
  el(`<div class="ttl" style="font-size:96px">F → R → U</div>`, TK, E, 960, 200, { cx: 1, snd: 'bigpop', punch: 1 });
  trick('Nephron ka "FRUit": Filtration · Reabsorption · Urine', TK + .3, E, 960, 480);
}
// ===== s31 180 L -> 1-2 L, dialysis, nephron board =====
{ const A = ss('s31'), E = c('s31', 'last') - .1, E2 = nx('s31');
  const N1 = c('s31', 'one', 1), UR = c('s31', 'urine'), RC = c('s31', 'recycling'), HD = c('s31', 'haemodialysis');
  item(`<div class="L" style="text-align:center"><div class="sub" style="font-size:40px">roz FILTRATE</div><div class="big c" style="font-size:200px">0 L</div></div>`, (e, t) => { const v = Math.round(180 * eo(lin(t, N1, N1 + 1.2))); e.querySelector('.big').textContent = v + ' L'; S_(e, { o: win(t, N1 - .1, HD - .2, .25), x: 300, y: 260 }) });
  ev(N1, 'count');
  el(`<div style="text-align:center"><div class="sub" style="font-size:40px">URINE</div><div class="big y" style="font-size:200px">1-2 L</div></div>`, UR, HD - .2, 1300, 260, { snd: 'bigpop' });
  el(`<div class="h2" style="font-size:54px">Baaki sab <span class="g">wapas body mein</span></div>`, c('s31', 'baaki'), HD - .2, 960, 640, { cx: 1, snd: 'pop' });
  el(`<div class="stamp g" style="font-size:66px">RECYCLING GAME STRONG</div>`, RC, HD - .2, 960, 830, { cx: 1, cy: 1, r: -4, snd: 'stamp2', punch: 1 });
  // dialysis
  svgEl(`<svg width="640" height="480" viewBox="-320 -240 640 480"><rect x="-120" y="-180" width="240" height="340" rx="26" fill="#1a2a52" stroke="#5cc8ff" stroke-width="7"/><rect x="-80" y="-140" width="160" height="90" rx="12" fill="#0a1734" stroke="#3ee07a" stroke-width="4"/><path class="hb" d="M-70 -95 L -30 -95 L -15 -125 L 5 -65 L 20 -95 L 70 -95" fill="none" stroke="#3ee07a" stroke-width="5"/>
    <circle cx="0" cy="40" r="50" fill="none" stroke="#ff5a6e" stroke-width="10" class="rot" stroke-dasharray="20 12"/><path d="M-120 40 C -220 40 -260 120 -300 120 M120 40 C 220 40 260 120 300 120" fill="none" stroke="#ff5a6e" stroke-width="14"/></svg>`, HD, E, 640, 320, {
    upd: (e, t) => { e.querySelector('.rot').setAttribute('transform', `rotate(${t * 120} 0 40)`); e.querySelector('.hb').style.strokeDasharray = '400'; e.querySelector('.hb').style.strokeDashoffset = 400 - ((t * 300) % 400) } });
  el(`<div class="ttl" style="font-size:72px">HAEMODIALYSIS</div>`, HD, E, 960, 170, { cx: 1, snd: 'bigpop' });
  el(`<div class="chip" style="font-size:40px">= artificial kidney · machine se khoon saaf</div>`, HD + .4, E, 960, 860, { cx: 1, snd: 'chip' });
  // NEPHRON BOARD
  const BC = c('s31', "bowman's"), GM = c('s31', 'glomerulus'), TU = c('s31', 'tubule'), CD = c('s31', 'collecting');
  BOARD(E, E2, 'NEPHRON', '#ffd23f');
  svgEl(`<svg width="760" height="760" viewBox="0 0 760 760">
    <path class="d" data-t="${BC}" data-dur=".8" d="M260 130 C 120 130 110 330 260 330 M260 130 C 380 130 400 230 340 250 M260 330 C 380 330 400 230 340 250" fill="none" stroke="#3ff0ff" stroke-width="12" filter="url(#gl)"/>
    <g>${[...Array(8)].map((_, i) => `<circle class="p" data-t="${GM + i * .06}" cx="${255 + Math.cos(i * .8) * 40}" cy="${232 + Math.sin(i * 1.7) * 40}" r="22" fill="none" stroke="#ff5a6e" stroke-width="8"/>`).join('')}</g>
    <path class="d" data-t="${GM}" data-dur=".4" d="M160 60 L 240 200 M300 200 L 360 60" fill="none" stroke="#ff5a6e" stroke-width="10"/>
    <path class="d" data-t="${TU}" data-dur="1.2" d="M300 330 C 380 400 170 430 260 480 C 350 530 170 560 260 600 C 300 620 300 700 360 700 C 420 700 420 600 460 560 C 500 520 520 420 600 400" fill="none" stroke="#3ff0ff" stroke-width="14" stroke-linecap="round"/>
    <path class="d" data-t="${CD}" data-dur=".6" d="M600 120 L 600 740" fill="none" stroke="#b18cff" stroke-width="22" stroke-linecap="round"/></svg>`, E + .2, E2, 580, 180, { s: .95 });
  ev(BC, 'draw'); ev(GM, 'dots'); ev(TU, 'draw2'); ev(CD, 'draw3');
  const X0 = 580 + 380 * .05, Y0 = 180 + 380 * .05, P = (x, y) => [X0 + x * .95, Y0 + y * .95];
  [["Bowman's capsule", BC, 360, 300, 150, 200, '#3ff0ff'], ['Glomerulus', GM, 360, 520, 255, 240, '#ff5a6e'], ['Tubule', TU, 1560, 620, 420, 640, '#3ff0ff'], ['Collecting duct', CD, 1560, 320, 600, 300, '#b18cff']].forEach(([n, a, lx, ly, px, py, col], i) => { const [qx, qy] = P(px, py); lab(n, a + .3, E2, lx, ly, qx, qy, col, ['lab', 'lab2', 'lab3'][i % 3]) });
  el(`<div class="stamp y" style="font-size:56px">4 LABELS = FULL MARKS</div>`, c('s31', 'bas'), E2, 960, 970, { cx: 1, cy: 1, r: -3, snd: 'stamp' });
}
// ===== s32 plant excretion =====
{ const A = ss('s32'), E = nx('s32'), OX = c('s32', 'oxygen'), LF = c('s32', 'leaves'), VA = c('s32', 'vacuoles'), RS = c('s32', 'resins'), SO = c('s32', 'soil');
  el(`<div class="ttl" style="font-size:80px">PLANTS ka <span class="g">simple style</span></div>`, A, E, 960, 130, { cx: 1, dy: -40 });
  svgEl(`<svg width="760" height="820" viewBox="-380 -410 760 820"><path d="M-30 330 L -20 -60 L 20 -60 L 30 330 Z" fill="#8a5a2a" stroke="#c8925a" stroke-width="5"/><circle cx="0" cy="-170" r="210" fill="rgba(62,224,122,.3)" stroke="#3ee07a" stroke-width="6"/>
    <ellipse cx="0" cy="340" rx="300" ry="40" fill="#5a3a1a"/><path d="M0 330 C -60 370 -160 380 -230 400 M0 330 C 60 380 160 380 230 400" stroke="#c8925a" stroke-width="10" fill="none"/>
    <g class="lf">${[...Array(5)].map(() => `<path d="M0 -18 C 24 -18 30 12 0 22 C -30 12 -24 -18 0 -18 Z" fill="#ffd23f"/>`).join('')}</g><g class="ox">${[...Array(5)].map(() => `<circle r="14" fill="url(#o2g)"/>`).join('')}</g>
    <g class="rs">${[...Array(3)].map((_, i) => `<path d="M${-22 + i * 22} ${80 + i * 50} c 8 0 10 18 0 22 c -10 -4 -8 -22 0 -22 Z" fill="#ff9a4d"/>`).join('')}</g><g class="sw">${[...Array(6)].map(() => `<circle r="8" fill="#8fa3cf"/>`).join('')}</g></svg>`, A, E, 120, 220, {
    s: .95, upd: (e, t) => { [...e.querySelectorAll('.lf path')].forEach((p, i) => { const ph = ((t - LF) * .35 + i / 5) % 1; p.setAttribute('transform', `translate(${-150 + i * 70 + Math.sin(ph * 8) * 30},${-120 + ph * 450}) rotate(${ph * 300})`); p.style.opacity = t > LF ? 1 - lin(ph, .85, 1) : 0 });
      [...e.querySelectorAll('.ox circle')].forEach((p, i) => { const ph = ((t - OX) * .5 + i / 5) % 1; p.setAttribute('cx', -160 + i * 80); p.setAttribute('cy', -300 - ph * 100); p.style.opacity = t > OX ? Math.sin(ph * Math.PI) : 0 });
      e.querySelector('.rs').style.opacity = lin(t, RS, RS + .4);
      [...e.querySelectorAll('.sw circle')].forEach((p, i) => { const ph = ((t - SO) * .6 + i / 6) % 1; p.setAttribute('cx', (i - 2.5) * 70); p.setAttribute('cy', 350 + ph * 40); p.style.opacity = t > SO ? Math.sin(ph * Math.PI) : 0 }) } });
  [['O₂ + extra paani → stomata se bahar', OX, 'c'], ['Waste → purani leaves → gir jaati', LF, 'y'], ['Kuch vacuoles mein', VA, 'g'], ['Purane xylem: resins + gums', RS, 'o'], ['Kuch soil mein', SO, 'm']].forEach(([s, a, cl], i) => el(`<div class="chip ${cl}" style="font-size:40px">${i + 1} · ${s}</div>`, a, E, 960, 280 + i * 125, { snd: i % 2 ? 'chip2' : 'chip', slide: 160 }));
}
// ===== s34 RECAP speedrun =====
{ const A = ss('s34'), E = nx('s34');
  const R1 = c('s34', 'roti'), R2 = c('s34', 'saans'), R3 = c('s34', 'khoon'), R4 = c('s34', 'waste');
  el(`<div class="tag pk" style="font-size:52px">1-MIN RECAP · SPEEDRUN</div>`, A, E, 960, 70, { cx: 1, snd: 'chest', punch: 1 });
  svgEl(`<svg width="600" height="1000" viewBox="0 0 600 1000">${BODY({ lungs: .2, heart: .2, gut: .2, kid: .2 })}</svg>`, A + .2, E, 660, 120, {
    s: .9, upd: (e, t) => { const on = (cls, a) => { const g = e.querySelector('.' + cls); g.style.opacity = t > a ? 1 : .25; g.style.filter = t > a && t < a + 2.5 ? `drop-shadow(0 0 ${10 + 8 * Math.sin(t * 8)}px #fff)` : '' };
      on('gut', R1); on('lungs', R2); on('heart', R3); on('kid', R4) } });
  const RC = [['ROTI', 'Mooh: Amylase · Pet: Pepsin · Pancreas: Trypsin + Lipase · Villi', R1, 'g', 90, 230], ['SAANS', 'Glucose → Pyruvate · Yeast: Ethanol · Muscle: Lactic · Mito: MAX', R2, 'c', 1300, 230], ['KHOON', 'Double circulation · Right = Raw · Left = Life', R3, 'r', 90, 640], ['WASTE', 'Nephron: F → R → U', R4, 'y', 1300, 640]];
  RC.forEach(([h, s, a, cl, x, y], i) => el(`<div class="card" style="width:540px;padding:20px 26px;border-color:var(--${cl})"><div class="tag ${cl}" style="display:inline-block;font-size:40px">${h}</div><div class="h2" style="font-size:34px;white-space:normal;margin-top:14px;line-height:1.3">${s}</div></div>`, a, E, x, y, { snd: 'card', dy: 60 }));
}
// ===== s35 4 diagrams + end =====
{ const A = ss('s35'), E = END - .2;
  el(`<div class="ttl" style="font-size:80px">4 DIAGRAMS <span class="y">PRACTICE KARO</span></div>`, A, E, 960, 120, { cx: 1, dy: -40 });
  const D = [['STOMATA', c('s35', 'stomata'), `<g transform="translate(150,150) scale(.7)"><path d="M-14 -150 C -120 -150 -130 -60 -130 0 C -130 60 -120 150 -14 150 C -46 100 -54 50 -54 0 C -54 -50 -46 -100 -14 -150 Z M14 -150 C 120 -150 130 -60 130 0 C 130 60 120 150 14 150 C 46 100 54 50 54 0 C 54 -50 46 -100 14 -150 Z" fill="rgba(62,224,122,.3)" stroke="#7dffb0" stroke-width="8"/></g>`, '#3ee07a'],
    ['ALIMENTARY CANAL', c('s35', 'alimentary'), `<g transform="translate(40,-10) scale(.34)">${gutSVG(null)}</g>`, '#ff9a4d'],
    ['HEART', c('s35', 'heart'), `<g transform="translate(20,0) scale(.33)"><path d="M400 760 C 260 680 120 560 130 380 C 135 250 230 200 300 230 C 340 205 380 210 400 236 C 430 206 520 196 580 230 C 680 270 690 420 650 520 C 610 620 500 700 400 760 Z" fill="rgba(255,90,110,.2)" stroke="#ff8a9a" stroke-width="16"/><path d="M470 250 C 460 120 560 70 630 130" stroke="#ff3b55" stroke-width="40" fill="none"/><path d="M360 250 C 360 150 300 110 220 140" stroke="#3b7bff" stroke-width="34" fill="none"/></g>`, '#ff5a6e'],
    ['NEPHRON', c('s35', 'nephron'), `<g transform="translate(20,10) scale(.36)"><path d="M260 130 C 120 130 110 330 260 330 M260 130 C 380 130 400 230 340 250 M260 330 C 380 330 400 230 340 250" fill="none" stroke="#3ff0ff" stroke-width="16"/><path d="M300 330 C 380 400 170 430 260 480 C 350 530 170 560 260 600 C 300 620 300 700 360 700 C 420 700 420 600 460 560 C 500 520 520 420 600 400" fill="none" stroke="#3ff0ff" stroke-width="16"/><path d="M600 120 L 600 740" stroke="#b18cff" stroke-width="26"/></g>`, '#ffd23f']];
  const OUT = c('s35', 'doubt') - .1;
  D.forEach(([n, a, g, col], i) => { const x = 230 + (i % 2) * 760, y = 230 + Math.floor(i / 2) * 330;
    item(`<div class="L card" style="width:700px;height:300px;border-color:${col};display:flex;align-items:center;gap:20px;padding:10px 26px"><svg width="300" height="280" viewBox="0 0 300 300" style="overflow:visible">${g}</svg><div class="h2" style="font-size:44px;white-space:normal;color:${col}">${n}</div></div>`, (e, t) => {
      const q = eio(lin(t, OUT, OUT + .6)); S_(e, { o: Math.min(lin(t, a, a + .25), 1 - lin(t, c('s35', 'science') - .3, c('s35', 'science'))), x: mix(x, 60 + i * 455, q), y: mix(y, 250, q), s: (t < a ? 0 : pop(t, a, .35)) * mix(1, .6, q) }) }); ev(a, 'card') });
  el(`<div class="h2" style="font-size:58px;text-align:center">Ab <span class="g">koi doubt nahi</span>... bacha hai? <span class="y">comment karo</span></div>`, OUT, c('s35', 'science') - .3, 960, 600, { cx: 1, snd: 'pop' });
  item(`<img class="L" src="assets/pack/p1.jpg" style="width:380px;border-radius:16px;border:6px solid var(--y);box-shadow:0 0 60px rgba(255,210,63,.45)">`, (e, t) => { const a = c('s35', 'science'); S_(e, { o: win(t, a, E), x: 360, y: 240 + (1 - eo(lin(t, a, a + .5))) * 800, r: -4, s: .95 }) }); ev(c('s35', 'science'), 'whoosh');
  el(`<div class="chip y" style="font-size:46px">Science Pack · link description mein</div>`, c('s35', 'link'), E, 860, 420, { snd: 'chip' });
  el(`<div class="chip pk" style="font-size:46px">Class 10 dost ko BHEJO</div>`, c('s35', 'bhejo') - .4, E, 860, 560, { snd: 'chip2' });
  el(`<div class="ttl" style="font-size:90px">LIFE PROCESSES <span class="g">✓</span></div>`, c('s35', 'bhejo'), E, 860, 720, { snd: 'stamp2', punch: 1 });
}

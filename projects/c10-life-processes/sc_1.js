// ===== characters + body map =====
var EYES = (x, y, s = 1) => `<g transform="translate(${x},${y}) scale(${s})"><ellipse cx="-10" cy="0" rx="5" ry="7" fill="#0a1430"/><ellipse cx="10" cy="0" rx="5" ry="7" fill="#0a1430"/><circle cx="-8" cy="-3" r="2" fill="#fff"/><circle cx="12" cy="-3" r="2" fill="#fff"/><path d="M-7 12 Q0 18 7 12" stroke="#0a1430" stroke-width="3" fill="none" stroke-linecap="round"/></g>`;
var ROTI = (r = 46) => `<g><circle r="${r}" fill="url(#rotig)" stroke="#ffe8b8" stroke-width="3"/><circle cx="${-r * .45}" cy="${-r * .4}" r="${r * .12}" fill="#a8642a" opacity=".7"/><circle cx="${r * .5}" cy="${r * .3}" r="${r * .1}" fill="#a8642a" opacity=".6"/><circle cx="${-r * .2}" cy="${r * .55}" r="${r * .08}" fill="#a8642a" opacity=".6"/>${EYES(0, -2, r / 46)}</g>`;
var O2C = (r = 42) => `<g><circle r="${r}" fill="url(#o2g)" stroke="#e9fdff" stroke-width="3"/><text y="${r * .62}" text-anchor="middle" font-family="A" font-size="${r * .55}" fill="#0a4a66">O₂</text>${EYES(0, -r * .18, r / 46)}</g>`;
var DROP = (r = 44) => `<g><path d="M0 ${-r * 1.5} C ${r * .9} ${-r * .4} ${r} ${-r * .1} ${r} ${r * .25} A ${r} ${r} 0 1 1 ${-r} ${r * .25} C ${-r} ${-r * .1} ${-r * .9} ${-r * .4} 0 ${-r * 1.5} Z" fill="url(#rbc)" stroke="#ffc0c8" stroke-width="3"/>${EYES(0, r * .15, r / 46)}</g>`;
var GLU = (s = 40) => `<g><rect x="${-s}" y="${-s}" width="${2 * s}" height="${2 * s}" rx="${s * .25}" fill="#fff7d6" stroke="#ffd23f" stroke-width="4"/><text y="${s * .2}" text-anchor="middle" font-family="A" font-size="${s * .55}" fill="#b07a00">GLU</text></g>`;
// body map (viewBox 0 0 600 1000)
var BODY_OUT = 'M240 190 Q300 206 360 190 L382 200 Q470 215 492 282 L522 520 Q527 562 500 566 L472 560 L450 332 L442 600 Q442 642 432 700 L420 960 Q420 986 395 986 L362 986 Q340 986 340 960 L312 702 L300 690 L288 702 L260 960 Q260 986 238 986 L205 986 Q180 986 180 960 L168 700 Q158 642 158 600 L150 332 L128 560 L100 566 Q73 562 78 520 L108 282 Q130 215 218 200 Z';
var GUT = 'M300 150 L300 200 L300 330 C 300 360 330 370 350 370 C 400 372 410 420 380 440 C 350 460 300 450 280 455 C 230 465 240 490 270 495 C 330 502 360 505 350 525 C 340 545 260 535 245 552 C 232 570 300 585 330 580';
var BODY = (o = {}) => `<path d="${BODY_OUT}" fill="rgba(63,240,255,.05)" stroke="#3ff0ff" stroke-width="5" filter="url(#gl)"/><circle cx="300" cy="112" r="72" fill="rgba(63,240,255,.05)" stroke="#3ff0ff" stroke-width="5" filter="url(#gl)"/>
  <g class="lungs" opacity="${o.lungs || .35}"><path d="M286 250 C 240 240 205 300 210 380 C 214 420 270 420 286 390 Z" fill="rgba(63,240,255,.15)" stroke="#3ff0ff" stroke-width="4"/><path d="M314 250 C 360 240 395 300 390 380 C 386 420 330 420 314 390 Z" fill="rgba(63,240,255,.15)" stroke="#3ff0ff" stroke-width="4"/></g>
  <g class="heart" opacity="${o.heart || .35}"><path d="M318 312 C 318 296 342 292 346 310 C 350 292 374 296 372 314 C 370 332 346 346 346 356 C 342 344 318 332 318 312 Z" fill="rgba(255,90,110,.5)" stroke="#ff5a6e" stroke-width="4"/></g>
  <g class="gut" opacity="${o.gut || .35}"><path d="${GUT}" fill="none" stroke="#3ee07a" stroke-width="12" stroke-linecap="round" stroke-linejoin="round" opacity=".7"/></g>
  <g class="kid" opacity="${o.kid || .35}"><path d="M250 455 C 225 455 220 500 245 510 C 258 512 258 490 252 482 C 262 470 262 455 250 455Z" fill="rgba(255,210,63,.4)" stroke="#ffd23f" stroke-width="4"/><path d="M350 455 C 375 455 380 500 355 510 C 342 512 342 490 348 482 C 338 470 338 455 350 455Z" fill="rgba(255,210,63,.4)" stroke="#ffd23f" stroke-width="4"/></g>`;

// ===== s01 HOOK =====
{ const A = ss('s01'), E = nx('s01');
  const T1 = c('s01', 'life'), T2 = c('s01', 'shot'), OUTT = c('s01', 'hum', 2) - .1;
  el(`<div class="tag c" style="font-size:44px">CLASS 10 · SCIENCE · BIOLOGY</div>`, c('s01', 'class'), OUTT, 960, 210, { cx: 1, snd: 'chip' });
  item(`<div class="L" style="width:1920px"><div class="big" style="text-align:center;font-size:250px;letter-spacing:4px">${'LIFE PROCESSES'.split('').map(ch => `<span style="display:inline-block">${ch === ' ' ? '&nbsp;' : ch}</span>`).join('')}</div></div>`, (e, t) => {
    [...e.querySelectorAll('span')].forEach((s, i) => { const a = T1 + i * .035; s.style.transform = `translateY(${(1 - eo(lin(t, a, a + .35))) * -260}px)`; s.style.opacity = lin(t, a, a + .15) });
    const up = eio(lin(t, OUTT, OUTT + .6)); S_(e, { o: Math.min(lin(t, T1 - .1, T1), 1 - lin(t, c('s01', 'safar', 1) - .3, c('s01', 'safar', 1))), x: 0, y: mix(300, 40, up), s: mix(1, .5, up) }) });
  ev(T1, 'slam'); PUNCH.push(T1 + .4); SHAKE.push(T1 + .4);
  el(`<div class="stamp y" style="font-size:120px">ONE SHOT</div>`, T2, OUTT, 960, 700, { cx: 1, cy: 1, r: -5, snd: 'stamp', punch: 1 });
  el(`<div class="card" style="display:flex;align-items:center;gap:26px;padding:22px 40px;border-color:var(--g)"><div class="big g" style="font-size:110px">0</div><div class="h2" style="font-size:56px">DOUBT</div></div>`, c('s01', 'doubt'), OUTT, 330, 860, { cx: 1, cy: 1, snd: 'pop', r: -3 });
  el(`<div class="chip pk" style="font-size:46px">NO CAP</div>`, c('s01', 'cap'), OUTT, 1580, 860, { cx: 1, cy: 1, snd: 'chip2', r: 4 });
  el(`<div class="chip r" style="font-size:46px">RATTA <span class="r">✕</span></div>`, c('s01', 'ratta'), OUTT, 960, 900, { cx: 1, cy: 1, snd: 'buzz' });
  // body map with three travellers
  const B0 = c('s01', 'roti') - .25, SF = c('s01', 'safar', 1);
  const pR = pathOf('M300 150 L300 330 C 300 360 330 370 350 370 C 400 372 410 420 380 440 C 350 460 300 450 280 455 C 230 465 240 490 270 495'), pO = pathOf('M300 120 L300 260 C 300 290 260 300 250 330'), pB = pathOf('M345 330 C 420 300 470 350 480 450 C 490 520 430 560 345 520 C 260 480 180 420 230 340 C 260 290 300 300 345 330');
  svgEl(`<svg width="600" height="1000" viewBox="0 0 600 1000">${BODY({ lungs: .6, heart: .7, gut: .6, kid: .5 })}<g class="cr">${ROTI(40)}</g><g class="co">${O2C(36)}</g><g class="cb">${DROP(34)}</g></svg>`, B0, E, 660, 60, {
    s: .98, upd: (e, t) => { const q = eio(lin(t, SF, SF + 2.2));
      const put = (cls, a, f, q2) => { const g = e.querySelector(cls); const [x, y] = f(q2); const k = t < a ? 0 : pop(t, a, .35); g.setAttribute('transform', `translate(${x},${y}) scale(${k})`) };
      put('.cr', c('s01', 'roti'), pR, q); put('.co', c('s01', 'saans'), pO, q); put('.cb', c('s01', 'boond'), pB, (q * 1.6) % 1) } });
  ev(c('s01', 'roti'), 'char'); ev(c('s01', 'saans'), 'char'); ev(c('s01', 'boond'), 'char'); ev(SF, 'travel');
  el(`<div class="chip y" style="font-size:40px">1 · Roti ka safar</div>`, c('s01', 'roti'), E, 240, 330, { cx: 1, snd: 'chip' });
  el(`<div class="chip" style="font-size:40px">2 · Saans ka safar</div>`, c('s01', 'saans'), E, 240, 450, { cx: 1, snd: 'chip' });
  el(`<div class="chip r" style="font-size:40px">3 · Khoon ki boond</div>`, c('s01', 'boond'), E, 240, 570, { cx: 1, snd: 'chip' });
  el(`<div class="stamp g" style="font-size:78px;text-align:center;line-height:1.1">SAFAR KHATAM<br>= CHAPTER KHATAM</div>`, c('s01', 'khatam', 1), E, 1560, 520, { cx: 1, cy: 1, r: 5, snd: 'stamp2', punch: 1 });
}

// ===== s02 GAME MAP =====
{ const A = ss('s02'), E = nx('s02');
  const ICON = [`<path d="M-28 10 C -28 -30 10 -36 30 -30 C 34 -6 20 30 -20 28 Z" fill="url(#leafg)"/><path d="M-22 24 L 22 -24" stroke="#0a3a20" stroke-width="4"/>`,
    `<path d="M-6 -30 C -30 -34 -40 0 -36 22 C -32 34 -10 32 -6 20 Z M6 -30 C 30 -34 40 0 36 22 C 32 34 10 32 6 20 Z" fill="#3ff0ff"/>`,
    `<path d="M0 30 C -40 4 -38 -30 -16 -30 C -6 -30 0 -22 0 -16 C 0 -22 6 -30 16 -30 C 38 -30 40 4 0 30 Z" fill="#ff5a6e"/>`,
    `<path d="M-6 -32 C -40 -32 -40 32 -6 32 C 8 32 8 12 0 4 C 8 -4 8 -32 -6 -32 Z" fill="#ffd23f"/>`];
  const CU = [c('s02', 'one'), c('s02', 'two'), c('s02', 'three'), c('s02', 'four')], COL = ['#3ee07a', '#3ff0ff', '#ff5a6e', '#ffd23f'], NM = ['NUTRITION', 'RESPIRATION', 'TRANSPORT', 'EXCRETION'];
  const SUBT = ['Khaana kaise milta hai', 'Energy kaise nikalti hai', 'Body mein ghoomta kaise', 'Kachra bahar kaise'];
  const NX = [250, 640, 1030, 1420], NY = [620, 490, 670, 510];
  const road = `M60 700 C 150 700 160 620 ${NX[0]} 620 C 420 620 470 490 ${NX[1]} 490 C 820 490 850 670 ${NX[2]} 670 C 1210 670 1240 510 ${NX[3]} 510 C 1580 510 1640 620 1790 620`;
  const CK = c('s02', 'checkpoint'), RC = c('s02', 'recap');
  svgEl(`<svg width="1920" height="1080" viewBox="0 0 1920 1080"><path class="d" data-t="${A + .1}" data-dur="1.4" d="${road}" fill="none" stroke="#3ff0ff" stroke-width="10" stroke-dasharray="1 1" stroke-linecap="round" filter="url(#gl)" opacity=".8"/>
    ${NX.map((x, i) => `<g transform="translate(${x},${NY[i]})"><circle r="78" fill="#0a1734" stroke="${COL[i]}" stroke-width="8" filter="url(#gl)"/><g class="lk${i}"><rect x="-22" y="-6" width="44" height="36" rx="6" fill="#8fa3cf"/><path d="M-14 -6 V-18 A14 14 0 0 1 14 -18 V-6" stroke="#8fa3cf" stroke-width="7" fill="none"/></g><g class="ic${i}" transform="scale(1.4)">${ICON[i]}</g></g>`).join('')}
    ${[0, 1, 2, 3].map(i => `<g class="fl${i}" transform="translate(${NX[i] + 120},${NY[i] - 70})"><line x1="0" y1="0" x2="0" y2="70" stroke="#fff" stroke-width="5"/><path d="M0 0 L44 12 L0 26 Z" fill="${COL[i]}"/></g>`).join('')}
    <g class="chest" transform="translate(1790,620)"><rect x="-64" y="-30" width="128" height="80" rx="12" fill="#8a5a1a" stroke="#ffd23f" stroke-width="6"/><path class="lid" d="M-64 -30 Q0 -80 64 -30 Z" fill="#a8722a" stroke="#ffd23f" stroke-width="6"/><rect x="-10" y="-14" width="20" height="24" rx="4" fill="#ffd23f"/></g></svg>`, A, E, 0, 0, {
    upd: (e, t) => { CU.forEach((a, i) => { const k = t < a ? 0 : pop(t, a, .4); e.querySelector('.ic' + i).setAttribute('transform', `scale(${1.4 * k})`); e.querySelector('.lk' + i).style.opacity = t < a ? 1 : 0 });
      [0, 1, 2, 3].forEach(i => { const a = CK + i * .12; e.querySelector('.fl' + i).style.opacity = t < a ? 0 : 1; e.querySelector('.fl' + i).style.transform = `scale(${t < a ? 0 : pop(t, a, .3)})`; e.querySelector('.fl' + i).style.transformBox = 'fill-box' });
      const ch = e.querySelector('.chest'); const k = t < RC ? .0 : pop(t, RC, .4); ch.style.opacity = t < RC - .2 ? .25 : 1; ch.querySelector('.lid').setAttribute('transform', `translate(0,${-12 * Math.max(0, Math.sin(t * 5)) * (t > RC ? 1 : 0)})`) } });
  CU.forEach((a, i) => { el(`<div style="text-align:center"><div class="tag" style="background:${COL[i]};font-size:34px;display:inline-block">LEVEL ${i + 1}</div><div class="h2" style="font-size:40px;margin-top:8px">${NM[i]}</div><div class="sub" style="font-size:28px;color:#9fb3d9">${SUBT[i]}</div></div>`, a, E, NX[i], NY[i] + (i % 2 ? -250 : 100), { cx: 1, dy: 40 }); ev(a, 'unlock') });
  el(`<div class="chip pk" style="font-size:38px">CHECKPOINT = pause + answer</div>`, CK, E, 960, 920, { cx: 1, snd: 'chip2' }); [0, 1, 2, 3].forEach(i => ev(CK + i * .12, 'flag'));
  el(`<div class="chip y" style="font-size:40px">1-MIN RECAP</div>`, RC, E, 1790, 750, { cx: 1, snd: 'chest' });
  el(`<div class="ttl" style="font-size:84px">CHAPTER = <span class="c">4 LEVELS</span> KA GAME</div>`, A + .1, E, 960, 80, { cx: 1, dy: -40 });
}

// ===== s03 SLEEPING DOG =====
{ const A = ss('s03'), E = nx('s03'), LP = c('s03', 'life') - .1;
  const DOG = `<g><ellipse cx="0" cy="70" rx="260" ry="34" fill="rgba(63,240,255,.12)"/><path class="tail" d="M170 40 C 230 30 250 -10 225 -40" stroke="#e9b97a" stroke-width="22" fill="none" stroke-linecap="round"/>
    <g class="chest"><path d="M-190 60 C -230 -10 -150 -110 0 -110 C 150 -110 220 -40 200 60 Z" fill="#e9b97a" stroke="#fff3df" stroke-width="5"/></g>
    <g transform="translate(-170,10)"><ellipse rx="95" ry="70" fill="#f2c98d" stroke="#fff3df" stroke-width="5"/><path d="M-60 -50 C -110 -40 -120 40 -70 50 Z" fill="#b87b3e"/><ellipse cx="-88" cy="18" rx="26" ry="20" fill="#3a2414"/><path d="M-30 -8 Q -14 2 2 -8" stroke="#3a2414" stroke-width="6" fill="none" stroke-linecap="round"/><path d="M22 -14 Q 38 -4 54 -14" stroke="#3a2414" stroke-width="6" fill="none" stroke-linecap="round"/></g></g>`;
  svgEl(`<svg width="900" height="600" viewBox="-450 -300 900 600">${DOG}<g class="z"><text font-family="A" font-size="70" fill="#5cc8ff">z</text><text font-family="A" font-size="54" fill="#5cc8ff">z</text><text font-family="A" font-size="40" fill="#5cc8ff">z</text></g>
    <g class="gears" opacity="0"><g class="g1" transform="translate(-20,-30)"><circle r="44" fill="none" stroke="#3ff0ff" stroke-width="12" stroke-dasharray="14 10"/><circle r="16" fill="#3ff0ff"/></g><g class="g2" transform="translate(60,10)"><circle r="30" fill="none" stroke="#ffd23f" stroke-width="10" stroke-dasharray="10 8"/><circle r="10" fill="#ffd23f"/></g></g></svg>`, A, LP + .2, 160, 260, {
    s: 1.3, upd: (e, t) => { const br = Math.sin(t * 2.4); e.querySelector('.chest').setAttribute('transform', `translate(0,${-br * 6}) scale(1,${1 + br * .04})`);
      [...e.querySelectorAll('.z text')].forEach((z, i) => { const ph = (t * .5 + i * .33) % 1; z.setAttribute('x', -300 + ph * 60 + i * 20); z.setAttribute('y', -120 - ph * 150); z.style.opacity = Math.sin(ph * Math.PI) });
      const g = e.querySelector('.gears'); g.style.opacity = lin(t, c('s03', 'kaam'), c('s03', 'kaam') + .3) * .9; e.querySelector('.g1').setAttribute('transform', `translate(-20,-30) rotate(${t * 90})`); e.querySelector('.g2').setAttribute('transform', `translate(60,10) rotate(${-t * 130})`);
      e.querySelector('.tail').setAttribute('transform', `rotate(${Math.sin(t * 1.2) * 4} 170 40)`) } });
  el(`<div class="chip y" style="font-size:52px">ZINDA HAI?</div>`, c('s03', 'zinda'), LP, 380, 210, { cx: 1, snd: 'chip' });
  el(`<div class="chip g" style="font-size:46px">SAANS le raha hai ✓</div>`, c('s03', 'saans'), LP, 380, 830, { cx: 1, snd: 'tick' });
  el(`<div class="chip" style="font-size:40px">sote waqt bhi andar ka kaam: ON</div>`, c('s03', 'kaam'), LP, 1440, 230, { cx: 1, snd: 'chip2' });
  const RP = [['REPAIR', 'repair', 'var(--b)'], ['MAINTENANCE', 'maintenance', 'var(--v)']];
  RP.forEach(([s, w, col], i) => el(`<div class="card" style="border-color:${col};padding:18px 36px"><span class="h2" style="font-size:52px">${s}</span></div>`, c('s03', w), LP, [1230, 1600][i], 400, { cx: 1, snd: 'card' }));
  // battery
  const EN = c('s03', 'energy', 1), KH = c('s03', 'khaane', 1);
  svgEl(`<svg width="420" height="190" viewBox="0 0 420 190"><rect x="6" y="20" width="360" height="150" rx="24" fill="#0a1734" stroke="#3ee07a" stroke-width="8"/><rect x="370" y="70" width="34" height="50" rx="8" fill="#3ee07a"/><rect class="fill" x="22" y="36" width="0" height="118" rx="14" fill="#3ee07a"/><text x="186" y="118" text-anchor="middle" font-family="A" font-size="70" fill="#fff">ENERGY</text></svg>`, EN, LP, 1180, 560, {
    upd: (e, t) => e.querySelector('.fill').setAttribute('width', 328 * eo(lin(t, KH, KH + 1.2))) }); ev(EN, 'pop');
  svgEl(`<svg width="120" height="120" viewBox="-60 -60 120 120">${ROTI(46)}</svg>`, KH, LP, 1000, 590, { snd: 'char', upd: () => 0, zoom: t => 1 }); ev(KH + .2, 'fill');
  // LIFE PROCESSES definition
  el(`<div class="ttl" style="font-size:120px">LIFE PROCESSES</div>`, LP, E, 960, 160, { cx: 1, snd: 'bigpop', punch: 1 });
  el(`<div class="sub" style="font-size:44px">= kaam jo body ko <span class="y">zinda + maintained</span> rakhte hain</div>`, LP + .4, E, 960, 300, { cx: 1 });
  const C4 = [['Nutrition', '#3ee07a'], ['Respiration', '#3ff0ff'], ['Transportation', '#ff5a6e'], ['Excretion', '#ffd23f']];
  C4.forEach(([n, col], i) => el(`<div class="card" style="width:400px;text-align:center;border-color:${col};box-shadow:0 0 30px ${col}55"><div class="h2" style="font-size:46px;color:${col}">${n}</div></div>`, LP + .7 + i * .18, E, 110 + i * 440, 480, { snd: 'chip', dy: 80 }));
  svgEl(`<svg width="160" height="160" viewBox="-80 -80 160 160">${ROTI(60)}</svg>`, c('s03', 'shuru'), E, 880, 700, { snd: 'char', zoom: t => 1 + .06 * Math.sin(t * 8) });
}

// ===== LEVEL 1: s04 auto vs hetero =====
{ const A = LV[0].a + 2.3, E = nx('s04');
  el(`<div class="ttl" style="font-size:90px">NUTRITION ke <span class="g">2 tareeke</span></div>`, c('s04', 'do') - .1, E, 960, 150, { cx: 1, nopop: 1, dy: -40 });
  const AU = c('s04', 'autotrophic'), HE = c('s04', 'heterotrophic');
  el(`<div class="card" style="width:780px;height:640px;border-color:var(--g);box-shadow:0 0 40px rgba(62,224,122,.3)"><div class="tag g" style="display:inline-block;font-size:44px">AUTOTROPHIC</div><div class="h2" style="font-size:44px;margin-top:26px;white-space:normal">Khud ka khaana <span class="g">khud banao</span></div></div>`, AU, E, 130, 290, { snd: 'card', slide: -300 });
  el(`<div class="card" style="width:780px;height:640px;border-color:var(--pk);box-shadow:0 0 40px rgba(255,111,174,.3)"><div class="tag pk" style="display:inline-block;font-size:44px">HETEROTROPHIC</div><div class="h2" style="font-size:44px;margin-top:26px;white-space:normal">Dusron pe <span class="pk">depend</span></div></div>`, HE, E, 1010, 290, { snd: 'card', slide: 300 });
  // plant cooking sugar
  svgEl(`<svg width="560" height="380" viewBox="-280 -190 560 380"><g class="sun"><circle cx="-190" cy="-110" r="46" fill="#ffd23f" filter="url(#gl)"/>${[...Array(8)].map((_, i) => `<line x1="-190" y1="-110" x2="${-190 + Math.cos(i * .785) * 80}" y2="${-110 + Math.sin(i * .785) * 80}" stroke="#ffd23f" stroke-width="6" stroke-dasharray="0 52 28"/>`).join('')}</g>
    <path d="M-20 170 C -10 80 -10 20 0 -40" stroke="#3ee07a" stroke-width="12" fill="none"/><path d="M0 -40 C -120 -60 -140 60 -10 40 Z" fill="url(#leafg)"/><path d="M0 0 C 120 -40 150 70 10 70 Z" fill="url(#leafg)"/><g class="sug" transform="translate(160,-60)">${GLU(34)}</g></svg>`, c('s04', 'khud', 1), E, 240, 470, {
    upd: (e, t) => { e.querySelector('.sun').setAttribute('transform', `rotate(${t * 20} -190 -110)`); const a = c('s04', 'banao') + .1; const k = t < a ? 0 : pop(t, a, .4); e.querySelector('.sug').setAttribute('transform', `translate(160,${-60 - 20 * Math.sin(t * 3)}) scale(${k})`) } });
  ev(c('s04', 'banao') + .1, 'pop');
  el(`<div class="chip g" style="font-size:40px">Green plants</div>`, c('s04', 'green'), E, 520, 760, { cx: 1, snd: 'chip' });
  el(`<div class="stamp g" style="font-size:64px">FULL SELF-MADE</div>`, c('s04', 'self'), E, 690, 860, { cx: 1, cy: 1, r: -6, snd: 'stamp' });
  [['Hum', 'hum'], ['Animals', 'animals'], ['Fungi', 'fungi']].forEach(([s, w], i) => el(`<div class="chip pk" style="font-size:46px">${s}</div>`, c('s04', w), E, 1180 + i * 230, 520 + (i % 2) * 60, { cx: 1, snd: 'chip' }));
  svgEl(`<svg width="320" height="220" viewBox="-160 -110 320 220"><ellipse cx="0" cy="50" rx="150" ry="40" fill="#2a3e6e" stroke="#8fa3cf" stroke-width="5"/><path d="M-150 50 Q 0 150 150 50" fill="#1b2b52" stroke="#8fa3cf" stroke-width="5"/><g transform="translate(-40,10)">${ROTI(52)}</g><g transform="translate(55,20) rotate(15)">${ROTI(40)}</g></svg>`, HE + .3, E, 1270, 680, { snd: 'char' });
}

// ===== s05 + s06 LEAF KITCHEN + EQUATION =====
{ const A = ss('s05'), E = c('s06', 'plot') - .1;
  el(`<div class="ttl" style="font-size:84px">PHOTOSYNTHESIS = <span class="g">LEAF KI KITCHEN</span></div>`, A, E, 960, 110, { cx: 1, dy: -40 });
  const CO = c('s05', 'carbon'), PA = c('s05', 'paani'), SU = c('s05', 'sunlight', 1), CH = c('s05', 'chlorophyll', 1), GL = c('s05', 'glucose');
  svgEl(`<svg width="760" height="620" viewBox="-380 -310 760 620">
    <path class="d" data-t="${A}" data-dur=".9" d="M-300 120 C -260 -160 120 -260 320 -230 C 300 -20 120 230 -300 120 Z" fill="none" stroke="#3ee07a" stroke-width="8" filter="url(#gl)"/>
    <path class="f" data-t="${A + .5}" d="M-300 120 C -260 -160 120 -260 320 -230 C 300 -20 120 230 -300 120 Z" fill="rgba(62,224,122,.22)"/>
    <path class="d" data-t="${A + .4}" data-dur=".8" d="M-300 120 C -120 20 120 -120 320 -230 M-150 40 L -170 -60 M-60 -10 L -40 -120 M40 -60 L 60 -170 M-120 30 L -40 90 M-20 -30 L 80 30 M80 -90 L 180 -40" fill="none" stroke="#2fb867" stroke-width="5"/>
    <g class="chl">${[[-90, -20], [-20, -70], [60, -110], [-150, 40], [20, 0], [120, -60]].map(([x, y]) => `<ellipse cx="${x}" cy="${y}" rx="26" ry="14" fill="#1fd36a" stroke="#c8ffd9" stroke-width="3"/>`).join('')}</g>
    <g class="sunb"><circle cx="300" cy="-270" r="40" fill="#ffd23f" filter="url(#gl2)"/><path d="M270 -240 L 20 -40 L 60 -10 L 290 -220 Z" fill="rgba(255,210,63,.35)"/></g>
    <g class="cos">${[0, 1, 2].map(i => `<g class="co${i}"><circle r="30" fill="#2a2f45" stroke="#b18cff" stroke-width="4"/><text y="10" text-anchor="middle" font-family="A" font-size="26" fill="#d9c8ff">CO₂</text></g>`).join('')}</g>
    <g class="hos">${[0, 1, 2].map(i => `<g class="ho${i}"><path d="M0 -30 C 18 -6 24 6 24 14 A 24 24 0 1 1 -24 14 C -24 6 -18 -6 0 -30Z" fill="#3ff0ff" opacity=".85"/><text y="22" text-anchor="middle" font-family="A" font-size="20" fill="#05324a">H₂O</text></g>`).join('')}</g>
    <g class="glo">${GLU(56)}</g><g class="oxo">${[0, 1].map(i => `<g class="ox${i}"><circle r="24" fill="url(#o2g)"/><text y="9" text-anchor="middle" font-family="A" font-size="22" fill="#05324a">O₂</text></g>`).join('')}</g></svg>`, A, E, 90, 210, {
    s: 1.05, upd: (e, t) => {
      [0, 1, 2].forEach(i => { const a = CO + i * .25, q = eio(lin(t, a, a + 1.1)); const g = e.querySelector('.co' + i); g.style.opacity = t < a ? 0 : 1 - lin(t, a + 1.0, a + 1.3); g.setAttribute('transform', `translate(${mix(-380, -60 + i * 60, q)},${mix(-200 + i * 70, -40 + i * 20, q)})`) });
      [0, 1, 2].forEach(i => { const a = PA + i * .25, q = eio(lin(t, a, a + 1.1)); const g = e.querySelector('.ho' + i); g.style.opacity = t < a ? 0 : 1 - lin(t, a + 1.0, a + 1.3); g.setAttribute('transform', `translate(${mix(-330 + i * 40, -40 + i * 40, q)},${mix(300, 20, q)})`) });
      e.querySelector('.sunb').style.opacity = lin(t, SU, SU + .4) * (.75 + .25 * Math.sin(t * 5));
      e.querySelector('.chl').style.filter = t > CH ? `drop-shadow(0 0 ${8 + 8 * Math.sin(t * 6)}px #3ee07a)` : '';
      const gq = t < GL ? 0 : eo(lin(t, GL, GL + .8)); const g = e.querySelector('.glo'); g.style.opacity = t < GL ? 0 : 1; g.setAttribute('transform', `translate(${mix(20, 290, gq)},${mix(-20, 200, gq)}) scale(${pop(t, GL, .4)})`);
      const oq = c('s05', 'six', 3); [0, 1].forEach(i => { const q = eo(lin(t, oq + i * .2, oq + i * .2 + 1.2)); const o = e.querySelector('.ox' + i); o.style.opacity = t < oq + i * .2 ? 0 : 1 - lin(t, oq + 1.6, oq + 2); o.setAttribute('transform', `translate(${mix(100, 260 + i * 50, q)},${mix(-60, -280 - i * 20, q)})`) }) } });
  ev(CO, 'whoosh'); ev(PA, 'drip'); ev(SU, 'shine'); ev(CH, 'glow'); ev(GL, 'pop');
  [['INGREDIENTS', 'ingredients', 'v'], ['POWER: Sunlight', 'power', 'y'], ['MACHINE: Chlorophyll', 'machine', 'g']].forEach(([s, w, cl], i) => el(`<div class="chip ${cl}" style="font-size:38px">${s}</div>`, c('s05', w), ss('s06') - .1, 1130, 300 + i * 120, { snd: 'chip', slide: 200 }));
  el(`<div class="chip v" style="font-size:36px">CO₂ + H₂O</div>`, c('s05', 'ingredients') + .4, ss('s06') - .1, 1560, 300, { snd: 'chip2' });
  // equation
  const EQ0 = c('s05', 'equation');
  const TK = [['6CO₂', c('s05', 'six', 1), '#d9c8ff'], ['+', c('s05', 'plus', 1), '#fff'], ['12H₂O', c('s05', 'twelve', 1), '#7ff6ff'], ['→', c('s05', 'sunlight', 2), '#ffd23f'], ['C₆H₁₂O₆', c('s05', 'c', 2), '#ffe9a0'], ['+', c('s05', 'plus', 2), '#fff'], ['6O₂', c('s05', 'six', 3), '#7ff6ff'], ['+', c('s05', 'plus', 3), '#fff'], ['6H₂O', c('s05', 'six', 4), '#7ff6ff']];
  item(`<div class="L card" style="padding:26px 40px;border-color:var(--y);display:flex;gap:20px;align-items:center">${TK.map(([s, a, col]) => `<span style="font:400 74px/1 A;color:${col};display:inline-block">${s}</span>`).join('')}</div>`, (e, t) => {
    [...e.children].forEach((s, i) => { const a = TK[i][1]; s.style.opacity = t < a ? .0 : 1; s.style.transform = `translateY(${(1 - eo(lin(t, a, a + .3))) * 30}px) scale(${t < a ? .6 : pop(t, a, .3)})` });
    const up = eio(lin(t, ss('s06') - .2, ss('s06') + .4)); S_(e, { o: win(t, EQ0 - .1, c('s06', 'trick') - .2, .25), x: 960 - e._w / 2, y: mix(860, 940, up), s: mix(1, .62, up) }) });
  TK.forEach(([s, a], i) => ev(a, s === '+' || s === '→' ? 'eqsm' : 'eqpop'));
  el(`<div class="sub" style="font-size:30px">sunlight + chlorophyll</div>`, c('s05', 'sunlight', 2), c('s06', 'trick') - .2, 960, 810, { cx: 1 });
  el(`<div class="chip y" style="font-size:40px">= GLUCOSE</div>`, GL, ss('s06') - .2, 1460, 720, { cx: 1, snd: 'chip2' });
  // s06 three steps
  const ST = [['1', 'Chlorophyll <span class="g">light absorb</span> karta hai', c('s06', 'ek')], ['2', 'Light → <span class="y">chemical energy</span> · H₂O → H + O', c('s06', 'do')], ['3', 'CO₂ <span class="v">reduce</span> → carbohydrate', c('s06', 'teen', 2)]];
  ST.forEach(([n, s, a], i) => el(`<div class="card" style="display:flex;align-items:center;gap:26px;width:1000px;padding:20px 30px"><div style="width:76px;height:76px;border-radius:20px;background:var(--y);font:400 56px/80px A;color:#0a1430;text-align:center">${n}</div><div class="h2" style="font-size:40px">${s}</div></div>`, a, c('s06', 'plot') - .1, 820, 230 + i * 150, { snd: 'step', slide: 200 }));
  el(`<div class="card" style="display:flex;align-items:center;gap:20px;padding:18px 30px;border-color:var(--o)"><span style="display:inline-block;transform:scale(.8)"><svg width="80" height="80" viewBox="-42 -42 84 84">${GLU(34)}</svg></span><span class="h2" style="font-size:40px">extra glucose → <span class="o">STARCH</span> (store)</span></div>`, c('s06', 'starch'), c('s06', 'plot') - .1, 820, 700, { snd: 'pop', dy: 60 });
  trick('Light pakdo · Paani todo · CO₂ jodo', c('s06', 'trick'), c('s06', 'plot') - .1, 1320, 860, { s: .95 });
}
// ===== s06 plot twist: desert plants =====
{ const A = c('s06', 'plot'), E = nx('s06'), DIN = c('s06', 'din'), RAAT = c('s06', 'raat');
  el(`<div class="tag pk" style="font-size:64px">PLOT TWIST</div>`, A, E, 960, 120, { cx: 1, snd: 'twist', punch: 1, r: -3 });
  el(`<div class="h2" style="font-size:52px">Desert plants</div>`, A + .3, E, 960, 230, { cx: 1 });
  const CAC = `<g><path d="M-30 160 V -120 A 30 30 0 0 1 30 -120 V 160 Z" fill="#2fb867" stroke="#b9ffd2" stroke-width="5"/><path d="M-30 30 H -80 V -50 A 22 22 0 0 1 -36 -50 V 0" fill="#2fb867" stroke="#b9ffd2" stroke-width="5"/><path d="M30 60 H 80 V -20 A 22 22 0 0 1 36 -20 V 30" fill="#2fb867" stroke="#b9ffd2" stroke-width="5"/><ellipse cx="0" cy="170" rx="140" ry="22" fill="#c79a4a"/></g>`;
  const ST = (open) => `<g transform="translate(110,-40)"><circle r="44" fill="#0a1734" stroke="#fff" stroke-width="3"/><path d="M-6 -30 C -34 -30 -34 30 -6 30 C -14 10 -14 -10 -6 -30Z M6 -30 C 34 -30 34 30 6 30 C 14 10 14 -10 6 -30Z" fill="#3ee07a"/>${open ? '<ellipse rx="8" ry="22" fill="#000"/>' : ''}</g>`;
  svgEl(`<svg width="700" height="520" viewBox="-350 -260 700 520"><rect x="-350" y="-260" width="700" height="520" rx="30" fill="#3a2a10" opacity=".55"/><circle cx="-220" cy="-170" r="54" fill="#ffd23f" filter="url(#gl2)"/>${CAC}${ST(false)}<text x="110" y="40" text-anchor="middle" font-family="P" font-weight="800" font-size="28" fill="#fff">BAND</text></svg>`, DIN, E, 140, 330, { snd: 'card', slide: -200 });
  svgEl(`<svg width="700" height="520" viewBox="-350 -260 700 520"><rect x="-350" y="-260" width="700" height="520" rx="30" fill="#0a1030"/><path d="M-230 -200 A 50 50 0 1 0 -180 -130 A 40 40 0 1 1 -230 -200Z" fill="#e8eeff" filter="url(#gl)"/>${CAC}${ST(true)}<text x="110" y="40" text-anchor="middle" font-family="P" font-weight="800" font-size="28" fill="#fff">KHULA</text><g class="cs">${[0, 1, 2].map(i => `<g class="c${i}"><circle r="26" fill="#2a2f45" stroke="#b18cff" stroke-width="4"/><text y="9" text-anchor="middle" font-family="A" font-size="22" fill="#d9c8ff">CO₂</text></g>`).join('')}</g></svg>`, RAAT, E, 1080, 330, { snd: 'card', slide: 200,
    upd: (e, t) => [0, 1, 2].forEach(i => { const a = RAAT + .4 + i * .3, q = eio(lin(t, a, a + 1)); const g = e.querySelector('.c' + i); g.style.opacity = t < a ? 0 : 1 - lin(t, a + .9, a + 1.1); g.setAttribute('transform', `translate(${mix(300, 110, q)},${mix(-200 + i * 50, -40, q)})`) }) });
  el(`<div class="chip y" style="font-size:40px">DIN · stomata band (paani bachao)</div>`, DIN + .3, E, 490, 880, { cx: 1 });
  el(`<div class="chip v" style="font-size:40px">RAAT · CO₂ store → din mein use</div>`, RAAT + .3, E, 1430, 880, { cx: 1 });
  el(`<div class="stamp g" style="font-size:70px">LOWKEY GENIUS</div>`, c('s06', 'lowkey'), E, 960, 600, { cx: 1, cy: 1, r: -4, snd: 'stamp2', punch: 1 });
}

// ===== s07 STOMATA DRAW-ALONG =====
var BOARD = (a, b, title, col = '#3ff0ff') => { el(`<div style="width:1760px;height:900px;border-radius:34px;background:linear-gradient(180deg,#0d2a2a,#0a1f22);border:6px solid #2d5a55;box-shadow:inset 0 0 80px rgba(0,0,0,.6),0 30px 80px rgba(0,0,0,.6)"></div>`, a, b, 80, 120, { nopop: 1 });
  el(`<div style="display:flex;align-items:center;gap:18px"><div class="tag" style="background:${col};font-size:40px">BOARD DIAGRAM</div><div class="ttl" style="font-size:70px">${title}</div></div>`, a + .1, b, 130, 150, { slide: -150 }) };
{ const A = ss('s07'), E = nx('s07');
  BOARD(A, E, 'STOMATA');
  const G1 = c('s07', 'guard', 1), PO = c('s07', 'pore', 1), CHL = c('s07', 'chloroplast'), NU = c('s07', 'nucleus'), OP = c('s07', 'aaya', 1), CLS = c('s07', 'gaya', 1);
  const LGC = 'M-14 -150 C -120 -150 -130 -60 -130 0 C -130 60 -120 150 -14 150 C -46 100 -54 50 -54 0 C -54 -50 -46 -100 -14 -150 Z';
  const RGC = 'M14 -150 C 120 -150 130 -60 130 0 C 130 60 120 150 14 150 C 46 100 54 50 54 0 C 54 -50 46 -100 14 -150 Z';
  const chl = side => [[-90, -80], [-100, -10], [-90, 70], [-70, 120], [-75, -120]].map(([x, y]) => `<ellipse class="p" data-t="${CHL + Math.abs(y) / 600}" cx="${x * side}" cy="${y}" rx="14" ry="9" fill="#2ee06f"/>`).join('');
  svgEl(`<svg width="700" height="700" viewBox="-250 -250 500 500"><g class="cells">
    <g class="lc"><path class="f" data-t="${G1 + .6}" d="${LGC}" fill="rgba(62,224,122,.25)"/><path class="d" data-t="${G1}" data-dur=".9" d="${LGC}" fill="none" stroke="#7dffb0" stroke-width="7" filter="url(#gl)"/>${chl(1)}<circle class="p" data-t="${NU}" cx="-92" cy="30" r="20" fill="#b18cff" stroke="#e9dcff" stroke-width="3"/></g>
    <g class="rc"><path class="f" data-t="${G1 + 1}" d="${RGC}" fill="rgba(62,224,122,.25)"/><path class="d" data-t="${G1 + .4}" data-dur=".9" d="${RGC}" fill="none" stroke="#7dffb0" stroke-width="7" filter="url(#gl)"/>${chl(-1)}<circle class="p" data-t="${NU + .15}" cx="92" cy="-30" r="20" fill="#b18cff" stroke="#e9dcff" stroke-width="3"/></g></g>
    <ellipse class="pore" cx="0" cy="0" rx="6" ry="120" fill="#020610" stroke="#3ff0ff" stroke-width="3"/>
    <g class="wd">${[0, 1, 2, 3].map(i => `<path class="w${i}" d="M0 -16 C 10 -3 13 4 13 8 A 13 13 0 1 1 -13 8 C -13 4 -10 -3 0 -16Z" fill="#3ff0ff"/>`).join('')}</g></svg>`, A + .3, E, 520, 230, {
    upd: (e, t) => { const open = eio(lin(t, OP, OP + .7)) * (1 - eio(lin(t, CLS, CLS + .7))); const cyc = t > c('s07', 'trick') ? (Math.sin((t - c('s07', 'trick')) * 2.4) * .5 + .5) : open;
      const o = cyc; e.querySelector('.lc').setAttribute('transform', `translate(${-o * 30},0) scale(${1 + o * .08},1)`); e.querySelector('.rc').setAttribute('transform', `translate(${o * 30},0) scale(${1 + o * .08},1)`);
      const p = e.querySelector('.pore'); p.setAttribute('rx', 6 + o * 40); p.style.opacity = lin(t, PO, PO + .3);
      [0, 1, 2, 3].forEach(i => { const a = OP + i * .15, q = lin(t, a, a + .6); const w = e.querySelector('.w' + i); w.style.opacity = t > a && t < a + .6 && t < CLS ? 1 - q : 0; w.setAttribute('transform', `translate(${(i % 2 ? 1 : -1) * mix(300, 110, q)},${-90 + i * 50})`) }) } });
  ev(G1, 'draw'); ev(G1 + .4, 'draw2');
  el(`<div class="chip" style="font-size:42px">Gas ka darwaza: <span class="v">CO₂ andar</span> · <span class="c">O₂ bahar</span></div>`, c('s07', 'gas'), G1 - .1, 960, 560, { cx: 1, snd: 'chip' }); ev(PO, 'draw3'); ev(CHL, 'dots'); ev(NU, 'pop'); ev(OP, 'swell'); ev(CLS, 'shrink');
  lab('Guard cell', G1 + .5, E, 420, 330, 712, 440, '#7dffb0'); lab('Stomatal pore', PO + .1, E, 1440, 360, 870, 470); lab('Chloroplast', CHL + .2, E, 420, 760, 744, 678, '#2ee06f', 'lab2'); lab('Nucleus', NU + .1, E, 1440, 700, 999, 538, '#b18cff', 'lab3');
  el(`<div class="chip g" style="font-size:44px">PAANI AAYA → PHOOLI → <span class="g">KHULA</span></div>`, OP, CLS, 960, 940, { cx: 1, snd: 'chip' });
  el(`<div class="chip r" style="font-size:44px">PAANI GAYA → SIKUDI → <span class="r">BAND</span></div>`, CLS, c('s07', 'trick') - .1, 960, 940, { cx: 1, snd: 'chip2' });
  trick('Paani aaya, pore khula · Paani gaya, pore band', c('s07', 'trick'), E, 960, 920);
}

// ===== s08 HETEROTROPHS + AMOEBA =====
{ const A = ss('s08'), AM = c('s08', 'amoeba') - .1, E = nx('s08');
  el(`<div class="ttl" style="font-size:80px">TEAM <span class="pk">ORDER KARO</span></div>`, A, AM, 960, 120, { cx: 1, dy: -40 });
  el(`<div class="card" style="width:820px;height:620px;border-color:var(--o)"><div class="tag o" style="display:inline-block;font-size:44px">SAPROPHYTES</div><div class="sub" style="margin-top:16px;white-space:normal">Bahar hi khaana tod ke <span class="o">absorb</span></div></div>`, c('s08', 'bread'), AM, 110, 260, { snd: 'card', slide: -200 });
  svgEl(`<svg width="620" height="380" viewBox="-310 -190 620 380"><path d="M-260 150 Q-270 40 -200 20 Q-150 -40 0 -40 Q150 -40 200 20 Q270 40 260 150 Z" fill="#d9a45a" stroke="#ffe2a8" stroke-width="5"/><path d="M-230 140 Q-240 50 -180 40 Q-140 -10 0 -10 Q140 -10 180 40 Q240 50 230 140Z" fill="#f2d39a"/>
    ${[[-120, 0], [10, -14], [120, 4]].map(([x, y], i) => `<g class="m${i}" transform="translate(${x},${y})"><rect x="-12" y="-60" width="24" height="64" rx="8" fill="#f4eadb"/><path d="M-60 -56 Q0 -130 60 -56 Z" fill="#c0563a" stroke="#ffd0b8" stroke-width="4"/><circle cx="-22" cy="-80" r="7" fill="#fff"/><circle cx="16" cy="-90" r="6" fill="#fff"/></g>`).join('')}
    <g class="dz">${[...Array(10)].map((_, i) => `<circle r="5" fill="#ffd23f"/>`).join('')}</g></svg>`, c('s08', 'mushroom'), AM, 210, 430, {
    upd: (e, t) => { [0, 1, 2].forEach(i => { const a = c('s08', 'mushroom') + i * .15; e.querySelector('.m' + i).style.opacity = t > a ? 1 : 0 }); [...e.querySelectorAll('.dz circle')].forEach((d, i) => { const ph = (t * .6 + i * .1) % 1; d.setAttribute('cx', -200 + i * 44); d.setAttribute('cy', 60 + ph * 80); d.style.opacity = Math.sin(ph * Math.PI) * (t > c('s08', 'absorb') ? 1 : 0) }) } });
  ev(c('s08', 'mushroom'), 'pop'); ev(c('s08', 'absorb'), 'drip');
  el(`<div class="card" style="width:820px;height:620px;border-color:var(--r)"><div class="tag r" style="display:inline-block;font-size:44px">PARASITES</div><div class="sub" style="margin-top:16px;white-space:normal">Dusre jeev se khaana, <span class="r">bina maare</span></div></div>`, c('s08', 'cuscuta'), AM, 990, 260, { snd: 'card', slide: 200 });
  svgEl(`<svg width="620" height="380" viewBox="-310 -190 620 380"><path d="M-120 170 V -150" stroke="#3ee07a" stroke-width="18"/><path d="M-120 -40 C -60 -80 -40 -120 -20 -110" stroke="#3ee07a" stroke-width="10" fill="none"/><path d="M-120 20 C -180 -20 -210 -40 -220 -20" stroke="#3ee07a" stroke-width="10" fill="none"/>
    <path class="d" data-t="${c('s08', 'cuscuta') + .3}" data-dur="1.6" d="M-120 160 C -60 140 -60 110 -120 90 C -180 70 -180 40 -120 20 C -60 0 -60 -30 -120 -50 C -180 -70 -180 -100 -120 -120 C -80 -134 -70 -150 -90 -170" fill="none" stroke="#ffb14d" stroke-width="7"/>
    <path class="d" data-t="${c('s08', 'tapeworm')}" data-dur="1" d="M60 60 C 100 0 140 120 180 60 C 220 0 250 100 280 60" fill="none" stroke="#f4eadb" stroke-width="16" stroke-linecap="round"/>
    <text x="-120" y="-180" text-anchor="middle" font-family="P" font-weight="800" font-size="26" fill="#ffb14d">cuscuta</text><text class="f" data-t="${c('s08', 'tapeworm')}" x="170" y="140" text-anchor="middle" font-family="P" font-weight="800" font-size="26" fill="#f4eadb">tapeworm</text><text class="f" data-t="${c('s08', 'lice')}" x="170" y="-60" text-anchor="middle" font-family="P" font-weight="800" font-size="26" fill="#cfe0ff">lice</text></svg>`, c('s08', 'cuscuta'), AM, 1090, 430, {});
  ev(c('s08', 'cuscuta') + .3, 'vine'); ev(c('s08', 'tapeworm'), 'draw2');
  el(`<div class="stamp r" style="font-size:66px">FREELOADERS</div>`, c('s08', 'freeloaders'), AM, 1400, 860, { cx: 1, cy: 1, r: -6, snd: 'stamp' });
  // AMOEBA
  const AS = [['1', 'Pseudopodia se gherna', c('s08', 'pseudopodia')], ['2', 'Food vacuole', c('s08', 'vacuole')], ['3', 'Andar digest', c('s08', 'digest')], ['4', 'Waste bahar', c('s08', 'waste')]];
  el(`<div class="ttl" style="font-size:84px">AMOEBA ka <span class="c">style</span></div>`, AM, E, 960, 120, { cx: 1, dy: -40 });
  svgEl(`<svg width="760" height="640" viewBox="-380 -320 760 640"><path class="blob" fill="rgba(127,246,255,.18)" stroke="#7ff6ff" stroke-width="7" filter="url(#gl)"/><circle class="nuc" cx="-60" cy="20" r="38" fill="#b18cff" stroke="#e9dcff" stroke-width="4"/>
    <circle class="vac" r="56" fill="rgba(255,210,63,.15)" stroke="#ffd23f" stroke-width="4"/><circle class="food" r="30" fill="#ffb14d" stroke="#ffe2a8" stroke-width="4"/><g class="wst"><circle r="12" fill="#8fa3cf"/><circle cx="16" cy="10" r="8" fill="#8fa3cf"/></g></svg>`, AM, E, 120, 280, {
    upd: (e, t) => { const P1 = AS[0][2], P2 = AS[1][2], P3 = AS[2][2], P4 = AS[3][2];
      const ext = eio(lin(t, P1, P1 + 1.2)) * (1 - eio(lin(t, P2, P2 + .8))); const pts = [];
      for (let i = 0; i < 64; i++) { const th = i / 64 * Math.PI * 2; let r = 170 + 14 * Math.sin(th * 3 + t * 1.3) + 10 * Math.sin(th * 5 - t);
        const d1 = Math.abs(((th - .5 + Math.PI) % (Math.PI * 2)) - Math.PI), d2 = Math.abs(((th + .5 + Math.PI) % (Math.PI * 2)) - Math.PI); r += ext * 120 * (Math.exp(-d1 * d1 * 18) + Math.exp(-d2 * d2 * 18)); pts.push([Math.cos(th) * r + 20, Math.sin(th) * r]) }
      e.querySelector('.blob').setAttribute('d', 'M' + pts.map(p => p.map(v => v.toFixed(1)).join(' ')).join(' L ') + ' Z');
      const fin = eio(lin(t, P2 - .2, P2 + .6)); const f = e.querySelector('.food'); f.setAttribute('cx', mix(300, 110, fin)); f.setAttribute('cy', 0); f.setAttribute('r', 30 * (1 - .9 * eio(lin(t, P3, P3 + 1.5))));
      const v = e.querySelector('.vac'); v.setAttribute('cx', 110); v.setAttribute('cy', 0); v.style.opacity = lin(t, P2, P2 + .3) * (1 - lin(t, P4 - .2, P4));
      const wq = eio(lin(t, P4, P4 + 1.2)); const w = e.querySelector('.wst'); w.style.opacity = t > P4 - .1 ? 1 : 0; w.setAttribute('transform', `translate(${mix(-40, -360, wq)},${mix(80, 160, wq)})`) } });
  AS.forEach(([n, s, a], i) => el(`<div class="card" style="display:flex;align-items:center;gap:22px;width:780px;padding:18px 28px"><div style="width:66px;height:66px;border-radius:18px;background:var(--c);font:400 50px/70px A;color:#0a1430;text-align:center">${n}</div><div class="h2" style="font-size:42px">${s}</div></div>`, a, E, 1000, 280 + i * 150, { snd: 'step', slide: 200 }));
  ev(AS[0][2], 'stretch'); ev(AS[1][2] + .2, 'gulp'); ev(AS[3][2], 'spit');
}

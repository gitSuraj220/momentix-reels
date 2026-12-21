// ===== GUT geometry (viewBox 0 0 700 960) =====
var G_OES = 'M350 120 L350 318';
var G_STO = 'M346 314 C 338 345 362 362 398 346 C 482 316 542 382 522 452 C 502 522 410 532 372 507 L 348 522 L 334 502 C 358 470 328 420 330 380 C 330 350 336 330 346 314 Z';
var G_LIV = 'M140 330 C 220 296 330 316 340 352 C 326 424 258 444 178 434 C 126 424 114 362 140 330 Z';
var G_GB = 'M246 430 C 230 440 232 476 252 478 C 272 478 276 440 262 430 Z';
var G_PAN = 'M362 540 C 420 522 500 530 548 518 C 556 538 524 562 472 562 C 420 566 382 566 362 556 Z';
var G_SI = 'M340 520 C 320 545 290 560 270 590 C 250 620 300 625 360 615 C 420 605 465 615 455 640 C 445 665 300 650 270 670 C 240 690 280 705 360 700 C 440 695 465 710 455 730 C 445 755 330 745 300 760 C 280 772 320 785 380 785 L 470 782';
var G_LI = 'M470 782 C 520 782 546 762 546 722 L 546 604 C 546 584 534 578 512 578 L 210 578 C 190 578 176 588 176 608 L 176 800 C 176 842 230 852 300 862 C 330 866 348 880 350 912';
var G_MOUTH = 'M296 96 Q350 74 404 96 Q 400 128 350 132 Q 300 128 296 96 Z';
var G_HEAD = 'M250 150 C 230 110 240 30 350 22 C 460 30 470 110 450 150';
var G_TORSO = 'M250 168 Q350 190 450 168 L 590 236 L 640 960 L 60 960 L 110 236 Z';
var ROTI_PATH = 'M350 112 L350 318 C 350 345 372 360 402 348 C 470 330 512 396 494 448 C 476 498 404 506 362 500 L 340 520 ' + G_SI.slice(G_SI.indexOf('C')) + ' ' + G_LI.slice(G_LI.indexOf('C'));
function gutSVG(T) { // T: map of part->time for board draw; null => static
  const d = (k, dur = .8) => T ? `class="d" data-t="${T[k]}" data-dur="${dur}"` : '', f = k => T ? `class="f" data-t="${T[k] + .4}"` : '';
  return `<path d="${G_TORSO}" fill="rgba(63,240,255,.03)" stroke="rgba(63,240,255,.25)" stroke-width="4" ${T ? '' : ''}/><path d="${G_HEAD}" fill="none" stroke="rgba(63,240,255,.25)" stroke-width="4"/>
  <path ${f('mouth')} d="${G_MOUTH}" fill="rgba(255,111,174,.25)"/><path ${d('mouth', .5)} d="${G_MOUTH}" fill="none" stroke="#ff6fae" stroke-width="6"/>
  <path ${d('oes', .6)} d="${G_OES}" fill="none" stroke="#ff9a4d" stroke-width="22" stroke-linecap="round" opacity=".9"/>
  <path ${f('liv')} d="${G_LIV}" fill="rgba(177,90,60,.45)"/><path ${d('liv')} d="${G_LIV}" fill="none" stroke="#e0805a" stroke-width="6"/>
  <path ${f('gb')} d="${G_GB}" fill="rgba(62,224,122,.5)"/><path ${d('gb', .4)} d="${G_GB}" fill="none" stroke="#3ee07a" stroke-width="5"/>
  <path ${f('sto')} d="${G_STO}" fill="rgba(255,154,77,.25)"/><path ${d('sto')} d="${G_STO}" fill="none" stroke="#ff9a4d" stroke-width="7"/>
  <path ${f('pan')} d="${G_PAN}" fill="rgba(255,210,63,.35)"/><path ${d('pan', .5)} d="${G_PAN}" fill="none" stroke="#ffd23f" stroke-width="5"/>
  <path ${d('li', 1)} d="${G_LI}" fill="none" stroke="#b18cff" stroke-width="30" stroke-linecap="round" stroke-linejoin="round" opacity=".85"/>
  <path ${d('si', 1.1)} d="${G_SI}" fill="none" stroke="#ff6fae" stroke-width="18" stroke-linecap="round" stroke-linejoin="round" opacity=".9"/>`;
}
// ===== s09-s12 ROTI KA SAFAR =====
{ const A = ss('s09'), E = nx('s12');
  const S1 = c('s09', 'one'), S2 = c('s09', 'two'), S3 = c('s10', 'three'), S4 = c('s11', 'four'), S5 = c('s12', 'five'), EX = c('s12', 'anus');
  const fR = pathOf(ROTI_PATH); const KQ = [[A, 0], [S2 - .6, 0], [S2 + .6, .09], [S3 - .3, .09], [S3 + 1, .2], [S4 - .3, .2], [S4 + 1.3, .36], [S5 - .5, .62], [S5 + 1.5, .8], [EX, .93], [EX + .7, 1]];
  const qAt = t => { if (t <= KQ[0][0]) return 0; for (let i = 1; i < KQ.length; i++) if (t < KQ[i][0]) { const [a, qa] = KQ[i - 1], [b, qb] = KQ[i]; return mix(qa, qb, eio(lin(t, a, b))) } return 1 };
  el(`<div class="ttl" style="font-size:72px">EK <span class="y">ROTI</span> KA SAFAR</div>`, A + .1, E, 60, 150, { slide: -200 });
  svgEl(`<svg width="700" height="960" viewBox="0 0 700 960">${gutSVG(null)}<g class="hl"></g><g class="rt">${ROTI(34)}</g></svg>`, A, E, 80, 190, {
    s: .86, upd: (e, t) => { const q = qAt(t); const [x, y] = fR(q); const sc = mix(1, .45, lin(q, .1, .25)) * (q > .9 ? 1 - lin(q, .95, 1) : 1) * (1 - .3 * lin(t, S3, S3 + 2)); e.querySelector('.rt').setAttribute('transform', `translate(${x},${y}) scale(${t < c('s09', 'roti') ? 0 : pop(t, c('s09', 'roti'), .4) * Math.max(.6, sc)}) rotate(${t * 60})`) } });
  ev(c('s09', 'roti'), 'char');
  // stop counter
  const STOPS = [[S1, 'MOOH'], [S2, 'OESOPHAGUS'], [S3, 'STOMACH'], [S4, 'SMALL INTESTINE'], [S5, 'LARGE INTESTINE']];
  item(`<div class="L" style="display:flex;gap:10px">${STOPS.map((s, i) => `<div style="width:44px;height:44px;border-radius:50%;border:3px solid rgba(255,255,255,.3);font:400 28px/40px A;color:#fff;text-align:center">${i + 1}</div>`).join('')}</div>`, (e, t) => {
    [...e.children].forEach((d, i) => { const on = t >= STOPS[i][0]; d.style.background = on ? '#ffd23f' : 'transparent'; d.style.color = on ? '#0a1430' : '#fff'; d.style.borderColor = on ? '#ffd23f' : 'rgba(255,255,255,.3)'; d.style.transform = `scale(${on ? pop(t, STOPS[i][0], .3) : 1})` });
    S_(e, { o: win(t, S1 - .2, E, .3), x: 70, y: 240 }) });
  STOPS.forEach(([a, n], i) => { const b = STOPS[i + 1] ? STOPS[i + 1][0] - .05 : E; el(`<div style="display:flex;align-items:center;gap:20px"><div class="tag" style="font-size:44px">STOP ${i + 1}</div><div class="ttl" style="font-size:76px">${n}</div></div>`, a, b, 760, 150, { slide: 160 }); ev(a, 'stop') });
  // --- stop 1: mouth
  { const a = S1, b = S2 - .05, AM = c('s09', 'amylase'), DA = c('s09', 'daant');
    svgEl(`<svg width="520" height="300" viewBox="-260 -150 520 300"><g class="up"><path d="M-220 -20 L220 -20 L220 -120 Q0 -170 -220 -120 Z" fill="#ff6fae" opacity=".35"/>${[...Array(8)].map((_, i) => `<path d="M${-200 + i * 52} -20 l26 50 l26 -50 Z" fill="#fff"/>`).join('')}</g><g class="dn"><path d="M-220 20 L220 20 L220 120 Q0 170 -220 120 Z" fill="#ff6fae" opacity=".35"/>${[...Array(8)].map((_, i) => `<path d="M${-200 + i * 52} 20 l26 -50 l26 50 Z" fill="#fff"/>`).join('')}</g><g class="cr">${[...Array(6)].map((_, i) => `<circle r="9" fill="#e0a050"/>`).join('')}</g></svg>`, DA, b, 860, 300, {
      upd: (e, t) => { const ch = t > DA ? Math.abs(Math.sin((t - DA) * 7)) * (t < DA + 2.2 ? 1 : 0) : 0; e.querySelector('.up').setAttribute('transform', `translate(0,${-40 + ch * 40})`); e.querySelector('.dn').setAttribute('transform', `translate(0,${40 - ch * 40})`);
        [...e.querySelectorAll('.cr circle')].forEach((p, i) => { const ph = ((t - DA) * 1.2 + i * .17) % 1; p.setAttribute('cx', -150 + i * 60 + ph * 20); p.setAttribute('cy', ph * 120 - 40); p.style.opacity = t > DA + .3 ? Math.sin(ph * Math.PI) : 0 }) } });
    for (let k = 0; k < 4; k++) ev(DA + .22 + k * .45, 'crunch');
    // starch chain -> sugar
    svgEl(`<svg width="900" height="200" viewBox="0 -100 900 200">${[...Array(8)].map((_, i) => `<g class="h${i}"><polygon points="0,-34 30,-17 30,17 0,34 -30,17 -30,-17" fill="rgba(255,210,63,.2)" stroke="#ffd23f" stroke-width="4"/></g>`).join('')}<g class="sc"><path d="M-20 -18 L20 18 M-20 18 L20 -18" stroke="#ff6fae" stroke-width="8" stroke-linecap="round"/><circle cx="-26" cy="-24" r="12" fill="none" stroke="#ff6fae" stroke-width="6"/><circle cx="-26" cy="24" r="12" fill="none" stroke="#ff6fae" stroke-width="6"/></g></svg>`, AM, b, 880, 650, {
      upd: (e, t) => { const sp = eio(lin(t, AM + .5, AM + 1.6)); for (let i = 0; i < 8; i++) { const g = e.querySelector('.h' + i); g.setAttribute('transform', `translate(${60 + i * 60 + sp * (i - 3.5) * 40},${sp * (i % 2 ? -24 : 24)})`) }
        const s = e.querySelector('.sc'); const sx = mix(20, 520, lin(t, AM + .2, AM + 1.4)); s.setAttribute('transform', `translate(${sx},-70) rotate(${Math.sin(t * 20) * 15})`); s.style.opacity = t > AM && t < AM + 1.6 ? 1 : 0 } });
    el(`<div class="chip y" style="font-size:42px">Saliva · <span class="y">SALIVARY AMYLASE</span></div>`, AM, b, 960, 560, { snd: 'chip' }); ev(AM + .4, 'snip');
    el(`<div class="sub" style="font-size:34px">STARCH → <span class="y">SUGAR</span></div>`, c('s09', 'starch'), b, 1520, 640, { snd: 'pop' });
    el(`<div class="chip pk" style="font-size:40px">Der tak chabao → meethi lagti hai</div>`, c('s09', 'isliye'), b, 940, 860, { snd: 'chip2', dy: 40 });
  }
  // --- stop 2: oesophagus peristalsis
  { const a = S2, b = S3 - .05, PE = c('s09', 'peristalsis');
    svgEl(`<svg width="900" height="640" viewBox="-450 -320 900 640"><path class="wl" fill="rgba(255,154,77,.2)" stroke="#ff9a4d" stroke-width="7"/><path class="wr" fill="rgba(255,154,77,.2)" stroke="#ff9a4d" stroke-width="7"/><g class="bol">${ROTI(40)}</g>${[0, 1, 2].map(i => `<path class="ar${i}" d="M0 0 l-16 -20 h32 Z" fill="#ffd23f"/>`).join('')}</svg>`, a + .3, b, 920, 250, {
      upd: (e, t) => { const ph = ((t - a) * .55) % 1; const by = -260 + ph * 520; const wall = side => { let s = ''; for (let y = -300; y <= 300; y += 12) { const d = y - by; const squeeze = Math.exp(-((d + 90) ** 2) / 1800) * 34 - Math.exp(-(d ** 2) / 2500) * 22; const x = side * (70 - squeeze); s += (y === -300 ? 'M' : 'L') + `${x} ${y} ` } return s + `L ${side * 140} 300 L ${side * 140} -300 Z` };
        e.querySelector('.wl').setAttribute('d', wall(-1)); e.querySelector('.wr').setAttribute('d', wall(1)); e.querySelector('.bol').setAttribute('transform', `translate(0,${by}) scale(.8)`);
        [0, 1, 2].forEach(i => { const ar = e.querySelector('.ar' + i); ar.setAttribute('transform', `translate(${(i - 1) * 300 / 2 * 0 + (i === 1 ? 0 : (i === 0 ? -200 : 200))},${((t * 140 + i * 120) % 520) - 260})`); ar.style.opacity = t > PE ? .8 : 0 }) } });
    el(`<div class="h2" style="font-size:46px">Muscles <span class="o">lehar</span> ki tarah sikudte hain</div>`, c('s09', 'muscles'), b, 900, 880, { snd: 'wave' });
    el(`<div class="stamp o" style="font-size:80px">PERISTALSIS</div>`, PE, b, 1380, 560, { cx: 1, cy: 1, r: 4, snd: 'stamp', punch: 1 });
  }
  // --- stop 3: stomach
  { const a = S3, b = S4 - .05, HC = c('s10', 'hydrochloric'), PP = c('s10', 'pepsin'), MU = c('s10', 'mucus'), BG = c('s10', 'bodyguard');
    svgEl(`<svg width="560" height="560" viewBox="-280 -280 560 560"><path d="M-60 -250 C -70 -170 -40 -140 20 -170 C 180 -230 280 -90 240 40 C 200 180 30 210 -40 160 L -90 210 L -120 170 C -60 110 -140 0 -130 -90 C -120 -170 -90 -220 -60 -250 Z" fill="rgba(255,154,77,.18)" stroke="#ff9a4d" stroke-width="8" filter="url(#gl)"/>
      <path class="mu" d="M-60 -250 C -70 -170 -40 -140 20 -170 C 180 -230 280 -90 240 40 C 200 180 30 210 -40 160 L -90 210 L -120 170 C -60 110 -140 0 -130 -90 C -120 -170 -90 -220 -60 -250 Z" fill="none" stroke="#5cc8ff" stroke-width="18" opacity="0" transform="scale(.93)"/>
      <g class="bb">${[...Array(14)].map(() => `<circle r="8" fill="none" stroke="#ffd23f" stroke-width="3"/>`).join('')}</g><g class="pr">${[...Array(5)].map((_, i) => `<rect x="${-80 + i * 36}" y="30" width="30" height="30" rx="6" fill="#ff6fae"/>`).join('')}</g></svg>`, a + .2, b, 820, 260, {
      upd: (e, t) => { [...e.querySelectorAll('.bb circle')].forEach((p, i) => { const ph = (t * .5 + i * .07) % 1; p.setAttribute('cx', -100 + (i * 53) % 300); p.setAttribute('cy', 120 - ph * 260); p.style.opacity = t > HC ? Math.sin(ph * Math.PI) : 0 });
        [...e.querySelectorAll('.pr rect')].forEach((r, i) => { const sp = eio(lin(t, PP + .3, PP + 1.3)); r.setAttribute('transform', `translate(${sp * (i - 2) * 30},${sp * (i % 2 ? -30 : 30)}) rotate(${sp * i * 30})`); r.style.opacity = t > PP - .3 ? 1 : 0 });
        const m = e.querySelector('.mu'); m.style.opacity = lin(t, MU, MU + .4) * (.6 + .3 * Math.sin(t * 6)) } });
    [['HCl', 'acidic medium', HC, 'y'], ['PEPSIN', 'protein todta hai', PP, 'pk'], ['MUCUS', 'lining ko acid se bachata', MU, 'b']].forEach(([n, s, t0, cl], i) => el(`<div class="card" style="width:560px;padding:18px 28px;border-color:var(--${cl})"><div class="h2 ${cl}" style="font-size:48px">${n}</div><div class="sub" style="font-size:32px">${s}</div></div>`, t0, b, 1340, 280 + i * 190, { snd: 'card', slide: 200 }));
    ev(HC + .2, 'bubble'); ev(PP + .3, 'snip'); ev(MU, 'shield');
    el(`<div class="stamp b" style="font-size:66px">BODYGUARD VIBES</div>`, BG, b, 1100, 900, { cx: 1, cy: 1, r: -4, snd: 'stamp2' });
  }
  // --- stop 4: small intestine
  { const a = S4, b = S5 - .05, BOSS = c('s11', 'boss'), BI = c('s11', 'bile'), BO = c('s11', 'boond', 1), AL = c('s11', 'alkaline'), TR = c('s11', 'trypsin'), LI = c('s11', 'lipase'), IJ = c('s11', 'intestinal'), JB = c('s12', 'ab') - .05;
    el(`<div class="tag r" style="font-size:44px">LEVEL BOSS</div>`, BOSS, BI - .1, 1500, 280, { cx: 1, snd: 'boss', r: 4 });
    // bile splits fat
    svgEl(`<svg width="560" height="360" viewBox="-280 -180 560 360"><g class="big"><circle r="90" fill="#ffd23f" opacity=".85"/><text y="16" text-anchor="middle" font-family="A" font-size="46" fill="#7a5a00">FAT</text></g>${[...Array(9)].map((_, i) => `<circle class="sm" r="28" fill="#ffd23f" opacity=".85"/>`).join('')}${[...Array(5)].map(() => `<path class="bd" d="M0 -16 C 10 -3 13 4 13 8 A 13 13 0 1 1 -13 8 C -13 4 -10 -3 0 -16Z" fill="#3ee07a"/>`).join('')}</svg>`, BI, IJ - .1, 860, 260, {
      upd: (e, t) => { const sp = eio(lin(t, BO, BO + .8)); e.querySelector('.big').style.opacity = 1 - sp; [...e.querySelectorAll('.sm')].forEach((s, i) => { const th = i / 9 * Math.PI * 2; s.setAttribute('cx', Math.cos(th) * 150 * sp); s.setAttribute('cy', Math.sin(th) * 110 * sp); s.style.opacity = sp });
        [...e.querySelectorAll('.bd')].forEach((d, i) => { const q = lin(t, BI + i * .12, BI + .8 + i * .12); d.setAttribute('transform', `translate(${-260 + q * 200},${-150 + i * 60})`); d.style.opacity = q > 0 && q < 1 ? 1 : 0 }) } });
    el(`<div class="chip g" style="font-size:40px">LIVER → <span class="g">BILE</span></div>`, BI, IJ - .1, 900, 640, { snd: 'chip' }); ev(BO, 'split');
    el(`<div class="chip" style="font-size:36px">badi boond → chhoti boondein</div>`, BO + .2, IJ - .1, 900, 740, { snd: 'chip2' });
    el(`<div class="chip b" style="font-size:38px">medium: ALKALINE</div>`, AL, IJ - .1, 1400, 640, { snd: 'chip' });
    el(`<div class="card" style="width:520px;padding:18px 26px;border-color:var(--y)"><div class="h2" style="font-size:40px">PANCREAS</div><div class="sub" style="font-size:34px"><span class="pk">Trypsin</span> → protein</div><div class="sub l2" style="font-size:34px"><span class="y">Lipase</span> → fat</div></div>`, TR - .3, IJ - .1, 1380, 340, { snd: 'card', slide: 150 });
    ev(LI, 'chip');
    const RW = [['Protein', 'Amino acids', c('s11', 'amino'), 'pk'], ['Carbs', 'Glucose', c('s11', 'glucose'), 'y'], ['Fat', 'Fatty acids + Glycerol', c('s11', 'glycerol') - .3, 'o']];
    el(`<div class="h2" style="font-size:46px">Intestinal juice: <span class="g">final touch</span></div>`, IJ, JB, 860, 300, { slide: 150 });
    RW.forEach(([f, to, t0, cl], i) => el(`<div class="card" style="display:flex;align-items:center;gap:24px;width:960px;padding:18px 30px"><div class="h2 ${cl}" style="width:220px;font-size:46px">${f}</div><div style="font:400 60px A;color:#fff">→</div><div class="h2" style="font-size:46px">${to}</div></div>`, t0, JB, 860, 420 + i * 150, { snd: 'row', slide: 150 }));
  }
  // --- s12 villi absorption
  { const a = c('s12', 'ab') - .05, b = S5 - .1, VI = c('s12', 'villi'), SU = c('s12', 'surface', 1), BV = c('s12', 'blood'), TK = c('s12', 'trick');
    svgEl(`<svg width="1000" height="520" viewBox="0 0 1000 520"><rect x="0" y="380" width="1000" height="140" fill="rgba(255,111,174,.25)"/><path d="M0 380 H1000" stroke="#ff6fae" stroke-width="6"/>
      ${[...Array(9)].map((_, i) => `<g class="v${i}" transform="translate(${60 + i * 110},380)"><path d="M-34 0 C -36 -120 -30 -200 0 -210 C 30 -200 36 -120 34 0 Z" fill="rgba(255,111,174,.35)" stroke="#ff9bc6" stroke-width="5"/><path class="cap" d="M-14 0 C -16 -120 -10 -170 0 -180 C 10 -170 16 -120 14 0" fill="none" stroke="#ff5a6e" stroke-width="5"/></g>`).join('')}
      <g class="gl">${[...Array(16)].map(() => `<rect width="16" height="16" rx="3" fill="#ffd23f"/>`).join('')}</g></svg>`, a, b, 820, 260, {
      upd: (e, t) => { for (let i = 0; i < 9; i++) { const g = e.querySelector('.v' + i); const k = t < VI + i * .06 ? 0 : eo(lin(t, VI + i * .06, VI + i * .06 + .5)); g.setAttribute('transform', `translate(${60 + i * 110},380) scale(1,${k}) rotate(${Math.sin(t * 2 + i) * 4})`); g.querySelector('.cap').style.opacity = t > BV ? .6 + .4 * Math.sin(t * 6 + i) : 0 }
        [...e.querySelectorAll('.gl rect')].forEach((r, i) => { const ph = (t * .45 + i * .0625) % 1; const vx = 60 + (i % 9) * 110; r.setAttribute('x', vx - 8 + Math.sin(i) * 20); r.setAttribute('y', 20 + ph * 330); r.style.opacity = t > c('s12', 'digested') ? Math.sin(ph * Math.PI) : 0 }) } });
    el(`<div class="tag pk" style="font-size:46px">VILLI = ungli jaise</div>`, VI, b, 860, 800, { snd: 'chip' });
    el(`<div class="chip y" style="font-size:40px">Surface area × kai guna</div>`, SU, b, 1270, 800, { snd: 'chip2' });
    el(`<div class="chip r" style="font-size:38px">Blood vessels → khoon mein</div>`, BV, b, 860, 885, { snd: 'chip' }); ev(VI, 'grow');
    trick('Ungli zyada → surface zyada → absorption zyada', TK, b, 1320, 965, { s: .78 });
  }
  // --- stop 5 large intestine
  { const a = S5, b = E;
    svgEl(`<svg width="700" height="420" viewBox="-350 -210 700 420"><path d="M-300 120 C -300 -160 300 -160 300 120" fill="none" stroke="#b18cff" stroke-width="70" stroke-linecap="round" opacity=".6"/>${[...Array(8)].map(() => `<path class="w" d="M0 -14 C 9 -3 12 4 12 7 A 12 12 0 1 1 -12 7 C -12 4 -9 -3 0 -14Z" fill="#3ff0ff"/>`).join('')}</svg>`, a + .2, b, 940, 320, {
      upd: (e, t) => [...e.querySelectorAll('.w')].forEach((w, i) => { const ph = (t * .6 + i / 8) % 1; const th = Math.PI * (1 - i / 7); w.setAttribute('transform', `translate(${Math.cos(th) * (250 + ph * 120)},${120 - Math.sin(th) * (230 + ph * 110)})`); w.style.opacity = Math.sin(ph * Math.PI) }) });
    el(`<div class="chip b" style="font-size:42px">Bacha paani SOAK</div>`, c('s12', 'soak'), b, 1000, 800, { snd: 'drip' });
    el(`<div class="chip" style="font-size:42px">Baaki → anus se bahar</div>`, c('s12', 'baaki'), b, 1400, 900, { snd: 'chip' });
  }
}
// ===== s13 enzyme trick + alimentary canal board =====
{ const A = ss('s13'), BD = c('s13', 'board') - .1, E = nx('s13');
  el(`<div class="ttl" style="font-size:80px">ENZYME <span class="y">TRICK</span></div>`, A, BD, 960, 160, { cx: 1, dy: -40 });
  [['Mooh', 'Amylase', c('s13', 'amylase'), 'y'], ['Pet', 'Pepsin', c('s13', 'pepsin'), 'pk'], ['Pancreas', 'Trypsin + Lipase', c('s13', 'trypsin'), 'o']].forEach(([p, z, a, cl], i) =>
    el(`<div class="trick" style="width:1200px"><div class="tt" style="background:var(--${cl === 'y' ? 'y' : cl})">${p.toUpperCase()}</div><div class="tx">mein → <span class="${cl}">${z}</span></div></div>`, a - .15, BD, 360, 320 + i * 190, { snd: 'row', slide: -200 }));
  const T = { mouth: c('s13', 'mooh', 2), oes: c('s13', 'oesophagus'), sto: c('s13', 'stomach'), liv: c('s13', 'liver'), gb: c('s13', 'gall'), pan: c('s13', 'pancreas', 2), si: c('s13', 'small'), li: c('s13', 'large') };
  BOARD(BD, E, 'ALIMENTARY CANAL', '#ff9a4d');
  svgEl(`<svg width="700" height="960" viewBox="0 0 700 960">${gutSVG(T)}</svg>`, BD + .2, E, 610, 130, { s: .74 });
  const s = .74, X0 = 610 + 350 * (1 - s), Y0 = 130 + 480 * (1 - s); const P = (x, y) => [X0 + x * s, Y0 + y * s];
  const LB = [['Mouth', T.mouth, 380, 280, 300, 104, '#ff6fae'], ['Oesophagus', T.oes, 1500, 330, 352, 220, '#ff9a4d'], ['Stomach', T.sto, 1500, 470, 470, 420, '#ff9a4d'], ['Liver', T.liv, 380, 450, 190, 380, '#e0805a'], ['Gall bladder', T.gb, 380, 590, 250, 460, '#3ee07a'], ['Pancreas', T.pan, 1500, 610, 500, 540, '#ffd23f'], ['Small intestine', T.si, 1500, 760, 410, 690, '#ff6fae'], ['Large intestine', T.li, 380, 760, 180, 700, '#b18cff'], ['Anus', c('s13', 'anus'), 1500, 900, 350, 905, '#b18cff']];
  LB.forEach(([n, a, lx, ly, px, py, col], i) => { const [qx, qy] = P(px, py); lab(n, a + .3, E, lx, ly, qx, qy, col, ['lab', 'lab2', 'lab3'][i % 3]) });
  ['mouth', 'oes', 'sto', 'liv', 'gb', 'pan', 'si', 'li'].forEach((k, i) => ev(T[k], ['draw', 'draw2', 'draw3'][i % 3]));
  el(`<div class="chip y" style="font-size:36px">Order = safar ka order</div>`, c('s13', 'order'), E, 960, 1000, { cx: 1, snd: 'chip' });
}

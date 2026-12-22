const CARDS = {}, YE = '#ffd23f', GR = '#3ee07a', RD = '#ff4d6d';
const PG = n => `assets/paper_${n}.jpg`, PK = n => `assets/pack/p-${n}.jpg`;
const row = (n, x, w = 1300) => `<div class="L" style="width:${w}px;border-radius:28px;background:rgba(8,18,44,.95);border:4px solid var(--c);padding:28px 40px;display:flex;align-items:center;gap:36px"><span style="font:400 110px/1 A;color:var(--y);padding-top:10px">${n}</span><span style="font:800 56px/1.2 P;color:#fff">${x}</span></div>`;
CARDS.hook = ({ c, el, fan, LAST }) => {
  const Y = c('twenty'), T = c('thirty'), SV = c('seventy'), AJ = c('aaj'), CB = c('cbse'), HR = c('har'), WL = c('wahi'), EX = c('examiner');
  fan(['11', '07', '05', '15', '21'].map(PG), .1, AJ, { w: 500, cx: 1360, y: 170, dx: 140, rot: 6 });
  el(`<div class="L big" style="font-size:150px">CLASS 12<br>CHEMISTRY</div>`, 0, AJ, 150, { x: 110, np: 1 });
  el(`<div class="L stamp" style="font-size:76px;background:var(--r);color:#fff">2026 BOARD PAPER</div>`, Y, AJ, 510, { x: 110, r: -2, slam: 1, snd: 'hit' });
  el(`<div class="L big" style="font-size:110px"><span class="y">33</span> QUESTIONS</div>`, T, AJ, 680, { x: 110, slam: 1, snd: 'stamp' });
  el(`<div class="L big" style="font-size:110px"><span class="y">70</span> MARKS</div>`, SV, AJ, 830, { x: 110, slam: 1, snd: 'big' });
  el(`<div class="L big" style="font-size:190px">POORA PAPER<br><span class="y">SOLVED</span></div>`, AJ, CB, 280, { cx: 960, slam: 1, snd: 'hit' });
  el(`<div class="L stamp" style="font-size:84px">CBSE MARKING SCHEME</div>`, CB, LAST, 110, { cx: 960, r: -1, slam: 1, snd: 'stamp' });
  el(`<div class="L" style="width:1400px;height:560px;border-radius:32px;background:#f7f3e8;box-shadow:0 30px 80px rgba(0,0,0,.6)"></div>`, HR - .5, LAST, 330, { cx: 960, dy: 200, snd: 'slide' });
  el(`<div class="L" style="font:800 46px P;color:#5b6478;white-space:nowrap">Q28. Racemisation kaun dega, aur kyun ?</div>`, HR - .2, LAST, 380, { x: 320, dx: -60, snd: 'pen' });
  el(`<div class="L" style="font:700 72px K;color:#17306e;white-space:nowrap">X, kyunki S<sub>N</sub>1 mein</div>`, HR + .3, LAST, 510, { x: 320, dx: -60, snd: 'pen' });
  el(`<div class="L" style="font:700 84px K;color:#17306e;white-space:nowrap;background:#ffe27a;border-radius:14px;padding:12px 24px 2px">planar carbocation</div>`, WL, LAST, 640, { x: 320, snd: 'pop' });
  el(`<div class="L" style="font:700 72px K;color:#17306e;white-space:nowrap">banta hai.</div>`, WL + .4, LAST, 780, { x: 320, dx: -60, snd: 'pen' });
  el(`<div class="L stamp" style="font-size:110px;background:var(--g)">+1</div>`, EX, LAST, 630, { x: 1320, slam: 1, r: -5, snd: 'ding' });
};
CARDS.structure = ({ c, el, item, S, ev, lin, eo, LAST }) => {
  const TO = c('total'), CA = LAST, rows = [['A', 16, 1, 'MCQ + ASSERTION–REASON'], ['B', 5, 2, 'VERY SHORT'], ['C', 7, 3, 'SHORT'], ['D', 2, 4, 'CASE STUDY'], ['E', 3, 5, 'LONG']];
  el(`<div class="L big" style="font-size:100px">PAPER KA <span class="y">STRUCTURE</span></div>`, .1, TO, 60, { cx: 960, slam: 1, snd: 'hit' });
  rows.forEach(([s, q, m, n], i) => { const a = c('section', i + 1); item(`<div class="L" style="width:1640px;height:138px;border-radius:26px;border:4px solid ${i % 2 ? '#4da3ff' : '#3ff0ff'};background:rgba(8,18,44,.94);display:flex;align-items:center;padding:0 36px;gap:34px"><span style="font:400 100px/1 A;color:var(--y);width:80px;padding-top:12px">${s}</span><span style="font:800 40px P;color:#fff;width:620px">${n}</span><span style="font:700 54px K;color:#cfd8ee;width:440px">${q} × ${m} mark${m > 1 ? 's' : ''}</span><span style="font:400 88px/1 A;color:var(--g);margin-left:auto;padding-top:12px">${q * m}</span></div>`, (e, t) => S(e, { o: t < a ? 0 : 1 - lin(t, TO - .15, TO), x: 140 + (1 - eo(lin(t, a, a + .4))) * -300, y: 210 + i * 158 })); ev(a, ['pop', 'bead', 'page', 'snap', 'tick'][i]) });
  el(`<div class="L big y" style="font-size:480px">70</div>`, TO, CA, 180, { cx: 960, slam: 1, snd: 'big' }); el(`<div class="L big" style="font-size:120px">MARKS</div>`, TO + .3, CA, 740, { cx: 960, slam: 1, snd: 'stamp' });
};
CARDS.pitch = ({ c, el, fan, LAST }) => {
  const E = c('ek'), P = c('crash'), LK = c('link'), CH = c('chalo');
  el(`<div class="L big" style="font-size:330px"><span class="y">16</span><span style="font-size:150px;color:#9fb6e6"> / 16</span></div>`, .05, E, 230, { cx: 960, slam: 1, snd: 'big' }); el(`<div class="L stamp" style="font-size:90px;background:var(--g)">SECTION A ✓</div>`, c('sixteen'), E, 680, { cx: 960, slam: 1, r: -2, snd: 'stamp' });
  fan(['023', '048', '072', '089'].map(PK), E + .3, P - .1, { w: 440, cx: 1370, y: 180, dx: 170, rot: 7, bc: '#ffd23f' });
  el(`<div class="L big" style="font-size:120px">JALDI<br><span class="y">REVISION</span></div>`, E, P - .1, 330, { x: 110, dx: -200 });
  el(`<img class="L page" src="${PK('001')}" style="width:590px;border-color:#ffd23f">`, P - .15, CH, 110, { x: 1220, dx: 500, r: 2, snd: 'slide' });
  el(`<div class="L big" style="font-size:112px">CHEMISTRY<br><span class="y">CRASH COURSE</span></div>`, P, CH, 120, { x: 110, dx: -200 });
  [['Poora syllabus', c('poora')], ['Last 5 saal ke questions', c('last')], ['3 solved papers', c('fully')], ['Step marks', c('step')]].forEach(([x, a], i) => el(`<div class="L fx" style="font:800 42px P;padding:16px 28px">✓ ${x}</div>`, a, CH, 400 + Math.floor(i / 2) * 112, { x: 110 + (i % 2) * (i > 1 ? 470 : 440), snd: ['bead', 'pop', 'tick', 'snap', 'page'][i] }));
  el(`<div class="L link">🔗 momentixstudy.com/class12/chemistry</div>`, LK, CH, 780, { x: 110, snd: 'boxpop', pulse: 1 }); el(`<div class="L sub">Link description mein ↓</div>`, LK + .4, CH, 905, { x: 114, dx: -60 });
  el(`<div class="L big" style="font-size:220px">SECTION <span class="y">B</span></div>`, CH, LAST, 300, { cx: 960, slam: 1, snd: 'hit' }); el(`<div class="L sub" style="font-size:60px">5 questions × 2 marks</div>`, CH + .4, LAST, 600, { cx: 960, snd: 'pop' });
};
CARDS.end = ({ c, el, item, S, ev, lin, eo, LAST }) => {
  const T = c('teen'), A1 = c('pehli'), A2 = c('doosri'), A3 = c('teesri'), AB = c('ab'), HC = c('aur', 3), CM = c('comment');
  item(`<div class="L big" style="font-size:420px;width:1300px;text-align:center"></div>`, (e, t) => { e.innerHTML = `<span class="y">${Math.round(70 * eo(lin(t, .1, 1)))}</span><span style="font-size:200px;color:#9fb6e6">/70</span>`; S(e, { o: 1 - lin(t, T - .2, T - .05), x: 310, y: 240 }) }); ev(.1, 'riser'); ev(1, 'ding');
  el(`<div class="L big" style="font-size:100px">3 BAATEIN</div>`, T, AB, 60, { cx: 960, slam: 1, snd: 'hit' });
  [['1', 'Keyword likho: planar carbocation, half-filled', A1], ['2', 'Reagent + condition, dono arrow pe', A2], ['3', 'Formula aur unit mat chhodo', A3]].forEach(([n, x, a], i) => el(row(n, x), a, AB, 230 + i * 230, { cx: 960, snd: ['pen', 'pop', 'tick'][i] }));
  el(`<div class="L big" style="font-size:150px">AB KHUD SOLVE KARO</div>`, AB, HC, 300, { cx: 960, slam: 1, snd: 'stamp' }); el(`<div class="L stamp" style="font-size:100px">⏱ TIMER LAGAKE</div>`, AB + .7, HC, 540, { cx: 960, r: -3, slam: 1, snd: 'snap' });
  el(`<img class="L page" src="${PK('001')}" style="width:560px;border-color:#ffd23f">`, HC, CM, 130, { x: 180, dx: -400, r: -3, snd: 'slide' }); el(`<div class="L big" style="font-size:110px">CHEMISTRY<br><span class="y">CRASH COURSE</span></div>`, c('chemistry'), CM, 260, { x: 840, dx: 200 }); el(`<div class="L link" style="font-size:42px">🔗 momentixstudy.com/class12/chemistry</div>`, c('link'), CM, 580, { x: 840, snd: 'boxpop', pulse: 1 });
  el(`<div class="L big" style="font-size:150px">💬 KYA TOUGH<br><span class="y">LAGTA HAI?</span></div>`, CM, LAST, 220, { cx: 960, slam: 1, snd: 'hit' });
  [['PHYSICAL', c('physical')], ['ORGANIC', c('organic')], ['INORGANIC', c('inorganic')]].forEach(([q, a], i) => el(`<div class="L fx" style="font:400 90px/1 A;padding:26px 44px 14px">${q}</div>`, a, LAST, 640, { cx: 420 + i * 540, snd: ['bead', 'pop', 'tick'][i] }));
};

const CARDS = {}, YE = '#ffd23f', GR = '#3ee07a', RD = '#ff4d6d';
const PG = n => `assets/paper_${n}.jpg`, PK = n => `assets/pack/p-${n}.jpg`;
const row = (n, x, w = 1300) => `<div class="L" style="width:${w}px;border-radius:28px;background:rgba(8,18,44,.95);border:4px solid var(--c);padding:28px 40px;display:flex;align-items:center;gap:36px"><span style="font:400 110px/1 A;color:var(--y);padding-top:10px">${n}</span><span style="font:800 56px/1.2 P;color:#fff">${x}</span></div>`;
CARDS.hook = ({ c, el, item, S, ev, fan, lin, eo, LAST, pop }) => {
  const Y = c('twenty'), T = c('thirty'), SV = c('seventy'), AJ = c('aaj'), CB = c('cbse'), ML = c('matlab'), HF = c('half'), KT = c('aur');
  fan(['11', '05', '01', '17', '21'].map(PG), .1, AJ, { w: 500, cx: 1360, y: 170, dx: 140, rot: 6 });
  el(`<div class="L big" style="font-size:150px">CLASS 12<br>PHYSICS</div>`, 0, AJ, 150, { x: 110, np: 1 });
  el(`<div class="L stamp" style="font-size:76px;background:var(--r);color:#fff">2026 BOARD PAPER</div>`, Y, AJ, 510, { x: 110, r: -2, slam: 1, snd: 'hit' });
  el(`<div class="L big" style="font-size:110px"><span class="y">33</span> QUESTIONS</div>`, T, AJ, 680, { x: 110, slam: 1, snd: 'stamp' });
  el(`<div class="L big" style="font-size:110px"><span class="y">70</span> MARKS</div>`, SV, AJ, 830, { x: 110, slam: 1, snd: 'big' });
  el(`<div class="L big" style="font-size:190px">POORA PAPER<br><span class="y">SOLVED</span></div>`, AJ, CB, 280, { cx: 960, slam: 1, snd: 'hit' });
  el(`<div class="L stamp" style="font-size:84px">CBSE MARKING SCHEME</div>`, CB, LAST, 110, { cx: 960, r: -1, slam: 1, snd: 'stamp' });
  const st = [['hν = φ₀ + K<sub>max</sub>', '+½'], ['φ₀ = hc/λ − eV₀', '+½'], ['= 6.2 − 0.8', '+½'], ['φ₀ = 5.4 eV', '+½']];
  el(`<div class="L" style="width:1100px;height:600px;border-radius:32px;background:#f7f3e8;box-shadow:0 30px 80px rgba(0,0,0,.6)"></div>`, CB + .6, LAST, 330, { cx: 960, dy: 200, snd: 'slide' });
  st.forEach(([h, m], i) => { const a = CB + 1 + i * .35; el(`<div class="L" style="font:700 66px K;color:#17306e;white-space:nowrap">${h}</div>`, a, LAST, 370 + i * 135, { x: 470, dx: -60, snd: 'pen' });
    el(`<div class="L stamp" style="font-size:60px;background:var(--g)">${m}</div>`, HF + i * .28, LAST, 372 + i * 135, { x: 1290, slam: 1, snd: ['pop', 'bead', 'tick', 'snap'][i] }) });
  const KA = c('katta'); el(`<div class="L stamp" style="font-size:60px;background:var(--r);color:#fff">unit bhoole? −½</div>`, KA, LAST, 850, { x: 1230, r: -5, slam: 1, snd: 'trap' });
};
CARDS.structure = ({ c, el, item, S, ev, lin, eo, LAST }) => {
  const TO = c('total'), CA = c('calculator'), rows = [['A', 16, 1, 'MCQ + ASSERTION–REASON'], ['B', 5, 2, 'VERY SHORT'], ['C', 7, 3, 'SHORT'], ['D', 2, 4, 'CASE STUDY'], ['E', 3, 5, 'LONG']];
  el(`<div class="L big" style="font-size:100px">PAPER KA <span class="y">STRUCTURE</span></div>`, .1, TO, 60, { cx: 960, slam: 1, snd: 'hit' });
  rows.forEach(([s, q, m, n], i) => { const a = c('section', i + 1); item(`<div class="L" style="width:1640px;height:138px;border-radius:26px;border:4px solid ${i % 2 ? '#4da3ff' : '#3ff0ff'};background:rgba(8,18,44,.94);display:flex;align-items:center;padding:0 36px;gap:34px"><span style="font:400 100px/1 A;color:var(--y);width:80px;padding-top:12px">${s}</span><span style="font:800 40px P;color:#fff;width:620px">${n}</span><span style="font:700 54px K;color:#cfd8ee;width:440px">${q} × ${m} mark${m > 1 ? 's' : ''}</span><span style="font:400 88px/1 A;color:var(--g);margin-left:auto;padding-top:12px">${q * m}</span></div>`, (e, t) => S(e, { o: t < a ? 0 : 1 - lin(t, TO - .15, TO), x: 140 + (1 - eo(lin(t, a, a + .4))) * -300, y: 210 + i * 158 })); ev(a, ['pop', 'bead', 'page', 'snap', 'tick'][i]) });
  el(`<div class="L big y" style="font-size:480px">70</div>`, TO, CA, 180, { cx: 960, slam: 1, snd: 'big' }); el(`<div class="L big" style="font-size:120px">MARKS</div>`, TO + .3, CA, 740, { cx: 960, slam: 1, snd: 'stamp' });
  el(`<div class="L" style="width:300px;height:400px;border-radius:34px;background:#22335f;border:6px solid #9fb6e6;padding:26px"><div style="height:84px;border-radius:12px;background:#b9e6c9;font:700 54px K;color:#0b1430;text-align:right;padding:4px 14px">6.63</div><div style="display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin-top:22px">${'789÷456×123−0.=+'.split('').map(k => `<span style="height:46px;border-radius:10px;background:${/[0-9.]/.test(k) ? '#e8edf8' : YE};font:800 30px/46px P;text-align:center;color:#0b1430">${k}</span>`).join('')}</div></div>`, CA, LAST, 130, { cx: 960, snd: 'pop' }); el(`<div class="L stamp" style="font-size:110px;background:var(--r);color:#fff">CALCULATOR ✗</div>`, c('nahi'), LAST, 420, { cx: 960, r: -5, slam: 1, snd: 'trap' }); el(`<div class="L big" style="font-size:100px">CALCULATION <span class="y">BHI SAATH MEIN</span></div>`, c('calculation'), LAST, 700, { cx: 960, slam: 1, snd: 'hit' });
};
CARDS.pitch = ({ c, el, fan, LAST }) => {
  const E = c('ek'), P = c('physics'), F = c('fourteen'), LK = c('link'), CH = c('chalo');
  el(`<div class="L big" style="font-size:330px"><span class="y">16</span><span style="font-size:150px;color:#9fb6e6"> / 16</span></div>`, .05, E, 230, { cx: 960, slam: 1, snd: 'big' }); el(`<div class="L stamp" style="font-size:90px;background:var(--g)">SECTION A ✓</div>`, c('sixteen'), E, 680, { cx: 960, slam: 1, r: -2, snd: 'stamp' });
  fan(['005', '009', '030', '061'].map(PK), E + .3, P - .1, { w: 440, cx: 1370, y: 180, dx: 170, rot: 7, bc: '#ffd23f' });
  el(`<div class="L big" style="font-size:120px">HAR CHAPTER<br><span class="y">STEP MARKS</span></div>`, E, P - .1, 330, { x: 110, dx: -200 });
  el(`<img class="L page" src="${PK('001')}" style="width:590px;border-color:#ffd23f">`, P - .15, CH, 110, { x: 1220, dx: 500, r: 2, snd: 'slide' });
  el(`<div class="L big" style="font-size:112px">CLASS 12<br><span class="y">PHYSICS PACK</span></div>`, P, CH, 120, { x: 110, dx: -200 });
  [['14 chapters', F], ['Derivations + marks', c('derivation')], ['Chapter summary', c('summary')], ['Board questions', c('board', 2)], ['Practice + key', c('practice')]].forEach(([x, a], i) => el(`<div class="L fx" style="font:800 42px P;padding:16px 28px">✓ ${x}</div>`, a, CH, 400 + Math.floor(i / 2) * 112, { x: 110 + (i % 2) * 540, snd: ['bead', 'pop', 'tick', 'snap', 'page'][i] }));
  el(`<div class="L link">🔗 momentixstudy.com/class12/physics</div>`, LK, CH, 780, { x: 110, snd: 'boxpop', pulse: 1 }); el(`<div class="L sub">Link description mein ↓</div>`, LK + .4, CH, 905, { x: 114, dx: -60 });
  el(`<div class="L big" style="font-size:220px">SECTION <span class="y">B</span></div>`, CH, LAST, 300, { cx: 960, slam: 1, snd: 'hit' }); el(`<div class="L sub" style="font-size:60px">5 questions × 2 marks</div>`, CH + .4, LAST, 600, { cx: 960, snd: 'pop' });
};
CARDS.end = ({ c, el, item, S, ev, lin, eo, LAST }) => {
  const T = c('teen'), A1 = c('pehli'), A2 = c('doosri'), A3 = c('teesri'), AB = c('ab'), HC = c('har'), CM = c('comment');
  item(`<div class="L big" style="font-size:420px;width:1300px;text-align:center"></div>`, (e, t) => { e.innerHTML = `<span class="y">${Math.round(70 * eo(lin(t, .1, 1)))}</span><span style="font-size:200px;color:#9fb6e6">/70</span>`; S(e, { o: 1 - lin(t, T - .2, T - .05), x: 310, y: 240 }) }); ev(.1, 'riser'); ev(1, 'ding');
  el(`<div class="L big" style="font-size:100px">3 BAATEIN</div>`, T, AB, 60, { cx: 960, slam: 1, snd: 'hit' });
  [['1', 'Formula likho: uska bhi ½ mark', A1], ['2', 'Diagram mein arrows + labels', A2], ['3', 'Last mein unit', A3]].forEach(([n, x, a], i) => el(row(n, x), a, AB, 230 + i * 230, { cx: 960, snd: ['pen', 'pop', 'tick'][i] }));
  el(`<div class="L big" style="font-size:150px">AB KHUD SOLVE KARO</div>`, AB, HC, 300, { cx: 960, slam: 1, snd: 'stamp' }); el(`<div class="L stamp" style="font-size:100px">⏱ 3 HOURS</div>`, c('three'), HC, 540, { cx: 960, r: -3, slam: 1, snd: 'snap' });
  el(`<img class="L page" src="${PK('001')}" style="width:560px;border-color:#ffd23f">`, HC, CM, 130, { x: 180, dx: -400, r: -3, snd: 'slide' }); el(`<div class="L big" style="font-size:110px">CLASS 12<br><span class="y">PHYSICS PACK</span></div>`, c('physics'), CM, 260, { x: 840, dx: 200 }); el(`<div class="L link" style="font-size:42px">🔗 momentixstudy.com/class12/physics</div>`, c('link'), CM, 580, { x: 840, snd: 'boxpop', pulse: 1 });
  el(`<div class="L big" style="font-size:150px">💬 SABSE TOUGH<br><span class="y">QUESTION KAUNSA?</span></div>`, CM, LAST, 220, { cx: 960, slam: 1, snd: 'hit' });
  ['Q18', 'Q24', 'Q28', 'Q31', 'Q32', 'Q33'].forEach((q, i) => el(`<div class="L fx" style="font:400 80px/1 A;padding:26px 40px 14px">${q}</div>`, CM + .8 + i * .14, LAST, 640, { x: 200 + i * 260, snd: ['bead', 'pop', 'tick'][i % 3] }));
};

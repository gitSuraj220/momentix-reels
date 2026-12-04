let BLK = null, OUT = null, CAPS6 = 0;
// Chapters 2..outro. Uses el(), I, person(), momoImg(), pizza(), T, W from reel.html.
let CUR = 0;
function nx(w, k = 1) { CUR = at(w, CUR, k) + 1e-3; return CUR - 1e-3; }
const aman = (m = 'neutral', arm = 'down', w = 250) => person({ hair: 'curly', top: '#e0533c', mood: m, arm, w });
const neha = (m = 'happy', arm = 'down', w = 240) => person({ hair: 'long', top: '#d23f84', skin: '#e8b48c', mood: m, arm, w });
const prin = (m = 'neutral', arm = 'down', w = 260) => person({ hair: 'grey', glasses: 1, top: '#8a6d3b', skin: '#d9a577', mood: m, arm, w });
const tiny = (c, w = 120) => person({ hair: 'short', top: c, mood: 'happy', arm: 'down', w });
const RUP = (v, c = '#1d1a16') => `<div class="lbl" style="color:${c}">${v}</div>`;
function initIcons() { Object.assign(I, {
  bag: `<svg width="200" height="220" viewBox="0 0 200 220"><path d="M60 50 q40 -40 80 0 l-10 20 h-60z" fill="#c9a35c" stroke="#1d1a16" stroke-width="6"/><path d="M40 90 q-30 120 60 120 q90 0 60 -120z" fill="#e8c27a" stroke="#1d1a16" stroke-width="6"/><text x="100" y="170" font-family="P" font-weight="800" font-size="70" text-anchor="middle">₹</text></svg>`,
  shop: `<svg width="170" height="160" viewBox="0 0 170 160"><rect x="20" y="60" width="130" height="90" fill="#fff" stroke="#1d1a16" stroke-width="6"/><path d="M10 60 l20 -40 h110 l20 40z" fill="#e0533c" stroke="#1d1a16" stroke-width="6"/><rect x="65" y="95" width="40" height="55" fill="#9cd3e8" stroke="#1d1a16" stroke-width="5"/></svg>`,
  factory: `<svg width="190" height="160" viewBox="0 0 190 160"><path d="M10 150 v-80 l40 25 v-25 l40 25 v-25 l40 25 v-80 h30 v135z" fill="#9aa4b5" stroke="#1d1a16" stroke-width="6" stroke-linejoin="round"/><path d="M150 10 q10 -10 20 0" stroke="#9aa4b5" stroke-width="6" fill="none"/></svg>`,
  box: `<svg width="160" height="160" viewBox="0 0 160 160"><path d="M20 50 l60 -30 l60 30 v70 l-60 30 l-60 -30z" fill="#e8b46a" stroke="#1d1a16" stroke-width="6" stroke-linejoin="round"/><path d="M20 50 l60 30 l60 -30 M80 80 v70" stroke="#1d1a16" stroke-width="6" fill="none"/></svg>`,
  city: `<svg width="200" height="160" viewBox="0 0 200 160"><rect x="10" y="60" width="50" height="95" fill="#6aa8ff" stroke="#1d1a16" stroke-width="6"/><rect x="70" y="20" width="55" height="135" fill="#3d8bfd" stroke="#1d1a16" stroke-width="6"/><rect x="135" y="80" width="55" height="75" fill="#6aa8ff" stroke="#1d1a16" stroke-width="6"/></svg>`,
  bank: `<svg width="260" height="230" viewBox="0 0 260 230"><path d="M20 70 l110 -55 l110 55z" fill="#9aa4b5" stroke="#1d1a16" stroke-width="6" stroke-linejoin="round"/><text x="130" y="62" font-family="P" font-weight="800" font-size="30" text-anchor="middle">BANK</text>${[0, 1, 2, 3].map(i => `<rect x="${40 + i * 50}" y="80" width="24" height="110" fill="#c5ccd8" stroke="#1d1a16" stroke-width="5"/>`).join('')}<rect x="15" y="190" width="230" height="26" fill="#9aa4b5" stroke="#1d1a16" stroke-width="6"/></svg>`,
  coins: `<svg width="150" height="120" viewBox="0 0 150 120">${[0, 1, 2, 3].map(i => `<ellipse cx="75" cy="${95 - i * 18}" rx="55" ry="16" fill="#ffd166" stroke="#1d1a16" stroke-width="5"/>`).join('')}</svg>`,
  vault: `<svg width="240" height="240" viewBox="0 0 240 240"><rect x="20" y="20" width="200" height="200" rx="18" fill="#9aa4b5" stroke="#1d1a16" stroke-width="8"/><circle cx="120" cy="120" r="60" fill="#c5ccd8" stroke="#1d1a16" stroke-width="7"/><path d="M120 70 v100 M70 120 h100" stroke="#1d1a16" stroke-width="7"/><circle cx="120" cy="120" r="14" fill="#1d1a16"/></svg>`,
  ship: `<svg width="300" height="190" viewBox="0 0 300 190"><path d="M20 110 h260 l-40 60 h-180z" fill="#3d6fd8" stroke="#1d1a16" stroke-width="7" stroke-linejoin="round"/><rect x="80" y="60" width="140" height="50" fill="#fff" stroke="#1d1a16" stroke-width="6"/><rect x="120" y="20" width="30" height="40" fill="#e0533c" stroke="#1d1a16" stroke-width="6"/><path d="M0 180 q25 -12 50 0 t50 0 t50 0 t50 0 t50 0 t50 0" stroke="#5ec2ff" stroke-width="6" fill="none"/></svg>`,
  car: `<svg width="280" height="170" viewBox="0 0 280 170"><path d="M20 110 q0 -30 40 -34 l40 -36 h80 l40 36 q50 4 50 34 v20 h-250z" fill="#2ecc71" stroke="#1d1a16" stroke-width="7" stroke-linejoin="round"/><circle cx="75" cy="135" r="24" fill="#444" stroke="#1d1a16" stroke-width="6"/><circle cx="210" cy="135" r="24" fill="#444" stroke="#1d1a16" stroke-width="6"/></svg>`,
  coaster: `<svg width="300" height="200" viewBox="0 0 300 200"><path d="M10 170 q40 -160 90 -60 q40 80 80 -60 q30 -80 110 40" stroke="#e0533c" stroke-width="12" fill="none" stroke-linecap="round"/>${[30, 70, 110, 150, 190, 230, 270].map(x => `<path d="M${x} 190 v-60" stroke="#1d1a16" stroke-width="5"/>`).join('')}<rect x="85" y="40" width="44" height="26" rx="6" fill="#ffd166" stroke="#1d1a16" stroke-width="5"/></svg>`,
  cal5: `<div style="width:220px;border:6px solid #1d1a16;background:#fff;text-align:center"><div style="background:#e0533c;color:#fff;font:800 30px P;padding:6px">SAAL</div><div style="font:800 80px P">+5</div></div>`,
  basket: (eggs, ok) => `<svg width="230" height="190" viewBox="0 0 230 190">${Array.from({ length: eggs }, (_, i) => `<ellipse cx="${55 + (i % 4) * 40}" cy="${80 - Math.floor(i / 4) * 30}" rx="18" ry="24" fill="#fff" stroke="#1d1a16" stroke-width="5"/>`).join('')}<path d="M20 90 h190 l-24 90 h-142z" fill="#c9a35c" stroke="#1d1a16" stroke-width="6"/></svg>`,
  idea: `<svg width="120" height="150" viewBox="0 0 120 150"><circle cx="60" cy="55" r="45" fill="#ffd166" stroke="#1d1a16" stroke-width="6"/><rect x="40" y="96" width="40" height="34" rx="6" fill="#9aa4b5" stroke="#1d1a16" stroke-width="5"/></svg>`,
  tree: `<svg width="220" height="260" viewBox="0 0 220 260"><rect x="95" y="150" width="30" height="100" fill="#8b5e34" stroke="#1d1a16" stroke-width="6"/><circle cx="110" cy="100" r="80" fill="#2ecc71" stroke="#1d1a16" stroke-width="6"/>${[[80, 80], [140, 110], [100, 130]].map(([x, y]) => `<circle cx="${x}" cy="${y}" r="12" fill="#ffd166" stroke="#1d1a16" stroke-width="4"/>`).join('')}</svg>`,
}); }
function blocks(n, owner) { // tapri split into 10 blocks; owner[i] = color
  return `<div style="display:grid;grid-template-columns:repeat(5,150px);gap:14px">${Array.from({ length: n }, (_, i) => `<div class="blk" data-i="${i}" style="height:110px;border:6px solid #1d1a16;border-radius:14px;background:#fff;display:flex;align-items:center;justify-content:center;font:800 30px P">₹20,000</div>`).join('')}</div>`;
}
function build2() {
  initIcons();
  CUR = T.p2 - .05; const t = {};
  // ---- Chapter 2: why companies sell ----
  t.c2 = nx('company'); t.c2b = nx('sawaal');
  TITLES.push({ a: t.c2 - .1, b: t.c2b - .15, html: 'Company apna <span>hissa</span> kyun bechti hai?' });
  t.paisa = nx('paisa'); t.outlet = nx('outlet'); t.factory = nx('factory'); t.product = nx('product'); t.sheher = nx('sheher');
  t.bank = nx('bank'); t.byaaj = nx('byaaj'); t.share = nx('share'); t.wapas = nx('wapas'); t.story = nx('story');
  el(I.company, 220, 330, t.c2b, t.bank - .3, 'pop'); el(I.q, 560, 330, t.c2b + .3, t.paisa, 'pop');
  el(I.bag, 560, 360, t.paisa, t.bank - .3, 'pop'); el(RUP('Paisa chahiye!'), 520, 620, t.paisa, t.bank - .3, 'fade');
  [[I.shop, t.outlet, 'Outlet'], [I.factory, t.factory, 'Factory'], [I.box, t.product, 'Product'], [I.city, t.sheher, 'Naye sheher']].forEach(([ic, a, nm], i) => {
    el(ic, 900 + i * 230, 360, a, t.bank - .3, 'pop'); el(`<div class="lbl sm">${nm}</div>`, 905 + i * 230, 560, a, t.bank - .3, 'fade'); });
  // bank vs shares (reference-style)
  el(I.bank, 150, 330, t.bank, t.story, 'pop'); el(`<div class="lbl sm">Loan + byaaj</div>`, 160, 600, t.byaaj, t.story, 'fade');
  el(I.arrow(200), 450, 430, t.bank + .3, t.story, 'left'); el(I.cross, 500, 300, t.byaaj, t.story, 'pop');
  el(I.company, 780, 300, t.bank, t.story, 'pop'); el(`<div class="lbl">Company</div>`, 800, 650, t.bank, t.story, 'fade');
  el(I.arrow(200, true), 1140, 430, t.share, t.story, 'right'); el(I.check, 1190, 290, t.wapas, t.story, 'pop');
  el(I.chart(true, 300), 1420, 330, t.share, t.story, 'pop'); el(`<div class="lbl sm">Shares: wapas nahi<br>karna padta</div>`, 1400, 560, t.wapas, t.story, 'fade');
  // ---- Chapter 3: Aman ki tapri ----
  t.aman = nx('aman'); t.tapri = nx('tapri'); t.chill = nx('chill'); t.pm = nx('pm'); t.kadak = nx('kadak'); t.hisaab = nx('hisaab'); t.thela = nx('thela');
  t.do = nx('do'); t.sirf = nx('sirf'); t.loan = nx('loan'); t.baarah = nx('baarah'); t.isliye = nx('isliye'); t.das = nx('das'); t.bees = nx('bees');
  t.apna = nx('apna'); t.paanch = nx('paanch'); t.baaki = nx('baaki'); t.idea = nx('idea'); t.principal = nx('principal'); t.neha = nx('neha'); t.boli = nx('boli');
  t.nehaLine = T.nehaLine; CUR = T.nehaEnd; t.usne = nx('usne'); t.maalik = nx('maalik'); t.chaar = nx('chaar'); t.khul = nx('khul');
  const tx = { college: at('college', t.aman), chai2: at('chai', t.kadak), maggi: at('maggi', t.kadak), vibe: at('vibe', t.kadak), gas: at('gas', t.thela), bartan: at('bartan', t.thela), saaman: at('saaman', t.thela),
    das2: at('das', t.das + .1), har: at('har', t.das + .1), milake: at('milake', t.chaar), aa: at('aa', t.chaar) };
  // 3a: college street (bg first so it sits behind)
  el(J.college, -10, -10, tx.college, t.hisaab, 'fade');
  [0, 1].forEach(i => el(jtiny({ top: ['#3d6fd8', '#2ecc71'][i], hair: i ? 'long' : 'short', arm: 'down' }, 95), 'walk', 700, tx.college + .2 + i * .4, t.hisaab, 'none', `from:${1980 + i * 120};to:${1330 + i * 90}`));
  el(aman('happy', 'wave', 260), 'walk', 420, t.aman, t.hisaab, 'none', 'from:-300;to:200');
  el(`<div class="bub" style="font-size:44px">Chai &amp; Chill</div>`, 560, 170, t.tapri, t.pm, 'pop');
  el(J.lights, 670, 470, tx.vibe, t.hisaab, 'drop');
  el(I.tapri, 690, 540, t.tapri, t.hisaab, 'pop'); el(`<div class="lbl">Chai &amp; Chill</div>`, 720, 900, t.chill, t.hisaab, 'fade');
  el(`<div class="bub">Bada sapna: PM banna!</div>`, 520, 160, t.pm, t.kadak - .1, 'pop');
  el(J.chai, 640, 230, tx.chai2, t.hisaab, 'pop'); el(`<div class="lbl sm">Kadak chai</div>`, 600, 395, tx.chai2, t.hisaab, 'fade');
  el(J.maggi, 880, 240, tx.maggi, t.hisaab, 'pop'); el(`<div class="lbl sm">Maggi</div>`, 915, 395, tx.maggi, t.hisaab, 'fade');
  el(`<div class="lbl sm" style="background:#ffd166;border:5px solid #1d1a16;border-radius:40px;padding:6px 24px">Full vibe</div>`, 1120, 400, tx.vibe, t.hisaab, 'pop');
  // 3b: hisaab - each item drops in on its word
  el(aman('neutral', 'chin', 260), 200, 420, t.hisaab, t.sirf, 'none');
  el(aman('sad', 'down', 260), 200, 420, t.sirf, t.loan - .3, 'none');
  [[J.thela, t.thela, 'Thela', 520, 290], [J.gas, tx.gas, 'Gas', 820, 280], [J.bartan, tx.bartan, 'Bartan', 990, 290], [J.saaman, tx.saaman, 'Saaman', 1250, 290]].forEach(([ic, a, nm, x, y]) => {
    el(ic, x, y, a, t.loan - .3, 'drop'); el(`<div class="lbl sm">${nm}</div>`, x + 30, 500, a + .2, t.loan - .3, 'fade'); });
  el(J.receipt, 1530, 150, t.do, t.loan - .3, 'pop');
  el(J.wallet, 640, 640, t.sirf, t.loan - .3, 'pop'); el(`<div class="lbl" style="font-size:64px">Paas hai: <span style="color:#e0533c">sirf ₹1 lakh</span></div>`, 920, 700, t.sirf + .2, t.loan - .3, 'pop');
  // 3c: bank loan - 12% stamp, Aman says no
  el(I.bank, 260, 330, t.loan, t.isliye, 'pop'); el(`<div class="lbl sm">Bank loan</div>`, 300, 580, t.loan, t.isliye, 'fade');
  el(J.stamp, 640, 400, t.baarah, t.isliye, 'slam'); el(I.cross, 1260, 420, t.baarah + .4, t.isliye, 'pop');
  el(`<div id="amanno" style="transform-origin:50% 90%">${aman('confused', 'chin', 240)}</div>`, 1450, 420, t.loan, t.isliye, 'right');
  // 3d: tapri cut into 10 pieces -> blocks
  const TW = 608, TH = 528, tap = I.tapri.replace('width="380" height="330"', `width="${TW}" height="${TH}"`);
  el(`<div id="tcut" style="position:relative;width:${TW}px;height:${TH}px">${Array.from({ length: 10 }, (_, i) => { const c = i % 5, r = Math.floor(i / 5);
      return `<div class="pc" data-c="${c}" data-r="${r}" style="position:absolute;inset:0;clip-path:inset(${r * TH / 2}px ${TW - (c + 1) * TW / 5}px ${TH - (r + 1) * TH / 2}px ${c * TW / 5}px)">${tap}</div>` }).join('')}
    <svg class="cuts" style="position:absolute;inset:0;overflow:visible" width="${TW}" height="${TH}">${[1, 2, 3, 4].map(c => `<line class="cl" pathLength="1" stroke-dasharray="1 1" x1="${c * TW / 5}" y1="-20" x2="${c * TW / 5}" y2="${TH + 20}" stroke="#e0533c" stroke-width="7"/>`).join('')}<line class="cl" pathLength="1" stroke-dasharray="1 1" x1="-20" y1="${TH / 2}" x2="${TW + 20}" y2="${TH / 2}" stroke="#e0533c" stroke-width="7"/></svg></div>`, 600, 230, t.isliye, tx.har, 'pop');
  el(`<div class="lbl" style="font-size:66px">10 barabar hisse</div>`, 1300, 420, t.das, tx.har, 'pop');
  el(`<div id="blk">${blocks(10)}</div>`, 140, 230, tx.har, t.khul - .2, 'pop');
  el(`<div class="lbl">10 shares × ₹20,000</div>`, 140, 120, t.bees, t.khul - .2, 'fade');
  el(aman('happy', 'up', 210), 1180, 520, t.apna, t.khul - .2, 'right'); el(`<div class="lbl sm" style="color:#e0533c">Aman: 5 shares</div>`, 1080, 450, t.paanch, t.idea, 'pop');
  // principal: first mention pops in, then hides behind Neha and keeps peeking
  el(prin('happy', 'point', 220), 1450, 500, t.principal, t.neha, 'right'); el(I.idea, 1660, 360, t.principal + .2, t.neha, 'pop');
  el(`<div class="bub">Share wala idea mera!</div>`, 1040, 200, t.principal + .3, t.neha, 'pop');
  el(`<div id="phide" style="transform-origin:50% 100%">${prin('shock', 'down', 220)}</div>`, 1500, 500, t.neha, t.khul - .2, 'none');
  el(neha('happy', 'wave', 210), 1450, 520, t.neha, t.khul - .2, 'right');
  el(`<div class="bub">Bro, ye tapri chalegi!</div>`, 1200, 360, t.nehaLine, t.maalik - .15, 'pop');
  el(`<div class="lbl" style="color:#d23f84;font-size:64px">Neha = 10% maalik</div>`, 1080, 380, t.maalik, t.khul - .2, 'pop');
  [0, 1, 2, 3].forEach(i => el(tiny(['#3d6fd8', '#2ecc71', '#8a6d3b', '#555'][i]), 160 + i * 150, 700, t.chaar + i * .15, t.khul - .2, 'up'));
  el(J.jar, 860, 600, t.chaar, t.khul - .2, 'pop'); el(`<div class="lbl sm">₹2 lakh ✓</div>`.replace(' ✓', ''), 875, 850, tx.aa, t.khul - .2, 'pop');
  el(`<div>${[0, 1, 2, 3].map(() => `<div class="cfly" style="position:absolute;width:46px;height:46px;border-radius:50%;background:#ffd166;border:5px solid #1d1a16;font:800 26px/36px P;text-align:center">₹</div>`).join('')}</div>`, 0, 0, tx.milake, tx.aa + .6, 'none');
  el(I.tapri, 640, 300, t.khul, (T.c4 = nx('paanch')) - .3, 'pop'); el(`<div class="lbl" style="font-size:90px;color:#2ecc71">OPEN!</div>`, 690, 170, t.khul + .2, T.c4 - .3, 'pop');
  el(`<div id="ribbon">${J.ribbon}</div>`, 550, 520, t.khul, T.c4 - .3, 'none');
  el(aman('happy', 'up', 230), 300, 450, t.khul, T.c4 - .3, 'left'); el(neha('happy', 'up', 220), 1150, 460, t.khul, T.c4 - .3, 'right');
  BLK = { das: t.das, paanch: t.paanch, baaki: t.baaki, usne: t.usne, chaar: t.chaar };
  // ---- Chapter 4: profit / loss ----
  t.saal = T.c4; t.hit = nx('hit'); t.teen = nx('teen'); t.chhe = nx('chhe'); t.saath = nx('saath'); t.chaalis = nx('chaalis'); t.par = nx('par'); t.twist = nx('twist');
  t.cafe = nx('cafe'); t.gir = nx('gir'); t.point = nx('point'); t.solah = nx('solah'); t.loss = nx('loss'); t.ouch = nx('ouch'); t.dividend = nx('dividend'); t.fair = nx('fair');
  el(I.cal5, 160, 200, t.saal, t.par, 'pop');
  [0, 1, 2, 3].forEach(i => el(`<div style="transform:scale(.6);transform-origin:0 0">${I.tapri}</div>`, 520 + i * 250, 200, i ? t.teen + i * .2 : t.saal, t.twist - .2, 'pop'));
  const c4 = { college: at('college', t.hit), teacher: at('teacher', t.hit), prof: at('professor', t.hit), sale: at('sale', t.cafe) };
  [0, 1, 2].forEach(i => el(jtiny({ top: ['#3d6fd8', '#2ecc71', '#e0533c'][i], hair: i === 1 ? 'long' : 'curly' }, 100), 540 + i * 125, 420, c4.college + i * .1, t.twist - .2, 'up'));
  el(jtiny({ top: '#d23f84', hair: 'long', skin: '#e8b48c', glasses: 1 }, 100), 975, 420, c4.teacher, t.twist - .2, 'up');
  el(jtiny({ top: '#8a6d3b', hair: 'grey', glasses: 1, skin: '#d9a577', mood: 'neutral' }, 100), 1150, 420, c4.prof, t.twist - .2, 'up');
  [['College ke bacche', c4.college, 560], ['Teacher', c4.teacher, 950], ['Professor', c4.prof, 1110]].forEach(([s, a, x]) => el(`<div class="lbl sm" style="font-size:32px">${s}</div>`, x, 610, a + .1, t.teen - .1, 'fade'));
  el(`<div class="lbl" style="font-size:56px">Full hit!</div>`, 1370, 470, t.hit, t.teen - .1, 'pop');
  el(`<div class="lbl" style="font-size:70px">₹2L → <span style="color:#2ecc71">₹6L</span></div>`, 200, 700, t.chhe, t.twist - .2, 'pop');
  el(neha('happy', 'up', 200), 1000, 640, t.saath, t.twist - .2, 'right'); el(`<div class="lbl" style="font-size:60px">Neha: ₹60,000</div>`, 1220, 700, t.saath, t.twist - .2, 'pop');
  el(`<div class="lbl" style="font-size:64px;color:#2ecc71">+₹40,000 profit</div>`, 1220, 830, t.chaalis, t.twist - .2, 'pop');
  el(I.tapri, 200, 360, t.twist, t.dividend - .2, 'pop'); el(prin('happy', 'point', 220), 1500, 420, t.twist, t.dividend - .2, 'right');
  el(J.cafe, 990, 260, t.cafe, t.dividend - .2, 'up');
  [0, 1, 2, 3].forEach(i => { const c = ['#3d6fd8', '#2ecc71', '#e0533c', '#555'][i];
    el(jtiny({ top: c, hair: i % 2 ? 'long' : 'curly' }, 95), 600 + i * 95, 560, t.twist + .2 + i * .1, t.cafe + .3, 'up');
    el(jtiny({ top: c, hair: i % 2 ? 'long' : 'curly' }, 95), 'walk', 560, t.cafe + .3 + i * .15, t.dividend - .2, 'none', `from:${600 + i * 95};to:${1040 + i * 92}`); });
  el(`<div class="lbl" style="font-size:56px;color:#e0533c">Sale ↓</div>`, 300, 250, c4.sale, t.dividend - .2, 'pop');
  el(I.chart(false, 300), 620, 330, t.gir, t.dividend - .2, 'pop'); el(`<div class="lbl" style="font-size:66px">Value: <span style="color:#e0533c">₹1.6L</span></div>`, 600, 700, t.point, t.dividend - .2, 'pop');
  el(neha('sad', 'down', 200), 160, 600, t.solah - .4, t.dividend - .2, 'left'); el(`<div class="lbl" style="font-size:56px">Neha: ₹16,000 <span style="color:#e0533c">(−₹4,000)</span></div>`, 420, 840, t.solah, t.dividend - .2, 'pop');
  el(`<div class="lbl" style="font-size:110px;color:#e0533c">OUCH!</div>`, 1480, 100, t.ouch, t.dividend - .2, 'pop');
  el(I.tapri, 220, 330, t.dividend - .1, (T.c5 = nx('share')) - .3, 'pop'); el(I.coins, 760, 420, t.dividend, T.c5 - .3, 'pop');
  el(I.arrow(260), 640, 600, t.dividend, T.c5 - .3, 'left'); el(neha('happy', 'up', 220), 1000, 420, t.dividend, T.c5 - .3, 'right');
  el(`<div class="lbl" style="font-size:80px"><span class="hl">Dividend</span></div>`, 1300, 360, t.dividend, T.c5 - .3, 'pop'); el(`<div class="lbl sm">Maalik ho, toh profit mein hissa</div>`, 1240, 520, t.fair, T.c5 - .3, 'fade');
  // ---- Chapter 5: where to buy ----
  t.c5 = T.c5; t.c5b = nx('toh'); TITLES.push({ a: t.c5 - .1, b: t.c5b - .15, html: 'Share <span>milte kahan</span> hain?' });
  t.exch = nx('exchange'); t.bazaar = nx('bazaar'); t.nse = nx('nse'); t.bse = nx('bse'); t.phone = nx('phone'); t.demat = nx('demat'); t.tijori = nx('tijori');
  t.yaad = nx('yaad'); t.sau = nx('sau'); t.list = nx('list'); t.ipo = nx('ipo'); t.ipo2 = nx('ipo'); t.koi = nx('koi');
  el(`<div style="width:820px;height:470px;border:7px solid #1d1a16;border-radius:20px;background:#fff;position:relative"><div style="position:absolute;left:0;right:0;top:0;background:#3d6fd8;color:#fff;font:800 56px P;text-align:center;padding:14px">STOCK EXCHANGE</div>${[0, 1, 2].map(i => `<div style="position:absolute;left:${60 + i * 250}px;top:150px">${I.shop}</div>`).join('')}<div style="position:absolute;left:0;right:0;bottom:30px;text-align:center;font:800 44px P">Shares ka bazaar</div></div>`, 160, 230, t.exch, t.phone - .3, 'pop');
  el(`<div class="bob">${J.chip('BUY!', '#2ecc71')}</div>`, 190, 150, t.bazaar, t.phone - .3, 'pop'); el(`<div class="bob">${J.chip('SELL!', '#e0533c')}</div>`, 760, 150, t.bazaar + .25, t.phone - .3, 'pop');
  el(`<div style="background:#1f3b7a;color:#fff;font:800 90px P;padding:20px 50px;border-radius:24px">NSE</div>`, 1180, 300, t.nse, t.phone - .3, 'pop');
  el(`<div style="background:#b71c1c;color:#fff;font:800 90px P;padding:20px 50px;border-radius:24px">BSE</div>`, 1500, 300, t.bse, t.phone - .3, 'pop');
  el(`<div class="lbl sm">India ke 2 bade exchange</div>`, 1220, 520, t.nse, t.phone - .3, 'fade');
  el(I.phone(`<div style="position:absolute;inset:0;background:#eef4ff;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:30px"><div style="font:800 52px P">Demat</div><div style="font:800 52px P">Account</div><div style="background:#2ecc71;color:#fff;font:800 40px P;padding:14px 34px;border-radius:20px">Open ✓</div></div>`.replace(' ✓', '')), 300, 140, t.phone, t.yaad - .3, 'up');
  el(`<div style="position:relative;width:240px;height:240px"><div style="position:absolute;inset:0;border-radius:18px;background:#5a6272;border:8px solid #1d1a16;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:8px">${[0, 1, 2].map(i => `<div style="width:150px;height:40px;background:#ffd166;border:4px solid #1d1a16;border-radius:6px;font:800 22px/32px P;text-align:center">SHARE</div>`).join('')}</div><div id="vdoor" style="position:absolute;inset:0;transform-origin:0 50%">${I.vault}</div></div>`, 1000, 330, t.tijori, t.yaad - .3, 'pop'); el(`<div class="lbl">Digital tijori</div>`, 970, 600, t.tijori, t.yaad - .3, 'fade');
  el(`<div class="lbl sm">Shares yahin safe</div>`, 1320, 420, t.tijori + .4, t.yaad - .3, 'fade');
  el(`<div id="outlets" style="width:900px;height:460px;position:relative"></div>`, 140, 260, t.yaad, (T.c6 = nx('saare')) - .3, 'fade');
  el(`<div class="lbl" style="font-size:72px">500 outlets</div>`, 1150, 300, t.sau, T.c6 - .3, 'pop');
  el(`<div style="background:#ffd166;border:7px solid #1d1a16;border-radius:24px;font:800 110px P;padding:10px 60px">IPO</div>`, 1180, 480, t.ipo, T.c6 - .3, 'pop');
  el(J.bell, 1610, 420, t.ipo, T.c6 - .3, 'pop'); el(J.confetti, 0, 0, t.ipo, t.ipo + 3, 'none');
  el(`<div class="lbl sm">Ab koi bhi share khareed sakta hai</div>`, 880, 740, t.koi, T.c6 - .3, 'fade');
  OUT = { a: t.yaad, b: t.sau };
  // ---- Chapter 6: caps ----
  t.c6 = T.c6; t.c6b = nx('ab'); TITLES.push({ a: t.c6 - .1, b: t.c6b - .15, html: 'Saare shares <span>ek jaise</span> nahi' });
  t.large = nx('large'); t.mid = nx('mid'); t.small = nx('small'); t.jitna = nx('jitna'); t.tumhare = nx('tumhare');
  const c6s = E.length;
  const coaster = `<svg width="300" height="200" viewBox="0 0 300 200" style="overflow:visible"><path id="cpath" d="M10 170 q40 -160 90 -60 q40 80 80 -60 q30 -80 110 40" stroke="#e0533c" stroke-width="12" fill="none" stroke-linecap="round"/>${[30, 70, 110, 150, 190, 230, 270].map(x => `<path d="M${x} 190 v-60" stroke="#1d1a16" stroke-width="5"/>`).join('')}<g id="ccart"><rect x="0" y="0" width="44" height="26" rx="6" fill="#ffd166" stroke="#1d1a16" stroke-width="5"/><circle cx="12" cy="-6" r="7" fill="#f2c49b" stroke="#1d1a16" stroke-width="3"/><circle cx="32" cy="-6" r="7" fill="#e8b48c" stroke="#1d1a16" stroke-width="3"/></g></svg>`;
  [[`<div id="cap0" style="transform-origin:50% 80%">${I.ship}</div>`, t.large, 'Large cap', 'Badi companies · kam hilte'], [`<div id="cap1" style="transform-origin:50% 90%">${I.car}</div>`, t.mid, 'Mid cap', 'Beech ki · zyada growth'], [coaster, t.small, 'Small cap', 'Chhoti · roller coaster']].forEach(([ic, a, nm, sub], i) => {
    el(ic, 160 + i * 580, 300, a, 9999, 'pop'); el(`<div class="lbl">${nm}</div>`, 190 + i * 580, 540, a, 9999, 'fade'); el(`<div class="lbl sm" style="color:#6b6257;font-size:32px">${sub}</div>`, 170 + i * 580, 620, a + .3, 9999, 'fade'); });
  el(`<div style="width:1350px;height:40px;border-radius:20px;background:linear-gradient(90deg,#2ecc71,#ffd166,#e0533c);border:6px solid #1d1a16"></div>`, 200, 760, t.jitna, 9999, 'fade');
  el(`<div style="display:flex;justify-content:space-between;width:1350px;font:800 40px P"><span>Kam risk</span><span>Zyada risk + zyada growth</span></div>`, 200, 820, t.jitna, 9999, 'fade');
  CAPS6 = c6s;
  // ---- Chapter 7: FD vs shares ----
  T.c7 = nx('fd'); t.c7b = nx('ab'); TITLES.push({ a: T.c7 - .25, b: t.c7b - .15, html: '<span>FD</span> chhod ke shares kyun?' });
  for (let i = CAPS6; i < E.length; i++) E[i].b = T.c7 - .3;
  t.growth = nx('growth'); t.fd = nx('fd'); t.mehngai = nx('mehngai'); t.pichhle = nx('pichhle'); t.terah = nx('terah'); t.seedhi = nx('seedhi'); t.bees20 = nx('bees');
  t.adtees = nx('adtees'); t.investing = nx('investing'); t.trading = nx('trading'); t.gawaate = nx('gawaate');
  el(`<div class="lbl" style="font-size:120px"><span class="hl">GROWTH</span></div>`, 640, 420, t.growth, t.fd - .2, 'pop');
  el(I.bank, 200, 300, t.fd, t.seedhi - .3, 'pop'); el(`<div class="lbl" style="font-size:66px">FD: 6-7%</div>`, 190, 560, t.fd, t.seedhi - .3, 'pop');
  el(`<div class="lbl sm" style="color:#e0533c">Mehngai kha jaati hai</div>`, 160, 660, t.mehngai, t.seedhi - .3, 'fade');
  el(I.chart(true, 380), 900, 280, t.pichhle, t.seedhi - .3, 'pop'); el(`<div class="lbl" style="font-size:62px">Large cap SIP (10 saal avg): ~13%</div>`, 760, 580, t.terah, t.seedhi - .3, 'pop');
  el(`<div class="lbl sm" style="color:#6b6257;font-size:30px">Pichhla data · future ki guarantee nahi</div>`, 900, 700, t.terah + .3, t.seedhi - .3, 'fade');
  el(`<div id="crashw">${J.crash}</div>`, 200, 230, t.seedhi, t.investing - .3, 'pop'); el(`<div class="lbl" style="font-size:80px;color:#e0533c">2020: −38%</div>`, 900, 360, t.adtees, t.investing - .3, 'pop');
  el(`<div class="lbl sm">Nifty 50, sirf 2 mahine mein</div>`, 920, 500, t.adtees + .3, t.investing - .3, 'fade');
  el(I.tree, 260, 300, t.investing, (T.out = nx('toh')) - .3, 'pop'); el(`<div class="lbl">Investing</div>`, 280, 590, t.investing, T.out - .3, 'fade'); el(`<div class="lbl sm">Lamba time, company ke saath</div>`, 160, 680, t.investing + .3, T.out - .3, 'fade');
  el(person({ hair: 'short', top: '#555', mood: 'shock', arm: 'shrug', w: 230 }), 1150, 360, t.trading, T.out - .3, 'right'); el(`<div class="lbl">Trading</div>`, 1170, 220, t.trading, T.out - .3, 'fade');
  el(`<div class="lbl sm" style="color:#e0533c">Zyada log paisa gawaate hain</div>`, 1030, 820, t.gawaate, T.out - .3, 'fade');
  // ---- Outro ----
  t.o1 = T.out; t.badhi = nx('badhi'); t.giri = nx('giri'); t.nseO = nx('nse'); t.golden = nx('golden'); t.ande = nx('ande'); t.video = nx('video'); t.research = nx('research'); t.agli = nx('agli'); t.comment = nx('comment'); t.haan = nx('haan');
  el(`<div class="lbl" style="font-size:72px">Recap</div>`, 200, 150, t.o1, t.golden - .2, 'pop');
  [['Share = company ka hissa', t.o1 + .3], ['Company badhi → hissa badha', t.badhi], ['Company giri → hissa gira', t.giri], ['NSE / BSE + demat account', t.nseO]].forEach(([s, a], i) =>
    el(`<div style="display:flex;align-items:center;gap:20px">${I.check.replace('width="110" height="110"', 'width="60" height="60"')}<div class="lbl" style="font-size:50px">${s}</div></div>`, 200, 280 + i * 120, a, t.golden - .2, 'left'));
  el(`<div id="egg8" style="transform-origin:90% 100%">${I.basket(8)}</div>`, 300, 330, t.golden, t.video - .2, 'pop'); el(J.splat, 480, 520, t.ande + .3, t.video - .2, 'pop'); el(I.cross, 380, 200, t.ande, t.video - .2, 'pop');
  [0, 1, 2].forEach(i => el(I.basket(3), 900 + i * 280, 330, t.ande + i * .15, t.video - .2, 'pop')); el(I.check, 1180, 180, t.ande + .5, t.video - .2, 'pop');
  el(`<div class="lbl" style="font-size:56px">Golden rule: saara paisa ek jagah nahi</div>`, 320, 640, t.golden, t.video - .2, 'fade');
  el(`<div style="background:#fff;border:7px solid #1d1a16;border-radius:24px;padding:34px 50px;text-align:center"><div style="font:800 64px P">Sirf jaankari ke liye</div><div style="font:700 40px P;color:#6b6257;margin-top:10px">Investment advice nahi · khud research karo</div></div>`, 470, 330, t.video, t.agli - .2, 'pop');
  el(`<div style="background:#1d1a16;color:#fff;border-radius:24px;padding:30px 46px"><div style="font:700 36px P;color:#ffd166">AGLI VIDEO</div><div style="font:800 56px P">₹10,000 salary se investing</div></div>`, 200, 300, t.agli, t.comment - .1, 'up');
  el(neha('happy', 'wave', 220), 300, 520, t.comment, 9999, 'left');
  el(`<div style="background:#fff;border:6px solid #1d1a16;border-radius:60px;padding:24px 50px;font:800 54px P">Neha hote toh ₹20,000 lagate?</div>`, 600, 300, t.comment, 9999, 'pop');
  el(`<div style="display:flex;gap:40px"><div style="background:#2ecc71;color:#fff;font:800 70px P;padding:14px 60px;border-radius:24px">HAAN</div><div style="background:#e0533c;color:#fff;font:800 70px P;padding:14px 60px;border-radius:24px">NA</div></div>`, 760, 520, t.haan, 9999, 'pop');

  A3 = { sirf: t.sirf, baarah: t.baarah, das: t.das, das2: at('das', t.das + .1), neha: t.neha, milake: at('milake', t.chaar), aa: at('aa', t.chaar), khul: t.khul, ipo: t.ipo, tijori: t.tijori, seedhi: t.seedhi, adtees: t.adtees, ande: t.ande };
  // Momo narrator in the corner, pose per chapter
  [[T.p2+.3, 'pointing', t.aman], [t.hisaab, 'thinking', t.das], [t.khul, 'happy', T.c4], [t.twist, 'shocked', t.dividend - .2], [t.dividend, 'laugh', T.c5],
   [t.c5b, 'pointing', T.c6], [t.c6b, 'thinking', T.c7], [t.c7b, 'pointing', T.out], [T.out, 'happy', t.comment], [t.comment, 'wave', 9999]].forEach(([a, p, b]) => el(momoImg(p, 300), 1700, 745, a, b - .25, 'right'));
}


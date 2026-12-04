// Rich-visual pass (Suraj, 4 Dec): props, backgrounds and gags. Icons in J, per-frame motion in ANIM3(t).
const K = '#1d1a16';
const J = {
  college: `<svg width="1940" height="1100" viewBox="0 0 1940 1100">
   <rect x="0" y="880" width="1940" height="220" fill="#ece3cf"/><path d="M0 880 h1940" stroke="${K}" stroke-width="6"/>
   <g opacity=".9"><rect x="1270" y="560" width="26" height="140" fill="#8b5e34" stroke="${K}" stroke-width="5"/><circle cx="1283" cy="520" r="70" fill="#9ed79a" stroke="${K}" stroke-width="5"/></g>
   <path d="M1040 250 L1380 120 L1720 250z" fill="#e8c27a" stroke="${K}" stroke-width="6" stroke-linejoin="round"/>
   <rect x="1270" y="178" width="220" height="52" rx="8" fill="#fff" stroke="${K}" stroke-width="5"/><text x="1380" y="217" font-family="P" font-weight="800" font-size="34" text-anchor="middle" fill="${K}">COLLEGE</text>
   <rect x="1070" y="250" width="620" height="460" fill="#f6e2bb" stroke="${K}" stroke-width="6"/>
   ${[0,1,2,3,4,5].map(i=>`<rect x="${1105+i*102}" y="290" width="36" height="420" fill="#fff8ea" stroke="${K}" stroke-width="5"/>`).join('')}
   ${[0,1,2,3,4].map(i=>`<rect x="${1155+i*102}" y="330" width="38" height="56" fill="#9cd3e8" stroke="${K}" stroke-width="4"/>`).join('')}
   <rect x="1050" y="700" width="660" height="24" fill="#e0c9a6" stroke="${K}" stroke-width="5"/>
   <rect x="880" y="740" width="1060" height="140" fill="#e9d2ad" stroke="${K}" stroke-width="6"/>
   ${[0,1,2,3,4,5,6,7,8,9].map(i=>`<path d="M${900+i*104} 760 v100" stroke="#cdb48c" stroke-width="4"/>`).join('')}
   <rect x="1250" y="730" width="260" height="152" fill="#ece3cf"/>
   <rect x="1220" y="640" width="44" height="242" fill="#d9bf95" stroke="${K}" stroke-width="6"/><rect x="1496" y="640" width="44" height="242" fill="#d9bf95" stroke="${K}" stroke-width="6"/>
   <rect x="1210" y="620" width="64" height="26" fill="#c9a35c" stroke="${K}" stroke-width="5"/><rect x="1486" y="620" width="64" height="26" fill="#c9a35c" stroke="${K}" stroke-width="5"/>
   ${[0,1,2,3,4].map(i=>`<path d="M${1268+i*12} 700 v180" stroke="${K}" stroke-width="5"/>`).join('')}${[0,1,2,3,4].map(i=>`<path d="M${1444+i*12} 700 v180" stroke="${K}" stroke-width="5"/>`).join('')}
   <g><rect x="1770" y="600" width="30" height="150" fill="#8b5e34" stroke="${K}" stroke-width="5"/><circle cx="1785" cy="560" r="80" fill="#8fd18a" stroke="${K}" stroke-width="5"/></g>
   <g><rect x="40" y="600" width="30" height="280" fill="#8b5e34" stroke="${K}" stroke-width="5"/><circle cx="55" cy="560" r="100" fill="#8fd18a" stroke="${K}" stroke-width="5"/></g>
  </svg>`,
  chai: `<svg width="130" height="160" viewBox="0 0 130 160" style="overflow:visible"><g class="steam">${[40,65,90].map(x=>`<path d="M${x} 40 q-12 -14 0 -28 q12 -14 0 -28" stroke="#9aa4b5" stroke-width="6" fill="none" stroke-linecap="round"/>`).join('')}</g>
   <path d="M20 50 h90 l-12 100 h-66z" fill="rgba(255,255,255,.7)" stroke="${K}" stroke-width="6" stroke-linejoin="round"/><path d="M26 74 h78 l-9 72 h-60z" fill="#b5732f"/><path d="M20 50 h90" stroke="${K}" stroke-width="6"/></svg>`,
  maggi: `<svg width="190" height="150" viewBox="0 0 190 150" style="overflow:visible"><path d="M150 10 l-40 70" stroke="#9aa4b5" stroke-width="9" stroke-linecap="round"/>
   <path d="M30 70 q20 -26 40 0 q20 -26 40 0 q20 -26 40 0" stroke="#f2c94c" stroke-width="12" fill="none" stroke-linecap="round"/><path d="M40 62 q20 -20 40 0 q20 -20 40 0" stroke="#e8a64b" stroke-width="8" fill="none"/>
   <path d="M10 70 h170 q-6 70 -85 74 q-79 -4 -85 -74z" fill="#e0533c" stroke="${K}" stroke-width="6" stroke-linejoin="round"/><path d="M40 100 h110" stroke="#fff" stroke-width="6" stroke-dasharray="10 12"/></svg>`,
  lights: `<svg width="440" height="90" viewBox="0 0 440 90" style="overflow:visible"><path d="M0 10 q220 70 440 0" stroke="${K}" stroke-width="4" fill="none"/>
   ${Array.from({length:9},(_,i)=>{const x=24+i*49,y=10+70*(x/440)*(1-x/440)*1.0*4*.5;const c=['#ffd166','#e0533c','#5ec2ff','#2ecc71'][i%4];return `<g class="bulb" data-i="${i}"><circle cx="${x}" cy="${y+16}" r="18" fill="${c}" opacity=".35"/><circle cx="${x}" cy="${y+16}" r="9" fill="${c}" stroke="${K}" stroke-width="3"/></g>`}).join('')}</svg>`,
  thela: `<svg width="250" height="190" viewBox="0 0 250 190"><rect x="20" y="40" width="190" height="80" rx="8" fill="#c9a35c" stroke="${K}" stroke-width="6"/><path d="M30 60 h170 M30 85 h170" stroke="#a9813e" stroke-width="5"/>
   <path d="M210 70 l36 -30" stroke="${K}" stroke-width="9" stroke-linecap="round"/><circle cx="70" cy="150" r="32" fill="#555" stroke="${K}" stroke-width="6"/><circle cx="70" cy="150" r="8" fill="#ddd"/><circle cx="170" cy="150" r="32" fill="#555" stroke="${K}" stroke-width="6"/><circle cx="170" cy="150" r="8" fill="#ddd"/></svg>`,
  gas: `<svg width="120" height="200" viewBox="0 0 120 200"><rect x="45" y="6" width="30" height="26" rx="4" fill="#9aa4b5" stroke="${K}" stroke-width="5"/><path d="M20 70 q0 -40 40 -40 q40 0 40 40 v110 q0 14 -14 14 h-52 q-14 0 -14 -14z" fill="#e0533c" stroke="${K}" stroke-width="6"/><path d="M20 100 h80 M20 150 h80" stroke="#b33a26" stroke-width="5"/></svg>`,
  bartan: `<svg width="230" height="190" viewBox="0 0 230 190"><path d="M20 110 h120 v50 q0 20 -20 20 h-80 q-20 0 -20 -20z" fill="#c5ccd8" stroke="${K}" stroke-width="6"/><path d="M10 110 h140" stroke="${K}" stroke-width="8" stroke-linecap="round"/>
   <path d="M150 70 q0 -36 36 -36 q36 0 36 36 v60 h-72z" fill="#d9dee8" stroke="${K}" stroke-width="6"/><path d="M150 80 q-30 -10 -34 -40" stroke="${K}" stroke-width="6" fill="none"/><circle cx="186" cy="30" r="8" fill="${K}"/>
   <path d="M40 90 h22 l-3 20 h-16z M80 90 h22 l-3 20 h-16z" fill="#fff" stroke="${K}" stroke-width="4"/></svg>`,
  saaman: `<svg width="200" height="190" viewBox="0 0 200 190"><rect x="110" y="80" width="80" height="100" fill="#e8b46a" stroke="${K}" stroke-width="6"/><text x="150" y="138" font-family="P" font-weight="800" font-size="20" text-anchor="middle">CHAI</text><text x="150" y="160" font-family="P" font-weight="800" font-size="16" text-anchor="middle">PATTI</text>
   <path d="M14 60 q40 -30 80 0 q20 60 0 120 h-80 q-20 -60 0 -120z" fill="#f1e2c0" stroke="${K}" stroke-width="6"/><path d="M24 56 q30 -14 60 0" stroke="${K}" stroke-width="6" fill="none"/><text x="54" y="140" font-family="P" font-weight="800" font-size="19" text-anchor="middle">DOODH</text></svg>`,
  receipt: `<div style="width:370px;white-space:nowrap;background:#fff;border:6px solid ${K};padding:20px 24px 26px;font:700 30px/1.5 P;box-shadow:8px 8px 0 rgba(0,0,0,.12)"><div style="font:800 36px P;text-align:center;border-bottom:4px dashed ${K};padding-bottom:6px;margin-bottom:8px">HISAAB</div>
   <div>Thela ........ ✓</div><div>Gas ........... ✓</div><div>Bartan ....... ✓</div><div>Saaman ...... ✓</div><div style="border-top:4px dashed ${K};margin-top:8px;padding-top:8px;font:800 40px P">TOTAL: <span style="background:#ffd166;padding:0 8px;border-radius:8px">₹2 lakh</span></div></div>`,
  wallet: `<svg width="240" height="200" viewBox="0 0 240 200" style="overflow:visible"><path d="M20 70 q0 -20 20 -20 h160 q20 0 20 20 v100 q0 20 -20 20 h-160 q-20 0 -20 -20z" fill="#8b5e34" stroke="${K}" stroke-width="6"/>
   <path d="M30 52 l120 -30 l20 30" fill="#a87443" stroke="${K}" stroke-width="6" stroke-linejoin="round"/><rect x="150" y="100" width="70" height="50" rx="10" fill="#a87443" stroke="${K}" stroke-width="6"/><circle cx="175" cy="125" r="8" fill="#ffd166" stroke="${K}" stroke-width="3"/>
   <g class="moth"><path d="M0 0 q-24 -26 -30 4 q14 12 30 -4 q24 -26 30 4 q-14 12 -30 -4z" fill="#bdbdbd" stroke="${K}" stroke-width="3"/><circle r="4" fill="${K}"/></g></svg>`,
  stamp: `<div style="border:9px solid #e0533c;color:#e0533c;font:800 86px P;padding:4px 34px;border-radius:16px;transform:rotate(-9deg);background:rgba(255,255,255,.6)">12% BYAAJ</div>`,
  jar: `<svg width="200" height="240" viewBox="0 0 200 240"><defs><clipPath id="jc"><path d="M40 50 h120 v150 q0 24 -24 24 h-72 q-24 0 -24 -24z"/></clipPath></defs>
   <g clip-path="url(#jc)"><rect id="jarfill" x="30" y="224" width="140" height="200" fill="#ffd166"/>${[0,1,2,3,4].map(i=>`<ellipse class="jc" cx="${70+(i%3)*30}" cy="${210-i*28}" rx="26" ry="9" fill="#f2b632" stroke="${K}" stroke-width="3"/>`).join('')}</g>
   <path d="M40 50 h120 v150 q0 24 -24 24 h-72 q-24 0 -24 -24z" fill="rgba(255,255,255,.35)" stroke="${K}" stroke-width="6"/><rect x="30" y="30" width="140" height="26" rx="8" fill="#c9a35c" stroke="${K}" stroke-width="6"/><text x="100" y="150" font-family="P" font-weight="800" font-size="54" text-anchor="middle" fill="${K}" opacity=".85">₹</text></svg>`,
  ribbon: `<svg width="560" height="120" viewBox="0 0 560 120"><path class="rl" d="M0 60 h280" stroke="#e0533c" stroke-width="18"/><path class="rr" d="M280 60 h280" stroke="#e0533c" stroke-width="18"/><path d="M262 40 l36 40 M298 40 l-36 40" stroke="${K}" stroke-width="8" stroke-linecap="round"/></svg>`,
  cafe: `<svg width="460" height="420" viewBox="0 0 460 420" style="overflow:visible"><rect x="20" y="110" width="420" height="300" fill="#5b3f8c" stroke="${K}" stroke-width="7"/>
   <path d="M10 110 h440 l-20 60 h-400z" fill="#fff" stroke="${K}" stroke-width="7" stroke-linejoin="round"/>${[0,1,2,3,4,5,6,7].map(i=>`<path d="M${30+i*50} 110 h25 l-2 60 h-25z" fill="#e0533c"/>`).join('')}<path d="M10 110 h440 l-20 60 h-400z" fill="none" stroke="${K}" stroke-width="7" stroke-linejoin="round"/>
   <rect x="50" y="14" width="360" height="80" rx="16" fill="#1d1a16" stroke="${K}" stroke-width="6"/><text class="neon" x="230" y="68" font-family="P" font-weight="800" font-size="34" text-anchor="middle" fill="#ffd166">MEGA CHAI CAFE</text>
   <rect x="50" y="200" width="140" height="120" fill="#ffe7a3" stroke="${K}" stroke-width="6"/><rect x="270" y="200" width="140" height="120" fill="#ffe7a3" stroke="${K}" stroke-width="6"/><rect x="195" y="230" width="70" height="180" fill="#3a2a5c" stroke="${K}" stroke-width="6"/>
   <g class="star"><path d="M420 120 l14 30 l32 4 l-24 22 l7 32 l-29 -16 l-29 16 l7 -32 l-24 -22 l32 -4z" fill="#ffd166" stroke="${K}" stroke-width="5"/><text x="420" y="168" font-family="P" font-weight="800" font-size="20" text-anchor="middle">NEW</text></g></svg>`,
  bell: `<svg width="170" height="190" viewBox="0 0 170 190" style="overflow:visible"><g id="bellg" style="transform-origin:85px 14px"><path d="M85 14 v20" stroke="${K}" stroke-width="8"/><path d="M30 150 q0 -110 55 -116 q55 6 55 116z" fill="#ffd166" stroke="${K}" stroke-width="7" stroke-linejoin="round"/><rect x="18" y="146" width="134" height="18" rx="9" fill="#e8b23a" stroke="${K}" stroke-width="6"/><circle cx="85" cy="176" r="14" fill="#e8b23a" stroke="${K}" stroke-width="6"/></g>
   <g class="ring" opacity="0"><path d="M10 60 q-12 30 0 60 M160 60 q12 30 0 60" stroke="${K}" stroke-width="6" fill="none" stroke-linecap="round"/></g></svg>`,
  crash: `<svg width="560" height="380" viewBox="0 0 560 380" style="overflow:visible"><path d="M20 10 v350 h530" stroke="${K}" stroke-width="7" fill="none"/>
   <path id="crashline" pathLength="1" d="M30 230 L90 200 L140 210 L200 150 L250 165 L300 110 L340 120 L370 330 L420 300 L470 240 L530 200" stroke="#e0533c" stroke-width="13" fill="none" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="1 1" stroke-dashoffset="1"/>
   <text x="300" y="80" font-family="P" font-weight="800" font-size="30" text-anchor="middle" fill="#6b6257">Feb 2020</text><text x="372" y="400" font-family="P" font-weight="800" font-size="30" text-anchor="middle" fill="#e0533c">Mar 2020</text></svg>`,
  splat: `<svg width="170" height="70" viewBox="0 0 170 70"><path d="M10 50 q20 -30 40 -10 q10 -30 40 -14 q30 -20 40 10 q30 6 20 24 h-150z" fill="#fff" stroke="${K}" stroke-width="5"/><circle cx="86" cy="44" r="18" fill="#ffd166" stroke="${K}" stroke-width="4"/></svg>`,
  chip: (s, c) => `<div style="background:${c};color:#fff;font:800 40px P;padding:6px 26px;border-radius:40px;border:5px solid ${K}">${s}</div>`,
  confetti: `<div id="confetti" style="position:absolute;left:0;top:0;width:1920px;height:1080px">${Array.from({length:70},(_,i)=>`<div style="position:absolute;width:${14+(i*7)%14}px;height:${24+(i*5)%16}px;border-radius:3px;background:${['#e0533c','#ffd166','#2ecc71','#3d6fd8','#d23f84'][i%5]};border:2px solid ${K}"></div>`).join('')}</div>`,
};
const jtiny = (o, w = 105) => person(Object.assign({ hair: 'short', mood: 'happy', arm: 'down', w }, o));

// ---------- motion ----------
let A3 = null;
function ANIM3(t) {
  if (!A3) return;
  const g = id => document.getElementById(id), vis = n => n && n.offsetParent !== null || (n && n.closest('.e') && n.closest('.e').style.display === 'block');
  // tapri lights blink, steam rise
  document.querySelectorAll('.bulb').forEach(b => b.style.opacity = (Math.floor(t * 4) + (+b.dataset.i)) % 3 ? 1 : .35);
  document.querySelectorAll('.steam').forEach(s => { s.style.transform = `translateY(${-((t * 30) % 14)}px)`; s.style.opacity = .6 + .4 * Math.sin(t * 4) });
  // moth flies out of the wallet
  document.querySelectorAll('.moth').forEach(m => { const k = lin(t, A3.sirf + .3, A3.sirf + 2.2); m.style.transform = `translate(${120 + k * 260}px,${90 - k * 220 + Math.sin(t * 9) * 12}px) scale(${.6 + k * .4},${(.6 + k * .4) * (Math.sin(t * 30) > 0 ? 1 : .5)})`; m.style.opacity = k > 0 && k < 1 ? 1 : 0 });
  // Aman shakes his head at the 12%
  const ac = g('amanno'); if (ac) ac.style.transform = `rotate(${Math.sin(t * 16) * 5 * lin(t, A3.baarah, A3.baarah + .2) * (1 - lin(t, A3.baarah + 1.2, A3.baarah + 1.5))}deg)`;
  // tapri cut into 10 pieces
  const tc = g('tcut'); if (tc) {
    const k1 = lin(t, A3.das - .1, A3.das + .9), k2 = eo(lin(t, A3.das2, A3.das2 + .6));
    tc.querySelectorAll('.cl').forEach((l, i) => l.style.strokeDashoffset = 1 - lin(k1, i / 5, (i + 1) / 5));
    tc.querySelector('.cuts').style.opacity = 1 - k2;
    tc.querySelectorAll('.pc').forEach(p => { const c = +p.dataset.c, r = +p.dataset.r; p.style.transform = `translate(${(c - 2) * 34 * k2}px,${(r - .5) * 40 * k2}px) rotate(${(c - 2) * 2 * k2 * (r ? 1 : -1)}deg)` });
  }
  // principal hides behind Neha, then peeks
  const ph = g('phide'); if (ph) { const k = eo(lin(t, A3.neha + .1, A3.neha + .6)); const s = t - A3.neha - 1.2, cyc = s > 0 ? s % 2.6 : 0, peek = s > 0 ? Math.sin(Math.PI * cl(cyc / .9)) : 0;
    ph.style.transform = `translate(${-90 * k + 70 * peek}px,${26 * k}px) rotate(${-4 * k + 10 * peek}deg) scale(${1 - .08 * k})`; }
  // coins fly into the jar, jar fills
  document.querySelectorAll('.cfly').forEach((c, i) => { const a = A3.milake + i * .22, k = lin(t, a, a + .7), x0 = 220 + i * 150, y0 = 700, x1 = 940, y1 = 640;
    c.style.left = lerp(x0, x1, k) + 'px'; c.style.top = (lerp(y0, y1, k) - Math.sin(Math.PI * k) * 160) + 'px'; c.style.opacity = k > 0 && k < 1 ? 1 : 0 });
  const jf = g('jarfill'); if (jf) { const k = lin(t, A3.milake, A3.aa); jf.setAttribute('y', 224 - 100 - k * 80); document.querySelectorAll('.jc').forEach((c, i) => c.style.opacity = k > i / 5 ? 1 : 0) }
  // ribbon cut
  const rb = g('ribbon'); if (rb) { const k = eo(lin(t, A3.khul + .1, A3.khul + .5)); rb.querySelector('.rl').style.transform = `translate(${-20 * k}px,${40 * k}px) rotate(${12 * k}deg)`; rb.querySelector('.rr').style.transform = `translate(${20 * k}px,${40 * k}px) rotate(${-12 * k}deg)` }
  // cafe neon flicker, star spin
  document.querySelectorAll('.neon').forEach(n => n.style.opacity = (Math.floor(t * 8) % 11 === 0) ? .3 : 1);
  document.querySelectorAll('.star').forEach(s => { s.style.transformOrigin = '420px 160px'; s.style.transform = `rotate(${Math.sin(t * 3) * 10}deg)` });
  // bell rings at IPO
  const bg = g('bellg'); if (bg) { const k = lin(t, A3.ipo, A3.ipo + 1.6); bg.style.transform = `rotate(${Math.sin(t * 18) * 22 * (k > 0 && k < 1 ? 1 - k : 0)}deg)`; const r = document.querySelector('.ring'); if (r) r.style.opacity = k > 0 && k < 1 && Math.sin(t * 18) > 0 ? 1 : 0 }
  // confetti
  const cf = g('confetti'); if (cf) { const s = t - A3.ipo; [...cf.children].forEach((p, i) => { const x = (i * 271) % 1920, v = 380 + (i * 37) % 260; p.style.left = (x + Math.sin(s * 3 + i) * 40) + 'px'; p.style.top = (-60 + s * v - (i % 9) * 40) + 'px'; p.style.transform = `rotate(${s * 300 + i * 40}deg)` }) }
  // vault door opens
  const vd = g('vdoor'); if (vd) { const k = eo(lin(t, A3.tijori + .2, A3.tijori + .9)); vd.style.transform = `perspective(800px) rotateY(${-75 * k}deg)` }
  // caps: ship bobs, car shakes, coaster cart rides
  const s0 = g('cap0'); if (s0) s0.style.transform = `rotate(${Math.sin(t * 1.5) * 2}deg) translateY(${Math.sin(t * 1.5) * 4}px)`;
  const s1 = g('cap1'); if (s1) s1.style.transform = `rotate(${Math.sin(t * 3) * 5}deg) translateY(${Math.abs(Math.sin(t * 5)) * -10}px)`;
  const cp = g('cpath'), cc = g('ccart'); if (cp && cc) { const L = cp.getTotalLength(), p = cp.getPointAtLength(((t * .35) % 1) * L); cc.setAttribute('transform', `translate(${p.x - 22},${p.y - 30})`) }
  // 2020 crash line draws + shake
  const cr = g('crashline'); if (cr) { cr.style.strokeDashoffset = 1 - lin(t, A3.seedhi, A3.adtees + .2) * .62 - lin(t, A3.adtees + .2, A3.adtees + 2.5) * .38;
    const w = g('crashw'); const k = lin(t, A3.adtees - .1, A3.adtees + .5); w.style.transform = k > 0 && k < 1 ? `translate(${Math.sin(t * 60) * 10 * (1 - k)}px,${Math.cos(t * 50) * 6 * (1 - k)}px)` : '' }
  // eggs basket tips
  const eg = g('egg8'); if (eg) { const k = eo(lin(t, A3.ande - .2, A3.ande + .3)); eg.style.transform = `rotate(${28 * k}deg)` }
  // BUY / SELL chips bob
  document.querySelectorAll('.bob').forEach((b, i) => b.style.transform = `translateY(${Math.sin(t * 5 + i * 2) * 8}px) rotate(${Math.sin(t * 3 + i) * 4}deg)`);
}

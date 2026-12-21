// ===== HUD: level tracker + progress bar, level banners, checkpoints =====
var LV = [
  { n: 1, name: 'NUTRITION', col: '#3ee07a', a: ss('s04'), done: c('s14', 'pepsin') },
  { n: 2, name: 'RESPIRATION', col: '#3ff0ff', a: ss('s15'), done: c('s20', 'lactic') },
  { n: 3, name: 'TRANSPORT', col: '#ff5a6e', a: ss('s22'), done: c('s28', 'left') },
  { n: 4, name: 'EXCRETION', col: '#ffd23f', a: ss('s29'), done: c('s33', 'glomerulus') }];
var HUD0 = ss('s04') - .2, HUD1 = ss('s34') - .1;
var progAt = t => { let v = 0; LV.forEach((l, i) => { if (t >= l.a) v = i * 25 + 18 * lin(t, l.a, l.done) + 7 * eo(lin(t, l.done + .6, l.done + 1.1)) }); return v };
item(`<div class="L hud" style="width:1920px;height:120px"><div class="lvl" style="position:absolute;left:50%;top:22px;transform:translateX(-50%)">${LV.map(l => `<div>LVL ${l.n} · ${l.name}</div>`).join('')}</div>
  <div style="position:absolute;left:540px;top:78px;width:840px;height:12px;border-radius:6px;background:rgba(255,255,255,.1)"><div class="pb" style="height:100%;border-radius:6px;background:linear-gradient(90deg,#3ee07a,#3ff0ff,#ff5a6e,#ffd23f);box-shadow:0 0 16px rgba(63,240,255,.7)"></div></div>
  <div class="pv" style="position:absolute;left:1396px;top:66px;font:400 34px/1 A;color:#fff"></div></div>`, (e, t) => {
  const kids = [...e.querySelector('.lvl').children];
  kids.forEach((k, i) => { const l = LV[i]; const on = t >= l.a && t < (LV[i + 1] ? LV[i + 1].a : HUD1); k.classList.toggle('on', on && t < l.done + 1.2); k.classList.toggle('done', t >= l.done + 1.2 || (!on && t >= l.a)); k.style.background = on && t < l.done + 1.2 ? l.col : ''; k.style.borderColor = on && t < l.done + 1.2 ? l.col : '' });
  const v = progAt(t); e.querySelector('.pb').style.width = v + '%'; e.querySelector('.pv').textContent = Math.round(v) + '%';
  const hide = t > ss('s21') + .3 && t < LV[2].a - .2; // hide during pitch
  S_(e, { o: hide ? 0 : win(t, HUD0, HUD1, .35), x: 0, y: 0 }) });
// level banner: big, no sound (no section-switch SFX)
function banner(l, extra) {
  const a = l.a - .05, b = a + 2.3;
  item(`<div class="L" style="width:1920px;height:1080px"><div class="bk" style="position:absolute;inset:0;background:radial-gradient(ellipse at center,${l.col}33,transparent 60%)"></div>
    <div style="position:absolute;left:0;right:0;top:330px;text-align:center"><div class="tag" style="display:inline-block;background:${l.col};font-size:56px;padding:14px 30px 8px">LEVEL ${l.n}</div></div>
    <div class="ttl" style="position:absolute;left:0;right:0;top:440px;text-align:center;font-size:210px;color:#fff;text-shadow:0 0 50px ${l.col}">${l.name}</div>
    <div class="sub" style="position:absolute;left:0;right:0;top:690px;text-align:center;font-size:46px">${extra}</div></div>`,
    (e, t) => { const q = lin(t, a + 1.7, b); S_(e, { o: win(t, a, b, .25), x: 0, y: -q * 380, s: pop(t, a, .45) * mix(1, .25, eio(q)) }) });
}
LV.forEach((l, i) => banner(l, ['Khaana kaise milta hai?', 'Khaane se energy kaise nikalti hai?', 'Sab body mein ghoomta kaise hai?', 'Kachra bahar kaise jaata hai?'][i]));
// checkpoint: question seg q, answer seg ans
function checkpoint(l, qid, aid, question, opts, right, endAt) {
  const a = ss(qid) + .1, cd0 = se(qid) + .1, cd1 = ss(aid), A = c(aid, opts[right].k), b = Math.max(A + 2.6, endAt || 0);
  item(`<div class="L" style="width:1920px;height:1080px">
    <div style="position:absolute;inset:0;background:rgba(3,8,22,.55)"></div>
    <div class="card qc" style="position:absolute;left:310px;top:170px;width:1300px;padding:40px 60px;border-color:${l.col};box-shadow:0 0 60px ${l.col}55">
      <div class="tag" style="display:inline-block;background:${l.col};font-size:44px">CHECKPOINT ${l.n}</div>
      <div class="h2" style="white-space:normal;font-size:62px;margin-top:28px;line-height:1.2">${question}</div>
      <div style="display:flex;gap:26px;margin-top:40px">${opts.map((o, i) => `<div class="op" style="flex:1;font:800 46px P;color:#fff;padding:26px 20px;border-radius:22px;border:4px solid rgba(255,255,255,.25);background:rgba(255,255,255,.04);text-align:center">${o.t}</div>`).join('')}</div>
    </div>
    <svg class="tm" style="position:absolute;left:1500px;top:110px;overflow:visible" width="190" height="190" viewBox="-95 -95 190 190"><circle r="80" fill="#0a1734" stroke="rgba(255,255,255,.15)" stroke-width="12"/><circle class="arc" r="80" fill="none" stroke="${l.col}" stroke-width="12" stroke-linecap="round" transform="rotate(-90)" stroke-dasharray="503"/><text class="n" y="30" text-anchor="middle" font-family="A" font-size="96" fill="#fff">3</text></svg>
    <div class="cl" style="position:absolute;left:0;right:0;top:790px;text-align:center"><div class="stamp" style="display:inline-block;color:var(--g);font-size:90px">LEVEL ${l.n} CLEARED</div></div>
    <div class="pz" style="position:absolute;left:0;right:0;top:690px;text-align:center;font:700 40px K;color:#cfe0ff">pause karo · socho · answer do</div></div>`,
    (e, t) => { const ops = e.querySelectorAll('.op'); const rv = t >= A;
      ops.forEach((o, i) => { const k = pop(t, a + .4 + i * .15, .3); o.style.transform = `scale(${t < a + .4 + i * .15 ? 0 : k})`; o.style.borderColor = rv ? (i === right ? '#3ee07a' : 'rgba(255,255,255,.12)') : 'rgba(255,255,255,.25)'; o.style.background = rv && i === right ? 'rgba(62,224,122,.22)' : 'rgba(255,255,255,.04)'; o.style.opacity = rv && i !== right ? .35 : 1; o.style.boxShadow = rv && i === right ? '0 0 40px rgba(62,224,122,.6)' : '' });
      const left = Math.max(0, cd1 - t), tot = cd1 - cd0; const tm = e.querySelector('.tm');
      tm.style.opacity = t > cd0 - .2 && t < A + .3 ? 1 : 0; tm.querySelector('.arc').style.strokeDashoffset = 503 * (1 - cl(left / tot)); tm.querySelector('.n').textContent = Math.max(1, Math.ceil(left / tot * 3));
      tm.style.transform = `scale(${1 + .08 * Math.max(0, Math.sin((t - cd0) / tot * 3 * Math.PI * 2))})`;
      e.querySelector('.pz').style.opacity = t > cd0 && t < cd1 ? .6 + .4 * Math.sin(t * 6) : 0;
      const cq = e.querySelector('.cl'); cq.style.opacity = t > A + .6 ? 1 : 0; cq.style.transform = `scale(${t > A + .6 ? pop(t, A + .6, .4) : 0}) rotate(-4deg)`;
      S_(e, { o: win(t, a - .2, b, .3), x: 0, y: 0 }) });
  ev(a, 'cardin'); opts.forEach((o, i) => ev(a + .4 + i * .15, 'opt'));
  for (let k = 0; k < 3; k++) ev(cd0 + (cd1 - cd0) * k / 3, 'clock');
  ev(A, 'correct'); ev(A + .6, 'clear'); PUNCH.push(A + .6); FLASH.push(A + .6);
  return b;
}
var CP1 = checkpoint(LV[0], 's14q', 's14', 'Protein todne wala enzyme <span class="y">stomach</span> mein kaunsa hai?', [{ t: 'Amylase', k: 'pepsin' }, { t: 'Pepsin', k: 'pepsin' }, { t: 'Lipase', k: 'pepsin' }], 1);
var CP2 = checkpoint(LV[1], 's20q', 's20', '<span class="c">Muscles</span> mein oxygen kam ho toh kya banta hai?', [{ t: 'Ethanol', k: 'lactic' }, { t: 'Lactic acid', k: 'lactic' }, { t: 'CO₂ + H₂O', k: 'lactic' }], 1);
var CP3 = checkpoint(LV[2], 's28q', 's28', 'Lungs se <span class="r">oxygen wala khoon</span> heart ke kis chamber mein aata hai?', [{ t: 'Right atrium', k: 'left' }, { t: 'Left atrium', k: 'left' }, { t: 'Left ventricle', k: 'left' }], 1, c('s28', 'cells') - .15);
var CP4 = checkpoint(LV[3], 's33q', 's33', 'Nephron mein <span class="y">filtration</span> kahan hota hai?', [{ t: 'Glomerulus', k: 'glomerulus' }, { t: 'Tubule', k: 'glomerulus' }, { t: 'Bladder', k: 'glomerulus' }], 0, ss('s34') - .1);
// confetti at chapter complete
{ const a = c('s33', 'chapter'); const N = 70;
  item(`<svg class="L" width="1920" height="1080">${[...Array(N)].map((_, i) => `<rect width="${10 + i % 3 * 4}" height="${18 + i % 4 * 3}" fill="${['#3ee07a', '#3ff0ff', '#ff5a6e', '#ffd23f', '#ff6fae', '#b18cff'][i % 6]}"/>`).join('')}</svg>`, (e, t) => {
    if (t < a || t > a + 3.2) { S_(e, { o: 0 }); return } const k = t - a; [...e.children].forEach((r, i) => { const vx = Math.sin(i * 12.9898) * 700, vy = -900 - (i * 37 % 500); const x = 960 + vx * k, y = 620 + vy * k + 900 * k * k; r.setAttribute('transform', `translate(${x},${y}) rotate(${i * 47 + k * 400})`) }); S_(e, { o: 1 - lin(t, a + 2.6, a + 3.2), x: 0, y: 0 }) });
  ev(a, 'confetti') }

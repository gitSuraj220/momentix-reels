// Flat whiteboard-style characters (Momentix). All SVG, black 6px outlines, round heads.
const INK = '#1d1a16';
// Generic person: {skin, hair:'short'|'curly'|'long'|'bald', hairC, top, legs:'#333', glasses, mood:'neutral'|'happy'|'shock'|'confused'|'sad', arm:'down'|'up'|'point'|'phone'|'wave'|'chin'}
function person(o = {}) {
  const skin = o.skin || '#f2c49b', hairC = o.hairC || '#1d1a16', top = o.top || '#3d6fd8', legs = o.legs || '#3a3a3a';
  const mood = o.mood || 'neutral', arm = o.arm || 'down';
  const eyes = mood === 'shock' ? `<ellipse cx="88" cy="92" rx="9" ry="12" fill="${INK}"/><ellipse cx="122" cy="92" rx="9" ry="12" fill="${INK}"/>`
    : mood === 'happy' ? `<path d="M80 94 q8 -10 16 0" stroke="${INK}" stroke-width="6" fill="none" stroke-linecap="round"/><path d="M114 94 q8 -10 16 0" stroke="${INK}" stroke-width="6" fill="none" stroke-linecap="round"/>`
    : `<ellipse cx="88" cy="92" rx="7" ry="10" fill="${INK}"/><ellipse cx="122" cy="92" rx="7" ry="10" fill="${INK}"/>`;
  const brows = mood === 'confused' ? `<path d="M78 74 l20 6" stroke="${INK}" stroke-width="6" stroke-linecap="round"/><path d="M114 80 l20 -8" stroke="${INK}" stroke-width="6" stroke-linecap="round"/>`
    : mood === 'sad' ? `<path d="M78 78 l18 -6" stroke="${INK}" stroke-width="6" stroke-linecap="round"/><path d="M116 72 l18 6" stroke="${INK}" stroke-width="6" stroke-linecap="round"/>`
    : `<path d="M80 74 q8 -6 16 0" stroke="${INK}" stroke-width="6" fill="none" stroke-linecap="round"/><path d="M114 74 q8 -6 16 0" stroke="${INK}" stroke-width="6" fill="none" stroke-linecap="round"/>`;
  const mouth = mood === 'happy' ? `<path d="M88 116 q17 18 34 0 z" fill="${INK}"/>` : mood === 'shock' ? `<ellipse cx="105" cy="122" rx="10" ry="13" fill="${INK}"/>`
    : mood === 'sad' ? `<path d="M90 124 q15 -12 30 0" stroke="${INK}" stroke-width="6" fill="none" stroke-linecap="round"/>` : `<path d="M92 118 q13 8 26 0" stroke="${INK}" stroke-width="6" fill="none" stroke-linecap="round"/>`;
  const hairs = {
    short: `<path d="M44 82 q2 -58 62 -58 q58 0 62 56 q-12 -24 -30 -30 q-30 12 -62 6 q-20 6 -32 26z" fill="${hairC}" stroke="${INK}" stroke-width="6"/>`,
    curly: `<g fill="${hairC}" stroke="${INK}" stroke-width="5">${[[52,62],[70,40],[96,30],[124,32],[148,46],[162,70],[60,40]].map(([x, y]) => `<circle cx="${x}" cy="${y}" r="20"/>`).join('')}</g>`,
    long: `<path d="M40 150 q-10 -120 66 -126 q76 6 66 126 l-16 0 q4 -60 -10 -80 q-40 10 -84 0 q-14 20 -10 80z" fill="${hairC}" stroke="${INK}" stroke-width="6"/>`,
    bald: `<path d="M98 20 q6 -10 14 0" stroke="${INK}" stroke-width="5" fill="none"/>`,
    grey: `<path d="M46 86 q-6 -40 20 -54 m98 54 q6 -40 -20 -54" stroke="#bdbdbd" stroke-width="14" fill="none" stroke-linecap="round"/>`
  };
  const glasses = o.glasses ? `<g stroke="${INK}" stroke-width="5" fill="rgba(255,255,255,.25)"><circle cx="88" cy="92" r="16"/><circle cx="122" cy="92" r="16"/><path d="M104 92 h2"/></g>` : '';
  const A = { // arms from shoulders (70,190) & (140,190)
    down: ['M72 196 q-26 40 -20 80', 'M138 196 q26 40 20 80'],
    up: ['M72 196 q-40 -30 -44 -80', 'M138 196 q40 -30 44 -80'],
    point: ['M72 196 q-26 40 -20 80', 'M138 196 q50 -10 80 -40'],
    phone: ['M72 196 q-26 40 -20 80', 'M138 196 q30 10 18 -40'],
    wave: ['M72 196 q-26 40 -20 80', 'M138 196 q40 -20 40 -80'],
    chin: ['M72 196 q-26 40 -20 80', 'M138 196 q10 -20 -16 -50'],
    shrug: ['M72 196 q-40 0 -50 -30', 'M138 196 q40 0 50 -30'],
  }[arm];
  const hand = (d) => { const m = d.match(/(-?\d+) (-?\d+)$/); const pts = d.match(/-?\d+/g).map(Number); let x = pts[0], y = pts[1];
    x += pts[4]; y += pts[5]; return `<circle cx="${x}" cy="${y}" r="11" fill="${skin}" stroke="${INK}" stroke-width="5"/>`; };
  const phone = arm === 'phone' ? `<rect x="140" y="128" width="34" height="56" rx="6" fill="#222" stroke="${INK}" stroke-width="4"/><rect x="145" y="134" width="24" height="42" rx="3" fill="#7fd3ff"/>` : '';
  return `<svg viewBox="-20 0 250 430" width="${o.w || 250}" height="${(o.w || 250) * 430 / 250}" style="overflow:visible">
  <ellipse cx="105" cy="420" rx="70" ry="10" fill="rgba(0,0,0,.12)"/>
  <g class="legL" style="transform-origin:85px 340px"><path d="M85 340 l-6 74" stroke="${INK}" stroke-width="12" stroke-linecap="round"/><path d="M85 340 l-6 74" stroke="${legs}" stroke-width="5" stroke-linecap="round"/></g>
  <g class="legR" style="transform-origin:125px 340px"><path d="M125 340 l6 74" stroke="${INK}" stroke-width="12" stroke-linecap="round"/><path d="M125 340 l6 74" stroke="${legs}" stroke-width="5" stroke-linecap="round"/></g>
  <path d="${A[0]}" stroke="${INK}" stroke-width="12" fill="none" stroke-linecap="round"/><path d="${A[0]}" stroke="${top}" stroke-width="5" fill="none" stroke-linecap="round"/>
  <path d="M60 230 q-4 -48 45 -48 q49 0 45 48 l-6 104 q-39 14 -78 0z" fill="${top}" stroke="${INK}" stroke-width="6"/>
  ${o.extra || ''}
  ${hand(A[0])}<g class="armR" data-arm="${arm}" style="transform-origin:138px 196px"><path d="${A[1]}" stroke="${INK}" stroke-width="12" fill="none" stroke-linecap="round"/><path d="${A[1]}" stroke="${top}" stroke-width="5" fill="none" stroke-linecap="round"/>
  ${hand(A[1])}${phone}</g>
  ${o.hair === 'long' ? hairs.long : ''}
  <circle cx="105" cy="96" r="62" fill="${skin}" stroke="${INK}" stroke-width="6"/>
  ${o.hair && o.hair !== 'long' ? hairs[o.hair] : ''}${brows}<g class="eyes" style="transform-box:fill-box;transform-origin:center">${eyes}</g>${glasses}<g class="mouth" style="transform-box:fill-box;transform-origin:center">${mouth}</g>
  </svg>`;
}
// Flat Momo: glowing bulb head, navy hoodie
function momo(o = {}) {
  const mood = o.mood || 'neutral', arm = o.arm || 'down', hood = '#1f2c66';
  const eyes = mood === 'happy' ? `<path d="M80 96 q10 -14 20 0" stroke="${INK}" stroke-width="7" fill="none" stroke-linecap="round"/><path d="M112 96 q10 -14 20 0" stroke="${INK}" stroke-width="7" fill="none" stroke-linecap="round"/>`
    : mood === 'shock' ? `<ellipse cx="90" cy="94" rx="10" ry="15" fill="${INK}"/><ellipse cx="122" cy="94" rx="10" ry="15" fill="${INK}"/>`
    : `<ellipse cx="90" cy="96" rx="8" ry="13" fill="${INK}"/><ellipse cx="122" cy="96" rx="8" ry="13" fill="${INK}"/><circle cx="93" cy="90" r="3" fill="#fff"/><circle cx="125" cy="90" r="3" fill="#fff"/>`;
  const A = { down: ['M72 220 q-26 40 -20 80', 'M140 220 q26 40 20 80'], point: ['M72 220 q-26 40 -20 80', 'M140 220 q50 -10 80 -44'],
    up: ['M72 220 q-40 -30 -44 -80', 'M140 220 q40 -30 44 -80'], wave: ['M72 220 q-26 40 -20 80', 'M140 220 q40 -20 40 -84'], shrug: ['M72 220 q-40 0 -50 -30', 'M140 220 q40 0 50 -30'] }[arm];
  const hand = (d) => { const p = d.match(/-?\d+/g).map(Number); return `<circle cx="${p[0] + p[4]}" cy="${p[1] + p[5]}" r="11" fill="#ffe08a" stroke="${INK}" stroke-width="5"/>`; };
  return `<svg viewBox="-30 -20 270 450" width="${o.w || 250}" height="${(o.w || 250) * 450 / 270}" style="overflow:visible">
  <ellipse cx="106" cy="420" rx="70" ry="10" fill="rgba(0,0,0,.12)"/>
  <path d="M86 350 l-4 62 M126 350 l4 62" stroke="${INK}" stroke-width="12" stroke-linecap="round"/>
  <path d="M70 420 h30 M112 420 h30" stroke="${INK}" stroke-width="14" stroke-linecap="round"/>
  <path d="${A[0]}" stroke="${INK}" stroke-width="13" fill="none" stroke-linecap="round"/><path d="${A[0]}" stroke="${hood}" stroke-width="6" fill="none" stroke-linecap="round"/>
  <path d="M58 250 q-4 -52 48 -52 q52 0 48 52 l-6 100 q-42 14 -84 0z" fill="${hood}" stroke="${INK}" stroke-width="6"/>
  <path d="M106 210 v60" stroke="#ffd166" stroke-width="5"/><circle cx="100" cy="246" r="3" fill="#ffd166"/><circle cx="112" cy="246" r="3" fill="#ffd166"/>
  <path d="${A[1]}" stroke="${INK}" stroke-width="13" fill="none" stroke-linecap="round"/><path d="${A[1]}" stroke="${hood}" stroke-width="6" fill="none" stroke-linecap="round"/>
  ${hand(A[0])}${hand(A[1])}
  <rect x="84" y="164" width="44" height="36" rx="8" fill="#c9a35c" stroke="${INK}" stroke-width="5"/><path d="M86 176 h40 M86 188 h40" stroke="${INK}" stroke-width="3"/>
  <circle cx="106" cy="96" r="88" fill="rgba(255,209,102,.25)"/>
  <path d="M106 18 c-46 0 -74 34 -74 74 c0 30 18 48 34 62 c8 8 10 12 10 14 h60 c0 -2 2 -6 10 -14 c16 -14 34 -32 34 -62 c0 -40 -28 -74 -74 -74z" fill="#ffe27a" stroke="${INK}" stroke-width="6"/>
  <path d="M60 60 q10 -24 34 -30" stroke="#fff" stroke-width="7" fill="none" stroke-linecap="round" opacity=".8"/>
  ${eyes}
  ${mood === 'happy' ? `<path d="M94 120 q12 14 24 0" stroke="${INK}" stroke-width="6" fill="none" stroke-linecap="round"/>` : ''}
  </svg>`;
}

// Real 3D Momo art (cutouts). pose: front|wave|walk|pointing|happy|thinking|shocked|laugh|facepalm|phone
function momoImg(pose='front',h=460){return `<img class="momoimg" src="art/momo_${pose}.png" style="height:${h}px;display:block;transform-origin:50% 100%;filter:drop-shadow(0 14px 18px rgba(0,0,0,.18))">`}

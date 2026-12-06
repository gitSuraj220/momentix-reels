// Labelled schematic diagrams for the Last 10 Min Sheets. Each returns an SVG string.
const INK = '#1d1a16', BL = '#16337a', RD = '#c0392b', GR = '#2e7d4f', GY = '#8a8073';
const T = (x, y, s, o = {}) => `<text x="${x}" y="${y}" font-size="${(o.fs || 11) * 1.15}" fill="${o.c || INK}" text-anchor="${o.a || 'middle'}" ${o.it ? 'font-style="italic"' : ''}>${s}</text>`;
const L = (x1, y1, x2, y2, o = {}) => `<line x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}" stroke="${o.c || INK}" stroke-width="${o.w || 1.6}" ${o.d ? `stroke-dasharray="${o.d}"` : ''} ${o.arr ? 'marker-end="url(#ar)"' : ''}/>`;
const lab = (x1, y1, x2, y2, s, a) => L(x1, y1, x2, y2, { c: GY, w: 1 }) + (s == null ? '' : T(x2 + (a === 'end' ? -4 : a === 'start' ? 4 : 0), y2 + (a && a !== 'middle' ? 4 : (y2 < y1 ? -5 : 15)), s, { fs: 10.5, a: a || 'middle' }));
const DEF = `<defs><marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="${INK}"/></marker>
 <marker id="arR" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="${RD}"/></marker>
 <marker id="arB" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="${BL}"/></marker></defs>`;
const S = (w, h, body, pad = 46) => `<svg viewBox="${-pad} -4 ${w + 2 * pad} ${h + 8}" width="${w + 2 * pad}" height="${h + 8}">${DEF}${body}</svg>`;
const D = {};
// ---------- MATHS ----------
D.bpt = () => S(300, 170, `<path d="M150 15 L30 155 L270 155 Z" fill="#eef3ff" stroke="${INK}" stroke-width="2"/>${L(90, 85, 210, 85, { c: RD, w: 2.2 })}
 ${T(150, 11, 'A')}${T(20, 165, 'B')}${T(280, 165, 'C')}${T(80, 88, 'D', { a: 'end' })}${T(220, 88, 'E', { a: 'start' })}${T(150, 78, 'DE ∥ BC', { c: RD, fs: 10 })}`);
D.tangent = () => S(300, 170, `<circle cx="95" cy="85" r="60" fill="#eef3ff" stroke="${INK}" stroke-width="2"/>
 ${(() => { const O = [95, 85], P = [270, 85], r = 60, d = 175, a = Math.acos(r / d); const A = [O[0] + r * Math.cos(a), O[1] - r * Math.sin(a)], B = [O[0] + r * Math.cos(a), O[1] + r * Math.sin(a)];
  return L(P[0], P[1], A[0], A[1], { w: 2 }) + L(P[0], P[1], B[0], B[1], { w: 2 }) + L(O[0], O[1], A[0], A[1], { c: RD }) + L(O[0], O[1], B[0], B[1], { c: RD }) +
   `<path d="M${A[0] - 9 * Math.cos(a)} ${A[1] + 9 * Math.sin(a)} l${7 * Math.sin(a)} ${7 * Math.cos(a)}" stroke="${RD}" fill="none"/>` + T(O[0] - 8, O[1] + 4, 'O') + `<circle cx="95" cy="85" r="2.5"/>` + T(A[0], A[1] - 6, 'A') + T(B[0], B[1] + 15, 'B') + T(P[0] + 8, P[1] + 4, 'P', { a: 'start' }) + T(200, 165, 'PA = PB,  OA ⟂ PA', { c: RD, fs: 10.5 }) })()}`);
D.sector = () => S(240, 150, `<circle cx="80" cy="75" r="62" fill="#fff" stroke="${INK}" stroke-width="2"/><path d="M80 75 L142 75 A62 62 0 0 0 111 21.3 Z" fill="#ffd166" stroke="${INK}" stroke-width="1.6"/>
 ${T(102, 66, 'θ', { fs: 13 })}${T(110, 90, 'r')}${T(180, 55, 'Sector', { a: 'start', fs: 10.5 })}${L(178, 52, 128, 48, { c: GY, w: 1 })}${T(180, 110, 'Arc', { a: 'start', fs: 10.5 })}${L(178, 106, 136, 40, { c: GY, w: 1 })}`);
D.elev = () => S(300, 160, `${L(20, 140, 280, 140, { w: 2 })}<rect x="230" y="30" width="22" height="110" fill="#eef3ff" stroke="${INK}" stroke-width="2"/>
 ${L(40, 140, 241, 30, { c: RD, w: 1.8, d: '5 4' })}<path d="M80 140 A40 40 0 0 0 75 121" fill="none" stroke="${RD}" stroke-width="1.6"/>${T(92, 133, 'θ', { c: RD, fs: 13 })}
 ${T(262, 90, 'h', { a: 'start', fs: 13 })}${T(140, 155, 'd', { fs: 13 })}${T(30, 155, 'Observer', { fs: 10 })}${T(150, 22, 'tan θ = h / d', { c: BL, fs: 12 })}`);
D.shapes = () => S(330, 90, `
 <g transform="translate(10,8)"><ellipse cx="25" cy="10" rx="22" ry="7" fill="#eef3ff" stroke="${INK}"/><path d="M3 10 V58 A22 7 0 0 0 47 58 V10" fill="#eef3ff" stroke="${INK}"/>${T(25, 80, 'Cylinder', { fs: 9.5 })}</g>
 <g transform="translate(78,8)"><path d="M25 0 L3 58 A22 7 0 0 0 47 58 Z" fill="#fff3d6" stroke="${INK}"/>${L(25, 0, 25, 58, { d: '3 3', w: 1 })}${T(25, 80, 'Cone', { fs: 9.5 })}</g>
 <g transform="translate(146,8)"><circle cx="27" cy="32" r="27" fill="#e9f7ef" stroke="${INK}"/><ellipse cx="27" cy="32" rx="27" ry="7" fill="none" stroke="${INK}" stroke-dasharray="3 3"/>${T(27, 80, 'Sphere', { fs: 9.5 })}</g>
 <g transform="translate(214,8)"><path d="M0 40 A27 27 0 0 0 54 40 Z" fill="#fdeaea" stroke="${INK}"/><ellipse cx="27" cy="40" rx="27" ry="7" fill="#fdeaea" stroke="${INK}"/>${T(27, 80, 'Hemisphere', { fs: 9.5 })}</g>
 <g transform="translate(280,14)"><path d="M0 14 L30 14 L30 54 L0 54 Z M0 14 L12 4 L42 4 L30 14 M30 54 L42 44 L42 4" fill="#f3ecff" stroke="${INK}"/>${T(21, 74, 'Cuboid', { fs: 9.5 })}</g>`);
// ---------- PHYSICS ----------
D.concave = () => { const ay = 110, P = 420, F = 320, C = 220, ox = 140, oh = 50, ix = 264.4, ih = 27.8, my = ay - oh + (P - 6 - ox) * (oh / (F - ox));
 return S(450, 200, `${L(10, ay, 440, ay, { c: GY, w: 1 })}<path d="M${P - 14} ${ay - 85} Q${P + 10} ${ay} ${P - 14} ${ay + 85}" fill="none" stroke="${INK}" stroke-width="3"/>
 ${[[P, 'P'], [F, 'F'], [C, 'C']].map(([x, s]) => `<circle cx="${x}" cy="${ay}" r="2.5"/>` + T(x + (x === P ? 10 : 0), ay - 8, s)).join('')}
 ${L(ox, ay, ox, ay - oh, { w: 2.4, arr: 1 })}${T(ox, ay + 18, 'Object')}
 <path d="M${ox} ${ay - oh} L${P - 4} ${ay - oh} L${ix - 30} ${ay + ih + 15}" fill="none" stroke="${RD}" stroke-width="1.6"/>
 <path d="M${ox} ${ay - oh} L${P - 6} ${my} L${ix - 40} ${my}" fill="none" stroke="${BL}" stroke-width="1.6"/>
 ${L(ix, ay, ix, ay + ih, { w: 2.4, c: GR, arr: 1 })}${T(ix, ay + ih + 20, 'Image', { c: GR })}`) };
D.convex = () => { const ay = 105, O = 260, f = 70, ox = 85, oh = 45, v = 116.7, ih = 30;
 return S(450, 195, `${L(10, ay, 440, ay, { c: GY, w: 1 })}<path d="M${O} ${ay - 80} Q${O + 22} ${ay} ${O} ${ay + 80} Q${O - 22} ${ay} ${O} ${ay - 80}" fill="#eef3ff" stroke="${INK}" stroke-width="2"/>
 ${[[O - f, 'F₁'], [O - 2 * f, '2F₁'], [O + f, 'F₂'], [O + 2 * f, '2F₂'], [O, 'O']].map(([x, s]) => `<circle cx="${x}" cy="${ay}" r="2.5"/>` + T(x, ay + 16, s, { fs: 10 })).join('')}
 ${L(ox, ay, ox, ay - oh, { w: 2.4, arr: 1 })}
 <path d="M${ox} ${ay - oh} L${O} ${ay - oh} L${O + v} ${ay + ih}" fill="none" stroke="${RD}" stroke-width="1.6"/>
 ${L(ox, ay - oh, O + v, ay + ih, { c: BL, w: 1.6 })}${L(O + v, ay, O + v, ay + ih, { w: 2.4, c: GR, arr: 1 })}${T(O + v + 4, ay + ih + 16, 'Image', { c: GR, a: 'start' })}
 `) };
D.eye = () => S(330, 205, `<circle cx="160" cy="95" r="70" fill="#fff" stroke="${INK}" stroke-width="2.4"/><path d="M95 60 Q78 95 95 130" fill="#eef7ff" stroke="${INK}" stroke-width="2"/>
 <path d="M160 25 A70 70 0 0 1 160 165" fill="none" stroke="${RD}" stroke-width="5" opacity=".55"/><ellipse cx="112" cy="95" rx="9" ry="22" fill="#cfe3ff" stroke="${INK}" stroke-width="1.6"/>
 ${L(103, 67, 103, 80, { w: 4 })}${L(103, 110, 103, 123, { w: 4 })}<path d="M222 85 L270 80 L270 110 L222 105" fill="#f6d5a8" stroke="${INK}"/>
 ${lab(84, 95, 20, 95, 'Cornea', 'end')}${lab(103, 72, 40, 45, 'Iris', 'end')}${lab(103, 118, 40, 150, 'Ciliary muscle', 'end')}${lab(97, 95, 80, 182, 'Pupil')}${lab(118, 85, 140, 10, 'Eye lens')}${lab(222, 50, 262, 25, 'Retina', 'start')}${lab(262, 104, 285, 150, 'Optic nerve', 'start')}`, 110);
D.prism = () => S(320, 160, `<path d="M110 20 L45 140 L175 140 Z" fill="#eef7ff" stroke="${INK}" stroke-width="2"/>${L(5, 95, 80, 80, { w: 3 })}${T(25, 78, 'White light', { fs: 10 })}
 ${['#8b00ff', '#4b0082', '#0000ff', '#00a000', '#e6c800', '#ff8c00', '#ff0000'].map((c, i) => `<path d="M80 80 L140 ${92 + i * 2} L300 ${145 - i * 14}" fill="none" stroke="${c}" stroke-width="2.2"/>`).join('')}
 ${T(305, 60, 'R', { fs: 10, a: 'start' })}${T(305, 148, 'V', { fs: 10, a: 'start' })}${T(230, 30, 'VIBGYOR', { c: BL, fs: 11 })}`);
D.circuit = () => S(330, 175, `<rect x="40" y="30" width="250" height="110" fill="none" stroke="${INK}" stroke-width="2"/>
 <rect x="110" y="22" width="60" height="16" fill="#fff" stroke="${INK}" stroke-width="2"/>${T(140, 14, 'Resistor R', { fs: 10 })}
 <circle cx="235" cy="30" r="13" fill="#fff" stroke="${INK}" stroke-width="2"/>${T(235, 35, 'A', { fs: 12 })}${T(235, 10, 'Ammeter (series)', { fs: 10 })}
 <rect x="34" y="68" width="12" height="34" fill="#fffdf7"/>${L(28, 72, 52, 72, { w: 2.4 })}${L(34, 80, 46, 80, { w: 4 })}${L(28, 88, 52, 88, { w: 2.4 })}${L(34, 96, 46, 96, { w: 4 })}${T(22, 90, 'Battery', { fs: 10, a: 'end' })}
 ${L(110, 30, 110, 75)}${L(170, 30, 170, 75)}${L(110, 75, 127, 75)}${L(153, 75, 170, 75)}<circle cx="140" cy="75" r="13" fill="#fff" stroke="${INK}" stroke-width="2"/>${T(140, 80, 'V', { fs: 12 })}${T(140, 106, 'Voltmeter (parallel)', { fs: 10 })}
 <rect x="150" y="134" width="30" height="12" fill="#fffdf7"/>${L(150, 140, 155, 140, { w: 2 })}${L(155, 140, 174, 127, { w: 2.2 })}<circle cx="155" cy="140" r="2.5"/><circle cx="177" cy="140" r="2.5"/>${T(165, 162, 'Key / switch', { fs: 10 })}`);
D.electrolysis = () => S(300, 190, `<path d="M60 70 L60 160 L240 160 L240 70" fill="#e8f3ff" stroke="${INK}" stroke-width="2"/><rect x="62" y="85" width="176" height="73" fill="#cfe5ff"/>
 <path d="M95 30 L95 130 A12 12 0 0 0 119 130 L119 30" fill="#fff" stroke="${INK}" stroke-width="1.8"/><rect x="96.5" y="80" width="21" height="62" fill="#cfe5ff"/>
 <path d="M180 30 L180 130 A12 12 0 0 0 204 130 L204 30" fill="#fff" stroke="${INK}" stroke-width="1.8"/><rect x="181.5" y="55" width="21" height="87" fill="#cfe5ff"/>
 ${L(107, 135, 107, 175, { w: 2.4 })}${L(192, 135, 192, 175, { w: 2.4 })}${L(107, 175, 192, 175, { w: 1.4 })}<rect x="138" y="168" width="24" height="14" fill="#fff" stroke="${INK}"/>${T(150, 179, '+ −', { fs: 9 })}
 ${T(107, 22, 'H₂', { c: BL, fs: 13 })}${T(192, 22, 'O₂', { c: RD, fs: 13 })}${T(88, 60, 'Cathode (−)', { fs: 9.5, a: 'end' })}${T(212, 60, 'Anode (+)', { fs: 9.5, a: 'start' })}${T(150, 115, 'H₂ : O₂ = 2 : 1', { fs: 10.5, c: BL })}`);
D.heart = () => S(390, 235, `<rect x="100" y="40" width="210" height="160" rx="36" fill="#fff" stroke="${INK}" stroke-width="2"/>
 <rect x="110" y="50" width="90" height="60" rx="10" fill="#cfe0ff" stroke="${INK}"/><rect x="210" y="50" width="90" height="60" rx="10" fill="#ffd1cc" stroke="${INK}"/>
 <rect x="110" y="118" width="90" height="72" rx="10" fill="#b6cff7" stroke="${INK}"/><rect x="210" y="118" width="90" height="72" rx="10" fill="#ffb8b0" stroke="${INK}"/>
 ${L(205, 50, 205, 190, { w: 3 })}${T(155, 78, 'Right', { fs: 10.5 })}${T(155, 92, 'atrium', { fs: 10.5 })}${T(255, 78, 'Left', { fs: 10.5 })}${T(255, 92, 'atrium', { fs: 10.5 })}${T(155, 150, 'Right', { fs: 10.5 })}${T(155, 164, 'ventricle', { fs: 10.5 })}${T(255, 150, 'Left', { fs: 10.5 })}${T(255, 164, 'ventricle', { fs: 10.5 })}
 ${L(114, 114, 196, 114, { c: GR, w: 3 })}${L(214, 114, 296, 114, { c: GR, w: 3 })}${lab(296, 114, 350, 114, 'Valves', 'start')}
 <path d="M150 16 L150 46" stroke="#3b6fd8" stroke-width="5" marker-end="url(#arB)"/>${T(158, 10, 'Vena cava (from body)', { fs: 10, c: BL, a: 'end' })}
 <path d="M260 16 L260 46" stroke="${RD}" stroke-width="5" marker-end="url(#arR)"/>${T(252, 10, 'Pulmonary vein (from lungs)', { fs: 10, c: RD, a: 'start' })}
 <path d="M110 165 L40 165" stroke="#3b6fd8" stroke-width="5" marker-end="url(#arB)"/>${T(45, 192, 'Pulmonary artery', { fs: 10, c: BL })}${T(45, 206, '(to lungs)', { fs: 10, c: BL })}
 <path d="M300 165 L370 165" stroke="${RD}" stroke-width="5" marker-end="url(#arR)"/>${T(345, 192, 'Aorta', { fs: 10, c: RD })}${T(345, 206, '(to body)', { fs: 10, c: RD })}
 ${T(205, 228, 'Blue = deoxygenated · Red = oxygenated (schematic)', { fs: 9.5, c: GY })}`);
D.nephron = () => S(330, 250, `<path d="M38 40 A30 30 0 1 0 82 40" fill="#eef3ff" stroke="${INK}" stroke-width="2.4"/>
 <path d="M48 52 q6 -12 12 0 q6 12 12 0 q-6 12 -12 0 q-6 12 -12 0" fill="none" stroke="${RD}" stroke-width="2.6"/>${L(20, 30, 50, 50, { c: RD, w: 2.4 })}${L(80, 50, 108, 28, { c: RD, w: 2.4 })}
 <path d="M82 40 C110 30 120 70 100 80 C80 92 120 110 140 95 C160 80 175 100 170 120 L170 200 Q190 225 210 200 L210 120 C210 100 240 95 245 110 C250 125 270 120 270 100 L270 30 L270 215" fill="none" stroke="${INK}" stroke-width="5" stroke-linejoin="round" opacity=".85"/>
 ${lab(45, 78, 5, 140, "Bowman's capsule", 'start')}${lab(58, 56, 5, 112, 'Glomerulus', 'start')}${lab(150, 92, 190, 60, 'PCT', 'start')}${lab(190, 214, 150, 238)}${T(150, 252, 'Loop of Henle', { fs: 10.5 })}${lab(242, 104, 238, 70, 'DCT')}${lab(270, 210, 300, 236)}${T(300, 252, 'Collecting duct', { fs: 10.5 })}${T(0, 22, 'Afferent', { fs: 9.5, c: RD, a: 'start' })}${T(112, 20, 'Efferent', { fs: 9.5, c: RD, a: 'start' })}`);
D.neuron = () => S(340, 140, `${[[-40, -30], [-45, 0], [-38, 28], [-20, -42], [-22, 40]].map(([dx, dy]) => `<path d="M60 65 L${60 + dx} ${65 + dy} l${dx / 3} ${dy / 3 - 8} M${60 + dx} ${65 + dy} l${dx / 3 - 6} ${dy / 3 + 6}" stroke="${INK}" stroke-width="2" fill="none"/>`).join('')}
 <circle cx="60" cy="65" r="20" fill="#f3ecff" stroke="${INK}" stroke-width="2"/><circle cx="60" cy="65" r="6" fill="#7b4fc9"/>
 ${L(80, 65, 290, 65, { w: 3 })}${[110, 150, 190, 230].map(x => `<rect x="${x}" y="57" width="32" height="16" rx="8" fill="#ffe7a3" stroke="${INK}"/>`).join('')}
 ${[-18, 0, 18].map(dy => `<path d="M290 65 L315 ${65 + dy}" stroke="${INK}" stroke-width="2"/><circle cx="317" cy="${65 + dy}" r="4" fill="${INK}"/>`).join('')}
 ${lab(30, 40, 30, 16, 'Dendrites')}${lab(60, 72, 45, 120, 'Cell body + nucleus')}${lab(205, 65, 205, 12, 'Axon')}${lab(165, 73, 175, 120, 'Myelin sheath')}${lab(316, 48, 316, 12, 'Nerve ending')}`);
D.stomata = () => { const gc = (cx, open) => `<path d="M${cx} 20 C${cx - (open ? 40 : 30)} 25 ${cx - (open ? 40 : 30)} 95 ${cx} 100 C${cx - (open ? 16 : 6)} 85 ${cx - (open ? 16 : 6)} 35 ${cx} 20 Z" fill="#9ed79a" stroke="${INK}" stroke-width="1.8"/>
 <path d="M${cx} 20 C${cx + (open ? 40 : 30)} 25 ${cx + (open ? 40 : 30)} 95 ${cx} 100 C${cx + (open ? 16 : 6)} 85 ${cx + (open ? 16 : 6)} 35 ${cx} 20 Z" fill="#9ed79a" stroke="${INK}" stroke-width="1.8"/>
 ${[[-26, 50], [-24, 70], [26, 50], [24, 70]].map(([dx, y]) => `<circle cx="${cx + dx * (open ? 1 : .8)}" cy="${y}" r="3" fill="${GR}"/>`).join('')}`;
 return S(330, 140, gc(80, 1) + gc(250, 0) + T(80, 122, 'Open stoma', { fs: 10.5 }) + T(250, 122, 'Closed stoma', { fs: 10.5 }) + lab(80, 55, 150, 22, 'Pore', 'start') + lab(50, 75, 0, 95, 'Guard cell', 'end') + lab(55, 50, 0, 30, 'Chloroplast', 'end'), 90) };
D.flower = () => S(320, 230, `<path d="M160 215 L160 150" stroke="${GR}" stroke-width="6"/><path d="M120 150 Q160 175 200 150 L190 140 Q160 160 130 140 Z" fill="#9ed79a" stroke="${INK}"/>
 <path d="M135 145 Q70 120 80 60 Q110 95 145 130" fill="#ffc6d9" stroke="${INK}" stroke-width="1.6"/><path d="M185 145 Q250 120 240 60 Q210 95 175 130" fill="#ffc6d9" stroke="${INK}" stroke-width="1.6"/>
 <path d="M145 140 Q160 150 175 140 Q178 118 165 110 L165 60 Q160 52 155 60 L155 110 Q142 118 145 140 Z" fill="#fff3d6" stroke="${INK}" stroke-width="1.6"/><ellipse cx="160" cy="54" rx="11" ry="6" fill="#f2c94c" stroke="${INK}"/>
 <circle cx="160" cy="128" r="4.5" fill="#fff" stroke="${INK}"/>${L(125, 135, 112, 80, { w: 1.6 })}<ellipse cx="111" cy="74" rx="5" ry="9" fill="#f2c94c" stroke="${INK}"/>${L(195, 135, 208, 80, { w: 1.6 })}<ellipse cx="209" cy="74" rx="5" ry="9" fill="#f2c94c" stroke="${INK}"/>
 ${lab(160, 50, 160, 18, 'Stigma')}${lab(160, 85, 230, 30, 'Style', 'start')}${lab(160, 128, 250, 175, 'Ovule', 'start')}${lab(108, 70, 45, 40, 'Anther', 'end')}${lab(118, 105, 45, 100, 'Filament', 'end')}${lab(85, 75, 45, 150, 'Petal', 'end')}${lab(195, 155, 250, 205, 'Sepal', 'start')}`);
D.pollen = () => S(260, 200, `<path d="M90 20 Q130 5 170 20 L150 45 L110 45 Z" fill="#fff3d6" stroke="${INK}" stroke-width="1.8"/><path d="M118 45 L118 140 Q100 150 100 175 Q130 195 160 175 Q160 150 142 140 L142 45" fill="#fff3d6" stroke="${INK}" stroke-width="1.8"/>
 <circle cx="130" cy="14" r="7" fill="#f2c94c" stroke="${INK}"/><path d="M130 20 Q128 80 132 160" fill="none" stroke="${RD}" stroke-width="2.4"/><ellipse cx="132" cy="168" rx="11" ry="8" fill="#fff" stroke="${INK}"/>
 ${lab(130, 12, 200, 12, 'Pollen grain', 'start')}${lab(128, 80, 190, 80, 'Pollen tube', 'start')}${lab(100, 30, 60, 30, 'Stigma', 'end')}${lab(118, 100, 60, 100, 'Style', 'end')}${lab(132, 168, 190, 185, 'Ovule', 'start')}${lab(103, 160, 60, 170, 'Ovary', 'end')}`);
D.punnett = () => S(260, 150, `${T(130, 14, 'Tt × Tt', { fs: 12, c: BL })}<rect x="70" y="40" width="160" height="100" fill="#fff" stroke="${INK}" stroke-width="1.6"/>${L(150, 40, 150, 140)}${L(70, 90, 230, 90)}
 ${T(110, 34, 'T')}${T(190, 34, 't')}${T(60, 70, 'T')}${T(60, 120, 't')}${T(110, 70, 'TT', { c: GR, fs: 13 })}${T(190, 70, 'Tt', { c: GR, fs: 13 })}${T(110, 120, 'Tt', { c: GR, fs: 13 })}${T(190, 120, 'tt', { c: RD, fs: 13 })}`);
// ---------- CLASS 12 ----------
D.ydse = () => S(330, 170, `${L(30, 20, 30, 150, { w: 3 })}${L(130, 20, 130, 70, { w: 3 })}${L(130, 80, 130, 90, { w: 3 })}${L(130, 100, 130, 150, { w: 3 })}<rect x="296" y="20" width="10" height="130" fill="#eef3ff" stroke="${INK}"/>
 ${[0, 1, 2, 3, 4, 5, 6].map(i => `<rect x="296" y="${27 + i * 18}" width="10" height="9" fill="#ffd166"/>`).join('')}
 ${L(130, 75, 296, 85, { c: RD, w: 1.2 })}${L(130, 95, 296, 85, { c: RD, w: 1.2 })}${T(118, 78, 'S₁', { fs: 10, a: 'end' })}${T(118, 100, 'S₂', { fs: 10, a: 'end' })}
 ${L(140, 160, 290, 160, { arr: 1, w: 1.2 })}${L(290, 160, 140, 160, { arr: 1, w: 1.2 })}${T(215, 156, 'D', { fs: 11 })}${T(142, 88, 'd', { fs: 11, a: 'start' })}${T(318, 50, 'β', { fs: 13, c: BL, a: 'start' })}${T(30, 14, 'Source', { fs: 10 })}${T(301, 14, 'Screen', { fs: 10 })}${T(215, 30, 'β = λD / d', { c: BL, fs: 12 })}`);
D.rectifier = () => S(330, 150, `<path d="M10 40 Q22 15 34 40 T58 40 T82 40" fill="none" stroke="${BL}" stroke-width="2"/>${T(46, 70, 'AC input', { fs: 10 })}
 ${L(95, 40, 130, 40, { arr: 1 })}<path d="M150 25 L150 55 L175 40 Z" fill="#fff" stroke="${INK}" stroke-width="2"/>${L(175, 25, 175, 55, { w: 2.4 })}${T(162, 75, 'Diode', { fs: 10 })}${L(185, 40, 215, 40, { arr: 1 })}
 <path d="M225 40 Q237 15 249 40 L273 40 Q285 15 297 40 L321 40" fill="none" stroke="${RD}" stroke-width="2"/>${T(272, 70, 'Half-wave output', { fs: 10 })}
 ${T(165, 110, 'Forward bias → conducts · Reverse bias → blocks', { fs: 10, c: GY })}${T(165, 132, 'Full-wave: 2 diodes (centre-tap) → both halves used', { fs: 10, c: GY })}`);
D.embryosac = () => S(260, 205, `<ellipse cx="130" cy="100" rx="70" ry="90" fill="#fff8ea" stroke="${INK}" stroke-width="2"/>
 ${[[112, 30], [148, 30]].map(([x, y]) => `<ellipse cx="${x}" cy="${y + 10}" rx="12" ry="16" fill="#cfe5ff" stroke="${INK}"/>`).join('')}<ellipse cx="130" cy="58" rx="12" ry="16" fill="#ffd1cc" stroke="${INK}"/>
 <circle cx="122" cy="100" r="7" fill="#ffe7a3" stroke="${INK}"/><circle cx="138" cy="100" r="7" fill="#ffe7a3" stroke="${INK}"/>${[[110, 165], [130, 172], [150, 165]].map(([x, y]) => `<ellipse cx="${x}" cy="${y}" rx="10" ry="12" fill="#e9f7ef" stroke="${INK}"/>`).join('')}
 ${lab(102, 38, 40, 25, 'Synergids', 'end')}${lab(140, 58, 215, 50, 'Egg cell', 'start')}${lab(145, 100, 215, 105, 'Polar nuclei', 'start')}${lab(158, 165, 215, 170, 'Antipodals', 'start')}${T(130, 204, '7 cells · 8 nuclei', { fs: 10, c: BL })}`);
D.anther = () => S(240, 175, `${[[80, 50], [160, 50], [80, 120], [160, 120]].map(([x, y]) => `<circle cx="${x}" cy="${y}" r="34" fill="#fff3d6" stroke="${INK}" stroke-width="2"/><circle cx="${x}" cy="${y}" r="20" fill="#ffe08a" stroke="${INK}" stroke-dasharray="3 2"/>${[0, 1, 2, 3, 4].map(i => `<circle cx="${x - 8 + (i % 3) * 8}" cy="${y - 5 + Math.floor(i / 3) * 10}" r="3" fill="${INK}"/>`).join('')}`).join('')}
 <rect x="110" y="78" width="20" height="14" fill="#9ed79a" stroke="${INK}"/>${lab(188, 32, 215, 10, 'Microsporangium', 'end')}${lab(72, 126, 20, 168, 'Pollen grains', 'start')}${lab(128, 88, 200, 98, 'Connective', 'start')}`);
D.dna = () => S(300, 120, `${Array.from({ length: 11 }, (_, i) => { const x = 20 + i * 26, y1 = 60 + 38 * Math.sin(i * .62), y2 = 60 - 38 * Math.sin(i * .62); const p = i % 2 ? ['A', 'T'] : ['G', 'C']; return L(x, y1, x, y2, { c: i % 2 ? BL : RD, w: 2.4 }) + (Math.abs(y1 - y2) > 30 ? T(x + 7, (y1 + y2) / 2 + 4, p[0] + p[1], { fs: 8, a: 'start' }) : '') }).join('')}
 <path d="${Array.from({ length: 60 }, (_, i) => `${i ? 'L' : 'M'}${20 + i * 260 / 59} ${60 + 38 * Math.sin(i * 260 / 59 / 26 * .62)}`).join(' ')}" fill="none" stroke="${INK}" stroke-width="3"/>
 <path d="${Array.from({ length: 60 }, (_, i) => `${i ? 'L' : 'M'}${20 + i * 260 / 59} ${60 - 38 * Math.sin(i * 260 / 59 / 26 * .62)}`).join(' ')}" fill="none" stroke="${INK}" stroke-width="3"/>
 ${T(150, 115, 'A = T (2 H-bonds) · G ≡ C (3 H-bonds) · antiparallel', { fs: 9.5, c: GY })}`);
D.lacop = () => S(330, 125, `${[['i', 20, '#e6dccb'], ['p', 70, '#cfe5ff'], ['o', 110, '#ffd1cc'], ['z', 150, '#ffe7a3'], ['y', 205, '#ffe7a3'], ['a', 260, '#ffe7a3']].map(([s, x, c]) => `<rect x="${x}" y="20" width="${'zya'.includes(s) ? 50 : 36}" height="26" fill="${c}" stroke="${INK}" stroke-width="1.6"/>` + T(x + ('zya'.includes(s) ? 25 : 18), 38, s, { fs: 13, it: 1 })).join('')}
 ${L(10, 33, 320, 33, { w: 1 })}${T(165, 66, 'i = regulator · p = promoter · o = operator · z, y, a = structural genes', { fs: 9 })}
 ${T(165, 92, 'No lactose: repressor binds operator → OFF', { fs: 10, c: RD })}${T(165, 112, 'Lactose (inducer) present: repressor removed → ON', { fs: 10, c: GR })}`);
D.pcr = () => S(330, 120, `${[['Denaturation', '94°C', '#ffd1cc'], ['Annealing', '~55°C', '#cfe5ff'], ['Extension', '72°C', '#e9f7ef']].map(([s, t, c], i) => `<rect x="${10 + i * 110}" y="20" width="95" height="56" rx="10" fill="${c}" stroke="${INK}" stroke-width="1.6"/>` + T(57 + i * 110, 44, s, { fs: 10.5 }) + T(57 + i * 110, 62, t, { fs: 10, c: BL }) + (i < 2 ? L(105 + i * 110, 48, 120 + i * 110, 48, { arr: 1 }) : '')).join('')}
 ${T(165, 98, 'Primers + Taq polymerase · repeat → 2ⁿ copies', { fs: 10, c: GY })}`);
D.pbr = () => S(260, 180, `<circle cx="120" cy="95" r="62" fill="none" stroke="${INK}" stroke-width="5"/><path d="M78 49 A62 62 0 0 1 120 33" fill="none" stroke="${RD}" stroke-width="9"/><path d="M175 66 A62 62 0 0 1 180 120" fill="none" stroke="${BL}" stroke-width="9"/>
 <path d="M90 149 A62 62 0 0 1 62 120" fill="none" stroke="${GR}" stroke-width="9"/>${T(120, 100, 'pBR322', { fs: 12 })}${T(60, 30, 'amp^R'.replace('^R', 'ᴿ'), { fs: 11, c: RD })}${T(214, 95, 'tetᴿ', { fs: 11, c: BL, a: 'start' })}${T(48, 165, 'ori', { fs: 11, c: GR })}
 ${T(150, 22, 'EcoRI, BamHI…', { fs: 9.5, a: 'start' })}${T(130, 176, 'rop · selectable markers ampᴿ, tetᴿ', { fs: 9, c: GY })}`);
D.pyramid = () => S(300, 150, `${[['Tertiary consumers', '#ffd1cc', 150], ['Secondary consumers', '#ffe7a3', 190], ['Primary consumers', '#cfe5ff', 230], ['Producers', '#9ed79a', 280]].map(([s, c, w], i) => `<rect x="${150 - w / 2}" y="${10 + i * 30}" width="${w}" height="28" fill="${c}" stroke="${INK}" stroke-width="1.6"/>` + T(150, 29 + i * 30, s, { fs: 10 })).join('')}${T(150, 145, 'Energy pyramid: always upright · 10% law', { fs: 9.5, c: GY })}`);
D.antibody = () => S(240, 185, `<path d="M120 170 L120 100 L60 40 M120 100 L180 40" fill="none" stroke="#3b6fd8" stroke-width="12" stroke-linecap="round"/><path d="M92 112 L45 65 M148 112 L195 65" fill="none" stroke="#e8892c" stroke-width="7" stroke-linecap="round"/>
 ${L(112, 108, 128, 108, { c: RD, w: 2 })}${T(120, 18, 'Antigen-binding sites', { fs: 9.5 })}${L(55, 40, 80, 24, { c: GY, w: 1 })}${L(185, 40, 160, 24, { c: GY, w: 1 })}${lab(120, 150, 175, 160, 'Heavy chain', 'start')}${lab(55, 75, 15, 140, 'Light chain', 'start')}${lab(128, 108, 175, 125, 'S–S bonds', 'start')}${T(120, 184, 'H₂L₂', { fs: 11, c: BL })}`);
D.sperm = () => S(330, 110, `<ellipse cx="45" cy="50" rx="30" ry="20" fill="#cfe5ff" stroke="${INK}" stroke-width="2"/><path d="M18 50 Q22 35 32 33" fill="#ffd1cc" stroke="${INK}"/><rect x="75" y="43" width="20" height="14" fill="#fff3d6" stroke="${INK}"/><rect x="95" y="45" width="60" height="10" fill="#ffe7a3" stroke="${INK}"/>
 <path d="M155 50 Q175 35 195 50 T235 50 T275 50 T315 50" fill="none" stroke="${INK}" stroke-width="2"/>${lab(22, 38, 10, 14, 'Acrosome')}${lab(45, 62, 40, 92, 'Head (nucleus)')}${lab(85, 43, 95, 14, 'Neck')}${lab(125, 55, 150, 92, 'Middle piece', 'start')}${lab(255, 50, 265, 14, 'Tail')}`);

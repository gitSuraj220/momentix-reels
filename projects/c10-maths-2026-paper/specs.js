// Scene specs. Cues: "word", "word:n" (nth time the word is spoken), "word:n+0.3", or seconds.
const F = (a, b) => `<span class="fr"><span>${a}</span><i>${b}</i></span>`;
const S = x => `<sup>${x}</sup>`;
const RT = x => `√<span style="text-decoration:overline">${x}</span>`;
const Y = x => `<span style="color:var(--y)">${x}</span>`;
const SPECS = {};
const A = (n, o) => SPECS['q' + n] = Object.assign({ n, sec: 'A', m: 1, base: n - 1 }, o);

// ======================= SECTION A =======================
A(1, { topic: 'REAL NUMBERS', text: 'The <b>HCF of 960 and 432</b> is :', opts: ['48', '54', '72', '36'], ok: 0,
  rows: [{ label: '432', vals: [2, 2, 2, 2, 3, 3, 3], at: 'four:2', to: 'equals', y: 120, hi: [0, 1, 2, 3, 4], hiAt: 'ab' },
         { label: '960', vals: [2, 2, 2, 2, 2, 2, 3, 5], at: 'nine:2', to: 'equals:2', y: 330, hi: [0, 1, 2, 3, 6], hiAt: 'ab' }],
  steps: [{ h: `= 2${S(4)} × 3${S(3)}`, at: 'two:2', x: 1100, y: 214, fs: 46 },
          { h: `= 2${S(6)} × 3 × 5`, at: 'two:3', x: 1100, y: 424, fs: 46 },
          { h: `HCF = 2${S(4)} × 3 = 16 × 3`, at: 'two:4', y: 540 }],
  ans: { h: 'HCF = 48', at: 'forty', y: 650 }, pack: { page: 'p-05', p: 5, at: 'prime' } });

A(2, { topic: 'REAL NUMBERS', text: 'The natural number 2 is :', opts: ['a prime number', 'a composite number', 'prime as well as composite', 'neither prime nor composite'], ok: 0,
  steps: [{ h: 'Factors of 2 → 1, 2', at: 'factors' }, { h: `Sirf 2 factors ⇒ ${Y('PRIME')}`, at: 'toh' }],
  notes: [{ k: 'tip', h: '<b>Yaad rakho:</b> 2 akela EVEN prime number hai.', at: 'yaad', x: 935, y: 330, w: 900 }],
  ans: { h: '2 = Prime', at: 'answer', y: 460 } });

A(3, { topic: 'REAL NUMBERS', text: `For any natural number <i>n</i>, 6${S('n')} ends with the digit :`, opts: ['0', '6', '3', '2'], ok: 1,
  steps: [{ h: `6${S(1)} = ${Y('6')}`, at: 'six:2' }, { h: `6${S(2)} = 3${Y('6')}`, at: 'thirty' }, { h: `6${S(3)} = 21${Y('6')}`, at: 'two' },
          { h: 'Last digit hamesha 6', at: 'last', c: 'b' }],
  ans: { h: `6${S('n')} → ends in 6`, at: 'hamesha' } });

A(4, { topic: 'POLYNOMIALS', text: 'The graph of <i>y = f(x)</i> is given. The number of zeroes of <i>f(x)</i> is :', opts: ['0', '1', '2', '4'], ok: 0, timer: 'zeroes:2',
  paper: { src: 'assets/fig/q4.png', w: 640, x: 1020, y: 130, at: 'graph' },
  steps: [{ h: 'Zeroes = graph x-axis ko kahan kaatta hai', at: 'zeroes:2', y: 490, fs: 46 }, { h: `Poora graph x-axis ke ${Y('UPAR')}`, at: 'poora' },
          { h: 'Kahin nahi kaata ⇒ 0 zeroes', at: 'toh' }],
  notes: [{ h: '<b>Trap:</b> jaldi mein "2" mat bolo. Graph x-axis ko touch bhi nahi karta.', at: 'jaldi' }] });

A(5, { topic: 'LINEAR EQUATIONS', text: 'If a pair of linear equations in two variables is represented by two <b>coincident lines</b>, then the pair of equations has :',
  opts: ['a unique solution', 'two solutions', 'no solution', 'an infinite number of solutions'], ok: 3,
  fig: { at: 'coincident:2', x: 960, y: 130, svg: `<svg width="620" height="300"><line class="d" x1="20" y1="270" x2="600" y2="30" stroke="#6cb6ff" stroke-width="16" stroke-linecap="round" data-at="coincident:2"/><line class="d" x1="20" y1="270" x2="600" y2="30" stroke="#ffd23f" stroke-width="5" stroke-linecap="round" data-at="dono"/>${[0.2, .4, .6, .8].map(k => `<circle cx="${20 + 580 * k}" cy="${270 - 240 * k}" r="11" fill="#3ee07a" data-at="har"/>`).join('')}</svg>` },
  steps: [{ h: 'Coincident ⇒ ek line doosri ke upar', at: 'coincident:2', y: 470, fs: 46 }, { h: `Har point common`, at: 'har' }, { h: `⇒ ${Y('Infinitely many')} solutions`, at: 'toh' }],
  pack: { page: 'p-13', p: 13, at: 'har' } });

A(6, { topic: 'AP', text: `The common difference of the AP : √2, 2√2, 3√2, 4√2, ..... is :`, opts: ['√2', '1', '2√2', '− √2'], ok: 0,
  steps: [{ h: `d = a${S('')}<sub>2</sub> − a<sub>1</sub>`, at: 'd' }, { h: '= 2√2 − √2', at: 'two:5' }],
  ans: { h: 'd = √2', at: 'equals:2' } });

A(7, { topic: 'TRIANGLES', text: 'If Δ ABC and Δ DEF are similar such that 2 AB = DE and BC = 8 cm, then EF is equal to :', opts: ['4 cm', '8 cm', '12 cm', '16 cm'], ok: 3,
  fig: { at: 'triangle', x: 990, y: 120, svg: `<svg width="620" height="300"><path class="d" d="M10 260 L90 130 L180 260 Z" stroke="#f4f1e8" stroke-width="5" data-at="triangle"/><path class="d" d="M250 260 L410 0 L590 260 Z" stroke="#ffd23f" stroke-width="5" data-at="def"/>
    <text x="95" y="295" fill="#9fb0d6" font-family="K" font-size="34" text-anchor="middle" data-at="triangle">BC = 8</text><text x="420" y="295" fill="#ffd23f" font-family="K" font-size="34" text-anchor="middle" data-at="ef">EF = ?</text><text x="420" y="150" fill="#ffd23f" font-family="A" font-size="48" text-anchor="middle" data-at="double">×2</text></svg>` },
  steps: [{ h: 'DE = 2 × AB ⇒ ratio 2', at: 'de', y: 460 }, { h: 'EF = 2 × BC', at: 'toh' }, { h: '= 2 × 8 = 16 cm', at: 'two', c: 'y' }],
  pack: { page: 'p-27', p: 27, at: 'similar:2' } });

A(8, { topic: 'COORDINATE GEOMETRY', text: 'The mid-point of the line segment joining the points (5, − 4) and (6, 4) lies on :', opts: ['x-axis', 'y-axis', 'origin', 'neither x-axis nor y-axis'], ok: 0,
  steps: [{ h: `x = ${F('5 + 6', '2')} = 5.5`, at: 'x' }, { h: `y = ${F('−4 + 4', '2')} = 0`, at: 'y' }, { h: `y = 0 ⇒ point ${Y('x-axis')} par`, at: 'y:2' }],
  ans: { h: '(5.5, 0)', at: 'toh' } });

A(9, { topic: 'TRIGONOMETRY', text: `Given that sin θ = ${F('a', 'b')}, then cos θ is equal to :`, optH: 120,
  opts: [F('b', '√(b² − a²)'), F('b', 'a'), F('√(b² − a²)', 'b'), F('a', '√(b² − a²)')], ok: 2,
  fig: { at: 'right', x: 1000, y: 120, svg: `<svg width="560" height="300"><path class="d" d="M30 260 L470 260 L470 40 Z" stroke="#f4f1e8" stroke-width="5" data-at="right"/><path d="M440 260 L440 230 L470 230" fill="none" stroke="#9fb0d6" stroke-width="3" data-at="right"/>
    <text x="490" y="160" fill="#6cb6ff" font-family="K" font-size="40" data-at="perpendicular">a</text><text x="230" y="130" fill="#ffd23f" font-family="K" font-size="40" data-at="hypotenuse">b</text><text x="250" y="300" fill="#3ee07a" font-family="K" font-size="32" text-anchor="middle" data-at="base">√(b² − a²)</text><text x="80" y="250" fill="#f4f1e8" font-family="K" font-size="32" data-at="right">θ</text></svg>` },
  steps: [{ h: 'Base = √(b² − a²)', at: 'base', y: 470 }, { h: `cos θ = ${F('Base', 'Hyp')}`, at: 'cos:2' }],
  ans: { h: `cos θ = ${F('√(b² − a²)', 'b')}`, at: 'hypotenuse:2' } });

A(10, { topic: 'TRIGONOMETRY', text: `If cos A = ${F(1, 2)}, then the value of sin${S(2)}A + 2 cos${S(2)}A is :`, optH: 110, opts: [F(3, 2), F(5, 4), '− 1', F(1, 2)], ok: 1,
  steps: [{ h: `cos${S(2)}A = ${F(1, 4)}`, at: 'cos:2' }, { h: `sin${S(2)}A = 1 − ${F(1, 4)} = ${F(3, 4)}`, at: 'sin' }, { h: `${F(3, 4)} + 2 × ${F(1, 4)}`, at: 'ab' },
          { h: `= ${F(3, 4)} + ${F(2, 4)}`, at: 'three:3' }],
  ans: { h: `= ${F(5, 4)}`, at: 'five' } });

A(11, { topic: 'HEIGHTS & DISTANCES', text: 'A car is moving away from the base of a 30 m high tower. The angle of elevation of the top of the tower from the car at an instant, when the car is 10√3 m away from the base of the tower, is :',
  opts: ['30°', '45°', '90°', '60°'], ok: 3,
  fig: { at: 'tower', x: 990, y: 110, svg: `<svg width="620" height="320"><line class="d" x1="0" y1="290" x2="600" y2="290" stroke="#9fb0d6" stroke-width="4" data-at="tower"/><rect x="500" y="30" width="44" height="260" fill="rgba(255,255,255,.1)" stroke="#f4f1e8" stroke-width="4" data-at="tower"/>
    <text x="575" y="170" fill="#f4f1e8" font-family="K" font-size="34" data-at="thirty">30 m</text><rect x="40" y="258" width="70" height="30" rx="8" fill="#6cb6ff" data-at="car"/><circle cx="58" cy="290" r="9" fill="#0b1530" stroke="#6cb6ff" stroke-width="3" data-at="car"/><circle cx="94" cy="290" r="9" fill="#0b1530" stroke="#6cb6ff" stroke-width="3" data-at="car"/>
    <line class="d" x1="110" y1="290" x2="522" y2="30" stroke="#ffd23f" stroke-width="4" data-at="tan"/><text x="300" y="320" fill="#f4f1e8" font-family="K" font-size="32" text-anchor="middle" data-at="ten">10√3 m</text><text x="160" y="280" fill="#ffd23f" font-family="K" font-size="34" data-at="tan">θ</text></svg>` },
  steps: [{ h: `tan θ = ${F(30, '10√3')}`, at: 'tan', y: 470 }, { h: '= √3', at: 'equals:2' }, { h: `tan 60° = √3 ⇒ θ = ${Y('60°')}`, at: 'aur' }],
  pack: { page: 'p-42', p: 42, at: 'height' } });

A(12, { topic: 'CIRCLES', text: 'If TP and TQ are two tangents to a circle with centre O from an external point T so that ∠ POQ = 120°, then ∠ PTQ is equal to :', opts: ['60°', '70°', '80°', '90°'], ok: 0,
  fig: { at: 'angle', x: 1010, y: 110, svg: `<svg width="560" height="320"><circle class="d" cx="150" cy="160" r="110" stroke="#f4f1e8" stroke-width="4" data-at="angle"/><path class="d" d="M205 65 L150 160 L205 255" stroke="#6cb6ff" stroke-width="4" data-at="poq"/>
    <path class="d" d="M205 65 L370 160 L205 255" stroke="#ffd23f" stroke-width="4" data-at="tangent"/><text x="110" y="170" fill="#6cb6ff" font-family="K" font-size="30" data-at="one">120°</text><text x="385" y="170" fill="#ffd23f" font-family="K" font-size="34" data-at="ptq">T</text>
    <text x="205" y="52" fill="#f4f1e8" font-family="K" font-size="30" data-at="angle">P</text><text x="205" y="292" fill="#f4f1e8" font-family="K" font-size="30" data-at="angle">Q</text><text x="300" y="120" fill="#3ee07a" font-family="K" font-size="28" data-at="ninety">90°</text><text x="300" y="225" fill="#3ee07a" font-family="K" font-size="28" data-at="ninety">90°</text></svg>` },
  steps: [{ h: '∠OPT = ∠OQT = 90°', at: 'ninety', y: 470 }, { h: '∠PTQ = 180° − 120°', at: 'equals' }],
  ans: { h: '∠PTQ = 60°', at: 'sixty' }, pack: { page: 'p-48', p: 48, at: 'tangent' } });

A(13, { topic: 'CIRCLES', text: 'In the given figure, PA is a tangent from an external point P to a circle with centre O. If ∠ POB = 125°, then ∠ APO is equal to :', opts: ['25°', '65°', '90°', '35°'], ok: 3, timer: 'ab',
  paper: { src: 'assets/fig/q13.png', w: 470, x: 1180, y: 110, at: 'angle' },
  steps: [{ h: '∠AOP = 180° − 125° = 55°', at: 'toh', y: 440 }, { h: '∠OAP = 90° (tangent ⟂ radius)', at: 'tangent' }, { h: '∠APO = 180° − 90° − 55°', at: 'triangle' }],
  ans: { h: '∠APO = 35°', at: 'thirty' },
  notes: [{ h: '<b>Trap:</b> 125° ko seedha use mat karo. Pehle 55° nikaalo.', at: 'equals' }] });

A(14, { topic: 'AREAS: CIRCLES', text: 'The length of the arc of the sector of a circle with radius 21 cm and of central angle 60°, is :', opts: ['22 cm', '44 cm', '88 cm', '11 cm'], ok: 0,
  fig: { at: 'radius', x: 1240, y: 110, svg: `<svg width="320" height="300"><circle cx="150" cy="160" r="120" fill="none" stroke="rgba(255,255,255,.2)" stroke-width="3"/><path class="d" d="M150 160 L270 160 A120 120 0 0 0 210 56 Z" stroke="#f4f1e8" stroke-width="4" data-at="radius"/><path class="d" d="M270 160 A120 120 0 0 0 210 56" stroke="#ffd23f" stroke-width="9" data-at="arc"/><text x="180" y="150" fill="#6cb6ff" font-family="K" font-size="26" data-at="angle">60°</text><text x="190" y="195" fill="#f4f1e8" font-family="K" font-size="26" data-at="radius">21</text></svg>` },
  steps: [{ h: `l = ${F('θ', '360')} × 2πr`, at: 'arc', y: 440 }, { h: `= ${F(60, 360)} × 2 × ${F(22, 7)} × 21`, at: 'sixty:2' }],
  ans: { h: 'l = 22 cm', at: 'twenty:4' }, pack: { page: 'p-51', p: 51, at: 'arc' } });

A(15, { topic: 'AREAS: CIRCLES', text: 'The hour hand of a clock is 7 cm long. The angle swept by it between 7:00 a.m. and 8:10 a.m. is :', optH: 110, opts: [`(${F(35, 4)})°`, `(${F(35, 2)})°`, '35°', '70°'], ok: 2, timer: 'hour:2',
  fig: { at: 'hour', x: 1300, y: 110, svg: `<svg width="300" height="300"><circle cx="150" cy="150" r="130" fill="rgba(255,255,255,.05)" stroke="#f4f1e8" stroke-width="5"/>${Array.from({ length: 12 }, (_, i) => `<line x1="${150 + 112 * Math.sin(i * Math.PI / 6)}" y1="${150 - 112 * Math.cos(i * Math.PI / 6)}" x2="${150 + 124 * Math.sin(i * Math.PI / 6)}" y2="${150 - 124 * Math.cos(i * Math.PI / 6)}" stroke="#9fb0d6" stroke-width="4"/>`).join('')}
    <line x1="150" y1="150" x2="${150 + 80 * Math.sin(210 * Math.PI / 180)}" y2="${150 - 80 * Math.cos(210 * Math.PI / 180)}" stroke="#6cb6ff" stroke-width="8" stroke-linecap="round" data-at="seven"/><line x1="150" y1="150" x2="${150 + 80 * Math.sin(245 * Math.PI / 180)}" y2="${150 - 80 * Math.cos(245 * Math.PI / 180)}" stroke="#ffd23f" stroke-width="8" stroke-linecap="round" data-at="aath"/>
    <path class="d" d="M${150 + 60 * Math.sin(210 * Math.PI / 180)} ${150 - 60 * Math.cos(210 * Math.PI / 180)} A60 60 0 0 1 ${150 + 60 * Math.sin(245 * Math.PI / 180)} ${150 - 60 * Math.cos(245 * Math.PI / 180)}" stroke="#3ee07a" stroke-width="6" data-at="seventy:2"/></svg>` },
  steps: [{ h: 'Hour hand: 1 min = ½°', at: 'hour:2', y: 440 }, { h: '7:00 → 8:10 = 70 min', at: 'seven:2' }, { h: '70 × ½ = 35°', at: 'seventy:2', c: 'y' }],
  notes: [{ h: '<b>Trap:</b> 7 cm length ka yahan koi kaam nahi.', at: 'length' }] });

A(16, { topic: 'SURFACE AREAS', text: `The total surface area of a solid hemisphere of diameter '2<i>d</i>' is :`, opts: [`3 π d${S(2)}`, `2 π d${S(2)}`, `½ π d${S(2)}`, `¾ π d${S(2)}`], ok: 0,
  fig: { at: 'solid', x: 1260, y: 120, svg: `<svg width="340" height="220"><path class="d" d="M20 40 A150 150 0 0 0 320 40" stroke="#f4f1e8" stroke-width="5" data-at="solid"/><ellipse cx="170" cy="40" rx="150" ry="28" fill="rgba(108,182,255,.15)" stroke="#6cb6ff" stroke-width="4" data-at="hemisphere"/><line class="d" x1="170" y1="40" x2="320" y2="40" stroke="#ffd23f" stroke-width="4" data-at="radius"/><text x="230" y="30" fill="#ffd23f" font-family="K" font-size="32" data-at="radius">r = d</text></svg>` },
  steps: [{ h: 'Diameter 2d ⇒ r = d', at: 'toh', y: 380 }, { h: `TSA = 3πr${S(2)}`, at: 'total' }],
  ans: { h: `= 3πd${S(2)}`, at: 'toh:2' } });

A(17, { topic: 'STATISTICS', text: 'If the mean and mode of a data are 12 and 21 respectively, then its median is :', opts: ['6', '13.5', '15', '14'], ok: 2,
  steps: [{ h: 'Mode = 3 Median − 2 Mean', at: 'mode:2', c: 'b' }, { h: '21 = 3M − 24', at: 'twenty:2' }, { h: '3M = 45', at: 'three:3' }],
  ans: { h: 'Median = 15', at: 'm:3' }, pack: { page: 'p-59', p: 59, at: 'formula' } });

A(18, { topic: 'PROBABILITY', text: 'A die is thrown once. Probability of getting a number other than 3 is :', optH: 110, opts: [F(1, 6), F(3, 6), F(5, 6), '1'], ok: 2,
  fig: { at: 'dice', x: 960, y: 130, svg: `<svg width="640" height="110">${[1, 2, 3, 4, 5, 6].map((v, i) => `<g data-at="six"><rect x="${i * 106}" y="5" width="92" height="92" rx="16" fill="rgba(255,255,255,.08)" stroke="${v === 3 ? '#ff5a52' : '#f4f1e8'}" stroke-width="4"/><text x="${i * 106 + 46}" y="70" fill="#f4f1e8" font-family="K" font-size="50" text-anchor="middle">${v}</text></g>`).join('')}<path class="d" d="M222 15 L290 87 M290 15 L222 87" stroke="#ff5a52" stroke-width="8" data-at="chhod"/></svg>` },
  steps: [{ h: 'Total = 6, favourable = 5', at: 'five', y: 290 }],
  ans: { h: `P = ${F(5, 6)}`, at: 'probability' }, pack: { page: 'p-64', p: 64, at: 'outcomes' } });

const ARO = ['Both true, R explains A', 'Both true, R does not explain A', 'A true, R false', 'A false, R true'];
A(19, { topic: 'ASSERTION–REASON', cw: 840, text: `<b>A:</b> The probability that a leap year has 53 Mondays is ${F(2, 7)}.<br><b>R:</b> The probability that a non-leap year has 53 Mondays is ${F(5, 7)}.`, opts: ARO, optFs: 27, ok: 2, timer: 1.0,
  steps: [{ h: 'Leap year = 52 weeks + 2 days', at: 'leap', fs: 48 }, { h: `7 pairs, 2 mein Monday ⇒ ${F(2, 7)}`, at: 'saat', fs: 48 }, { h: `Non-leap = 52 weeks + 1 day ⇒ ${F(1, 7)}`, at: 'non', fs: 48 }],
  verdicts: [{ h: 'A ✓', ok: 1, at: 'sahi', x: 935, y: 520 }, { h: 'R ✗', ok: 0, at: 'galat', x: 1090, y: 520 }] });

A(20, { topic: 'ASSERTION–REASON', cw: 840, text: `<b>A:</b> The polynomial p(y) = y${S(2)} + 4y + 3 has two zeroes.<br><b>R:</b> A quadratic polynomial can have at most two zeroes.`, opts: ARO, optFs: 27, ok: 1,
  steps: [{ h: `y${S(2)} + 4y + 3 = (y + 1)(y + 3)`, at: 'equals', fs: 50 }, { h: 'Zeroes: −1, −3', at: 'zeroes' }],
  verdicts: [{ h: 'A ✓', ok: 1, at: 'sahi', x: 935, y: 300 }, { h: 'R ✓', ok: 1, at: 'sahi:2', x: 1090, y: 300 }],
  notes: [{ k: 'tip', h: '<b>Par:</b> R sach hai, lekin ye nahi batata ki <i>is</i> polynomial ke do zeroes KYUN hain.', at: 'par', x: 935, y: 400, w: 900 }] });

// ======================= SECTION B =======================
const B = (n, o) => SPECS['q' + n] = Object.assign({ n, sec: 'B', m: 2, base: 20 + (n - 21) * 2 }, o);
B(21, { topic: 'POLYNOMIALS', text: `If α, β are the zeroes of the polynomial p(x) = x${S(2)} − 3x − 1, then find the value of ${F(1, 'α')} + ${F(1, 'β')}.`,
  steps: [{ h: `α + β = ${F('−b', 'a')} = 3`, at: 'alpha:3' }, { h: `αβ = ${F('c', 'a')} = −1`, at: 'alpha:4', mark: '+1', markAt: 'minus:4+0.5' },
          { h: `${F(1, 'α')} + ${F(1, 'β')} = ${F('α + β', 'αβ')}`, at: 'alpha:5' }, { h: `= ${F(3, '−1')} = −3`, at: 'three:3', mark: '+1', markAt: 'three:4' }],
  notes: [{ h: '<b>Trap:</b> −b/a ka minus mat bhoolna.', at: 'minus:7' }], pack: { page: 'p-10', p: 10, at: 'pehle' } });
B(22, { topic: 'TRIANGLES', or: 'OR · (A)', pages: ['option:2'], text: 'In Δ ABC, DE ∥ BC. If AD = x, DB = x − 2, AE = x + 2 and EC = x − 1, then find the value of x.',
  text2: 'In the figure, Δ ABC ~ Δ XYZ. Find the values of x and y.',
  paper: [{ src: 'assets/fig/q22b.png', w: 820, x: 60, y: 330, at: 'triangle', pg: 1 }],
  fig: [{ at: 'de', x: 160, y: 360, pg: 0, svg: `<svg width="560" height="400"><path class="d" d="M280 20 L40 380 L520 380 Z" stroke="#f4f1e8" stroke-width="5" data-at="de"/><line class="d" x1="160" y1="200" x2="400" y2="200" stroke="#ffd23f" stroke-width="5" data-at="parallel"/>
    <text x="272" y="14" fill="#f4f1e8" font-family="K" font-size="34">A</text><text x="120" y="205" fill="#ffd23f" font-family="K" font-size="34">D</text><text x="415" y="205" fill="#ffd23f" font-family="K" font-size="34">E</text><text x="10" y="398" fill="#f4f1e8" font-family="K" font-size="34">B</text><text x="528" y="398" fill="#f4f1e8" font-family="K" font-size="34">C</text>
    <text x="180" y="110" fill="#6cb6ff" font-family="K" font-size="30" data-at="ad">x</text><text x="40" y="300" fill="#6cb6ff" font-family="K" font-size="30" data-at="ad">x − 2</text><text x="345" y="110" fill="#6cb6ff" font-family="K" font-size="30" data-at="ad">x + 2</text><text x="465" y="300" fill="#6cb6ff" font-family="K" font-size="30" data-at="ad">x − 1</text></svg>` }],
  steps: [{ h: `${F('AD', 'DB')} = ${F('AE', 'EC')}  (BPT)`, at: 'ad', mark: '+½' }, { h: `${F('x', 'x − 2')} = ${F('x + 2', 'x − 1')}`, at: 'x' },
          { h: 'x(x − 1) = (x + 2)(x − 2)', at: 'cross' }, { h: `x${S(2)} − x = x${S(2)} − 4`, at: 'x:5', mark: '+1' },
          { pg: 1, h: `${F('BC', 'YZ')} = ${F(6, '7.2')} = ${F(5, 6)}`, at: 'bc:2' }, { pg: 1, h: `${F(4, 'x')} = ${F(5, 6)} ⇒ x = 4.8 cm`, at: 'toh:3' }, { pg: 1, h: `${F('y', 6)} = ${F(5, 6)} ⇒ y = 5 cm`, at: 'aur' }],
  ans: [{ h: 'x = 4', at: 'x:9', pg: 0 }, { h: 'x = 4.8 cm, y = 5 cm', at: 'y:2', pg: 1 }], pack: { page: 'p-27', p: 27, at: 'basic' } });
B(23, { topic: 'COORDINATE GEOMETRY', timer: 'centre:2', text: 'The coordinates of the centre of a circle are (x − 7, 2x). Find the value(s) of x, if the circle passes through the point (− 9, 11) and has radius 5√2 units.',
  steps: [{ h: 'Distance (centre, point) = radius', at: 'distance', fs: 48 }, { h: `(x − 7 + 9)${S(2)} + (2x − 11)${S(2)} = (5√2)${S(2)}`, at: 'distance:2', mark: '+½' },
          { h: `(x + 2)${S(2)} + (2x − 11)${S(2)} = 50`, at: 'x:3' }, { h: `5x${S(2)} − 40x + 75 = 0`, at: 'five:2' }, { h: `x${S(2)} − 8x + 15 = 0`, at: 'x:7', mark: '+1' },
          { h: '(x − 3)(x − 5) = 0', at: 'factor' }],
  ans: { h: 'x = 3 or x = 5', at: 'x:9' }, notes: [{ h: '<b>Dono answers likho!</b> Ek likha toh ½ mark gaya.', at: 'dono' }], pack: { page: 'p-32', p: 32, at: 'distance:2' } });
B(24, { topic: 'TRIGONOMETRY', or: 'OR · (A)', pages: ['option:2'], text: `If tan θ = ${F(24, 7)}, then find the value of sin θ + cos θ.`,
  text2: `If cot θ = ${F(7, 8)}, then find the value of ${F('(1 + sin θ)(1 − sin θ)', '(1 + cos θ)(1 − cos θ)')}.`,
  fig: [{ at: 'hypotenuse', x: 140, y: 360, pg: 0, svg: `<svg width="560" height="340"><path class="d" d="M20 300 L500 300 L500 20 Z" stroke="#f4f1e8" stroke-width="5" data-at="hypotenuse"/><path d="M470 300 L470 270 L500 270" fill="none" stroke="#9fb0d6" stroke-width="3"/>
    <text x="515" y="170" fill="#6cb6ff" font-family="K" font-size="40">24</text><text x="250" y="338" fill="#6cb6ff" font-family="K" font-size="40">7</text><text x="210" y="140" fill="#ffd23f" font-family="K" font-size="44" data-at="twenty:4">25</text><text x="70" y="290" fill="#f4f1e8" font-family="K" font-size="34">θ</text></svg>` }],
  steps: [{ h: `Hyp = √(24${S(2)} + 7${S(2)}) = 25`, at: 'hypotenuse', mark: '+½' }, { h: `sin θ = ${F(24, 25)}, cos θ = ${F(7, 25)}`, at: 'sin', mark: '+1' },
          { pg: 1, h: `${F(`1 − sin${S(2)}θ`, `1 − cos${S(2)}θ`)}`, at: 'upar' }, { pg: 1, h: `= ${F(`cos${S(2)}θ`, `sin${S(2)}θ`)} = cot${S(2)}θ`, at: 'neeche' }],
  ans: [{ h: `sin θ + cos θ = ${F(31, 25)}`, at: 'thirty', pg: 0 }, { h: `= ${F(49, 64)}`, at: 'forty', pg: 1 }],
  notes: [{ k: 'tip', pg: 1, h: '<b>Shortcut:</b> (a + b)(a − b) = a² − b². Values nikaalne ki zarurat hi nahi!', at: 'values', x: 60, y: 480 }] });
B(25, { topic: 'CIRCLES', text: 'Two concentric circles are of radii 5 cm and 4 cm. Find the length of the chord of the larger circle which touches the smaller circle.',
  fig: { at: 'concentric', x: 230, y: 420, s: .92, svg: `<svg width="420" height="420"><circle class="d" cx="200" cy="200" r="190" stroke="#f4f1e8" stroke-width="4" data-at="concentric"/><circle class="d" cx="200" cy="200" r="152" stroke="#6cb6ff" stroke-width="4" data-at="circles"/>
    <line class="d" x1="86" y1="352" x2="314" y2="352" stroke="#ffd23f" stroke-width="6" data-at="chord"/><line class="d" x1="200" y1="200" x2="200" y2="352" stroke="#6cb6ff" stroke-width="4" data-at="radius:2"/><path d="M200 334 L218 334 L218 352" fill="none" stroke="#3ee07a" stroke-width="4" data-at="perpendicular"/>
    <line class="d" x1="200" y1="200" x2="314" y2="352" stroke="#f4f1e8" stroke-width="4" data-at="half"/><text x="170" y="285" fill="#6cb6ff" font-family="K" font-size="30" data-at="radius:2">4</text><text x="265" y="265" fill="#f4f1e8" font-family="K" font-size="30" data-at="half">5</text><text x="250" y="392" fill="#ffd23f" font-family="K" font-size="30" data-at="three">3</text><circle cx="200" cy="200" r="6" fill="#fff"/></svg>` },
  steps: [{ h: 'Radius ⟂ chord ⇒ chord bisect hoti hai', at: 'point', mark: '+½', fs: 48 }, { h: `Half chord = √(5${S(2)} − 4${S(2)}) = 3 cm`, at: 'half', mark: '+1' }],
  ans: { h: 'Chord = 2 × 3 = 6 cm', at: 'chord:5' }, pack: { page: 'p-48', p: 48, at: 'concentric' } });

// ======================= SECTION C =======================
const C = (n, o) => SPECS['q' + n] = Object.assign({ n, sec: 'C', m: 3, base: 30 + (n - 26) * 3 }, o);
C(26, { topic: 'REAL NUMBERS', text: 'Prove that √3 is an irrational number.', gap: 18,
  steps: [{ h: `Maan lo √3 rational: √3 = ${F('a', 'b')}`, at: 'maan', fs: 48 }, { h: 'a, b co-prime, b ≠ 0', at: 'jahan', mark: '+½', fs: 48 },
          { h: `3b${S(2)} = a${S(2)} ⇒ 3 | a${S(2)} ⇒ 3 | a`, at: 'three:4', mark: '+1', markAt: 'karega', fs: 48 }, { h: `a = 3c ⇒ 3b${S(2)} = 9c${S(2)} ⇒ b${S(2)} = 3c${S(2)}`, at: 'equals:3', fs: 48 },
          { h: '⇒ 3 | b', at: 'matlab', mark: '+1', fs: 48 }, { h: '3 divides a & b ⇒ contradiction!', at: 'ab', c: 'y', fs: 48 }],
  ans: { h: '∴ √3 is irrational', at: 'toh:4' }, notes: [{ h: '<b>Co-prime likhna mat bhoolna</b> — conclusion ka mark isi pe tika hai.', at: 'co:3' }],
  pack: { page: 'p-07', p: 7, at: 'maan' } });
C(27, { topic: 'COORDINATE GEOMETRY', text: 'Find the ratio in which the x-axis divides the line segment joining the points (− 6, 5) and (− 4, − 1). Also, find the point of intersection.',
  steps: [{ h: 'Ratio k : 1, point on x-axis ⇒ y = 0', at: 'ratio:2', mark: '+½', fs: 48 }, { h: `${F('k(−1) + 1(5)', 'k + 1')} = 0`, at: 'toh' },
          { h: '−k + 5 = 0 ⇒ k = 5 ⇒ 5 : 1', at: 'k:4', mark: '+1' }, { h: `x = ${F('5(−4) + 1(−6)', '6')}`, at: 'x:3' }, { h: `= ${F('−26', 6)} = ${F('−13', 3)}`, at: 'minus:7', mark: '+1', markAt: 'thirteen' }],
  ans: { h: `5 : 1,  (${F('−13', 3)}, 0)`, at: 'point:2' }, pack: { page: 'p-35', p: 35, at: 'ratio:2' } });
C(28, { topic: 'TRIGONOMETRY', or: 'OR · (A)', pages: ['option:2'], text: `If x = h + a cos θ, y = k + b sin θ, then prove that (${F('x − h', 'a')})${S(2)} + (${F('y − k', 'b')})${S(2)} = 1.`,
  text2: `Prove that : ${F('tan A', '1 + sec A')} − ${F('tan A', '1 − sec A')} = 2 cosec A`,
  steps: [{ h: `cos θ = ${F('x − h', 'a')},  sin θ = ${F('y − k', 'b')}`, at: 'cos', mark: '+1', markAt: 'b' }, { h: `cos${S(2)}θ + sin${S(2)}θ = 1`, at: 'cos:2', mark: '+1' },
          { h: `⇒ (${F('x − h', 'a')})${S(2)} + (${F('y − k', 'b')})${S(2)} = 1`, at: 'toh', mark: '+1' },
          { pg: 1, h: `LHS = ${F('tan A [(1 − sec A) − (1 + sec A)]', `1 − sec${S(2)}A`)}`, at: 'tan', fs: 46 }, { pg: 1, h: `= ${F('tan A (−2 sec A)', `−tan${S(2)}A`)}`, at: 'upar' },
          { pg: 1, h: `= ${F('2 sec A', 'tan A')} = 2 × ${F(1, 'cos A')} × ${F('cos A', 'sin A')}`, at: 'two:2', fs: 48 }],
  ans: [{ h: 'Proved ✓', at: 'proved', pg: 0 }, { h: `= ${F(2, 'sin A')} = 2 cosec A ✓`, at: 'cosec', pg: 1 }],
  notes: [{ pg: 1, h: `<b>Trap:</b> 1 − sec²A = −tan²A. Ye minus sign sabse zyada chhoot-ta hai!`, at: 'ye' }] });
C(29, { topic: 'CIRCLES', or: 'OR · (A)', pages: ['option:2'], text: 'In the given figure, Δ ABC is a right triangle in which ∠B = 90°, AB = 4 cm and BC = 3 cm. Find the radius of the circle inscribed in the triangle ABC.',
  text2: 'A circle touches the side QR of Δ PQR at S and extended sides PQ and PR at M and N. Prove that PM = ½ (PQ + QR + PR).',
  paper: [{ src: 'assets/fig/q29a.png', w: 300, x: 300, y: 470, at: 'right', pg: 0 }, { src: 'assets/fig/q29b.png', w: 300, x: 300, y: 420, at: 'external', pg: 1 }],
  steps: [{ h: `AC = √(4${S(2)} + 3${S(2)}) = 5 cm`, at: 'toh', mark: '+½' }, { h: 'ar(ABC) = ½ r (AB + BC + CA)', at: 'incentre' },
          { h: '½ r (3 + 4 + 5) = ½ × 3 × 4', at: 'half', mark: '+1' }, { h: '6r = 6', at: 'six' },
          { pg: 1, h: 'PM = PN, QM = QS, RN = RS', at: 'pm', mark: '+1' }, { pg: 1, h: 'Perimeter = PQ + QS + SR + PR', at: 'perimeter', fs: 50 }, { pg: 1, h: '= PQ + QM + RN + PR', at: 'ye' }, { pg: 1, h: '= PM + PN = 2 PM', at: 'yaani' }],
  ans: [{ h: 'r = 1 cm', at: 'r:3', pg: 0 }, { h: 'PM = ½ (PQ + QR + PR) ✓', at: 'pm:4', pg: 1 }] });
C(30, { topic: 'SURFACE AREAS & VOLUMES', timer: 'radius', text: `A solid is in the form of a cylinder with hemispherical ends. The total height of the solid is 20 cm and the diameter of the cylinder is 7 cm. Find the total volume of the solid. (Use π = ${F(22, 7)})`,
  fig: { at: 'cylinder', x: 200, y: 600, svg: `<svg width="560" height="220"><path class="d" d="M110 30 L450 30 A80 80 0 0 1 450 190 L110 190 A80 80 0 0 1 110 30 Z" stroke="#f4f1e8" stroke-width="5" data-at="cylinder"/><line x1="110" y1="30" x2="110" y2="190" stroke="#6cb6ff" stroke-width="3" stroke-dasharray="8 6" data-at="hemisphere"/><line x1="450" y1="30" x2="450" y2="190" stroke="#6cb6ff" stroke-width="3" stroke-dasharray="8 6" data-at="hemisphere"/>
    <text x="280" y="20" fill="#ffd23f" font-family="K" font-size="30" text-anchor="middle" data-at="total">20 cm (total)</text><text x="280" y="122" fill="#3ee07a" font-family="K" font-size="30" text-anchor="middle" data-at="thirteen">h = 13</text><text x="485" y="118" fill="#6cb6ff" font-family="K" font-size="26" data-at="radius">r = 3.5</text></svg>` },
  steps: [{ h: 'r = 3.5 cm, h = 20 − 7 = 13 cm', at: 'radius', mark: '+1', markAt: 'thirteen' }, { h: `V = πr${S(2)}h + 2 × ${F(2, 3)}πr${S(3)}`, at: 'volume' },
          { h: `= ${F(22, 7)} × 12.25 × (13 + ${F(14, 3)})`, at: 'pi:3', mark: '+1' }],
  ans: { h: `V ≈ 680.17 cm${S(3)}`, at: 'six' }, notes: [{ h: '<b>Trap:</b> total height mein dono hemisphere ki radius shamil hai. 20 ko seedha h mat lo.', at: 'total:2', x: 935, y: 580, w: 680 }],
  pack: { page: 'p-56', p: 56, at: 'volume' } });
C(31, { topic: 'PROBABILITY', text: 'Two dice of different colours are thrown at the same time. Write down all the possible outcomes. What is the probability that (i) same number appears on both the dice? (ii) different number appears on both the dice?',
  fig: { at: 'total', x: 960, y: 120, svg: `<svg width="360" height="360">${Array.from({ length: 36 }, (_, k) => { const i = k % 6, j = (k / 6) | 0; return `<g data-at="${i === j ? 'diagonal' : 'total'}"><rect x="${i * 58 + 4}" y="${j * 58 + 4}" width="52" height="52" rx="10" fill="${i === j ? 'rgba(255,210,63,.35)' : 'rgba(255,255,255,.07)'}" stroke="${i === j ? '#ffd23f' : 'rgba(255,255,255,.25)'}" stroke-width="2"/><text x="${i * 58 + 30}" y="${j * 58 + 38}" fill="#f4f1e8" font-family="K" font-size="19" text-anchor="middle">${j + 1},${i + 1}</text></g>` }).join('')}</svg>` },
  steps: [{ h: 'Total outcomes = 36', at: 'total', mark: '+1', y: 520 }, { h: `Same: 6 ⇒ ${F(6, 36)} = ${F(1, 6)}`, at: 'six', mark: '+1' }, { h: `Different: 1 − ${F(1, 6)} = ${F(5, 6)}`, at: 'different', mark: '+1' }],
  pack: { page: 'p-64', p: 64, at: 'total' } });

// ======================= SECTION D =======================
const D = (n, o) => SPECS['q' + n] = Object.assign({ n, sec: 'D', m: 5, base: 48 + (n - 32) * 5 }, o);
const GX = x => 36 * (x + 4) + 20, GY = y => 20 + 36 * (7 - y);
D(32, { topic: 'LINEAR EQUATIONS', text: 'Determine graphically, the coordinates of vertices of a triangle whose equations are 2x − 3y + 6 = 0; 2x + 3y − 18 = 0 and x = 0. Also, find the area of this triangle.', gap: 16,
  fig: { at: 'graph', x: 140, y: 440, svg: `<svg width="560" height="340">${Array.from({ length: 15 }, (_, i) => `<line x1="${20 + 36 * i}" y1="20" x2="${20 + 36 * i}" y2="308" stroke="rgba(255,255,255,.08)"/>`).join('')}${Array.from({ length: 9 }, (_, j) => `<line x1="20" y1="${20 + 36 * j}" x2="524" y2="${20 + 36 * j}" stroke="rgba(255,255,255,.08)"/>`).join('')}
    <line x1="20" y1="${GY(0)}" x2="524" y2="${GY(0)}" stroke="#9fb0d6" stroke-width="3"/><line x1="${GX(0)}" y1="20" x2="${GX(0)}" y2="308" stroke="#9fb0d6" stroke-width="3"/><line x1="${GX(0)}" y1="20" x2="${GX(0)}" y2="308" stroke="#3ee07a" stroke-width="6" data-at="teesri"/>
    <polygon points="${GX(0)},${GY(2)} ${GX(0)},${GY(6)} ${GX(3)},${GY(4)}" fill="rgba(255,210,63,.35)" stroke="#ffd23f" stroke-width="3" data-at="triangle"/>
    <line class="d" x1="${GX(-4)}" y1="${GY(-2 / 3)}" x2="${GX(7.5)}" y2="${GY(7)}" stroke="#6cb6ff" stroke-width="5" data-at="points:1+1.5"/><line class="d" x1="${GX(-0.5)}" y1="${GY(6.333)}" x2="${GX(10)}" y2="${GY(-0.667)}" stroke="#ff8a3d" stroke-width="5" data-at="points:2+1.5"/>
    ${[[0, 2, 'zero:2'], [-3, 0, 'minus:2'], [3, 4, 'three:3']].map(([x, y, c]) => `<circle cx="${GX(x)}" cy="${GY(y)}" r="9" fill="#6cb6ff" data-at="${c}"/>`).join('')}${[[0, 6, 'zero:5'], [9, 0, 'nine'], [3, 4, 'three:5']].map(([x, y, c]) => `<circle cx="${GX(x)}" cy="${GY(y)}" r="9" fill="#ff8a3d" data-at="${c}"/>`).join('')}
    <text x="${GX(3) + 12}" y="${GY(4) - 10}" fill="#ffd23f" font-family="K" font-size="26" data-at="dono">(3, 4)</text></svg>` },
  steps: [{ h: 'Line 1: (0, 2), (−3, 0), (3, 4)', at: 'points', mark: '+1', c: 'b', fs: 46 }, { h: 'Line 2: (0, 6), (9, 0), (3, 4)', at: 'points:2', mark: '+1', fs: 46 },
          { h: 'Lines milti hain (3, 4) pe', at: 'dono', mark: '+1½', fs: 46 }, { h: 'Vertices: (0, 2), (0, 6), (3, 4)', at: 'vertices', mark: '+½', fs: 46 },
          { h: 'Area = ½ × base × height = ½ × 4 × 3', at: 'area', fs: 44 }],
  ans: { h: 'Area = 6 sq units', at: 'six:4' } });
D(33, { topic: 'QUADRATIC EQUATIONS', or: 'OR · (A)', pages: ['option:2'], text: 'A faster train takes one hour less than a slower train for a journey of 200 km. If the speed of the slower train is 10 km/hr less than that of the faster train, find the speeds of the two trains.',
  text2: `The sum of the areas of two squares is 640 m${S(2)}. If the difference in their perimeters is 64 m, find the sides of the two squares.`,
  steps: [{ h: 'Faster = x, slower = x − 10 (km/h)', at: 'tez', mark: '+1', fs: 48 }, { h: `${F(200, 'x − 10')} − ${F(200, 'x')} = 1`, at: 'do:2', mark: '+1' },
          { h: `x${S(2)} − 10x − 2000 = 0`, at: 'x:5', mark: '+1' }, { h: '(x − 50)(x + 40) = 0', at: 'x:7' }, { h: 'x ≠ −40 (speed negative nahi)', at: 'speed:2', mark: '+1½', fs: 48 },
          { pg: 1, h: `a${S(2)} + b${S(2)} = 640`, at: 'a:3' }, { pg: 1, h: '4a − 4b = 64 ⇒ a = b + 16', at: 'toh:2' }, { pg: 1, h: `b${S(2)} + 16b − 192 = 0`, at: 'substitute' },
          { pg: 1, h: '(b + 24)(b − 8) = 0 ⇒ b = 8', at: 'twenty-0.4' }],
  ans: [{ h: 'Faster 50 km/h, slower 40 km/h', at: 'tez:2', pg: 0 }, { h: 'Sides: 24 m and 8 m', at: 'sides:2', pg: 1 }], pack: { page: 'p-20', p: 20, at: 'tez' } });
D(34, { topic: 'TRIANGLES', or: 'OR · (A)', pages: ['option:2'], text: 'State and prove Basic Proportionality Theorem.',
  text2: 'In the given figure, CM and RN are respectively the medians of Δ ABC and Δ PQR. If Δ ABC ~ Δ PQR, then prove that : (i) Δ AMC ~ Δ PNR (ii) Δ CMB ~ Δ RNQ', gap: 16,
  fig: [{ at: 'agar', x: 150, y: 330, pg: 0, svg: `<svg width="600" height="430"><path class="d" d="M300 20 L40 410 L560 410 Z" stroke="#f4f1e8" stroke-width="5" data-at="agar"/><line class="d" x1="170" y1="215" x2="430" y2="215" stroke="#ffd23f" stroke-width="5" data-at="parallel"/>
    <line class="d" x1="40" y1="410" x2="430" y2="215" stroke="#6cb6ff" stroke-width="3" data-at="be"/><line class="d" x1="560" y1="410" x2="170" y2="215" stroke="#6cb6ff" stroke-width="3" data-at="cd"/>
    <line class="d" x1="430" y1="215" x2="262" y2="77" stroke="#3ee07a" stroke-width="3" data-at="en"/><line class="d" x1="170" y1="215" x2="338" y2="77" stroke="#3ee07a" stroke-width="3" data-at="dm"/>
    <text x="292" y="14" fill="#f4f1e8" font-family="K" font-size="30">A</text><text x="135" y="220" fill="#ffd23f" font-family="K" font-size="30">D</text><text x="440" y="220" fill="#ffd23f" font-family="K" font-size="30">E</text><text x="10" y="425" fill="#f4f1e8" font-family="K" font-size="30">B</text><text x="568" y="425" fill="#f4f1e8" font-family="K" font-size="30">C</text></svg>` }],
  paper: [{ src: 'assets/fig/q34b.png', w: 560, x: 160, y: 500, at: 'triangle:3', pg: 1 }],
  steps: [{ h: `DE ∥ BC ⇒ ${F('AD', 'DB')} = ${F('AE', 'EC')}`, at: 'agar', mark: '+1', fs: 46 }, { h: 'Join BE, CD; EN ⟂ AB, DM ⟂ AC', at: 'construction', mark: '+1', fs: 44 },
          { h: `${F('ar(ADE)', 'ar(BDE)')} = ${F('AD', 'DB')}`, at: 'area', fs: 46 }, { h: `${F('ar(ADE)', 'ar(DEC)')} = ${F('AE', 'EC')}`, at: 'area:3', mark: '+1', fs: 46 },
          { h: 'ar(BDE) = ar(DEC) (same base DE, same ∥s)', at: 'triangle:2', mark: '+1', fs: 40 },
          { pg: 1, h: `∠A = ∠P, ∠B = ∠Q, ${F('AB', 'PQ')} = ${F('AC', 'PR')} = ${F('BC', 'QR')}`, at: 'angle', mark: '+1', fs: 40 }, { pg: 1, h: 'AM = ½ AB, PN = ½ PQ', at: 'am', fs: 44 },
          { pg: 1, h: `${F('AM', 'PN')} = ${F('AC', 'PR')}, ∠A = ∠P ⇒ ΔAMC ~ ΔPNR`, at: 'am:2', mark: '+2', fs: 40 }, { pg: 1, h: `${F('BM', 'QN')} = ${F('BC', 'QR')}, ∠B = ∠Q ⇒ ΔCMB ~ ΔRNQ`, at: 'bm', mark: '+2', fs: 40 }],
  ans: [{ h: `∴ ${F('AD', 'DB')} = ${F('AE', 'EC')} ✓`, at: 'isliye', pg: 0 }, { h: 'Proved (SAS) ✓', at: 'sas:2', pg: 1 }], pack: { page: 'p-27', p: 27, at: 'construction' } });
D(35, { topic: 'STATISTICS', text: 'The mean of the following frequency distribution is 35. Find the values of x and y, if the sum of frequencies is 25.', gap: 18,
  paper: { src: 'assets/fig/q35.png', w: 380, x: 260, y: 400, at: 'mean', r: 0 },
  steps: [{ h: '1 + x + 5 + 7 + y + 3 + 1 = 25', at: 'one', fs: 48 }, { h: '⇒ x + y = 8', at: 'toh', mark: '+1' }, { h: 'Class marks: 5, 15, 25, …, 65', at: 'class', fs: 48 },
          { h: 'Σfx = 605 + 15x + 45y', at: 'sigma', mark: '+2' }, { h: 'Σfx = 35 × 25 = 875', at: 'sigma:2' }, { h: 'x + 3y = 18', at: 'x:6', mark: '+1' }],
  ans: { h: 'y = 5, x = 3', at: 'y:5' }, pack: { page: 'p-59', p: 59, at: 'pehle' } });

// ======================= SECTION E =======================
const E = (n, o) => SPECS['q' + n] = Object.assign({ n, sec: 'E', m: 4, base: 68 + (n - 36) * 4 }, o);
E(36, { topic: 'AP · CASE STUDY', hero: { img: 'assets/hf/h5.jpg', title: 'Potato Race' }, text: 'Bucket 5 m from the first potato, other potatoes 3 m apart in a line, 10 potatoes. A competitor brings each potato back to the bucket.<br><b>(i)</b> 1st potato distance? <b>(ii)</b> 2nd? <b>(iii)(a)</b> Total distance? <b>OR (iii)(b)</b> Time at 5 m/s?', gap: 14,
  paper: { src: 'assets/fig/q36.png', w: 820, x: 60, y: 610, at: 'pehla', r: 0 },
  steps: [{ h: '(i) 2 × 5 = 10 m', at: 'pehla:2', mark: '+1' }, { h: '(ii) 2 × 8 = 16 m', at: 'doosra', mark: '+1' }, { h: 'AP: 10, 16, 22, …  d = 6', at: 'ap', c: 'b' },
          { h: `S<sub>10</sub> = ${F(10, 2)} [2(10) + 9(6)]`, at: 's' }, { h: '= 5 × 74 = 370 m', at: 'five:4', mark: '+2' }, { h: `(iii)(b) t = ${F(370, 5)} = 74 s`, at: 'speed' }],
  ans: { h: '370 m · 74 s', at: 'seventy:3' } });
E(37, { topic: 'TRIGONOMETRY · CASE STUDY', hero: { img: 'assets/hf/h6.jpg', title: 'Radio Tower' }, text: 'Tower PA has sections A and B. Wires from point O; PO = 6 m. Angle of elevation of B from O is 30°, of A is 60°.<br><b>(i)</b> OB? <b>(ii)</b> OA? <b>(iii)(a)</b> AB? <b>OR (iii)(b)</b> area of ΔOPB?', gap: 16,
  paper: { src: 'assets/fig/q37.png', w: 360, x: 260, y: 560, at: 'tower', r: 0 },
  steps: [{ h: '(i) OB = 6 / cos 30° = 4√3 m', at: 'ob', mark: '+1' }, { h: '(ii) OA = 6 / cos 60° = 12 m', at: 'oa', mark: '+1' }, { h: 'PA = 6√3, PB = 2√3', at: 'pa:2' },
          { h: '(iii)(a) AB = 6√3 − 2√3 = 4√3 m', at: 'toh', mark: '+2', fs: 48 }, { h: `(iii)(b) ar(OPB) = ½ × 6 × 2√3 = 6√3 m${S(2)}`, at: 'triangle', fs: 44, c: 'y' }],
  pack: { page: 'p-42', p: 42, at: 'ob' } });
E(38, { topic: 'CIRCLES · CASE STUDY', hero: { img: 'assets/hf/h7.jpg', title: 'Silver Brooch' }, text: 'A brooch: silver wire circle of diameter 35 cm, plus 5 diameters dividing it into 10 equal sectors.<br><b>(i)</b> Radius? <b>(ii)</b> Circumference? <b>(iii)(a)</b> Total wire? <b>OR (iii)(b)</b> Area of each sector?', gap: 16,
  fig: { at: 'circle', x: 260, y: 520, svg: `<svg width="400" height="400"><circle class="d" cx="200" cy="200" r="180" stroke="#f4f1e8" stroke-width="5" data-at="circle"/>${[0, 1, 2, 3, 4].map(i => { const a = i * Math.PI / 5; return `<line class="d" x1="${200 - 180 * Math.cos(a)}" y1="${200 - 180 * Math.sin(a)}" x2="${200 + 180 * Math.cos(a)}" y2="${200 + 180 * Math.sin(a)}" stroke="#6cb6ff" stroke-width="4" data-at="paanch"/>` }).join('')}<path d="M200 200 L380 200 A180 180 0 0 0 345.6 94.2 Z" fill="rgba(255,210,63,.35)" data-at="sector"/></svg>` },
  steps: [{ h: '(i) r = 35/2 = 17.5 cm', at: 'radius', mark: '+1' }, { h: '(ii) C = π × 35 = 110 cm', at: 'circumference', mark: '+1' }, { h: '(iii)(a) Wire = 110 + 5 × 35 = 285 cm', at: 'wire', mark: '+2', fs: 48 },
          { h: `(iii)(b) Sector = ${F(1, 10)} × ${F(22, 7)} × 17.5${S(2)}`, at: 'sector', fs: 46 }],
  ans: { h: `= 96.25 cm${S(2)}`, at: 'chhiyaanve' }, pack: { page: 'p-51', p: 51, at: 'circumference' } });

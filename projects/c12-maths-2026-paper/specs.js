// Class 12 Maths 2026 (65/1/1) scene specs. Cues: "word", "word:n" (nth time spoken), "word:n+0.3", or seconds.
const F = (a, b) => `<span class="fr"><span>${a}</span><i>${b}</i></span>`;
const S = x => `<sup>${x}</sup>`;
const RT = x => `√<span style="text-decoration:overline">${x}</span>`;
const Y = x => `<span style="color:var(--y)">${x}</span>`;
const G = x => `<span style="color:var(--gn)">${x}</span>`;
const R_ = x => `<span style="color:var(--rd)">${x}</span>`;
const INV = x => `${x}${S('−1')}`;
const V = x => `${x}&#8407;`;
const INT = (a, b) => `∫<span style="display:inline-flex;flex-direction:column;font-size:.5em;vertical-align:middle;line-height:1.1;margin-left:-2px"><span>${b}</span><span>${a}</span></span>`;
const MX = (rows, det) => `<span class="mx${det ? ' det' : ''}" style="grid-template-columns:repeat(${rows[0].length},auto)">${rows.flat().map(v => `<span>${v}</span>`).join('')}</span>`;
const SPECS = {};
const A = (n, o) => SPECS['q' + n] = Object.assign({ n, sec: 'A', m: 1, base: n - 1 }, o);
const B = (n, o) => SPECS['q' + n] = Object.assign({ n, sec: 'B', m: 2, base: 20 + (n - 21) * 2 }, o);
const C = (n, o) => SPECS['q' + n] = Object.assign({ n, sec: 'C', m: 3, base: 30 + (n - 26) * 3 }, o);
const D = (n, o) => SPECS['q' + n] = Object.assign({ n, sec: 'D', m: 5, base: 48 + (n - 32) * 5 }, o);
const E = (n, o) => SPECS['q' + n] = Object.assign({ n, sec: 'E', m: 4, base: 68 + (n - 36) * 4 }, o);
const PK = (p, at) => ({ page: 'p-' + String(p).padStart(3, '0'), p, at });

// ======================= SECTION A =======================
A(1, { topic: 'INVERSE TRIG', text: `If 2 cos${S('−1')}x = y, then :`, opts: ['0 ≤ y ≤ π', '−π ≤ y ≤ π', '0 ≤ y ≤ 2π', '−π ≤ y ≤ 0'], ok: 2,
  steps: [{ h: `cos${S('−1')}x ∈ [0, π]`, at: 'principal' }, { h: `× 2 ⇒ y = 2cos${S('−1')}x`, at: 'multiply', c: 'b' }, { h: `0 ≤ y ≤ ${Y('2π')}`, at: 'zero:2' }],
  notes: [{ k: 'tip', h: '<b>Range bhi double:</b> poore cos⁻¹ ko 2 se multiply kiya hai.', at: 'double' }], pack: PK(92, 'double') });

A(2, { topic: 'MATRICES', text: 'Which of the following <b>cannot</b> be the order of a row-matrix ?', opts: ['2 × 1', '1 × 2', '1 × 1', '1 × n'], ok: 0,
  steps: [{ h: `Row matrix ⇒ sirf ${Y('1 row')}`, at: 'matlab' }, { h: 'Order = 1 × n', at: 'iska' }, { h: `2 × 1 ⇒ ${R_('2 rows')} ⇒ column`, at: 'two:2' }],
  ans: { h: '2 × 1 ✗ row matrix', at: 'column' } });

A(3, { topic: 'TRANSPOSE', text: `Which properties are true ?<br>(i) (A+B)′ = A′+B′ &nbsp;(ii) (A−B)′ = B′−A′<br>(iii) (AB)′ = A′B′ &nbsp;(iv) (kAB)′ = kB′A′`, opts: ['(i) only', '(i), (ii) and (iii)', '(i) and (ii)', '(i) and (iv)'], ok: 3, optH: 84,
  steps: [{ h: `(A+B)′ = A′ + B′ ${G('✓ (i)')}`, at: 'sum' }, { h: `(AB)′ = ${Y('B′A′')} — order ulta`, at: 'product' }, { h: `(kAB)′ = kB′A′ ${G('✓ (iv)')}`, at: 'chauthi' }],
  notes: [{ h: '<b>Trap:</b> (AB)′ ≠ A′B′ — order reverse hota hai.', at: 'common' }] });

A(4, { topic: 'DETERMINANTS', text: `Δ₁ = ${MX([[1,0,0],[0,2,0],[0,0,3]],1)} and Δ₂ = ${MX([[0,2,0],[1,0,0],[0,0,6]],1)}, then :`, opts: ['Δ₁ = 2Δ₂', 'Δ₂ = −2Δ₁', 'Δ₁ = Δ₂', 'Δ₂ = −Δ₁'], ok: 1, hl: 150,
  steps: [{ h: 'Δ₁ = diagonal ⇒ 1 × 2 × 3 = 6', at: 'diagonal' }, { h: 'Δ₂ = −2 × (1·6 − 0) = −12', at: 'expand' }, { h: `−12 = ${Y('−2 × 6')}`, at: 'minus:3' }],
  ans: { h: 'Δ₂ = −2Δ₁', at: 'answer' }, pack: PK(93, 'expand') });

A(5, { topic: 'DETERMINANTS', text: `One value of x for which ${MX([['cos x','sin x'],['−cos x','sin x']],1)} = 1 is :`, opts: ['0', 'π/4', 'π/3', 'π/2'], ok: 1, hl: 110,
  steps: [{ h: 'cos x sin x − (−cos x sin x)', at: 'expand' }, { h: `= 2 sin x cos x = ${Y('sin 2x')}`, at: 'yaani' }, { h: 'sin 2x = 1 ⇒ 2x = π/2', at: 'one:2' }, { h: `x = ${Y('π/4')}`, at: 'four' }] });

A(6, { topic: 'MATRICES', text: 'If A and B are <b>skew symmetric</b> matrices of same order, which is also skew symmetric ?', opts: ['AB', 'AB + BA', '(A + B)²', 'A − B'], ok: 3,
  steps: [{ h: `Skew ⇒ A′ = −A, B′ = −B`, at: 'matlab' }, { h: '(A − B)′ = A′ − B′', at: 'transpose:2' }, { h: `= −A + B = ${Y('−(A − B)')}`, at: 'yaani' }],
  ans: { h: 'A − B is skew ✓', at: 'answer' } });

A(7, { topic: 'MAX & MIN', text: `Least value of f(x) = x³ − 12x, x ∈ [0, 3] is :`, opts: ['−16', '−9', '0', '16'], ok: 0,
  steps: [{ h: `f′(x) = 3x² − 12 = 0 ⇒ ${Y('x = 2')}`, at: 'dash' }, { h: 'f(0) = 0', at: 'zero:3' }, { h: `f(2) = ${Y('−16')}`, at: 'sixteen' }, { h: 'f(3) = −9', at: 'nine' }],
  notes: [{ h: '<b>Trap:</b> sirf end points dekhe toh −9 aata hai. Critical point x = 2 zaroor check karo.', at: 'sirf' }], pack: PK(93, 'critical') });

A(8, { topic: 'INTEGRALS', text: `If ∫ ${F('3ax', 'b² + c²x²')} dx = A log|b² + c²x²| + K, then A = ?`, opts: ['3a', F('3a', '2b²'), F('3a', 'b²c²'), F('3a', '2c²')], ok: 3, optH: 110, hl: 120,
  steps: [{ h: `d/dx (b² + c²x²) = ${Y('2c²x')}`, at: 'derivative' }, { h: `${F('3a', '2c²')} ∫ ${F('2c²x', 'b² + c²x²')} dx`, at: 'bahar' }, { h: `= ${F('3a', '2c²')} log|b² + c²x²|`, at: 'log' }],
  ans: { h: `A = 3a / 2c²`, at: 'a:5' } });

A(9, { topic: 'DEFINITE INTEGRALS', text: `∫ from −1 to 1 of ${F('x³', 'x² + 2|x| + 1')} dx is :`, opts: ['0', 'log 2', '2 log 2', '½ log 2'], ok: 0, timer: 'pehle', hl: 130,
  steps: [{ h: `x³ → ${Y('odd')}`, at: 'upar' }, { h: `x² + 2|x| + 1 → ${G('even')}`, at: 'neeche' }, { h: 'odd / even = odd function', at: 'odd:3' }, { h: `∫₋ₐᵃ odd = ${Y('0')}`, at: 'aur' }],
  notes: [{ k: 'tip', h: '<b>Shortcut:</b> odd function, symmetric limits ⇒ bina integrate kiye 0.', at: 'bina' }], pack: PK(93, 'odd:3') });

A(10, { topic: 'AREA', text: 'Area bounded by y = x|x|, x-axis and x = −1, x = 1 is :', opts: ['0', '1/3', '2/3', '4/3'], ok: 2,
  fig: { at: 'right', x: 1350, y: 120, svg: `<svg width="460" height="330"><line x1="10" y1="165" x2="450" y2="165" stroke="#9fb0d6" stroke-width="3"/><line x1="230" y1="10" x2="230" y2="320" stroke="#9fb0d6" stroke-width="3"/>
    <path d="M230 165 Q330 165 430 25 L430 165 Z" fill="rgba(62,224,122,.3)" data-at="right"/><path d="M230 165 Q130 165 30 305 L30 165 Z" fill="rgba(62,224,122,.3)" data-at="left"/>
    <path class="d" d="M30 305 Q130 165 230 165 Q330 165 430 25" stroke="#ffd23f" stroke-width="6" data-at="right"/><text x="380" y="80" fill="#fff" font-family="K" font-size="30" data-at="right">x²</text><text x="40" y="260" fill="#fff" font-family="K" font-size="30" data-at="left">−x²</text></svg>` },
  rx: 935, steps: [{ h: 'Dono areas barabar', at: 'dono', y: 470 }, { h: `Area = 2 ∫₀¹ x² dx`, at: 'toh' }, { h: `= 2 × ⅓ = ${Y('2/3')}`, at: 'three' }],
  notes: [{ h: '<b>Trap:</b> seedha −1 se 1 integrate kiya ⇒ 0 (option A). Area negative nahi hota!', at: 'seedha' }] });

A(11, { topic: 'DIFF. EQUATIONS', text: `Integrating factor of R ${F('dx', 'dy')} + Px = Q (P, Q, R functions of y) is :`, opts: [`e<sup>∫(P/Q)dy</sup>`, `e<sup>∫P dy</sup>`, `e<sup>∫(P/R)dy</sup>`, `e<sup>∫(P/R)dx</sup>`], ok: 2, hl: 110,
  steps: [{ h: 'Standard form: ÷ R', at: 'standard' }, { h: `${F('dx', 'dy')} + ${Y('(P/R)')} x = Q/R`, at: 'poori' }, { h: `IF = e<sup>∫(P/R) dy</sup>`, at: 'integrating:2' }],
  notes: [{ h: '<b>Trap:</b> pehle R se divide karo, warna IF galat.', at: 'pehle' }] });

A(12, { topic: 'DIFF. EQUATIONS', text: `Order and degree of ${F('d', 'dx')}(e${S('y')}) = 0 are :`, opts: ['0, 1', '1, 1', '2, 1', '1, not defined'], ok: 1,
  steps: [{ h: `e${S('y')} · ${F('dy', 'dx')} = 0`, at: 'kholo' }, { h: 'Highest derivative: dy/dx ⇒ order 1', at: 'highest' }, { h: 'Power 1 ⇒ degree 1', at: 'power' }],
  ans: { h: 'Order 1, Degree 1', at: 'order:2' } });

A(13, { topic: 'VECTORS', text: `p for which î + 2ĵ + 3k̂ and 2î − pĵ + k̂ are perpendicular :`, opts: ['0', '1', '5/2', '−5/2'], ok: 2,
  steps: [{ h: `⊥ ⇒ ${Y('dot product = 0')}`, at: 'matlab' }, { h: '1·2 + 2(−p) + 3·1 = 0', at: 'two:2' }, { h: `5 − 2p = 0 ⇒ p = ${Y('5/2')}`, at: 'toh:2' }] });

A(14, { topic: 'VECTORS', text: `m for which points −î − ĵ + 2k̂, 2î + mĵ + 5k̂, 3î + 11ĵ + 6k̂ are collinear :`, opts: ['8', '−8', '2', '5/2'], ok: 0,
  steps: [{ h: `AB = (3, m + 1, 3)`, at: 'b:2' }, { h: 'AC = (4, 12, 4)', at: 'c:2' }, { h: `Ratio 3/4 ⇒ m + 1 = 9`, at: 'ratio' }, { h: `m = ${Y('8')}`, at: 'eight' }] });

A(15, { topic: 'VECTORS', text: `|a⃗| = 8, |b⃗| = 3, |a⃗ × b⃗| = 12, then |a⃗ · b⃗| = ?`, opts: ['6√3', '8√3', '12√3', '3√12'], ok: 2,
  steps: [{ h: '8 · 3 · sin θ = 12', at: 'eight:2' }, { h: `sin θ = ½ ⇒ ${Y('θ = 30°')}`, at: 'half' }, { h: `a⃗·b⃗ = 24 cos 30° = ${Y('12√3')}`, at: 'dot' }] });

A(16, { topic: '3D GEOMETRY', text: `Length of perpendicular from (2, 5, 7) on x/1 = y/0 = z/0 is :`, opts: ['2', '5', '√74', '√78'], ok: 2,
  steps: [{ h: `DR (1, 0, 0) ⇒ ${Y('x-axis')}`, at: 'direction' }, { h: 'Distance from x-axis = √(y² + z²)', at: 'doori' }, { h: `√(25 + 49) = ${Y('√74')}`, at: 'twenty' }] });

A(17, { topic: 'LPP', text: 'Feasible region shown, Z = 5x + 7y. Maximum value of Z − minimum value of Z is :', opts: ['8', '29', '35', '43'], ok: 3,
  paper: { src: 'assets/paper/q17.png', w: 800, x: 60, y: 560, at: 'corner', r: -1 },
  rows: [], steps: [{ h: '(0,0) → 0', at: 'corner', x: 935, y: 140 }, { h: '(0,2) → 14', at: 'fourteen', x: 935 }, { h: `(3,4) → ${Y('43')}`, at: 'forty', x: 935 }, { h: '(7,0) → 35', at: 'thirty', x: 935 }, { h: `43 − 0 = ${Y('43')}`, at: 'difference', x: 935 }] });

A(18, { topic: 'LPP', text: 'The degree of an objective function of a linear programming problem is :', opts: ['0', '1', '2', 'Any natural number'], ok: 1,
  steps: [{ h: 'Z = ax + by', at: 'jaise' }, { h: `Linear ⇒ ${Y('degree 1')}`, at: 'linear:2' }] });

A(19, { topic: 'ASSERTION-REASON', text: `<b>A:</b> Die thrown, P(prime | odd) = 2/3.<br><b>R:</b> P(A|B) = P(A ∪ B) / P(B).`, opts: ['A, R true; R explains A', 'A, R true; R not explanation', 'A true, R false', 'A false, R true'], ok: 2, optFs: 28, timer: 'odd:2', timerPos: [60, 700],
  steps: [{ h: 'Odd: {1, 3, 5}', at: 'odd:2' }, { h: `Prime in odd: {3, 5} ⇒ ${Y('2/3')}`, at: 'inme' }, { h: `Formula: P(A ∩ B) / P(B), ${R_('∪ nahi')}`, at: 'reason:2' }],
  verdicts: [{ h: 'A ✓', ok: true, at: 'assertion:2', x: 940, y: 440 }, { h: 'R ✗', ok: false, at: 'galat', x: 1090, y: 440 }] });

A(20, { topic: 'ASSERTION-REASON', text: `<b>A:</b> x = py + q, z = ry + s and x = p′y + q′, z = r′y + s′ are ⊥ when pp′ + rr′ = 1.<br><b>R:</b> lines ⊥ if b⃗₁ · b⃗₂ = 0.`, opts: ['A, R true; R explains A', 'A, R true; R not explanation', 'A true, R false', 'A false, R true'], ok: 3, optFs: 28, cw: 840,
  steps: [{ h: 'DRs: (p, 1, r) and (p′, 1, r′)', at: 'direction' }, { h: 'pp′ + 1 + rr′ = 0', at: 'zero' }, { h: `pp′ + rr′ = ${Y('−1')}, not +1`, at: 'yaani' }],
  verdicts: [{ h: 'A ✗', ok: false, at: 'assertion:2', x: 1500, y: 420 }, { h: 'R ✓', ok: true, at: 'reason', x: 1650, y: 420 }] });

// ======================= SECTION B =======================
B(21, { topic: 'CONTINUITY', or: 'OR · (A)', text: `f(x) = |x − 3| / 2(x − 3), x < 3 ; (x − 6)/6, x ≥ 3. Continuous at x = 3 ?`, pages: ['option:2'], hl: 170,
  text2: `If √3(x² + y²) = 4xy, find dy/dx at (½, √3/2).`,
  steps: [{ h: 'x < 3: |x − 3| = −(x − 3)', at: 'mod' }, { h: `LHL = −1/2`, at: 'left:2', mark: '+1' }, { h: 'RHL = (3 − 6)/6 = −1/2', at: 'right:2', mark: '+½' }, { h: `f(3) = −1/2 ⇒ ${Y('continuous')}`, at: 'teeno', mark: '+½' },
    { h: '√3(2x + 2y y′) = 4(x y′ + y)', at: 'root:2', pg: 1, mark: '+1' }, { h: `y′ = ${F('2y − √3x', '√3y − 2x')}`, at: 'laao', pg: 1, mark: '+½' }, { h: `At (½, √3/2): y′ = ${Y('√3')}`, at: 'answer:2', pg: 1, mark: '+½' }],
  notes: [{ h: '<b>Trap:</b> |x − 3| ko x − 3 likha ⇒ LHL = +½, poora answer galat.', at: 'mod:2', pg: 0 }], pack: PK(96, 'option:2') });

B(22, { topic: 'RATE OF CHANGE', text: 'Inverted cone, volume decreases 1 mm³/min. Rate of fall of level when h = 10 mm, semi-vertical angle π/6 ?', pDur: 3.2,
  fig: { at: 'semi', x: 120, y: 520, svg: `<svg width="380" height="330"><path class="d" d="M20 20 L360 20 L190 320 Z" stroke="#6cb6ff" stroke-width="5" data-at="semi"/><path d="M95 150 L285 150 L190 320 Z" fill="rgba(108,182,255,.25)" data-at="semi"/>
    <line class="d" x1="190" y1="150" x2="190" y2="320" stroke="#ffd23f" stroke-width="4" stroke-dasharray="8 6" data-at="semi"/><line class="d" x1="190" y1="150" x2="285" y2="150" stroke="#3ee07a" stroke-width="4" data-at="semi"/>
    <text x="200" y="250" fill="#ffd23f" font-family="K" font-size="30" data-at="semi">h</text><text x="225" y="140" fill="#3ee07a" font-family="K" font-size="30" data-at="semi">r</text><text x="168" y="300" fill="#fff" font-family="K" font-size="24" data-at="semi">30°</text></svg>` },
  steps: [{ h: `r/h = tan 30° ⇒ r = h/√3`, at: 'tan', mark: '+½' }, { h: `V = ⅓πr²h = ${Y('πh³/9')}`, at: 'volume', mark: '+½' }, { h: `dV/dt = (π/3) h² · dh/dt`, at: 'dv', mark: '+½' }, { h: '−1 = (π/3)(100) dh/dt', at: 'minus' }, { h: `dh/dt = ${Y('−3/100π')} mm/min`, at: 'toh:2', mark: '+½' }],
  notes: [{ h: '<b>Trap:</b> r ko alag variable rakha ⇒ 2 unknowns, sawaal atak jaata hai.', at: 'agar', x: 520, y: 760, w: 760 }], pack: PK(96, 'level:3') });

B(23, { topic: 'VECTORS', text: 'Vector of magnitude 14 in the direction of QP⃗, P(1, 3, 2), Q(−1, 0, 8).',
  steps: [{ h: `QP⃗ = P − Q = 2î + 3ĵ − 6k̂`, at: 'two', mark: '+½' }, { h: '|QP⃗| = √(4 + 9 + 36) = 7', at: 'magnitude:2', mark: '+½' }, { h: 'Unit vector = QP⃗ / 7', at: 'unit' }, { h: `14 × QP⃗/7 = ${Y('4î + 6ĵ − 12k̂')}`, at: 'four:2', mark: '+1' }],
  notes: [{ h: '<b>Trap:</b> QP⃗ = P − Q, ulta nahi. Q − P likha toh sign ulta.', at: 'ulta' }] });

B(24, { topic: 'VECTORS', text: 'a⃗ = 3î − 2ĵ + 2k̂, b⃗ = î + 2k̂ are adjacent sides of a parallelogram. Find diagonals and their lengths.',
  steps: [{ h: 'Diagonals = a⃗ + b⃗, a⃗ − b⃗', at: 'diagonals' }, { h: 'a⃗ + b⃗ = 4î − 2ĵ + 4k̂', at: 'equals', mark: '+½' }, { h: 'a⃗ − b⃗ = 2î − 2ĵ', at: 'equals:2', mark: '+½' }, { h: `Lengths: ${Y('6')} and ${Y('2√2')}`, at: 'length:2', mark: '+1' }] });

B(25, { topic: 'INVERSE TRIG', or: 'OR · (A)', text: `Simplify: tan${S('−1')}((cos 2x − sin 2x)/(cos 2x + sin 2x)), 0 < x < π/4`, pages: ['option:2'], hl: 110,
  text2: `Evaluate: tan(sin${S('−1')}1 − cos${S('−1')}(−½))`,
  steps: [{ h: `÷ cos 2x ⇒ ${F('1 − tan 2x', '1 + tan 2x')}`, at: 'upar', mark: '+1' }, { h: `= tan(π/4 − 2x)`, at: 'formula' }, { h: `Answer = ${Y('π/4 − 2x')}`, at: 'toh', mark: '+1' },
    { h: 'sin⁻¹1 = π/2', at: 'sin:3', pg: 1 }, { h: `cos⁻¹(−½) = ${Y('2π/3')}`, at: 'cos:4', pg: 1 }, { h: 'tan(π/2 − 2π/3) = tan(−π/6)', at: 'pi:8', pg: 1, mark: '+1' }, { h: `= ${Y('−1/√3')}`, at: 'tan:5', pg: 1, mark: '+1' }],
  notes: [{ h: '<b>Trap:</b> cos⁻¹(−½) = 2π/3 (range 0 to π), −π/3 nahi!', at: 'nahi', pg: 1 }], pack: PK(97, 'option:2') });

// ======================= SECTION C =======================
C(26, { topic: 'INTEGRALS · BY PARTS', text: `Evaluate: ∫₀¹ x tan${S('−1')}x dx`,
  steps: [{ h: 'ILATE ⇒ I = tan⁻¹x, II = x', at: 'ilate' }, { h: `[${F('x²', '2')} tan⁻¹x]₀¹ = π/8`, at: 'pehla:2', mark: '+1' }, { h: `− ½ ∫ ${F('x²', '1 + x²')} dx`, at: 'doosre' }, { h: `x² = (1 + x²) − 1 ⇒ ½[x − tan⁻¹x]₀¹`, at: 'likho', mark: '+1' }, { h: '= π/8 − ½ + π/8', at: 'total' }, { h: `= ${Y('π/4 − ½')}`, at: 'answer', mark: '+1' }], pack: PK(97, 'ilate') });

C(27, { topic: 'INTEGRALS', or: 'OR · (A)', text: `Find ∫ √((x + 2)/(x − 2)) dx`, pages: ['option:2'], hl: 110,
  text2: `Find ∫ ${F('x²', '(x² + 9)(x² + 16)')} dx`,
  steps: [{ h: `Rationalise: ∫ ${F('x + 2', '√(x² − 4)')} dx`, at: 'rationalise', mark: '+1' }, { h: `½∫ ${F('2x', '√(x² − 4)')} dx + 2∫ ${F('1', '√(x² − 4)')} dx`, at: 'todo', mark: '+1' }, { h: 'I₁ = √(x² − 4)', at: 'substitution', mark: '+½' }, { h: `I₂ = 2 log|x + √(x² − 4)| + C`, at: 'standard', mark: '+½' },
    { h: `x² = t: ${F('t', '(t + 9)(t + 16)')} = ${F('A', 't + 9')} + ${F('B', 't + 16')}`, at: 'maan', pg: 1, mark: '+½' }, { h: 'A = −9/7, B = 16/7', at: 'equals:2', pg: 1, mark: '+1' }, { h: `= −${F('3', '7')}tan⁻¹${F('x', '3')} + ${F('4', '7')}tan⁻¹${F('x', '4')} + C`, at: 'minus:8', pg: 1, mark: '+1½' }],
  notes: [{ h: '<b>Yaad rakho:</b> t sirf partial fraction ke liye, integrate x mein.', at: 'yaad', k: 'tip', pg: 1 }] });

C(28, { topic: 'DEFINITE INTEGRALS', text: `I₁ = ∫ from −π/4 to π/4 of ${F('dx', '1 + cos 2x')}, I₂ = ∫ from −½ to ½ of |x| dx. Show I₁ − 4I₂ = 0.`, hl: 150,
  steps: [{ h: 'Both even ⇒ 2∫₀', at: 'even' }, { h: '1 + cos 2x = 2cos²x', at: 'cos' }, { h: `I₁ = ∫₀^π/4 sec²x dx = ${Y('1')}`, at: 'sec', mark: '+1½' }, { h: `I₂ = 2∫₀^½ x dx = ${Y('¼')}`, at: 'x:4', mark: '+1' }, { h: `I₁ − 4I₂ = 1 − 1 = 0 ✓`, at: 'proved', mark: '+½' }], pack: PK(97, 'even') });

C(29, { topic: 'DIFF. EQUATIONS', or: 'OR · (A)', text: `General solution: x² ${F('dy', 'dx')} = x² + xy + y²`, pages: ['option:2'], timer: 'har', hl: 120,
  text2: `Particular solution: xy ${F('dy', 'dx')} = (x + 2)(y + 2), y(1) = −1`,
  steps: [{ h: `Homogeneous: y′ = 1 + ${F('y', 'x')} + (${F('y', 'x')})²`, at: 'homogeneous', mark: '+½' }, { h: 'y = vx ⇒ v + xv′ = 1 + v + v²', at: 'rakho', mark: '+½' }, { h: `${F('dv', '1 + v²')} = ${F('dx', 'x')}`, at: 'alag', mark: '+½' }, { h: 'tan⁻¹v = log|x| + C', at: 'integrate', mark: '+1' }, { h: `${Y('tan⁻¹(y/x) = log|x| + C')}`, at: 'wapas', mark: '+½' },
    { h: `${F('y', 'y + 2')}dy = ${F('x + 2', 'x')}dx`, at: 'alag:2', pg: 1, mark: '+1' }, { h: `∫(1 − ${F('2', 'y + 2')})dy = ∫(1 + ${F('2', 'x')})dx`, at: 'likho', pg: 1 }, { h: 'y − 2log|y + 2| = x + 2log|x| + C', at: 'integrate:2', pg: 1, mark: '+1½' }, { h: `y(1) = −1 ⇒ ${Y('C = −2')}`, at: 'daalo:2', pg: 1, mark: '+½' }] });

C(30, { topic: 'LPP', text: 'Minimise Z = 13x − 15y s.t. x + y ≤ 7, 2x − 3y + 6 ≥ 0, x, y ≥ 0', hl: 60,
  fig: { at: 'pehli', x: 120, y: 360, svg: `<svg width="640" height="480"><g transform="translate(110,420)"><line x1="-100" y1="0" x2="520" y2="0" stroke="#9fb0d6" stroke-width="3"/><line x1="0" y1="20" x2="0" y2="-410" stroke="#9fb0d6" stroke-width="3"/>
    ${[1, 2, 3, 4, 5, 6, 7].map(i => `<text x="${i * 60 - 8}" y="34" fill="#9fb0d6" font-family="P" font-size="20">${i}</text>`).join('')}
    <path d="M0 0 L420 0 L180 -240 L0 -120 Z" fill="rgba(62,224,122,.28)" data-at="corners"/>
    <line class="d" x1="0" y1="-420" x2="420" y2="0" stroke="#6cb6ff" stroke-width="5" data-at="pehli"/><line class="d" x1="-90" y1="0" x2="300" y2="-260" stroke="#ffd23f" stroke-width="5" data-at="doosri"/>
    ${[[0, 0, 'corners'], [420, 0, 'corners'], [180, -240, 'milti'], [0, -120, 'corners']].map(([x, y, a]) => `<circle cx="${x}" cy="${y}" r="10" fill="#fff" data-at="${a}"/>`).join('')}
    <text x="190" y="-250" fill="#fff" font-family="K" font-size="28" data-at="milti">(3,4)</text><text x="12" y="-130" fill="#3ee07a" font-family="K" font-size="28" data-at="minimum">(0,2) min</text></g></svg>` },
  steps: [{ h: 'x + y = 7: (0,7), (7,0)', at: 'pehli', mark: '+1½', markAt: 'corners' }, { h: '2x − 3y + 6 = 0: (0,2), (−3,0)', at: 'doosri' }, { h: 'Corner → Z: (0,0) 0 · (7,0) 91', at: 'values' }, { h: '(3,4) −21 · (0,2) −30', at: 'twenty', mark: '+1' }, { h: `Min Z = ${Y('−30')} at (0, 2)`, at: 'minimum', mark: '+½' }],
  notes: [{ k: 'tip', h: '<b>Q17 wala hi region!</b> Paper khud hint de raha tha.', at: 'graph', x: 935, y: 760, w: 660 }], pack: PK(98, 'corners') });

C(31, { topic: 'PROBABILITY', or: 'OR · (A)', text: 'Bag I: 3R, 4W. Bag II: 8R, 6W. Die < 3 ⇒ bag I, else bag II. P(red) = ?', pages: ['option:2'], hl: 250,
  text2: `P(at least one of X, Y) = a, P(exactly one) = b. Prove P(X′) + P(Y′) = 2 − 2a + b.`,
  steps: [{ h: 'E₁: die < 3 ⇒ P = 2/6', at: 'die:2', mark: '+½' }, { h: 'E₂: P = 4/6', at: 'baaki' }, { h: 'P(R|E₁) = 3/7, P(R|E₂) = 8/14', at: 'bag:3', mark: '+1' }, { h: `P(R) = ${F('2', '6')}·${F('3', '7')} + ${F('4', '6')}·${F('8', '14')}`, at: 'total:2', mark: '+1' }, { h: `= ${Y('11/21')}`, at: 'eleven', mark: '+½' },
    { h: 'P(X ∪ Y) = a', at: 'matlab:2', pg: 1, mark: '+½' }, { h: `P(X ∩ Y) = ${Y('a − b')}`, at: 'intersection:2', pg: 1, mark: '+1' }, { h: `P(X′) + P(Y′) = 2 − [P(X) + P(Y)]`, at: 'dash', pg: 1, mark: '+1' }, { h: `= 2 − [a + a − b] = ${Y('2 − 2a + b')}`, at: 'proved', pg: 1, mark: '+½' }],
  notes: [{ h: '<b>Trap:</b> "less than 3" = sirf 1, 2. Three nahi!', at: 'three:4', pg: 0 }], pack: PK(98, 'total') });

// ======================= SECTION D =======================
D(32, { topic: 'RELATIONS', or: 'OR · (A)', text: `R = {(x, y) : |x − y| divisible by prime p, x, y ∈ Z}. Equivalence relation ?`, pages: ['option:2'], hl: 110,
  text2: `f : R − {3/5} → R − {3/5}, f(x) = ${F('3x + 2', '5x − 3')}. Show f is one-one and onto.`,
  steps: [{ h: `Reflexive: |x − x| = 0 ⋮ p ✓`, at: 'reflexive', mark: '+1½', markAt: 'symmetric-.4' }, { h: `Symmetric: |x − y| = |y − x| ✓`, at: 'symmetric', mark: '+1½', markAt: 'transitive-.4' }, { h: `Transitive: (x − y) + (y − z) = x − z ⋮ p ✓`, at: 'jodo', mark: '+1½' }, { h: `${Y('R is an equivalence relation')}`, at: 'teeno', mark: '+½' },
    { h: 'f(x₁) = f(x₂) ⇒ cross multiply', at: 'one:2', pg: 1 }, { h: `19x₁ = 19x₂ ⇒ x₁ = x₂ ⇒ ${Y('one-one')}`, at: 'nineteen', pg: 1, mark: '+2½' }, { h: `y = f(x) ⇒ x = ${F('3y + 2', '5y − 3')} ∈ domain`, at: 'onto', pg: 1 }, { h: `${Y('onto')} ✓`, at: 'domain', pg: 1, mark: '+2½' }],
  pack: PK(99, 'teeno') });

D(33, { topic: 'MATRICES', or: 'OR · (A)', text: `A = ${MX([[0,2,1],['−2','−1','−2'],[1,'−1',0]])}. Find A⁻¹, solve −2y + z = 7, 2x − y − z = 8, x − 2y = 10.`, pages: ['option:2'], hl: 160, gap: 16, timer: 'equations', timerPos: [60, 860],
  text2: `${MX([[3,'−1','sin 3x'],['−7',4,'cos 2x'],['−11',7,2]])} is singular. Find all x ∈ [0, π/2].`,
  steps: [{ h: '|A| = −2(2) + 1(3) = −1 ≠ 0', at: 'determinant', mark: '+1' }, { h: `adj A = ${MX([['−2','−1','−3'],['−2','−1','−2'],[3,2,4]])}`, at: 'adjoint', mark: '+1½' }, { h: `A⁻¹ = −adj A = ${MX([[2,1,3],[2,1,2],['−3','−2','−4']])}`, at: 'inverse:2', mark: '+½' }, { h: `System = ${R_('Aᵀ')}X = B`, at: 'important', mark: '+½' }, { h: 'X = (A⁻¹)ᵀB', at: 'yaani' }, { h: `x = 0, y = −5, z = −3`, at: 'multiply', mark: '+1½', c: 'y' },
    { h: '|M| = 0 ⇒ 2cos 2x + sin 3x = 2', at: 'expand', pg: 1, mark: '+1+1' }, { h: '4sin³x + 4sin²x − 3sin x = 0', at: 'simplify', pg: 1, mark: '+1' }, { h: 'sin x(2sin x − 1)(2sin x + 3) = 0', at: 'factor', pg: 1, mark: '+1' }, { h: `x = ${Y('0, π/6')}`, at: 'pi', pg: 1, mark: '+1' }],
  notes: [{ h: '<b>Big trap:</b> pehli equation ke coefficients A ka pehla <b>column</b> hain. Seedha A⁻¹B = galat answer.', at: 'pehli', pg: 0 }], pack: PK(99, 'important') });

D(34, { topic: 'DIFFERENTIATION', text: `x = cos t, y = cos mt. Prove (1 − x²) ${F('d²y', 'dx²')} − x ${F('dy', 'dx')} + m²y = 0.`, hl: 90, gap: 18,
  steps: [{ h: 'dx/dt = −sin t, dy/dt = −m sin mt', at: 'dx', mark: '+1' }, { h: `sin t · ${F('dy', 'dx')} = m sin mt`, at: 'isko', mark: '+1' }, { h: `sin t·y″ + y′cos t·${F('dt', 'dx')} = m²cos mt·${F('dt', 'dx')}`, at: 'dobara', fs: 46 }, { h: `dt/dx = −1/sin t ⇒ × sin t`, at: 'poori' }, { h: 'sin²t·y″ − cos t·y′ = −m² cos mt', at: 'square:2', mark: '+2' }, { h: `${Y('(1 − x²)y″ − xy′ + m²y = 0')}`, at: 'proved', mark: '+1' }], pack: PK(99, 'parametric') });

D(35, { topic: '3D GEOMETRY', text: `(x − 1)/2 = (y − 2)/3 = (z − 3)/4 and (x − 4)/5 = (y − 1)/2 = z. Parallel or intersecting ?`, hl: 90,
  steps: [{ h: 'DRs (2, 3, 4), (5, 2, 1) ⇒ not ∥', at: 'direction', mark: '+1+1' }, { h: '(2λ + 1, 3λ + 2, 4λ + 3)', at: 'general', mark: '+1' }, { h: '(5μ + 4, 2μ + 1, μ)', at: 'aur:2' }, { h: 'λ = −1, μ = −1', at: 'lambda:4', mark: '+1' }, { h: `Check: 4(−1) + 3 = −1 = μ ✓`, at: 'teesri' }, { h: `Point ${Y('(−1, −1, −1)')}`, at: 'point', mark: '+1' }],
  notes: [{ h: '<b>Trap:</b> teesri equation check kiye bina "intersect" mat likho.', at: 'haq' }], pack: PK(100, 'teesri') });

// ======================= SECTION E =======================
E(36, { topic: 'DERIVATIVES · CASE STUDY', hero: { img: 'assets/hf/h6.jpg', title: 'Delivery Subscriptions' }, text: '5000 subscribers × ₹300. Every ₹1 increase ⇒ 10 discontinue. Fee increased by ₹x.<br>(i) Subscribers lost? (ii) R(x)? (iii)(a) x for max R <b>OR</b> (b) increasing/decreasing intervals', pDur: 3.0, gap: 18,
  steps: [{ h: `(i) ${Y('10x')} subscribers`, at: 'part', mark: '+1' }, { h: '(ii) R(x) = (5000 − 10x)(300 + x)', at: 'revenue', mark: '+1' }, { h: `(iii)(a) R′ = 2000 − 20x = 0 ⇒ ${Y('x = 100')}`, at: 'dash', mark: '+½+½' }, { h: 'R″ = −20 < 0 ⇒ maximum', at: 'double', mark: '+½+½' }, { h: `(b) ↑ on (0, 100), ↓ on (100, 5000)`, at: 'part:4', mark: '+1+1' }], pack: PK(100, 'revenue') });

E(37, { topic: 'PROBABILITY · CASE STUDY', hero: { img: 'assets/hf/h7.jpg', title: 'Online Jackpot' }, text: '1 × ₹3,00,000, 2 × ₹2,00,000, 3 × ₹50,000 prizes; 1,00,000 tickets. (i) amounts? (ii)(a) P(≥ ₹2L) <b>OR</b> (b) P(no prize) (iii) two jackpots, exactly one win?', pDur: 3.0, gap: 16,
  steps: [{ h: '(i) ₹3L, ₹2L, ₹50,000', at: 'amounts', mark: '+1' }, { h: `(ii)(a) 3/1,00,000`, at: 'probability', mark: '+2' }, { h: '(ii)(b) 1 − 6/10⁵ = 99994/10⁵', at: 'koi' }, { h: `(iii) ${F('6', '10⁵')}·${F('99999', '10⁵')} + ${F('99994', '10⁵')}·${F('1', '10⁵')}`, at: 'pehle', mark: '+1' }, { h: `= ${Y('699988 / 10¹⁰')}`, at: 'plus:2' }], pack: PK(100, 'jackpot:2') });

E(38, { topic: 'AREA · CASE STUDY', hero: { img: 'assets/hf/h8.jpg', title: 'The Roundabout' }, text: 'Roundabout C₁ : x² + y² = 64, pond C₂ : x² + y² = 4. (i) diagram (ii) y = f(x) (iii)(a) area of roundabout <b>OR</b> (b) area of pond', pDur: 3.0, gap: 16,
  fig: { at: 'part', x: 140, y: 560, svg: `<svg width="420" height="420"><g transform="translate(210,210)"><line x1="-200" y1="0" x2="200" y2="0" stroke="#9fb0d6" stroke-width="3"/><line x1="0" y1="-200" x2="0" y2="200" stroke="#9fb0d6" stroke-width="3"/>
    <circle class="d" r="180" stroke="#3ee07a" stroke-width="6" data-at="part"/><circle class="d" r="45" stroke="#6cb6ff" stroke-width="6" fill="rgba(108,182,255,.25)" data-at="part"/>
    <path d="M0 0 L180 0 A180 180 0 0 0 0 -180 Z" fill="rgba(255,210,63,.3)" data-at="integral"/><text x="120" y="-130" fill="#fff" font-family="K" font-size="30" data-at="part">C₁</text><text x="20" y="-50" fill="#fff" font-family="K" font-size="26" data-at="part">C₂</text></g></svg>` },
  steps: [{ h: '(i) centre O, r = 8 and r = 2', at: 'centre', mark: '+1' }, { h: '(ii) y = ±√(64 − x²), y = ±√(4 − x²)', at: 'part:2', mark: '+½+½' }, { h: `(iii)(a) 4∫₀⁸ √(64 − x²) dx`, at: 'integral', mark: '+1' }, { h: `= ${Y('64π')}`, at: 'sixty:4', mark: '+1' }, { h: `(b) 4∫₀² √(4 − x²) dx = ${Y('4π')}`, at: 'pond:2' }], pack: PK(101, 'standard') });

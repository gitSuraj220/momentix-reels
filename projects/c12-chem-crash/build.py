import subprocess, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.chdir(os.path.dirname(os.path.abspath(__file__)))
from content import CH, UNITS
from content_extra import EX, AR_OPTS
import importlib
PAPERS = []
for mod, nm, tag in [('papersqp', 'Sample Paper 2026-27', 'CBSE SQP 2026-27'), ('paper2026', 'Board Paper 2026', 'CBSE 2026'), ('paper2025', 'Board Paper 2025', 'CBSE 2025')]:
    try: PAPERS.append((importlib.import_module(mod), nm, tag))
    except ModuleNotFoundError: pass
try: from pyq_extra import X as PX
except ModuleNotFoundError: PX = []
PY = {}
for P, nm, tag in PAPERS:
    for no, m, ch, qq, op, st, an in P.Q:
        PY.setdefault(ch, []).append((tag, no, m, qq, op, an, f'Full solution → {nm}, Q{no}'))
for yr, no, m, ch, qq, op, an in PX:
    PY.setdefault(ch, []).append((f'CBSE {yr}', no, m, qq, op, an, ''))
ORD = {'CBSE SQP 2026-27': 0, 'CBSE 2026': 1, 'CBSE 2025': 2, 'CBSE 2024': 3, 'CBSE 2023': 4, 'CBSE 2022': 5}
for k in PY: PY[k].sort(key=lambda r: (ORD[r[0]], r[2], r[1]))
NPY = sum(len(v) for v in PY.values())
LL = 'ABCD'
COL = ['#1c9bd6', '#e0a100', '#e8590c', '#7048e8', '#0ca678', '#d6336c', '#2f9e44', '#c2255c', '#5f3dc4', '#e8590c']
css = open('style.css').read()
h = [f'<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="../node_modules/katex/dist/katex.css"><style>{css}</style></head><body>']
# ---------- cover ----------
SYM = ['H₂O', 'Λₘ', 'E°', 'ΔTf', 'k', 't½', '⇌', '→', 'CH₃', 'C=O', 'NH₂', 'OH', 'Δo', 'dsp²', 'e⁻', 'π', 'Kc', 'mol', 'Cr₂O₇²⁻', 'MnO₄⁻']
import random
random.seed(7)
bg = ''.join(f'<span style="left:{random.uniform(-5,95):.0f}%;top:{random.uniform(0,96):.0f}%;font-size:{random.choice([18,24,30,40,54])}px;transform:rotate({random.uniform(-25,25):.0f}deg)">{random.choice(SYM)}</span>' for _ in range(46))
curve = """<svg class="cv" viewBox="0 0 300 240"><defs><linearGradient id="ga" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5ff2c1" stop-opacity=".85"/><stop offset="1" stop-color="#0ca678" stop-opacity=".5"/></linearGradient></defs>
<g stroke="#ffd23f" stroke-width="4" fill="none"><polygon points="70,40 110,63 110,109 70,132 30,109 30,63"/><circle cx="70" cy="86" r="26" stroke-width="3"/><line x1="110" y1="63" x2="140" y2="45"/><text x="142" y="44" fill="#fff" stroke="none" font-size="20" font-family="Arial" font-weight="700">OH</text></g>
<path d="M190 70 h40 v40 l40 90 q6 16 -12 16 h-96 q-18 0 -12 -16 l40 -90 z" fill="none" stroke="#fff" stroke-width="4"/>
<path d="M168 160 h84 l14 36 q4 12 -9 12 h-94 q-13 0 -9 -12 z" fill="url(#ga)"/>
<circle cx="200" cy="182" r="5" fill="#fff" opacity=".8"/><circle cx="222" cy="170" r="3.5" fill="#fff" opacity=".8"/><circle cx="238" cy="190" r="4" fill="#fff" opacity=".7"/>
<line x1="186" y1="70" x2="234" y2="70" stroke="#fff" stroke-width="5"/></svg>"""
h.append(f'''<section class="cover"><div class="cbg">{bg}</div>{curve}
<div class="ck">CBSE · CLASS 12 · BOARDS 2027</div>
<div class="ribbon">PYQ EDITION · 2022 – 2026</div>
<h1>CHEMISTRY<br><span>CRASH COURSE</span></h1>
<p class="cs">Poora syllabus, ek PDF mein. Har chapter: formula + reaction sheet → tricks → solved board questions with step marks → asli CBSE PYQs → practice + answer key.</p>
<div class="cfeat">
<div><b>{NPY}</b><span>CBSE Questions</span><small>Board PYQs 2022–2026 + SQP, year-tagged, chapter-wise</small></div>
<div><b>3</b><span>Full Solved Papers</span><small>Board 2026 · Board 2025 · SQP 2026-27</small></div>
<div><b>10</b><span>Chapters</span><small>formula + reaction sheets, revision sheet</small></div></div>
<div class="cver">✓ Answers matched with CBSE's official marking schemes</div>
<div class="cgrid">''' + ''.join(f'<div style="--c:{COL[i]}"><b>{c["n"]:02d}</b>{c["name"]}</div>' for i, c in enumerate(CH)) + '''</div>
<div class="cflow"><i>HAR CHAPTER MEIN</i>''' + ''.join(f'<span>{t}</span>' for t in ['Formula + Reactions', 'Board Tricks', 'Solved Qs + step marks', 'MCQ + A-R', 'Case Study', 'PYQ Corner', 'Practice + Key']) + '''</div>
<div class="cfoot"><div><b>70</b>marks</div><div><b>33</b>questions</div><div><b>3 hrs</b>paper</div><div class="hot"><b>27 FEB</b>exam day 2027</div></div><div class="brand">MOMENTIX</div></section>''')
# ---------- contents + weightage + pattern ----------
rows = ''.join(f'<tr><td>Unit {u}</td><td>{nm}</td><td>{['Physical','Physical','Physical','Inorganic','Inorganic','Organic','Organic','Organic','Organic','Organic'][int(u)-1]}</td><td class="mk">{mk}</td><td><div class="bar" style="width:{mk*2}mm"></div></td></tr>' for u, nm, chs, mk in UNITS)
toc = ''.join(f'<li><span class="dot" style="background:{COL[i]}">{c["n"]}</span>{c["name"]}<em>{c["unit"]}</em></li>' for i, c in enumerate(CH))
h.append(f'''<section class="pgb"><h2 class="sec">MARKS WEIGHTAGE <small>CBSE 2026-27</small></h2>
<table class="wt"><tr><th>Unit</th><th>Topic</th><th>Branch</th><th>Marks</th><th></th></tr>{rows}<tr class="tot"><td></td><td>Total (theory)</td><td></td><td class="mk">70</td><td></td></tr></table>
<div class="tip">⭐ Organic (Ch 6–10) = <b>33/70</b>, Physical (Ch 1–3) = <b>23/70</b>. Physical ke numericals pakke karo — sabse scoring. Organic mein name reactions + conversions roz revise karo.</div>
<h2 class="sec" style="margin-top:7mm">PAPER PATTERN <small>CBSE SQP 2026-27</small></h2>
<div class="pat">
<div><b>A</b>16 × 1<br><small>12 MCQ + 4 Assertion-Reason</small><i>16</i></div>
<div><b>B</b>5 × 2<br><small>Very short answer</small><i>10</i></div>
<div><b>C</b>7 × 3<br><small>Short answer</small><i>21</i></div>
<div><b>D</b>2 × 4<br><small>Case-based</small><i>8</i></div>
<div><b>E</b>3 × 5<br><small>Long answer</small><i>15</i></div></div>
<h2 class="sec" style="margin-top:7mm">CONTENTS</h2><ol class="toc">{toc}<li><span class="dot" style="background:#b0242f">P</span>Sample Paper 2026-27 — Fully Solved<em>Source: CBSE</em></li><li><span class="dot" style="background:#b0242f">P</span>Board Paper 2026 — Fully Solved<em>Source: CBSE</em></li><li><span class="dot" style="background:#b0242f">P</span>Board Paper 2025 — Fully Solved<em>Source: CBSE</em></li><li><span class="dot" style="background:#14223f">★</span>Last-10-Minute Revision Sheet<em>Exam ke din</em></li></ol>
<div class="how"><b>Kaise use karein:</b> har chapter mein pehle Formula Sheet padho → Solved Questions mein step marks dekho → Practice Sheet khud solve karo → Answer Key se check karo. Galat hue sawaal ek notebook mein likho aur 1-3-7 din baad dobara karo.</div></section>''')
# ---------- chapters ----------
for i, c in enumerate(CH):
    col = COL[i]
    fm = ''.join(f'<div class="fr">{"<b>" + hd + "</b>" if hd else ""}<div>{bd}</div></div>' for hd, bd in c['formulas'])
    tr = ''.join(f'<div class="tk">💡 {t}</div>' for t in c['tricks'])
    h.append(f'''<section class="pgb"><div class="chh" style="background:{col}"><div class="cn">CHAPTER {c["n"]}</div><div class="ct">{c["name"]}</div><div class="cu">{c["unit"]}</div></div>
<h3 class="sh" style="color:{col}">FORMULA + REACTION SHEET</h3><div class="fs">{fm}</div><h3 class="sh" style="color:{col}">BOARD TRICKS</h3>{tr}''')
    h.append(f'<h3 class="sh" style="color:{col}">SOLVED BOARD-STYLE QUESTIONS <small>step marks shown</small></h3>')
    for j, q in enumerate(c['solved']):
        st = ''.join(f'<div class="s">{t}</div><span class="m">{mk}</span>' for t, mk in q['steps'])
        h.append(f'<div class="qb"><div class="q"><span class="src" style="color:{col}">{q["m"]} MARK{"S" if q["m"] > 1 else ""}</span>Q{j + 1}. {q["q"]}</div><div class="st">{st}</div><div class="ans">Answer: {q["ans"]}</div></div>')
    ex = EX[c['n']]; L = 'abcd'
    mc = ''.join(f'<div class="mq"><div class="mqq"><b>{k + 1}.</b> {q}</div><div class="op">' + ''.join(f'<span>({L[o]}) {t}</span>' for o, t in enumerate(opts)) + '</div></div>' for k, (q, opts, ci, why) in enumerate(ex['mcq']))
    mk = ''.join(f'<div><b>{k + 1}.</b> ({L[ci]}) <span class="why">{why}</span></div>' for k, (q, opts, ci, why) in enumerate(ex['mcq']))
    cs = ex['case']; cp = ''.join(f'<div class="cpq"><b>({"i ii iii".split()[k]})</b> {q}</div><div class="cpa">✓ {a}</div>' for k, (q, a) in enumerate(cs['parts']))
    h.append(f'''<div class="pblock"><h3 class="sh" style="color:{col}">SECTION A PRACTICE <small>MCQ + ASSERTION-REASON (1 mark each)</small></h3><div class="mcqs">{mc}</div>
<div class="arn">A-R options: (a) {AR_OPTS[0]} · (b) {AR_OPTS[1]} · (c) {AR_OPTS[2]} · (d) {AR_OPTS[3]}</div>
<h3 class="sh" style="color:{col}">CASE-BASED QUESTION <small>SECTION D · 4 MARKS · SOLVED</small></h3><div class="case"><div class="ctt" style="background:{col}">CASE: {cs['title']}</div><div class="ctx">{cs['text']}</div>{cp}</div>
<h3 class="sh" style="color:{col}">MCQ ANSWER KEY</h3><div class="key">{mk}</div></div>''')
    pq = PY.get(c['n'], [])
    if pq:
        def fa(an, op):
            import re
            mm = re.match(r'^\(([A-Da-d])\)', an)
            if isinstance(op, list) and mm: return f'({mm.group(1).upper()}) ' + op['ABCD'.index(mm.group(1).upper())] + an[3:]
            return an
        def opsh(op): return ('<div class="op">' + ''.join(f'<span>({LL[o]}) {t}</span>' for o, t in enumerate(op)) + '</div>') if isinstance(op, list) else ''
        it = ''.join(f'<div class="py"><div class="pyt"><b style="background:{col}">{tag}</b>{'' if 'SQP' in tag else '56/1/1 · '}Q{no} · {m} MARK{"S" if m > 1 else ""}</div><div class="pyq">{qq}{opsh(op)}</div><div class="pya">✓ {fa(an, op)}' + (f'<i class="rf">{ref}</i>' if ref else '') + '</div></div>' for tag, no, m, qq, op, an, ref in pq)
        yrs = sorted({r[0] for r in pq}, key=lambda t: ORD[t])
        h.append(f'<div class="pblock"><h3 class="sh" style="color:{col}">PYQ CORNER <small>{len(pq)} ASLI CBSE SAWAAL · {" · ".join(y.replace("CBSE ", "") for y in yrs)} · SOURCE: CBSE</small></h3><div class="pyw">{it}</div></div>')
    pr = ''.join(f'<li>{q}</li>' for q, a in c['practice'])
    ky = ''.join(f'<div><b>{k + 1}.</b> {a}</div>' for k, (q, a) in enumerate(c['practice']))
    h.append(f'''<div class="pblock"><h3 class="sh" style="color:{col}">PRACTICE SHEET <small>khud solve karo</small></h3><ol class="pr">{pr}</ol>
<h3 class="sh" style="color:{col}">ANSWER KEY</h3><div class="key">{ky}</div></div></section>''')

# ---------- full solved papers ----------
SEC = [('A', 1, 16, 'Section A · 16 × 1 mark · MCQ + Assertion-Reason'), ('B', 17, 21, 'Section B · 5 × 2 marks'), ('C', 22, 28, 'Section C · 7 × 3 marks'), ('D', 29, 30, 'Section D · 2 × 4 marks · Case-based'), ('E', 31, 33, 'Section E · 3 × 5 marks')]
for P, nm, tag in PAPERS:
    h.append(f"""<section class="pgb"><div class="pph"><div class="ppk">FULLY SOLVED · OFFICIAL CBSE PAPER</div><div class="ppt">{P.P['title']}</div><div class="ppc">{P.P['code']}</div>
<div class="pps">{P.P['src']}</div><div class="ppi"><div><b>70</b>marks</div><div><b>33</b>questions</div><div><b>3 hrs</b>time</div><div><b>{P.P.get('year', '2026')}</b>paper</div></div></div>
<div class="how"><b>Kaise use karein:</b> 3 ghante ka timer lagao aur bina solution dekhe paper do. Phir har sawaal ka solution aur step-marks dekh ke khud ko check karo. OR wale sawaalon mein dono parts solved hain.</div>
<div class="arn" style="margin-top:3mm">A-R options (Q13–Q16): (A) {AR_OPTS[0]} · (B) {AR_OPTS[1]} · (C) {AR_OPTS[2]} · (D) {AR_OPTS[3]}</div>""")
    for sc, a, b, nm2 in SEC:
        h.append(f'<div class="psec">{nm2}</div>')
        for no, m, ch, qq, op, st, an in P.Q:
            if not a <= no <= b: continue
            ops = ('<div class="op">' + ''.join(f'<span>({LL[o]}) {t}</span>' for o, t in enumerate(op)) + '</div>') if isinstance(op, list) else ''
            stp = ''.join(f'<div class="s">{t}</div><span class="m">{mk}</span>' for t, mk in st)
            h.append(f'<div class="qb"><div class="q"><span class="src" style="color:{COL[ch - 1]}">CH {ch} · {m} MARK{"S" if m > 1 else ""}</span>Q{no}. {qq}{ops}</div><div class="st">{stp}</div><div class="ans">Answer: {an}</div></div>')
    h.append('</section>')
# ---------- last 10 minutes ----------
cards = ''.join(f'<div class="lc"><div class="lh" style="background:{COL[i]}">{c["n"]}. {c["name"]}</div>' + ''.join(f'<div class="lf">{bd}</div>' for hd, bd in c['formulas'][:5]) + '</div>' for i, c in enumerate(CH))
h.append(f'''<section class="pgb"><div class="chh" style="background:#14223f"><div class="cn">EXAM DAY</div><div class="ct">Last-10-Minute Revision Sheet</div><div class="cu">Sirf ye dekh ke jaana</div></div><div class="last">{cards}</div>
<div class="tip" style="margin-top:5mm">✅ Paper mein: 15 min reading time mein Section E (5 marks) ke OR choose kar lo · numericals mein formula → values → answer with unit · reactions mein conditions (catalyst, temperature) arrow ke upar likho · structures neat banao.</div></section>''')
h.append('</body></html>')
open('src/crash.html', 'w').write('\n'.join(h))
subprocess.run(['node', '-e', r'''
const katex=require('./node_modules/katex'),fs=require('fs');require('./node_modules/katex/dist/contrib/mhchem.js');
let s=fs.readFileSync('src/crash.html','utf8');
s=s.replace(/\$([^$]+?)\$/g,(m,t)=>katex.renderToString(t,{throwOnError:true}));
fs.writeFileSync('src/crash_out.html',s);'''], check=True)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page()
    pg.goto('file://' + os.path.abspath('src/crash_out.html')); pg.wait_for_timeout(1200)
    foot = '<div style="width:100%;font:700 8px Helvetica,Arial;color:#8a94a8;padding:0 15mm;display:flex;justify-content:space-between"><span>MOMENTIX · Class 12 Chemistry Crash Course 2027</span><span><span class="pageNumber"></span> / <span class="totalPages"></span></span></div>'
    pg.pdf(path='out/Class12_Chemistry_Crash_Course_2027.pdf', format='A4', print_background=True, display_header_footer=True,
           header_template='<div></div>', footer_template=foot, margin=dict(top='14mm', bottom='16mm', left='14mm', right='14mm'))
    b.close()
print(subprocess.run(['pdfinfo', 'out/Class12_Chemistry_Crash_Course_2027.pdf'], capture_output=True, text=True).stdout.split('Pages:')[1].split('\n')[0].strip(), 'pages')

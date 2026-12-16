"""60-din Class 12 PCM timetable (16 Dec 2026 -> 9 Mar 2027) -> Class12_60_Din_Timetable.pdf"""
import datetime as D, html
from playwright.sync_api import sync_playwright
PHY = [('Electric Charges & Fields', 3), ('Electrostatic Potential & Capacitance', 5), ('Current Electricity', 5), ('Moving Charges & Magnetism', 4), ('Magnetism & Matter', 2),
       ('Electromagnetic Induction', 3), ('Alternating Current', 3), ('Electromagnetic Waves', 1), ('Ray Optics & Optical Instruments', 5), ('Wave Optics', 3),
       ('Dual Nature of Radiation & Matter', 2), ('Atoms', 2), ('Nuclei', 2), ('Semiconductor Electronics', 4)]
CHE = [('Solutions', 4), ('Electrochemistry', 5), ('Chemical Kinetics', 4), ('d- & f-Block Elements', 4), ('Coordination Compounds', 5), ('Haloalkanes & Haloarenes', 4),
       ('Alcohols, Phenols & Ethers', 4), ('Aldehydes, Ketones & Carboxylic Acids', 6), ('Amines', 4), ('Biomolecules', 4)]
MAT = [('Relations & Functions', 3), ('Inverse Trigonometric Functions', 2), ('Matrices', 3), ('Determinants', 3), ('Continuity & Differentiability', 5), ('Applications of Derivatives', 4),
       ('Integrals', 6), ('Applications of Integrals', 2), ('Differential Equations', 4), ('Vectors', 3), ('Three-Dimensional Geometry', 3), ('Linear Programming', 2), ('Probability', 4)]
for L in (PHY, CHE, MAT): assert sum(d for _, d in L) == 44, (L[0], sum(d for _, d in L))
start = D.date(2026, 12, 16); days = [start + D.timedelta(i) for i in range((D.date(2027, 3, 9) - start).days + 1)]
def expand(L):
    out = []
    for name, d in L: out += [f'{name}' + (f' <i>({k + 1}/{d})</i>' if d > 1 else '') for k in range(d)]
    return out
P, C, M = expand(PHY), expand(CHE), expand(MAT)
rows = []
for i, d in enumerate(days):
    k = d.strftime('%a'); ds = d.strftime('%d %b')
    if d <= D.date(2027, 1, 28): r = (P[i], C[i], M[i], 'ph1')
    elif d <= D.date(2027, 1, 31): r = ('Backlog + formula sheet', 'Backlog + reactions list', 'Backlog + formula sheet', 'buf')
    elif d <= D.date(2027, 2, 15):
        n = (d - D.date(2027, 2, 1)).days
        phy = 'Full paper (3 hr timer) + check with marking scheme' if n % 2 == 0 else 'PYQ chapter-wise: weak chapters + derivations'
        oth = ('Chemistry: 1 PYQ set (reactions + numericals)' if n % 2 == 0 else 'Maths: 1 PYQ set (calculus focus)')
        r = (phy, oth.split(': ', 1)[1] if oth.startswith('Chemistry') else '—', oth.split(': ', 1)[1] if oth.startswith('Maths') else '—', 'ph2')
        if d == D.date(2027, 2, 15): r = ('Light revision: formulas, derivations, diagrams. Sleep by 10:30 pm', '—', '—', 'eve')
    elif d == D.date(2027, 2, 16): r = ('PHYSICS BOARD EXAM', '', '', 'exam')
    elif d <= D.date(2027, 2, 26):
        n = (d - D.date(2027, 2, 17)).days
        ch = ['Solutions + Electrochemistry', 'Kinetics + full paper', 'd & f-Block + Coordination', 'Haloalkanes + Alcohols', 'Full paper (3 hr) + marking scheme',
              'Aldehydes & Ketones (5-marker)', 'Amines + Biomolecules', 'Full paper (3 hr) + named reactions', 'Weak chapters + all PYQs once more', 'Light revision: reactions, formulas. Sleep early'][n]
        r = ('—', ch, 'Light: 1 hr formula revision' if n % 3 == 0 and n < 9 else '—', 'ph3' if n < 9 else 'eve')
    elif d == D.date(2027, 2, 27): r = ('', 'CHEMISTRY BOARD EXAM', '', 'exam')
    elif d <= D.date(2027, 3, 3): r = ('—', '—', ['Calculus PYQs', 'Algebra + Vectors + 3D PYQs', 'Full paper (3 hr)', 'LPP + Probability + weak chapters'][(d - D.date(2027, 2, 28)).days], 'ph4')
    elif d == D.date(2027, 3, 4): r = ('—', '—', 'English Core: sample paper + writing formats', 'ph4')
    elif d == D.date(2027, 3, 5): r = ('ENGLISH CORE BOARD EXAM', '', '', 'exam')
    elif d <= D.date(2027, 3, 7): r = ('—', '—', ['Full paper (3 hr) + marking scheme', 'Full paper (3 hr) + mistakes list'][(d - D.date(2027, 3, 6)).days], 'ph4')
    elif d == D.date(2027, 3, 8): r = ('—', '—', 'Light revision: formulas + mistakes list. Sleep early', 'eve')
    else: r = ('', '', 'MATHS BOARD EXAM', 'exam')
    rows.append((i + 1, ds, k) + r)
def row(n, ds, k, p, c, m, cls):
    if cls == 'exam': return f'<tr class="exam"><td>{n}</td><td>{ds}<br><small>{k}</small></td><td colspan="3">🎯 {p or c or m} · 10:30 am</td><td>☐</td></tr>'
    return f'<tr class="{cls}"><td>{n}</td><td>{ds}<br><small>{k}</small></td><td>{p}</td><td>{c}</td><td>{m}</td><td>☐</td></tr>'
PH = [('ph1', 'PHASE 1 · 16 Dec – 31 Jan', 'Syllabus khatam. Roz teeno subjects, ek-ek slot (2–2.5 hr). 29–31 Jan buffer for backlog.'),
      ('ph2', 'PHASE 2 · 1 – 15 Feb', 'Sirf PYQs + sample papers, 3 ghante ka timer laga ke. Har paper ke baad marking scheme se check.'),
      ('ph3', 'PHASE 3 · 17 – 26 Feb', 'Physics ke baad 10 din ka gap = Chemistry revision. Waste bilkul mat karna.'),
      ('ph4', 'PHASE 4 · 28 Feb – 8 Mar', 'Maths PYQs + full papers (English Core 5 Mar beech mein).')]
css = open('style.css').read()
body = f'''<section class="cover"><div class="brand">MOMENTIX STUDY</div><h1>60 DIN<br><span>KA PLAN</span></h1><p class="sub">Class 12 · PCM · CBSE Boards 2027<br>Day-by-day timetable: 16 Dec 2026 → 9 Mar 2027</p>
<div class="dates"><div style="--c:#4da3ff"><b>PHYSICS</b><span>16 FEB</span></div><div style="--c:#3ee07a"><b>CHEMISTRY</b><span>27 FEB</span></div><div style="--c:#ffb020"><b>ENGLISH</b><span>5 MAR</span></div><div style="--c:#ff7a45"><b>MATHS</b><span>9 MAR</span></div></div>
<p class="src">Exam dates: CBSE Class 12 date sheet 2027 (cbse.gov.in), all papers 10:30 am. Plan by Momentix Study — ek suggested plan hai, apni speed ke hisaab se adjust karo.</p></section>
<section class="how"><h2>Kaise use karein</h2><div class="phases">{"".join(f'<div class="phase {c}"><b>{t}</b><p>{d}</p></div>' for c, t, d in PH)}</div>
<ul><li><b>Roz 3 slots:</b> Physics, Chemistry, Maths — har slot 2 se 2.5 ghante. School/coaching ke baad bhi ho jaata hai.</li><li><b>Har din ☐ tick karo.</b> Din chhoot gaya? Next buffer day (29–31 Jan) mein cover karo, aage ka plan mat todna.</li>
<li><b>Har chapter ke end:</b> NCERT examples + intext + us chapter ke last 5 saal ke PYQs.</li><li><b>Raat ko 15 min:</b> aaj ke formulas / reactions ek page pe likho. Yahi tumhari last-day revision sheet banegi.</li>
<li><b>Exam se pehle wali raat:</b> naya kuch nahi. Sirf revision sheet + 7–8 ghante neend.</li></ul></section>
<section class="tt"><table><thead><tr><th>#</th><th>Date</th><th class="p">⚛️ Physics</th><th class="c">🧪 Chemistry</th><th class="m">📐 Maths</th><th>✓</th></tr></thead><tbody>{"".join(row(*r) for r in rows)}</tbody></table></section>
<section class="end"><h2>Syllabus + PYQs + solved papers, sab ek jagah</h2><p>Class 12 Crash Course: Physics · Chemistry · Maths — poora syllabus chapter-wise, important topics, PYQs 2022–2026, solved sample papers step-by-step (CBSE marking scheme).</p>
<div class="price"><div><b>Koi 2 courses</b><span>₹148</span></div><div><b>Teeno (PCM)</b><span>₹197</span></div></div><a href="https://momentixstudy.com/class12">momentixstudy.com/class12</a><p class="small">Sirf jaankari ke liye: ye ek suggested study plan hai. Exam dates/time ke liye CBSE ki official date sheet dekho.</p></section>'''
open('timetable.html', 'w').write(f'<!doctype html><html><head><meta charset="utf-8"><style>{css}</style></head><body>{body}</body></html>')
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(); pg.goto('file://' + __import__('os').path.abspath('timetable.html')); pg.wait_for_timeout(500)
    pg.pdf(path='Class12_60_Din_Timetable.pdf', format='A4', print_background=True, margin={'top': '0', 'bottom': '0', 'left': '0', 'right': '0'}); b.close()
print('rows', len(rows))

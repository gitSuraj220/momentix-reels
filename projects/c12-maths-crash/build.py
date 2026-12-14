import subprocess, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.chdir(os.path.dirname(os.path.abspath(__file__)))
from content import CH, UNITS
from content_extra import EX, AR_OPTS
COL = ['#4ea1ff', '#19a37e', '#ff9a3c', '#a77bff', '#d7262e', '#1c7ed6', '#e0457b', '#0f9d8a', '#f2a900', '#6c5ce7', '#00a8cc', '#e17055', '#2d9c4a']
css = open('style.css').read()
h = [f'<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="../node_modules/katex/dist/katex.css"><style>{css}</style></head><body>']
# ---------- cover ----------
h.append('''<section class="cover"><div class="ck">CBSE · CLASS 12 · BOARDS 2027</div><h1>MATHS<br><span>CRASH COURSE</span></h1>
<p class="cs">All 13 chapters · formula sheets · solved board-style questions with step marks · practice sheets with answer keys · last-10-minute revision sheet</p>
<div class="cgrid">''' + ''.join(f'<div style="background:{COL[i]}"><b>{c["n"]:02d}</b>{c["name"]}</div>' for i, c in enumerate(CH)) + '''</div>
<div class="cfoot"><div><b>80</b>marks</div><div><b>38</b>questions</div><div><b>3 hrs</b>paper</div><div><b>9 MAR</b>2027</div></div><div class="brand">MOMENTIX</div></section>''')
# ---------- contents + weightage + pattern ----------
rows = ''.join(f'<tr><td>Unit {u}</td><td>{nm}</td><td>Ch {chs}</td><td class="mk">{mk}</td><td><div class="bar" style="width:{mk*5}mm"></div></td></tr>' for u, nm, chs, mk in UNITS)
toc = ''.join(f'<li><span class="dot" style="background:{COL[i]}">{c["n"]}</span>{c["name"]}<em>{c["unit"]}</em></li>' for i, c in enumerate(CH))
h.append(f'''<section class="pgb"><h2 class="sec">MARKS WEIGHTAGE <small>CBSE 2026-27</small></h2>
<table class="wt"><tr><th>Unit</th><th>Topic</th><th>Chapters</th><th>Marks</th><th></th></tr>{rows}<tr class="tot"><td></td><td>Total (theory)</td><td></td><td class="mk">80</td><td></td></tr></table>
<div class="tip">⭐ Calculus (Ch 5–9) alone = <b>35/80</b>. Pehle Calculus pakka karo, phir Vectors + 3D (14).</div>
<h2 class="sec" style="margin-top:7mm">PAPER PATTERN <small>CBSE SQP 2026-27</small></h2>
<div class="pat">
<div><b>A</b>20 × 1<br><small>18 MCQ + 2 Assertion-Reason</small><i>20</i></div>
<div><b>B</b>5 × 2<br><small>Very short answer</small><i>10</i></div>
<div><b>C</b>6 × 3<br><small>Short answer</small><i>18</i></div>
<div><b>D</b>4 × 5<br><small>Long answer</small><i>20</i></div>
<div><b>E</b>3 × 4<br><small>Case-based</small><i>12</i></div></div>
<h2 class="sec" style="margin-top:7mm">CONTENTS</h2><ol class="toc">{toc}<li><span class="dot" style="background:#14223f">★</span>Last-10-Minute Revision Sheet<em>Exam ke din</em></li></ol>
<div class="how"><b>Kaise use karein:</b> har chapter mein pehle Formula Sheet padho → Solved Questions mein step marks dekho → Practice Sheet khud solve karo → Answer Key se check karo. Galat hue sawaal ek notebook mein likho aur 1-3-7 din baad dobara karo.</div></section>''')
# ---------- chapters ----------
for i, c in enumerate(CH):
    col = COL[i]
    fm = ''.join(f'<div class="fr">{"<b>" + hd + "</b>" if hd else ""}<div>{bd}</div></div>' for hd, bd in c['formulas'])
    tr = ''.join(f'<div class="tk">💡 {t}</div>' for t in c['tricks'])
    h.append(f'''<section class="pgb"><div class="chh" style="background:{col}"><div class="cn">CHAPTER {c["n"]}</div><div class="ct">{c["name"]}</div><div class="cu">{c["unit"]}</div></div>
<h3 class="sh" style="color:{col}">FORMULA SHEET</h3><div class="fs">{fm}</div><h3 class="sh" style="color:{col}">BOARD TRICKS</h3>{tr}''')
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
<h3 class="sh" style="color:{col}">CASE-BASED QUESTION <small>SECTION E · 4 MARKS · SOLVED</small></h3><div class="case"><div class="ctt" style="background:{col}">CASE: {cs['title']}</div><div class="ctx">{cs['text']}</div>{cp}</div>
<h3 class="sh" style="color:{col}">MCQ ANSWER KEY</h3><div class="key">{mk}</div></div>''')
    pr = ''.join(f'<li>{q}</li>' for q, a in c['practice'])
    ky = ''.join(f'<div><b>{k + 1}.</b> {a}</div>' for k, (q, a) in enumerate(c['practice']))
    h.append(f'''<div class="pblock"><h3 class="sh" style="color:{col}">PRACTICE SHEET <small>khud solve karo</small></h3><ol class="pr">{pr}</ol>
<h3 class="sh" style="color:{col}">ANSWER KEY</h3><div class="key">{ky}</div></div></section>''')
# ---------- last 10 minutes ----------
cards = ''.join(f'<div class="lc"><div class="lh" style="background:{COL[i]}">{c["n"]}. {c["name"]}</div>' + ''.join(f'<div class="lf">{bd}</div>' for hd, bd in c['formulas'][:5]) + '</div>' for i, c in enumerate(CH))
h.append(f'''<section class="pgb"><div class="chh" style="background:#14223f"><div class="cn">EXAM DAY</div><div class="ct">Last-10-Minute Revision Sheet</div><div class="cu">Sirf ye dekh ke jaana</div></div><div class="last">{cards}</div>
<div class="tip" style="margin-top:5mm">✅ Paper mein: 15 min reading time mein pehle Section E (case-based, 12 marks) aur D dekh lo · har step likho · units aur "+ C" mat bhoolna · graph/figure neat banao.</div></section>''')
h.append('</body></html>')
open('src/crash.html', 'w').write('\n'.join(h))
subprocess.run(['node', '-e', r'''
const katex=require('./node_modules/katex'),fs=require('fs');
let s=fs.readFileSync('src/crash.html','utf8');
s=s.replace(/\$([^$]+?)\$/g,(m,t)=>katex.renderToString(t,{throwOnError:true}));
fs.writeFileSync('src/crash_out.html',s);'''], check=True)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page()
    pg.goto('file://' + os.path.abspath('src/crash_out.html')); pg.wait_for_timeout(1200)
    foot = '<div style="width:100%;font:700 8px Helvetica,Arial;color:#8a94a8;padding:0 15mm;display:flex;justify-content:space-between"><span>MOMENTIX · Class 12 Maths Crash Course 2027</span><span><span class="pageNumber"></span> / <span class="totalPages"></span></span></div>'
    pg.pdf(path='out/Class12_Maths_Crash_Course_2027.pdf', format='A4', print_background=True, display_header_footer=True,
           header_template='<div></div>', footer_template=foot, margin=dict(top='14mm', bottom='16mm', left='14mm', right='14mm'))
    b.close()
print(subprocess.run(['pdfinfo', 'out/Class12_Maths_Crash_Course_2027.pdf'], capture_output=True, text=True).stdout.split('Pages:')[1].split('\n')[0].strip(), 'pages')

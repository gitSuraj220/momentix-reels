"""Build the full Physics Complete Board Pack PDF.

Cover + how-to + contents (pages 1-3), the 14 chapters with continuous page
numbers (in-text "p. N" references shifted to match), a bonus divider and the
Last 10 Minute Sheet. Page numbers equal PDF page numbers.
"""
import os, re, sys, threading, http.server, socketserver
from playwright.sync_api import sync_playwright
from pypdf import PdfReader, PdfWriter

HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
KIT, BUILD = 'kit', 'build'
os.makedirs(BUILD, exist_ok=True)
BONUS = '../physics12-sheet/final/Class12_Physics_Last_10_Min_Sheet.pdf'
OUT = 'final/Physics_Complete_Board_Pack.pdf'
FRONT = 3

UNITS = [  # (label, marks, [chapters])
 ('Unit I · Electrostatics', 'Units I–II · 16 marks', [1, 2]),
 ('Unit II · Current Electricity', None, [3]),
 ('Unit III · Magnetic Effects of Current and Magnetism', 'Units III–IV · 17 marks', [4, 5]),
 ('Unit IV · EMI and Alternating Currents', None, [6, 7]),
 ('Unit V · Electromagnetic Waves', 'Units V–VI · 18 marks', [8]),
 ('Unit VI · Optics', None, [9, 10]),
 ('Unit VII · Dual Nature of Radiation and Matter', 'Units VII–VIII · 12 marks', [11]),
 ('Unit VIII · Atoms and Nuclei', None, [12, 13]),
 ('Unit IX · Electronic Devices', 'Unit IX · 7 marks', [14]),
]

src = {n: open(f'{KIT}/ch{n:02d}.html').read() for n in range(1, 15)}
pages = {n: src[n].count('class="pg"') for n in src}
title = {n: re.search(r'<h1>(.*?)</h1>', src[n], re.S).group(1).replace('<br>', ' ') for n in src}
start, p = {}, FRONT + 1
for n in range(1, 15):
    start[n] = p; p += pages[n]
P_BONUS = p
bonus_n = len(PdfReader(BONUS).pages)
total = P_BONUS + bonus_n

# --- chapter copies with shifted numbers -------------------------------------
REF = re.compile(r'\b(pp?)\. (\d+)(?:([–-])(\d+))?')
for n in src:
    off = start[n] - 1
    s = src[n]
    s = re.sub(r'(<span class="pn">)(\d+)(</span>)', lambda m: f'{m.group(1)}{int(m.group(2)) + off}{m.group(3)}', s)
    def ref(m):
        a = int(m.group(2))
        if a > pages[n]:
            print(f'  !! ch{n:02d}: reference {m.group(0)} beyond chapter length')
        r = f'{m.group(1)}. {a + off}'
        if m.group(4): r += f'{m.group(3)}{int(m.group(4)) + off}'
        return r
    # only shift references in prose, never inside KaTeX ($...$)
    parts = re.split(r'(\$[^$]*\$)', s)
    s = ''.join(x if x.startswith('$') else REF.sub(ref, x) for x in parts)
    open(f'{KIT}/_book_ch{n:02d}.html', 'w').write(s)

# --- front matter ----------------------------------------------------------
cnt = lambda pat: sum(len(re.findall(pat, src[n])) for n in src)
prac = sum(len(re.findall(r'<li', m.group(1))) for n in src for m in re.finditer(r'<ol class="prac">(.*?)</ol>', src[n], re.S))
rows = []
for label, marks, chs in UNITS:
    rows.append(f'<tr class="unit"><td colspan="4">{label}{f"<span>{marks}</span>" if marks else ""}</td></tr>')
    for n in chs:
        rows.append(f'<tr><td class="n">Ch {n}</td><td class="t">{title[n]}</td><td class="np">{pages[n]} pages</td><td class="pp">{start[n]}</td></tr>')
rows.append(f'<tr class="bonus"><td class="n">Bonus</td><td class="t">Last 10 Minute Sheet</td><td class="np">{bonus_n} pages</td><td class="pp">{P_BONUS}</td></tr>')
f = open(f'{KIT}/front.tpl.html').read()
for k, v in {'N_DER': cnt(r'>DERIVATION ·'), 'N_EX': cnt(r'>SOLVED EXAMPLE'), 'N_PYQ': cnt(r'class="pyq"'),
             'N_PRAC': prac, 'N_QC': cnt(r'Quick check ·'), 'N_BONUS': bonus_n, 'N_PAGES': total,
             'P_BONUS': P_BONUS, 'TOC': '\n'.join(rows)}.items():
    f = f.replace('{{' + k + '}}', str(v))
open(f'{KIT}/_book_front.html', 'w').write(f)
open(f'{KIT}/_book_cover.html', 'w').write(open(f'{KIT}/cover.html').read())

# --- render ------------------------------------------------------------------
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = socketserver.TCPServer(('127.0.0.1', 0), Q); threading.Thread(target=srv.serve_forever, daemon=True).start()
FIT = "[...document.querySelectorAll('.pg')].map((p,i)=>{const ft=p.querySelector('.ft');if(!ft)return [i+1,999];const f=ft.getBoundingClientRect().top;const kids=[...p.children].filter(c=>!['ft','rh','edge','art','in'].some(k=>c.classList.contains(k)));const m=kids.length?Math.max(...kids.map(c=>c.getBoundingClientRect().bottom)):0;return [i+1, Math.round(f-m)]})"
bad = []
with sync_playwright() as pw:
    b = pw.chromium.launch()
    for name in ['cover', 'front'] + [f'ch{n:02d}' for n in range(1, 15)]:
        pg = b.new_page(); pg.on('pageerror', lambda e: print('ERR', e))
        pg.goto(f'http://127.0.0.1:{srv.server_address[1]}/{KIT}/_book_{name}.html'); pg.wait_for_function('window.READY'); pg.wait_for_timeout(400)
        fit = pg.evaluate(FIT); ke = pg.evaluate("document.querySelectorAll('.katex-error').length")
        neg = [x for x in fit if x[1] < 0]
        print(name, fit, 'katex', ke)
        if neg or ke: bad.append((name, neg, ke))
        if name == 'cover':  # chalk filters rasterise badly in print: use a sharp screenshot instead
            pg.close(); pg = b.new_page(viewport={'width': 794, 'height': 1123}, device_scale_factor=3)
            pg.goto(f'http://127.0.0.1:{srv.server_address[1]}/{KIT}/_book_cover.html'); pg.wait_for_function('window.READY'); pg.wait_for_timeout(600)
            pg.screenshot(path=f'{BUILD}/cover.png'); pg.close()
            from PIL import Image
            im = Image.open(f'{BUILD}/cover.png').convert('RGB'); im.save('final/Physics_Pack_Cover.jpg', quality=92)
            im.save(f'{BUILD}/cover.pdf', 'PDF', resolution=288.0)
            continue
        pg.add_style_tag(content='body{background:#fff}.pg{margin:0}'); pg.emulate_media(media='print')
        pg.pdf(path=f'{BUILD}/{name}.pdf', format='A4', print_background=True, margin={'top': '0', 'bottom': '0', 'left': '0', 'right': '0'})
        pg.close()
    b.close()
srv.shutdown()
if bad: print('PROBLEMS', bad); sys.exit(1)

# --- merge -------------------------------------------------------------------
w = PdfWriter()
fr = PdfReader(f'{BUILD}/front.pdf')
w.add_page(PdfReader(f'{BUILD}/cover.pdf').pages[0])
for i in range(1, FRONT): w.add_page(fr.pages[i])
for n in range(1, 15):
    for pgx in PdfReader(f'{BUILD}/ch{n:02d}.pdf').pages: w.add_page(pgx)
w.add_page(fr.pages[FRONT])
for pgx in PdfReader(BONUS).pages: w.add_page(pgx)
assert len(w.pages) == total, (len(w.pages), total)
w.add_outline_item('Cover', 0); w.add_outline_item('How to use this pack', 1); w.add_outline_item('Contents', 2)
for n in range(1, 15): w.add_outline_item(f'Ch {n} · {title[n]}', start[n] - 1)
w.add_outline_item('Bonus · Last 10 Minute Sheet', P_BONUS - 1)
w.add_metadata({'/Title': 'Physics Complete Board Pack · CBSE Class 12 · 2026-27', '/Author': 'Momentix'})
w.page_mode = '/UseOutlines'
with open(OUT, 'wb') as fh: w.write(fh)
print('pages', total, 'chapter starts', start, 'bonus', P_BONUS, '->', OUT, os.path.getsize(OUT) // 1024, 'KB')

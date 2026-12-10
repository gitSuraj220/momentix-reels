"""Build the full Class 10 Science Complete Board Pack PDF.

Cover + how-to + contents (pages 1-3), the 14 chapters, a bonus divider and the formula sheet, with continuous
page numbers (in-text "p. N" references shifted to match). Page numbers equal
PDF page numbers.
"""
import os, re, sys, threading, http.server, socketserver
from playwright.sync_api import sync_playwright
from pypdf import PdfReader, PdfWriter

HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
KIT, BUILD = 'kit', 'build'
os.makedirs(BUILD, exist_ok=True)
OUT = 'final/Science_Complete_Board_Pack.pdf'
FRONT = 3
BONUS = '../class10-science-plan/final/Class10_Science_Plan_Sheet.pdf'
NCH = 13

UNIT = {1: 'I · Chemistry', 2: 'I · Chemistry', 3: 'I · Chemistry', 4: 'I · Chemistry', 5: 'II · Biology', 6: 'II · Biology',
        7: 'II · Biology', 8: 'II · Biology', 9: 'III · Light', 10: 'III · Light', 11: 'IV · Current', 12: 'IV · Current',
        13: 'V · Environment'}

src = {n: open(f'{KIT}/ch{n:02d}.html').read() for n in range(1, NCH + 1)}
pages = {n: src[n].count('class="pg"') for n in src}
title = {n: re.sub(r'\s+', ' ', re.search(r'<h1>(.*?)</h1>', src[n], re.S).group(1).replace('<br>', ' ')) for n in src}
start, p = {}, FRONT + 1
for n in range(1, NCH + 1):
    start[n] = p; p += pages[n]
P_BONUS = p
bonus_n = len(PdfReader(BONUS).pages)
total = P_BONUS + bonus_n

REF = re.compile(r'\b(pp?)\. (\d+)(?:([–-])(\d+))?')
for n in src:
    off = start[n] - 1
    s = re.sub(r'(<span class="pn">)(\d+)(</span>)', lambda m: f'{m.group(1)}{int(m.group(2)) + off}{m.group(3)}', src[n])
    def ref(m):
        a = int(m.group(2))
        if a > pages[n]: print(f'  !! ch{n:02d}: reference {m.group(0)} beyond chapter length')
        r = f'{m.group(1)}. {a + off}'
        if m.group(4): r += f'{m.group(3)}{int(m.group(4)) + off}'
        return r
    parts = re.split(r'(\$[^$]*\$)', s)
    s = ''.join(x if x.startswith('$') else REF.sub(ref, x) for x in parts)
    open(f'{KIT}/_book_ch{n:02d}.html', 'w').write(s)

cnt = lambda pat: sum(len(re.findall(pat, src[n])) for n in src)
prac = sum(len(re.findall(r'<li', m.group(1))) for n in src for m in re.finditer(r'<ol class="prac"[^>]*>(.*?)</ol>', src[n], re.S))
import subprocess
def _eq(n):
    w = subprocess.run(['python3', 'chk.py', f'src/ch{n:02d}.src.html'], capture_output=True, text=True).stdout.strip().split()
    return int(w[-5]) - int(w[-2])   # balanced equations (skeletal practice ones excluded)
n_eq = sum(_eq(n) for n in range(1, NCH + 1))
vals = {'N_EX': cnt(r'>SOLVED EXAMPLE') + cnt(r'>KEY (?:REACTION|PROCESS|CROSS)'), 'N_PYQ': cnt(r'class="pyq"'), 'N_PRAC': prac, 'N_QC': cnt(r'Quick check ·'),
        'N_EQ': n_eq, 'N_PAGES': total, 'N_BONUS': bonus_n, 'P_BONUS': P_BONUS}
rows = [f'<tr><td class="n">Ch {n}</td><td class="t">{title[n]}</td><td class="u">Unit {UNIT[n]}</td>'
        f'<td class="np">{pages[n]} pages</td><td class="pp">{start[n]}</td></tr>' for n in range(1, NCH + 1)]
rows.append(f'<tr class="bonus"><td class="n">Bonus</td><td class="t">73-Day Plan + Last 10 Min Sheet</td><td class="u">All units</td><td class="np">{bonus_n} pages</td><td class="pp">{P_BONUS}</td></tr>')
vals['TOC'] = '\n'.join(rows)
for name in ['front', 'cover']:
    f = open(f'{KIT}/{name}.tpl.html').read()
    for k, v in vals.items(): f = f.replace('{{' + k + '}}', str(v))
    assert '{{' not in f, name
    open(f'{KIT}/_book_{name}.html', 'w').write(f)
print(vals | {'TOC': '…'})

class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = socketserver.TCPServer(('127.0.0.1', 0), Q); threading.Thread(target=srv.serve_forever, daemon=True).start()
URL = f'http://127.0.0.1:{srv.server_address[1]}/{KIT}/_book_'
FIT = "[...document.querySelectorAll('.pg')].map((p,i)=>{const ft=p.querySelector('.ft');if(!ft)return [i+1,999];const f=ft.getBoundingClientRect().top;const kids=[...p.children].filter(c=>!['ft','rh','edge','art','in'].some(k=>c.classList.contains(k)));const m=kids.length?Math.max(...kids.map(c=>c.getBoundingClientRect().bottom)):0;return [i+1, Math.round(f-m)]})"
bad = []
with sync_playwright() as pw:
    b = pw.chromium.launch()
    for name in ['cover', 'front'] + [f'ch{n:02d}' for n in range(1, NCH + 1)]:
        if name == 'cover':  # chalk filter rasterises badly in print: use a sharp screenshot
            pg = b.new_page(viewport={'width': 794, 'height': 1123}, device_scale_factor=3)
            pg.goto(URL + 'cover.html'); pg.wait_for_function('window.READY'); pg.wait_for_timeout(600)
            pg.screenshot(path=f'{BUILD}/cover.png'); pg.close()
            from PIL import Image
            im = Image.open(f'{BUILD}/cover.png').convert('RGB'); im.save('final/Science_Pack_Cover.jpg', quality=92)
            im.save(f'{BUILD}/cover.pdf', 'PDF', resolution=288.0)
            continue
        pg = b.new_page(); pg.on('pageerror', lambda e: print('ERR', e))
        pg.goto(URL + name + '.html'); pg.wait_for_function('window.READY'); pg.wait_for_timeout(400)
        fit = pg.evaluate(FIT); ke = pg.evaluate("document.querySelectorAll('.katex-error').length")
        neg = [x for x in fit if x[1] < 0]
        print(name, fit, 'katex', ke)
        if neg or ke: bad.append((name, neg, ke))
        pg.add_style_tag(content='body{background:#fff}.pg{margin:0}'); pg.emulate_media(media='print')
        pg.pdf(path=f'{BUILD}/{name}.pdf', format='A4', print_background=True, margin={'top': '0', 'bottom': '0', 'left': '0', 'right': '0'})
        pg.close()
    b.close()
srv.shutdown()
if bad: print('PROBLEMS', bad); sys.exit(1)

w = PdfWriter()
w.add_page(PdfReader(f'{BUILD}/cover.pdf').pages[0])
fr = PdfReader(f'{BUILD}/front.pdf')
for i in range(FRONT - 1): w.add_page(fr.pages[i])
for n in range(1, NCH + 1):
    for pgx in PdfReader(f'{BUILD}/ch{n:02d}.pdf').pages: w.add_page(pgx)
w.add_page(fr.pages[FRONT - 1])
for pgx in PdfReader(BONUS).pages: w.add_page(pgx)
assert len(w.pages) == total, (len(w.pages), total)
w.add_outline_item('Cover', 0); w.add_outline_item('How to use this pack', 1); w.add_outline_item('Contents', 2)
for n in range(1, NCH + 1): w.add_outline_item(f'Ch {n} · {title[n]}', start[n] - 1)
w.add_outline_item('Bonus · 73-Day Plan + Last 10 Min Sheet', P_BONUS - 1)
w.add_metadata({'/Title': 'Science Complete Board Pack · CBSE Class 10 · 2026-27', '/Author': 'Momentix'})
w.page_mode = '/UseOutlines'
with open(OUT, 'wb') as fh: w.write(fh)
print('pages', total, 'starts', start, '->', OUT, os.path.getsize(OUT) // 1024, 'KB')

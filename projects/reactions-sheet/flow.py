"""Auto-paginate a chapter: src/chNN.src.html (blocks in reading order; <!--PAGE--> marks are ignored except
<!--BREAK--> which forces a new page) -> kit/chNN.html, packing whole blocks into A4 pages.
usage: python3 flow.py chNN   (writes kit/chNN.html and prints spare px per page)"""
import sys, re, os, json, threading, http.server, socketserver, subprocess
from playwright.sync_api import sync_playwright
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
ch = sys.argv[1]
src = open(f'src/{ch}.src.html').read()
title = re.search(r'<!-- TITLE: (.*?) -->', src).group(1)
body = re.sub(r'<!-- TITLE: .*? -->', '', src).replace('<!--PAGE-->', '')
def split_prac(m):
    items = re.findall(r'<li>.*?</li>', m.group(1), re.S); out = []
    for i in range(0, len(items), 3):
        out.append(f'<ol class="prac" start="{i + 1}" style="margin-top:0;margin-bottom:0">' + ''.join(items[i:i + 3]) + '</ol>')
    return '\n'.join(out)
body = re.sub(r'<ol class="prac">(.*?)</ol>', split_prac, body, flags=re.S)
HEAD = open('wrap_head.html').read() if os.path.exists('wrap_head.html') else '''<!doctype html><html><head><meta charset="utf-8">
<link rel="stylesheet" href="katex/katex.min.css">
<script src="katex/katex.min.js"></script><script src="katex/mhchem.min.js"></script><script src="katex/auto-render.min.js"></script>
<link rel="stylesheet" href="pack.css">
</head><body>
'''
TAIL = '''<script>
renderMathInElement(document.body, { delimiters: [{ left: '$', right: '$', display: false }], throwOnError: false });
document.fonts.ready.then(() => { window.READY = true; });
</script>
</body></html>
'''
def page(i, inner):
    return f'''<div class="pg">
<div class="rh"><span><b>Boards 2027</b> · Class 10 Science</span><span>{title}</span></div>
<div class="edge"></div>
{inner}
<div class="ft"><span>Momentix · Class 10 Science · Important Reactions · Free</span><span class="pn">{i}</span></div>
</div>
'''
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = socketserver.TCPServer(('127.0.0.1', 0), Q); threading.Thread(target=srv.serve_forever, daemon=True).start()
URL = f'http://127.0.0.1:{srv.server_address[1]}/kit/'
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page()
    # 1) one tall page with every block, to read blocks and their heights
    tall = HEAD + '<style>.pg{height:auto!important;min-height:297mm}</style>' + page(1, body) + TAIL
    open('kit/_flow_measure.html', 'w').write(tall)
    pg.goto(URL + '_flow_measure.html'); pg.wait_for_function('window.READY'); pg.wait_for_timeout(300)
    info = pg.evaluate("""() => { const p = document.querySelector('.pg'); const ft = p.querySelector('.ft');
      const kids = [...p.children].filter(c => !['rh','edge','ft'].some(k => c.classList.contains(k)));
      const top0 = kids[0].getBoundingClientRect().top;
      return { tops: kids.map(c => c.getBoundingClientRect().top - top0), bots: kids.map(c => c.getBoundingClientRect().bottom - top0), html: kids.map(c => c.outerHTML), tags: kids.map(c => c.tagName + '.' + c.className) } }""")
    # 2) usable height on a real page: footer top minus first-block top, from a page with one block
    one = HEAD + page(1, info['html'][0]) + TAIL
    open('kit/_flow_one.html', 'w').write(one)
    pg.goto(URL + '_flow_one.html'); pg.wait_for_function('window.READY'); pg.wait_for_timeout(200)
    avail = pg.evaluate("() => { const p = document.querySelector('.pg'); return p.querySelector('.ft').getBoundingClientRect().top - p.children[2].getBoundingClientRect().top }") - 6
    b.close()
srv.shutdown(); os.remove('kit/_flow_measure.html'); os.remove('kit/_flow_one.html')
tops, bots, html, tags = info['tops'], info['bots'], info['html'], info['tags']
n = len(html)
keep = lambda i: tags[i].startswith('H2') or tags[i].startswith('H3') or 'sec-banner' in tags[i]
pages, start = [], 0
while start < n:
    end = start
    while end < n and bots[end] - tops[start] <= avail: end += 1
    if end == start: end = start + 1
    while end - 1 > start and keep(end - 1) and end < n: end -= 1   # no heading left alone at page bottom
    pages.append((start, end)); start = end
def fix(h, first):
    # first block on a page gets a small top margin
    return re.sub(r'^<(\w+)', lambda m: f'<{m.group(1)} data-first="1"', h, count=1) if first else h
out = HEAD + '<style>.pg>[data-first]{margin-top:1.5mm!important}</style>' + ''.join(page(i + 1, '\n'.join(fix(html[k], k == a and i > 0) for k in range(a, e))) for i, (a, e) in enumerate(pages)) + TAIL
open(f'kit/{ch}.html', 'w').write(out)
print(len(pages), 'pages, avail', round(avail))

import sys, os, threading, http.server, socketserver
from playwright.sync_api import sync_playwright
os.chdir(os.path.dirname(os.path.abspath(__file__)))
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = socketserver.TCPServer(('127.0.0.1', 0), Q); threading.Thread(target=srv.serve_forever, daemon=True).start()
with sync_playwright() as p:
    b = p.chromium.launch()
    for src, out in [a.split(':') for a in sys.argv[1:]]:
        pg = b.new_page(); pg.on('console', lambda m: print('CONSOLE', m.text)); pg.on('pageerror', lambda e: print('ERR', e))
        pg.goto(f'http://127.0.0.1:{srv.server_address[1]}/kit/{src}'); pg.wait_for_function('window.READY'); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(500)
        print(src, pg.evaluate("[...document.querySelectorAll('.pg')].map((p,i)=>{const c=p.querySelector('.cols');const f=p.querySelector('.foot').getBoundingClientRect();const boxes=[...p.querySelectorAll('.box')];const maxb=Math.max(...boxes.map(b=>b.getBoundingClientRect().bottom));return [i+1, c.scrollWidth>c.clientWidth+2?'OVERFLOW':'ok', Math.round(f.top-maxb)]})"))
        print('wide', pg.evaluate("[...document.querySelectorAll('.box')].flatMap(b=>{const r=b.getBoundingClientRect();return [...b.querySelectorAll('.katex, table, svg')].filter(k=>k.getBoundingClientRect().right>r.right+1).map(k=>b.querySelector('h2').textContent.slice(0,30)+' | '+k.textContent.slice(0,50))})"))
        print('katex errors', pg.evaluate("document.querySelectorAll('.katex-error').length"))
        pg.emulate_media(media='print')
        pg.pdf(path=out, format='A4', print_background=True, margin={'top': '0', 'bottom': '0', 'left': '0', 'right': '0'})
    b.close()

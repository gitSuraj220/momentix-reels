import sys, os, threading, http.server, socketserver
from playwright.sync_api import sync_playwright
os.chdir(os.path.dirname(os.path.abspath(__file__)))
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = socketserver.TCPServer(('127.0.0.1', 0), Q); threading.Thread(target=srv.serve_forever, daemon=True).start()
src, out = sys.argv[1], sys.argv[2]
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(); pg.on('pageerror', lambda e: print('ERR', e))
    pg.goto(f'http://127.0.0.1:{srv.server_address[1]}/kit/{src}'); pg.wait_for_function('window.READY'); pg.wait_for_timeout(400)
    print(pg.evaluate("[...document.querySelectorAll('.pg')].map((p,i)=>{const f=p.querySelector('.ft').getBoundingClientRect().top;const kids=[...p.children].filter(c=>!c.classList.contains('ft')&&!c.classList.contains('rh')&&!c.classList.contains('edge'));const m=Math.max(...kids.map(c=>c.getBoundingClientRect().bottom));return [i+1, Math.round(f-m)]})"), 'katex errors', pg.evaluate("document.querySelectorAll('.katex-error').length"))
    pg.add_style_tag(content='body{background:#fff}.pg{margin:0}'); pg.emulate_media(media='print')
    pg.pdf(path=out, format='A4', print_background=True, margin={'top':'0','bottom':'0','left':'0','right':'0'}); b.close()
srv.shutdown()

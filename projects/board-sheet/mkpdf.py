import sys, os, threading, http.server, socketserver
from playwright.sync_api import sync_playwright
os.chdir(os.path.dirname(os.path.abspath(__file__)))
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = socketserver.TCPServer(('127.0.0.1', 0), Q); threading.Thread(target=srv.serve_forever, daemon=True).start()
with sync_playwright() as p:
    b = p.chromium.launch()
    for src, out in [a.split(':') for a in sys.argv[1:]]:
        pg = b.new_page(); pg.goto(f'http://127.0.0.1:{srv.server_address[1]}/kit/{src}'); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(400)
        pg.pdf(path=out, format='A4', print_background=True, margin={'top': '0', 'bottom': '0', 'left': '0', 'right': '0'})
        # overflow check per page
        print(src, pg.evaluate("[...document.querySelectorAll('.page')].map(p=>{const s=p.querySelector('.stack');return [s.scrollWidth,s.clientWidth]})"))
    b.close()

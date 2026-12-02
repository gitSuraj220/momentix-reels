import threading, http.server, socketserver, os
from playwright.sync_api import sync_playwright
os.chdir(os.path.dirname(os.path.abspath(__file__)))
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
srv=socketserver.TCPServer(('127.0.0.1',0),Q); threading.Thread(target=srv.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1080,'height':1920})
    pg.goto(f'http://127.0.0.1:{srv.server_address[1]}/reel.html?cover'); pg.wait_for_function('window.READY',timeout=120000)
    pg.evaluate('renderAt(2.38)'); pg.screenshot(path='final/R1_cover.png'); b.close()
srv.shutdown()

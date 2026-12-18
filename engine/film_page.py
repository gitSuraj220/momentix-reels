"""Film any page that exposes window.render(t) (or renderAt) and window.READY: python3 film_page.py ROOT PAGE SECONDS OUT.mp4 [--fn render]
ROOT is served as http root (absolute imports like /core/lib.js resolve against it)."""
import sys, threading, http.server, socketserver, subprocess, functools
from playwright.sync_api import sync_playwright
root, page, dur, out = sys.argv[1], sys.argv[2], float(sys.argv[3]), sys.argv[4]
fn = sys.argv[sys.argv.index('--fn') + 1] if '--fn' in sys.argv else 'render'
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = socketserver.TCPServer(('127.0.0.1', 0), functools.partial(H, directory=root)); threading.Thread(target=srv.serve_forever, daemon=True).start()
ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'image2pipe', '-framerate', '30', '-i', '-', '-c:v', 'libx264', '-crf', '16', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
with sync_playwright() as p:
    b = p.chromium.launch(args=['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    pg = b.new_page(viewport={'width': 1920, 'height': 1080}); pg.on('pageerror', lambda e: print('ERR', e))
    pg.goto(f'http://127.0.0.1:{srv.server_address[1]}/{page}'); pg.wait_for_function('window.READY', timeout=120000)
    for i in range(int(dur * 30)):
        pg.evaluate(f'{fn}({i / 30})'); ff.stdin.write(pg.screenshot(type='jpeg', quality=92))
    b.close()
ff.stdin.close(); ff.wait(); print('ok', out)

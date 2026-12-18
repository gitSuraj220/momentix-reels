"""Open scenes, print missing cues, save a contact sheet of frames: python3 check.py q1 q2 ... [--t 1.2,4,8]"""
import sys, os, json, threading, http.server, socketserver
from playwright.sync_api import sync_playwright
from PIL import Image
ROOT = os.path.dirname(os.path.abspath(__file__)); os.chdir(ROOT); os.makedirs('build/check', exist_ok=True)
args = [a for a in sys.argv[1:] if not a.startswith('--')]; TS = None
for a in sys.argv[1:]:
    if a.startswith('--t='): TS = [float(x) for x in a[4:].split(',')]
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = socketserver.TCPServer(('127.0.0.1', 0), H); threading.Thread(target=srv.serve_forever, daemon=True).start(); port = srv.server_address[1]
with sync_playwright() as p:
    b = p.chromium.launch(args=['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader']); pg = b.new_page(viewport={'width': 1920, 'height': 1080})
    pg.on('pageerror', lambda e: print('ERR', e))
    for q in args:
        page = f'scene.html?q={q}' if q.startswith('q') and q[1:].isdigit() else f'extras.html?q={q}'
        pg.goto(f'http://127.0.0.1:{port}/{page}'); pg.wait_for_function('window.READY', timeout=120000)
        miss = pg.evaluate('window.MISS'); end = json.load(open(f'scenes/{q}.json'))['end']
        ts = [round(end + x, 2) if x < 0 else x for x in TS] if TS else [round(end * f, 2) for f in (.08, .3, .55, .8, .97)]
        shots = []
        for t in ts:
            if t > end: continue
            pg.evaluate(f'renderAt({t})'); fn = f'build/check/{q}_{t}.png'; pg.screenshot(path=fn); shots.append(fn)
        ims = [Image.open(f).resize((640, 360)) for f in shots]; W = Image.new('RGB', (640 * min(3, len(ims)), 360 * ((len(ims) + 2) // 3)))
        for i, im in enumerate(ims): W.paste(im, ((i % 3) * 640, (i // 3) * 360))
        W.save(f'build/check/{q}_sheet.jpg', quality=80)
        print(q, 'end', end, 'MISS', miss, 'times', ts, flush=True)
    b.close()

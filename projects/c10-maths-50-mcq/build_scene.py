"""Render one scene page + mix its voice and SFX -> final/scenes/<q>.mp4
usage: python3 build_scene.py q1 [workers]"""
import sys, os, json, subprocess, threading, http.server, socketserver, time, numpy as np
from multiprocessing import Process
HERE = os.path.dirname(os.path.realpath(__file__)); sys.path.insert(0, os.path.join(HERE, '../../engine')); from earshot_bank import bank
ROOT = os.getcwd()
Q = sys.argv[1]; NW = int(sys.argv[2]) if len(sys.argv) > 2 else 6; FPS = 30
PAGE = sys.argv[3] if len(sys.argv) > 3 and sys.argv[3] != '--audio' else (f'scene.html?q={Q}' if Q[0] == 'q' and Q[1].isdigit() else f'cards.html?q={Q}')
END = json.load(open(f'scenes/{Q}.json'))['end']; OUT = f'build/sc/{Q}'; os.makedirs(OUT, exist_ok=True); os.makedirs('final/scenes', exist_ok=True)
ARGS = ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist']
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
def serve():
    srv = socketserver.TCPServer(('127.0.0.1', 0), H); threading.Thread(target=srv.serve_forever, daemon=True).start(); return srv
def work(k, f0, f1):
    from playwright.sync_api import sync_playwright
    srv = serve(); ff = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'image2pipe', '-framerate', str(FPS), '-c:v', 'mjpeg', '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '16', '-pix_fmt', 'yuv420p', f'{OUT}/seg_{k:02d}.mp4'], stdin=subprocess.PIPE)
    with sync_playwright() as p:
        b = p.chromium.launch(args=ARGS); pg = b.new_page(viewport={'width': 1920, 'height': 1080}); pg.on('pageerror', lambda e: print('ERR', k, e))
        pg.goto(f'http://127.0.0.1:{srv.server_address[1]}/{PAGE}'); pg.wait_for_function('window.READY', timeout=180000)
        buf = None
        for f in range(f0, f1):
            ch = pg.evaluate(f'renderAt({f / FPS})')
            if ch or buf is None: buf = pg.screenshot(type='jpeg', quality=96)
            ff.stdin.write(buf)
        b.close()
    ff.stdin.close(); ff.wait(); srv.shutdown()
def events():
    from playwright.sync_api import sync_playwright
    srv = serve()
    with sync_playwright() as p:
        b = p.chromium.launch(args=ARGS); pg = b.new_page(viewport={'width': 1920, 'height': 1080})
        pg.goto(f'http://127.0.0.1:{srv.server_address[1]}/{PAGE}'); pg.wait_for_function('window.READY', timeout=180000)
        ev, miss = pg.evaluate('window.EV'), pg.evaluate('window.MISS'); b.close()
    srv.shutdown()
    # Suraj, 20 Dec: no sound when a new section / question / part opens. Keep only sounds on actions inside it.
    if Q != 'hook': ev = [e for e in ev if e[0] >= .6 and e[1] != 'swish']
    return ev, miss
MAP = {  # cards
 'big': (['cut_hit/punch', 'cut_hit/kick'], -5), 'pen': (['swish/stick', 'swish/cane', 'swish/soft'], -11), 'snap': (['shutter/snap', 'knock/snap', 'shutter/quick'], -8),
 'glow': (['shimmer/m3', 'pro_shimmer/m2'], -10), 'bead': (['drip/plink', 'drip/tiny', 'ui_pop/blip'], -9), 'zip': (['swish/flick', 'swipe/flick', 'swish/zing'], -10), 'page': (['swipe/paper'], -9),  # energetic, varied families (Suraj, 18 Dec): each kind its own sound, repeats rotate through 2-4 takes
 'whoosh': (['whoosh_fast/crisp', 'whoosh_fast/tight', 'swish/blade', 'whoosh_fast/whip'], -6), 'wipe': (['whoosh_fast/whip', 'whoosh_fast/heavy'], -6),
 'tick': (['pro_tap/glass', 'knock/wood', 'pro_tap/knock'], -9), 'pop': (['ui_pop/boop', 'ui_pop/wide', 'pro_pop/thup', 'pro_pop/tink'], -9),
 'write': (['swish/stick', 'swish/soft', 'swish/cane'], -13), 'draw': (['swish/zing', 'swipe/glide'], -11), 'hl': (['swish/stick', 'swipe/flick'], -12),
 'flip': (['swipe/paper'], -6), 'chip': (['drip/plink', 'ui_pop/blip', 'drip/tiny', 'ui_pop/step'], -11), 'link': (['shutter/snap', 'shutter/quick'], -9),
 'boxpop': (['pro_pop_in/round', 'pro_pop_in/knock', 'pro_pop_in/deep'], -6), 'correct': (['mallet/up4'], -5),
 'ding': (['pro_notify/ding_2045', 'pro_notify/ding_2167', 'pro_notify/ding_1930'], -4), 'mark': (['mallet/marimba', 'mallet/glock'], -7),
 'trap': (['glitch/mid', 'knock/plastic', 'glitch/hit'], -8), 'tip': (['notify/mid_tine', 'mallet/celesta'], -9), 'slide': (['swish/zing', 'whoosh_fast/sleeve'], -9),
 'tag': (['knock/plastic', 'knock/snap'], -10), 'riser': (['riser/snatch', 'pro_riser/chop'], -9), 'hit': (['cut_hit/punch', 'cut_hit/kick', 'impact/punch'], -4),
 'stamp': (['knock/desk', 'knock/double', 'pro_pop_in/knock'], -6), 'zoom': (['shutter/dslr', 'shutter/mirror'], -9), 'swish': (['swish/bright', 'swish/flick'], -9),
 'reveal': (['pro_shimmer/m2', 'reverse_swell/short', 'shimmer/m3'], -9)}
if __name__ == '__main__':
    t0 = time.time(); ev, miss = events()
    if miss: print('MISS', Q, miss)
    if '--audio' in sys.argv: subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', f'final/scenes/{Q}.mov', '-map', '0:v', '-c', 'copy', f'{OUT}/v.mp4'], check=True)
    n = 0 if '--audio' in sys.argv else int(END * FPS); per = max(1, -(-n // NW))
    if n:
        ps = [Process(target=work, args=(k, k * per, min(n, (k + 1) * per))) for k in range(NW) if k * per < n]; [p.start() for p in ps]; [p.join() for p in ps]
        open(f'{OUT}/list.txt', 'w').write(''.join(f"file 'seg_{k:02d}.mp4'\n" for k in range(len(ps))))
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', f'{OUT}/list.txt', '-c', 'copy', f'{OUT}/v.mp4'])
    SR = 48000; L = int(END * SR)
    vo = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f'scenes/{Q}.wav', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32).astype(float)[:L]; vo = np.pad(vo, (0, L - len(vo)))
    fr = vo[:L // 2400 * 2400].reshape(-1, 2400); fr = np.sqrt((fr ** 2).mean(1)); VREF = 20 * np.log10(np.sqrt(np.mean(fr[fr > fr.max() * .1] ** 2)))
    mix = np.zeros(L + 2 * SR); cnt = {}; seed = sum(map(ord, Q))
    for t, k in ev:
        ids, tg = MAP[k]; c = cnt.get(k, 0) + seed; cnt[k] = cnt.get(k, 0) + 1; sid = ids[c % len(ids)]
        kw = {'pitch': ['C5', 'E5', 'G5', 'A5'][c % 4]} if sid in ('mallet/marimba', 'mallet/glock') else ({'pitch': ['G4', 'C5', 'E5', 'G5'][c % 4]} if sid.startswith('knock') else {})
        s = np.asarray(bank(sid, **kw), float); w = 2400
        pk = max(np.sqrt(np.mean(s[j:j + w] ** 2)) for j in range(0, max(1, len(s) - w), w // 2))
        s = s * 10 ** ((VREF + tg - 20 * np.log10(pk + 1e-9)) / 20); i = int(t * SR); mix[i:i + len(s)] += s[:len(mix) - i]
    out = (mix[:L] * .9 + vo) * .6; print("peak", round(float(np.abs(out).max()), 2)); np.stack([out, out], 1).astype(np.float32).tofile(f'{OUT}/a.f32')
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', f'{OUT}/a.f32', '-i', f'{OUT}/v.mp4', '-map', '1:v', '-map', '0:a', '-c:v', 'copy', '-c:a', 'pcm_s16le', '-shortest', f'final/scenes/{Q}.mov'])
    import shutil; shutil.rmtree(OUT, ignore_errors=True)
    print('ok', Q, END, len(ev), f'{time.time() - t0:.0f}s', flush=True)

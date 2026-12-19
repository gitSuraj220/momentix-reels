"""Render the 5-diagrams Short: page frames + VO + varied SFX + ducked music bed.
usage: python3 build_diag.py ig|yt [workers] [--frames-only|--audio-only]"""
import sys, os, json, subprocess, threading, http.server, socketserver, time, numpy as np
from multiprocessing import Process
sys.path.insert(0, '../../engine'); from earshot_bank import bank
ROOT = os.path.dirname(os.path.abspath(__file__)); os.chdir(ROOT)
Q = sys.argv[1]; NW = int(sys.argv[2]) if len(sys.argv) > 2 and sys.argv[2].isdigit() else 3; FPS = 30; SR = 48000
J = json.load(open(f'scenes/{Q}.json')); END = J['end']; WD = J['words']
OUT = f'build/sc/{Q}'; os.makedirs(OUT, exist_ok=True); os.makedirs('final', exist_ok=True)
ARGS = ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist']
USE_MUSIC = False
MUSIC = '../maths-65day-plan/music/bed.mp3'; BEATS = json.load(open('build/beats.json'))

def wd(w, n=1):
    k = 0
    for x in WD:
        if x['w'] == w:
            k += 1
            if k == n: return x['s']
# music offset: put downbeats on the five section starts
SECT = [wd('number', 1), wd('number', 2), wd('number', 3), wd('number', 4), wd('aur', 7)]
db = np.array(BEATS['downbeats']); bt = np.array(BEATS['beats'])
best = min(((sum(min(abs((db - o) - s)) for s in SECT), o) for o in np.arange(0, 60, .005) if o + END < BEATS['duration'] - 1))
MOFF = float(best[1]); bg = bt - MOFF; PH = float(bg[bg >= 0][0]) if len(bg[bg >= 0]) else 0
PAGE = f'short.html?q={Q}&ph={PH:.3f}'

class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
def serve():
    srv = socketserver.TCPServer(('127.0.0.1', 0), H); threading.Thread(target=srv.serve_forever, daemon=True).start(); return srv
def work(k, f0, f1):
    from playwright.sync_api import sync_playwright
    srv = serve(); ff = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'image2pipe', '-framerate', str(FPS), '-c:v', 'mjpeg', '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '16', '-pix_fmt', 'yuv420p', f'{OUT}/seg_{k:02d}.mp4'], stdin=subprocess.PIPE)
    with sync_playwright() as p:
        b = p.chromium.launch(args=ARGS); pg = b.new_page(viewport={'width': 1080, 'height': 1920}); pg.on('pageerror', lambda e: print('ERR', k, e))
        pg.goto(f'http://127.0.0.1:{srv.server_address[1]}/{PAGE}'); pg.wait_for_function('window.READY', timeout=180000)
        for f in range(f0, f1): pg.evaluate(f'renderAt({f / FPS})'); ff.stdin.write(pg.screenshot(type='jpeg', quality=94))
        b.close()
    ff.stdin.close(); ff.wait(); srv.shutdown()
def events():
    from playwright.sync_api import sync_playwright
    srv = serve()
    with sync_playwright() as p:
        b = p.chromium.launch(args=ARGS); pg = b.new_page(viewport={'width': 1080, 'height': 1920})
        pg.goto(f'http://127.0.0.1:{srv.server_address[1]}/{PAGE}'); pg.wait_for_function('window.READY', timeout=180000)
        ev, miss = pg.evaluate('window.EV'), pg.evaluate('window.MISS'); b.close()
    srv.shutdown(); return ev, miss

# each moment kind gets its own sound family; repeats rotate takes / pitches
MAP = {'whoosh': (['whoosh_fast/crisp', 'whoosh_fast/tight', 'whoosh_fast/sleeve'], -9), 'slam': (['cut_hit/punch', 'cut_hit/air'], -5),
       'pop': (['ui_pop/boop', 'pro_pop/thup', 'ui_pop/wide', 'pro_pop/tink'], -12), 'swish': (['swish/soft', 'swish/flick'], -16),
       'hitword': (['shutter/snap', 'knock/snap', 'shutter/quick'], -10), 'lub': (['cut_hit/sub'], -7), 'dub': (['cut_hit/kick'], -13),
       'lub2': (['cut_hit/sub'], -17), 'dub2': (['cut_hit/kick'], -23),
       'label': (['drip/plink', 'ui_pop/blip', 'drip/tiny', 'ui_pop/step', 'drip/drop'], -14), 'draw': (['swish/stick', 'swipe/glide'], -15),
       'draw2': (['swipe/glide', 'swish/cane'], -17), 'zip': (['swish/zing'], -15), 'zip2': (['whoosh_fast/whistle'], -16), 'lens': (['mallet/celesta'], -15),
       'erase': (['swipe/cloth'], -11), 'error': (['glitch/mid', 'glitch/hit'], -8), 'stamp': (['knock/desk', 'pro_pop_in/knock'], -7),
       'riser': (['pro_riser/air_gate'], -14), 'reveal': (['mallet/flourish'], -12), 'slide': (['swipe/paper'], -12), 'slide2': (['swipe/flick'], -12),
       'flow': (['drip/bubble', 'drip/bloop'], -18), 'win': (['mallet/up4'], -8), 'page': (['swipe/paper', 'fit/whoosh.short/bamboo_swish'], -14),
       'sweep': (['whoosh_big/thump_airy', 'whoosh_big/thump'], -11), 'boxpop': (['pro_pop_in/round', 'pro_pop_in/deep'], -8),
       'chip': (['ui_pop/step', 'drip/tiny'], -18), 'tick': (['pro_tap/glass', 'knock/wood', 'pro_tap/soft'], -13), 'wipe': (['whoosh_fast/whip'], -9)}
PITCH = {'mallet/celesta': ['E5'], 'mallet/up4': ['C5'], 'knock/wood': ['G4', 'C5', 'E5'], 'knock/snap': ['C5', 'E5'], 'drip/plink': None}
DUR = {'pro_riser/air_gate': .6}

def rms_db(x):
    fr = x[:len(x) // 2400 * 2400].reshape(-1, 2400); fr = np.sqrt((fr ** 2).mean(1)); return 20 * np.log10(np.sqrt(np.mean(fr[fr > fr.max() * .1] ** 2)) + 1e-9)
def load(path, ss=0, t=None):
    cmd = ['ffmpeg', '-v', 'error', '-ss', str(ss), '-i', path] + (['-t', str(t)] if t else []) + ['-ac', '1', '-ar', str(SR), '-f', 'f32le', '-']
    return np.frombuffer(subprocess.run(cmd, capture_output=True).stdout, np.float32).astype(float)

def audio(ev):
    L = int(END * SR); vo = load(f'scenes/{Q}.wav')[:L]; vo = np.pad(vo, (0, L - len(vo))); VREF = rms_db(vo)
    sfx = np.zeros(L + 3 * SR); cnt = {}
    ev = [x for x in ev if x[1] not in ('lub', 'dub', 'lub2', 'dub2')]  # Suraj 19 Dec: no heartbeat SFX (he places it himself)
    for t, k in ev:
        ids, tg = MAP[k]; c = cnt.get(k, 0); cnt[k] = c + 1; sid = ids[c % len(ids)]
        kw = {}
        if sid in PITCH and PITCH[sid]: kw['pitch'] = PITCH[sid][(c // len(ids)) % len(PITCH[sid])]
        if sid in DUR: kw['dur'] = DUR[sid]
        if k in ('label', 'chip', 'pop', 'tick'): kw['seed'] = c  # different take each repeat
        s = np.asarray(bank(sid, **kw), float); w = 2400
        pk = max(np.sqrt(np.mean(s[j:j + w] ** 2)) for j in range(0, max(1, len(s) - w), w // 2))
        s = s * 10 ** ((VREF + tg - 20 * np.log10(pk + 1e-9)) / 20)
        if k == 'riser': t = t - .0
        i = max(0, int(t * SR)); sfx[i:i + len(s)] += s[:len(sfx) - i]
    sfx = sfx[:L]
    # music: offset so downbeats land on section starts, ducked under the voice, short dip before each section hit
    mu = load(MUSIC, MOFF, END + .5)[:L]; mu = np.pad(mu, (0, L - len(mu))); mu *= 10 ** ((VREF - 17 - rms_db(mu)) / 20)
    env = np.convolve(np.abs(vo), np.ones(SR // 10) / (SR // 10), 'same'); speak = np.clip(env / (env.max() * .08), 0, 1)
    sm = np.convolve(speak, np.ones(SR // 5) / (SR // 5), 'same'); g = 10 ** ((-7 * sm) / 20)
    tt = np.arange(L) / SR
    for s in SECT: g *= 1 - .6 * np.clip(1 - np.abs(tt - (s - .2)) / .25, 0, 1) * (tt < s)
    g *= np.clip(tt / .4, 0, 1) * np.clip((END - tt) / .8, 0, 1); mu *= g
    out = vo + .9 * sfx + (mu if USE_MUSIC else 0)  # Suraj 19 Dec: SFX only, no music bed
    np.stack([out, out], 1).astype(np.float32).tofile(f'{OUT}/a.f32')
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', f'{OUT}/a.f32', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=9', '-ar', str(SR), f'{OUT}/a.wav'])

if __name__ == '__main__':
    t0 = time.time(); print('music offset', round(MOFF, 3), 'beat phase', round(PH, 3), 'section miss', round(best[0], 3))
    ev, miss = events()
    if miss: print('MISS', Q, miss)
    if '--audio-only' not in sys.argv and '--frames-only' not in sys.argv or '--frames-only' in sys.argv:
        n = int(END * FPS); per = -(-n // NW)
        ps = [Process(target=work, args=(k, k * per, min(n, (k + 1) * per))) for k in range(NW) if k * per < n]; [p.start() for p in ps]; [p.join() for p in ps]
        open(f'{OUT}/list.txt', 'w').write(''.join(f"file 'seg_{k:02d}.mp4'\n" for k in range(len(ps))))
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', f'{OUT}/list.txt', '-c', 'copy', f'{OUT}/v.mp4'])
    if '--frames-only' not in sys.argv:
        audio(ev)
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', f'{OUT}/v.mp4', '-i', f'{OUT}/a.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'slow', '-b:v', '10M', '-maxrate', '12M', '-bufsize', '20M', '-pix_fmt', 'yuv420p', '-r', '30', '-c:a', 'aac', '-b:a', '256k', '-shortest', '-movflags', '+faststart', f'final/Diagrams_{Q.upper()}.mp4'])
    print('ok', Q, END, len(ev), f'{time.time() - t0:.0f}s', flush=True)

"""Sound for the trig-circle video: no music (Suraj), clean SFX from the page's cue log (window.SFX -> build/sfx_cues.json),
light ducking under the voice, loudnorm -14 LUFS, mux.  usage: python3 sfx.py [--mux]"""
import sys, os, json, subprocess, threading, http.server, socketserver, numpy as np
from scipy.signal import butter, sosfilt
ROOT = os.path.dirname(os.path.abspath(__file__)); os.chdir(ROOT)
sys.path.insert(0, os.path.join(ROOT, '..', '..', 'engine'))
from earshot_bank import bank
# ---- export the cue log from the page ----
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = socketserver.TCPServer(('127.0.0.1', 0), Q); threading.Thread(target=srv.serve_forever, daemon=True).start()
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1920, 'height': 1080})
    pg.goto(f'http://127.0.0.1:{srv.server_address[1]}/reel.html'); pg.wait_for_function('window.READY', timeout=120000)
    CUES = pg.evaluate('window.SFX'); b.close()
srv.shutdown(); os.makedirs('build', exist_ok=True); json.dump(CUES, open('build/sfx_cues.json', 'w'))
END = json.load(open('timeline.json'))['T']['end']; SR = 48000; n = int((END + 1) * SR); mix = np.zeros((n, 2)); R = np.random.default_rng(5)
def add(t, s, g=1.0, pan=0.0):
    i = max(0, int(t * SR)); s = np.asarray(s, float)
    if s.ndim == 2: s = s.mean(1)
    s = s[:max(0, n - i)]; l, r = np.cos((pan + 1) * np.pi / 4) * 1.414, np.sin((pan + 1) * np.pi / 4) * 1.414
    mix[i:i + len(s), 0] += s * g * l; mix[i:i + len(s), 1] += s * g * r
bp = lambda x, lo, hi: sosfilt(butter(4, [lo, hi], 'band', fs=SR, output='sos'), x)
def pour(d=1.4):
    m = int(d * SR); t = np.arange(m) / SR; x = bp(R.standard_normal(m), 600, 3000) * (0.5 + 0.5 * np.sin(2 * np.pi * 9 * t) ** 2)
    return x / np.abs(x).max() * np.sin(np.pi * t / d) ** 0.7
def riser(d=2.2):
    m = int(d * SR); t = np.arange(m) / SR; f = 300 + 900 * (t / d) ** 2; x = np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.4 + bp(R.standard_normal(m), 1500, 6000) * 0.25 * (t / d)
    return x * (t / d) ** 1.5 * np.minimum(1, (d - t) / 0.05)
G = {'pop': 0.22, 'tick': 0.16, 'whoosh': 0.2, 'swish': 0.15, 'draw': 0.12, 'ding': 0.16, 'stamp': 0.3, 'suck': 0.22, 'boing': 0.2, 'pour': 0.08, 'ticks': 0.07, 'riser': 0.1}
for t, k, g in CUES:
    gg = G[k] * g
    if k == 'pop': add(t, bank('ui_pop/soft'), gg, R.uniform(-.2, .2))
    elif k == 'tick': add(t, bank('ui_pop/step'), gg)
    elif k == 'whoosh': add(t - 0.12, bank('whoosh_fast/crisp'), gg)
    elif k in ('swish', 'draw'): add(t, bank('swish/soft'), gg)
    elif k == 'ding': add(t, bank('pro_notify/ding_2045'), gg)
    elif k == 'stamp': add(t, bank('impact/punch'), gg); add(t + 0.01, bank('cut_hit/sub'), gg * 0.5)
    elif k == 'suck': add(t, bank('whoosh_fast/tight'), gg)
    elif k == 'boing': add(t, bank('mallet/marimba', pitch='G5'), gg); add(t + 0.09, bank('mallet/marimba', pitch='C6'), gg * 0.8)
    elif k == 'pour': add(t, pour(), gg)
    elif k == 'ticks':
        for i in range(14): add(t + i * 0.085, bank('ui_pop/step'), gg)
    elif k == 'riser': add(t, riser(), gg)
L = int(END * SR); sfx = mix[:L]
vo = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', 'vo/vo_full.wav', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32)[:L]
vo = np.pad(vo, (0, L - len(vo)))
e = np.convolve(np.abs(vo), np.ones(4800) / 4800, 'same'); act = np.clip(e / (np.percentile(e, 95) * 0.35 + 1e-9), 0, 1)
vrms = np.sqrt((vo[np.abs(vo) > 0.02] ** 2).mean()); srms = np.sqrt((sfx[np.abs(sfx).max(1) > 1e-4] ** 2).mean()) + 1e-9
sfxd = sfx * (vrms / srms) * 10 ** (-13 / 20) * (1 - act * 0.3)[:, None]
out = sfxd + vo[:, None]; g = .95 / (np.abs(out).max() + 1e-9)
w = lambda arr, ch, f: subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', str(ch), '-i', '-', f], input=arr.astype(np.float32).tobytes())
w(out * g, 2, 'build/mix_raw.wav')
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', 'build/mix_raw.wav', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', '48000', 'build/mix.wav'])
print('mix ok', len(CUES), 'cues')
if os.path.exists('build/video_only.mp4') and '--mux' in sys.argv:
    os.makedirs('final', exist_ok=True); name = 'final/Trig_Ek_Circle.mp4'
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', 'build/video_only.mp4', '-i', 'build/mix.wav', '-map', '0:v', '-map', '1:a',
                    '-c:v', 'libx264', '-preset', 'slow', '-b:v', '10M', '-maxrate', '12M', '-bufsize', '16M', '-pix_fmt', 'yuv420p', '-r', '30',
                    '-c:a', 'aac', '-b:a', '256k', '-shortest', '-movflags', '+faststart', name])
    print('ok', name)

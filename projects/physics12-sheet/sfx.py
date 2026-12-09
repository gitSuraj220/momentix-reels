"""Physics sheet reel (SFX only, no music): upbeat code-made bed + comic SFX + VO -> final/Last_10_Min_Sheet.mp4"""
import sys, os, json, subprocess, threading, http.server, socketserver, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'engine'))
from earshot_bank import bank
os.chdir(os.path.dirname(os.path.abspath(__file__)))
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = socketserver.TCPServer(('127.0.0.1', 0), Q); threading.Thread(target=srv.serve_forever, daemon=True).start()
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(); pg.goto(f'http://127.0.0.1:{srv.server_address[1]}/reel.html'); pg.wait_for_function('window.READY')
    cues = pg.evaluate("E.map(e=>[e.a,e.an])"); scenes = pg.evaluate("S.map(s=>s.a)"); b.close()
srv.shutdown()
TL = json.load(open('timeline.json')); T = TL['T']; END = T['end']; SR = 48000
n = int((END + 1) * SR); mix = np.zeros((n, 2)); t_ = np.arange(n) / SR
def add(t, sid, g=1.0, pan=0.0):
    s = np.asarray(bank(sid), float); s = s if s.ndim == 1 else s.mean(1)
    i = max(0, int(t * SR)); s = s[:n - i]; l, r = np.cos((pan + 1) * np.pi / 4) * 1.414, np.sin((pan + 1) * np.pi / 4) * 1.414
    mix[i:i + len(s), 0] += s * g * l; mix[i:i + len(s), 1] += s * g * r
# --- upbeat bed, 120 BPM ---
bed = np.zeros(n); beat = .5; rng = np.random.default_rng(3)
def put(t, s, g):
    i = int(t * SR); s = s[:n - i]; bed[i:i + len(s)] += s * g
kt = np.arange(int(.25 * SR)) / SR; kick = np.sin(2 * np.pi * (50 + 90 * np.exp(-kt * 30)) * kt) * np.exp(-kt * 14)
ct = np.arange(int(.18 * SR)) / SR; clap = rng.standard_normal(len(ct)) * np.exp(-ct * 30)
clap = np.convolve(clap, np.ones(6) / 6, 'same')
ht = np.arange(int(.05 * SR)) / SR; hat = np.diff(rng.standard_normal(len(ht) + 1)) * np.exp(-ht * 90) * .5
roots = [130.81, 110.0, 87.31, 98.0]  # C A F G
bt = np.arange(int(.22 * SR)) / SR
for i in range(int(END / beat) + 1):
    t0 = i * beat
    if t0 < 0.15: continue
    put(t0, kick, .55)
    if i % 2 == 1: put(t0, clap, .25)
    put(t0 + beat / 2, hat, .35); put(t0, hat, .18)
    f = roots[(i // 4) % 4]; put(t0 + beat / 2, (np.sin(2 * np.pi * f * bt) + .4 * np.sin(4 * np.pi * f * bt)) * np.exp(-bt * 9), .22)
    if i % 2 == 0: put(t0, sum(np.sin(2 * np.pi * f * m * bt) for m in (2, 2.5, 3)) / 3 * np.exp(-bt * 6), .09)
bed *= np.clip(t_ / .3, 0, 1) * (1 - np.clip((t_ - END + 1.2) / 1.2, 0, 1))
pass  # no music bed (Suraj: SFX only)
# --- SFX ---
for a in scenes[1:]: add(a - .08, 'whoosh_fast/tight', .28)
last = -1
for a, an in sorted(cues):
    if a - last < .1: continue
    last = a
    if an == 'slam': add(a + .18, 'impact/punch', .4)
    elif an == 'pop': add(a, 'pro_pop_in/round', .3)
    elif an == 'drop': add(a, 'swish/soft', .2); add(a + .3, 'knock/wood', .3)
    elif an in ('left', 'right', 'up'): add(a, 'swish/soft', .22)
for i in range(7): add(.1 + i * .62, 'tap/glass', .12)
add(T['free'], 'pro_shimmer/m2', .3); add(T['baar'] + .2, 'pro_notify/ding_2045', .2)
for i in range(15): add(T['elec'] + i * .14, 'swish/soft', .08)
for i in range(4): add([T['deriv'], T['deriv'] + .45, T['steps'], T['steps'] + .4][i], 'ui_pop/soft', .25)
for i in range(7): add(T['diag'] + i * .22, 'swish/soft', .1)
for i in range(6): add(T['pn'] + i * .2, 'swish/soft', .1)
add(T['phys'], 'swish/soft', .25)
for i in range(7): add(T['kw'] - .2 + i * .09, 'ui_pop/step', .18)
add(T['kw'] + .45, 'pro_zip/down', .2)
add(T['trap'], 'shutter/snap', .25); add(T['marks'], 'impact/punch', .3)
L = int(END * SR); out = mix[:L]
vo = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', 'vo/vo_full.wav', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32)[:L]
vo = np.pad(vo, (0, L - len(vo)))
e = np.convolve(np.abs(vo), np.ones(2400) / 2400, 'same'); duck = 1 - np.clip(e / (e.max() * .25 + 1e-9), 0, 1) * .45
out = out * duck[:, None] * .6 + vo[:, None]; out *= .95 / (np.abs(out).max() + 1e-9)
os.makedirs('final', exist_ok=True)
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', '48000', 'build/mix.wav'], input=out.astype(np.float32).tobytes())
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', 'build/video_only.mp4', '-i', 'build/mix.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'slow', '-b:v', '10M', '-maxrate', '10M', '-bufsize', '20M',
                '-pix_fmt', 'yuv420p', '-r', '30', '-c:a', 'aac', '-b:a', '256k', '-shortest', '-movflags', '+faststart', 'final/Class12_Physics_Sheet.mp4'])
print('ok')

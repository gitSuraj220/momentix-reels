import sys, os, json, subprocess, threading, http.server, socketserver, numpy as np
sys.path.insert(0, '../../engine'); from earshot_bank import bank
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s, *a): pass
srv = socketserver.TCPServer(('127.0.0.1', 0), Q); threading.Thread(target=srv.serve_forever, daemon=True).start()
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1920, 'height': 1080})
    pg.goto(f'http://127.0.0.1:{srv.server_address[1]}/q1.html'); pg.wait_for_function('window.READY'); EV = pg.evaluate('window.EV'); print('MISS', pg.evaluate('window.MISS'))
SR = 48000; END = 22.5; L = int(END * SR)
vo = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', 'vo/q1_full.wav', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32).astype(float)[:L]; vo = np.pad(vo, (0, L - len(vo)))
fr = vo[:L // 2400 * 2400].reshape(-1, 2400); fr = np.sqrt((fr ** 2).mean(1)); VREF = 20 * np.log10(np.sqrt(np.mean(fr[fr > fr.max() * .1] ** 2)))
mix = np.zeros(L + SR); cnt = {}
MAP = {'whoosh': (['whoosh_fast/crisp'], -6), 'tick': (['pro_tap/glass'], -12), 'pop': (['ui_pop/boop', 'pro_pop/thup', 'ui_pop/wide', 'pro_pop/tink'], -10),
       'tile': (['knock/wood', 'knock/plastic'], -12), 'draw': (['swish/soft'], -13), 'write': (['swish/stick'], -12), 'flip': (['mallet/marimba'], -10),
       'boxpop': (['pro_pop_in/round'], -6), 'correct': (['mallet/up4'], -6), 'ding': (['pro_notify/ding_2045'], -4), 'slide': (['swish/zing'], -10), 'wipe': (['whoosh_fast/whip'], -6), 'chip': (['drip/plink', 'ui_pop/blip', 'drip/tiny', 'ui_pop/step'], -14), 'link': (['shutter/snap'], -11), 'tag': (['knock/plastic'], -9)}
for t, k in EV:
    ids, tg = MAP[k]; c = cnt.get(k, 0); cnt[k] = c + 1; sid = ids[c % len(ids)]
    kw = {'pitch': ['C5', 'E5', 'G5'][c % 3]} if sid == 'mallet/marimba' else ({'pitch': ['G4', 'C5', 'E5', 'G5'][c % 4]} if sid.startswith('knock') else {})
    s = np.asarray(bank(sid, **kw), float); m = s; w = 2400
    pk = max(np.sqrt(np.mean(m[j:j + w] ** 2)) for j in range(0, max(1, len(m) - w), w // 2))
    s = s * 10 ** ((VREF + tg - 20 * np.log10(pk + 1e-9)) / 20); i = int(t * SR); mix[i:i + len(s)] += s[:len(mix) - i]
out = mix[:L] * .9 + vo; out = np.stack([out, out], 1); out *= .95 / np.abs(out).max()
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', '48000', 'build/mix.wav'], input=out.astype(np.float32).tobytes())
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', 'build/video_only.mp4', '-i', 'build/mix.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-crf', '17', '-preset', 'slow', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '256k', '-shortest', '-movflags', '+faststart', 'final/Q1_sample.mp4'])
print('ok', len(EV))

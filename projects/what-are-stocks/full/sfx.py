"""Stocks preview: SFX from element cues (pop / slide / title), soft background bed off, VO, loudnorm, mux."""
import sys, os, json, subprocess, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'engine'))
from earshot_bank import bank
os.chdir(os.path.dirname(os.path.abspath(__file__)))
C = json.load(open('cues.json')); END = json.load(open('timeline.json'))['T']['end']; SR = 48000
n = int((END + 1) * SR); mix = np.zeros((n, 2))
def add(t, s, g=1.0, pan=0.0):
    i = max(0, int(t * SR)); s = np.asarray(s, float)[:n - i]
    l, r = np.cos((pan + 1) * np.pi / 4) * 1.414, np.sin((pan + 1) * np.pi / 4) * 1.414
    mix[i:i + len(s), 0] += s * g * l; mix[i:i + len(s), 1] += s * g * r
last = -1
for t, an in sorted(C['cues']):
    if t - last < .12: continue
    last = t
    if an == 'pop': add(t, bank('pro_pop_in/round'), .22)
    elif an in ('left', 'right', 'up'): add(t - .1, bank('swish/soft'), .2)
    elif an == 'fade': add(t, bank('ui_pop/step'), .1)
    elif an == 'drop': add(t + .3, bank('knock/wood'), .3)
    elif an == 'slam': add(t + .25, bank('impact/punch'), .4)
for t, sid, g in C.get('extra', []): add(t, bank(sid), g)
add(0, bank('ui_pop/step'), 0)
for tt in C['titles']: add(tt - .2, bank('whoosh_fast/tight'), .25); add(tt, bank('impact/punch'), .35)
L = int(END * SR); sfx = mix[:L]
vo = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', 'vo/vo_final.wav', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32)[:L]
vo = np.pad(vo, (0, L - len(vo)))
e = np.convolve(np.abs(vo), np.ones(2400) / 2400, 'same'); duck = 1 - np.clip(e / (e.max() * .25 + 1e-9), 0, 1) * .4
out = sfx * duck[:, None] * .7 + vo[:, None]; out *= .95 / (np.abs(out).max() + 1e-9)
os.makedirs('final', exist_ok=True)
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', '48000', 'build/mix.wav'], input=out.astype(np.float32).tobytes())
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', 'build/video_only.mp4', '-i', 'build/mix.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'slow', '-b:v', '10M',
                '-pix_fmt', 'yuv420p', '-r', '30', '-c:a', 'aac', '-b:a', '256k', '-shortest', '-movflags', '+faststart', 'final/Share_Kya_Hota_Hai.mp4'])
print('ok')

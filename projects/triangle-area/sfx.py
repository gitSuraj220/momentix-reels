"""Triangle reel SFX (no music) + VO mix -> final/Triangle_Area.mp4"""
import sys, os, json, subprocess, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'engine'))
from earshot_bank import bank
os.chdir(os.path.dirname(os.path.abspath(__file__)))
TL = json.load(open('timeline.json')); T = TL['T']; END = T['end']; SR = 48000
n = int((END + 1) * SR); mix = np.zeros((n, 2))
def add(t, sid, g=1.0, pan=0.0):
    s = np.asarray(bank(sid), float); s = s if s.ndim == 1 else s.mean(1)
    i = max(0, int(t * SR)); s = s[:n - i]; l, r = np.cos((pan + 1) * np.pi / 4) * 1.414, np.sin((pan + 1) * np.pi / 4) * 1.414
    mix[i:i + len(s), 0] += s * g * l; mix[i:i + len(s), 1] += s * g * r
add(0.0, 'swish/soft', .25)                                  # paper slides in
add(T['half'], 'pro_zip/down', .22)                          # red circle scribble
add(T['kahan'], 'pro_pop_in/round', .3)                      # ? pops
add(T['ek'], 'whoosh_fast/tight', .3)                        # paper flies off
add(T['ek'] + .62, 'tap/glass', .45); add(T['ek'] + .66, 'knock/plastic', .25)   # glass lands
add(T['ek'] + .2, 'ui_pop/step', .15)                        # chip
add(T['base'], 'ui_pop/step', .18); add(T['height'], 'swish/soft', .15)
add(T['kaat'] - .15, 'glitch/chirp', .18); add(T['kaat'] + .3, 'shutter/snap', .35)   # laser cut
add(T['kaato'] - .1, 'glitch/chirp', .15); add(T['kaato'] + .2, 'shutter/snap', .3)
add(T['beech'], 'fit/bell/small_bell', .22, -.4); add(T['beech'] + .15, 'fit/bell/small_bell', .22, .4)
add(T['ghum1'], 'swish/soft', .3, -.3); add(T['fit1'] - .02, 'tap/glass', .5, -.4); add(T['fit1'], 'knock/wood', .25, -.4)
add(T['ghum2'], 'swish/soft', .3, .3); add(T['fit2'] - .02, 'tap/glass', .5, .4); add(T['fit2'], 'knock/wood', .25, .4)
add(T['arre'], 'mallet/flourish', .3); add(T['arre'] + .1, 'pro_shimmer/m2', .2)
add(T['bb'], 'ui_pop/step', .15); add(T['h2'] - .3, 'swish/soft', .15)
for d in (.3, .55, .8): add(T['kuch'] + d, 'tap/glass', .18)
for x in (T['rect'], T['rect'] + .25, T['rb'], T['rh2'], T['matlab'] + .3, T['half2']): add(x, 'pro_pop_in/round', .18)
add(T['ratta'], 'impact/punch', .25); add(T['logic'], 'mallet/flourish', .25); add(T['aise'] + .1, 'pro_pop_in/round', .3)
L = int(END * SR); sfx = mix[:L]
vo = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', 'vo/vo_full.wav', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32)[:L]
vo = np.pad(vo, (0, L - len(vo)))
e = np.convolve(np.abs(vo), np.ones(2400) / 2400, 'same'); duck = 1 - np.clip(e / (e.max() * .25 + 1e-9), 0, 1) * .35
out = sfx * duck[:, None] * .8 + vo[:, None]; out *= .95 / (np.abs(out).max() + 1e-9)
os.makedirs('final', exist_ok=True)
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', '48000', 'build/mix.wav'], input=out.astype(np.float32).tobytes())
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', 'build/video_only.mp4', '-i', 'build/mix.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'slow', '-b:v', '10M', '-maxrate', '10M', '-bufsize', '20M',
                '-pix_fmt', 'yuv420p', '-r', '30', '-c:a', 'aac', '-b:a', '256k', '-shortest', '-movflags', '+faststart', 'final/Triangle_Area.mp4'])
print('ok')

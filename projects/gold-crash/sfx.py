"""Gold reel SFX + tension bed + VO mix -> final/Gold_Crash.mp4"""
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
# tension bed (code-made): low drone + clock tick until "Chill", then a soft warm pad
t_ = np.arange(n) / SR
drone = (np.sin(2*np.pi*55*t_) + .5*np.sin(2*np.pi*82.4*t_) + .3*np.sin(2*np.pi*110*t_*(1+.002*np.sin(t_)))) * .05
rise = np.clip(t_ / T['chill'], 0, 1) ** 1.5 * (t_ < T['chill'])
pad = (np.sin(2*np.pi*110*t_) + .6*np.sin(2*np.pi*164.8*t_) + .4*np.sin(2*np.pi*220*t_)) * .018 * np.clip((t_ - T['chill'] - .6) / 2, 0, 1) * (1 - np.clip((t_ - T['end'] + 1.5) / 1.5, 0, 1))
pad *= (1 + .25 * np.sin(2*np.pi*.5*t_))
mix[:, 0] += drone * (.4 + rise) * (t_ < T['chill']) + pad; mix[:, 1] += drone * (.4 + rise) * (t_ < T['chill']) + pad
for i in range(int(T['chill'] / .5)): add(i * .5, 'tap/glass', .06 + .03 * (i / 10))
add(1.8, 'impact/punch', .3); add(T['loss'] - .05, 'shutter/snap', .45); add(T['loss'], 'impact/punch', .45); add(T['loss'] + .3, 'downlifter/synth_fall', .35)
add(T['panic'], 'glitch/burst' if False else 'glitch/chirp', .3)
add(T['chill'] - .05, 'pro_shimmer/m2', .3); add(T['chill'], 'reverse_swell/soft' if False else 'swish/soft', .2)
add(T['jan'], 'swish/soft', .2); add(T['p165'], 'tap/glass', .35); add(T['aaj'], 'swish/soft', .2); add(T['p127'], 'tap/glass', .3)
add(T['pct'], 'impact/punch', .3)
add(T['kyun'] - .1, 'whoosh_fast/tight', .25)
for x in (T['ek'], T['do'], T['teen']): add(x - .2, 'whoosh_fast/tight', .3)
add(T['ek'] + .5, 'pro_pop_in/round', .25); add(T['ek'] + .8, 'pro_pop_in/round', .25)
for i in range(8): add(T['shift'] - .3 + i * .77 / 1.3 * .5, 'tap/glass', .15)
add(T['strong'] - .3, 'swish/soft', .2); add(T['do'] + .6, 'pro_pop_in/round', .2); add(T['mehenga'], 'ui_pop/step', .2); add(T['demand'], 'impact/punch', .25)
add(T['taraf'] - .2, 'pro_zip/down', .15); add(T['girte'], 'downlifter/synth_fall', .3)
add(T['scene'] - .6, 'pro_pop_in/round', .3)
add(T['y1980'], 'swish/soft', .2); add(T['p850'], 'pro_pop_in/round', .25); add(T['saal28'], 'mallet/flourish', .2)
add(T['y2011'] - .1, 'whoosh_fast/tight', .25); add(T['p1900'], 'pro_pop_in/round', .25); add(T['p45'], 'downlifter/synth_fall', .3); add(T['record'], 'mallet/flourish', .25)
add(T['pattern'], 'swish/soft', .2); add(T['correction'], 'pro_shimmer/m2', .25)
L = int(END * SR); sfx = mix[:L]
vo = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', 'vo/vo_full.wav', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32)[:L]
vo = np.pad(vo, (0, L - len(vo)))
e = np.convolve(np.abs(vo), np.ones(2400) / 2400, 'same'); duck = 1 - np.clip(e / (e.max() * .25 + 1e-9), 0, 1) * .35
out = sfx * duck[:, None] * .8 + vo[:, None]; out *= .95 / (np.abs(out).max() + 1e-9)
os.makedirs('final', exist_ok=True)
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', '48000', 'build/mix.wav'], input=out.astype(np.float32).tobytes())
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', 'build/video_only.mp4', '-i', 'build/mix.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'slow', '-b:v', '10M', '-maxrate', '10M', '-bufsize', '20M',
                '-pix_fmt', 'yuv420p', '-r', '30', '-c:a', 'aac', '-b:a', '256k', '-shortest', '-movflags', '+faststart', 'final/Gold_Crash.mp4'])
print('ok')

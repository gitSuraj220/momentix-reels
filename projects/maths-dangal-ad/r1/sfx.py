"""Maths Dangal R1: code-made light beat + SFX cues (mirror reel.html), VO ducking, loudnorm, stems, mux.
usage: python3 sfx.py [video_only.mp4] [out.mp4]"""
import sys, os, json, subprocess, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'engine'))
from earshot_bank import bank
os.chdir(os.path.dirname(os.path.abspath(__file__)))
TL = json.load(open('timeline.json')); T = TL['T']; END = T['end']; SR = 48000
VID = sys.argv[1] if len(sys.argv) > 1 else 'build/video_only.mp4'; NAME = sys.argv[2] if len(sys.argv) > 2 else 'final/R1_time_haarta_hai.mp4'
n = int((END + 1) * SR); sfx = np.zeros((n, 2)); mus = np.zeros((n, 2)); rng = np.random.default_rng(7)
def add(buf, t, s, g=1.0, pan=0.0):
    i = max(0, int(t * SR)); s = np.asarray(s, float)[:n - i]
    l, r = np.cos((pan + 1) * np.pi / 4) * 1.414, np.sin((pan + 1) * np.pi / 4) * 1.414
    buf[i:i + len(s), 0] += s * g * l; buf[i:i + len(s), 1] += s * g * r
# ---- beat (112 BPM, A minor: Am F C G) ----
BPM = 112; B = 60 / BPM; tt = lambda d: np.arange(int(d * SR)) / SR
def kick():
    x = tt(.32); f = 45 + 95 * np.exp(-x * 28); return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-x * 9)
def hat(d=.05):
    x = tt(d); w = rng.standard_normal(len(x)); w = np.diff(np.concatenate([[0], w])); return w * np.exp(-x * 70) * .5
def clap():
    x = tt(.18); w = rng.standard_normal(len(x)); w = np.convolve(w, [1, -1], 'same'); return w * np.exp(-x * 22) * .45
def bass(f, d):
    x = tt(d); return (np.sin(2 * np.pi * f * x) + .3 * np.sin(4 * np.pi * f * x)) * np.minimum(1, x * 60) * np.exp(-x * 2.2) * .55
def stab(fs, d):
    x = tt(d); s = sum(np.sin(2 * np.pi * f * x) + .25 * np.sin(4 * np.pi * f * x + .3) for f in fs) / len(fs)
    return s * np.minimum(1, x * 80) * np.exp(-x * 7) * .35
CH = [(110, [220, 261.6, 329.6]), (87.3, [174.6, 220, 261.6]), (130.8, [261.6, 329.6, 392]), (98, [196, 246.9, 293.7])]
START = T['sawaal2'] - .08
beat = 0
while True:
    t0 = START + beat * B
    if t0 > END - .05: break
    bar, b4 = divmod(beat, 4); root, chord = CH[bar % 4]
    add(mus, t0, kick(), .9)
    if b4 in (1, 3): add(mus, t0, clap(), .7)
    add(mus, t0 + B / 2, hat(), .5, .3); add(mus, t0, hat(.03), .25, -.3)
    add(mus, t0 + B / 2, bass(root, B * .5), .8)
    if b4 == 0: add(mus, t0, stab(chord, B * 1.6), .9); add(mus, t0, bass(root, B * .45), .9)
    beat += 1
for i in range(int(START / (B / 2))): add(mus, i * B / 2, hat(.03), .22, .2)   # hook: only soft hats
# ---- SFX ----
for x in (0.18, 0.6, 0.76, 1.06, 1.64, 1.92, 2.24): add(sfx, x, bank('pro_hover_tick/detent'), .5)   # tick per hook word
add(sfx, T['time1'] - .02, bank('cut_hit/sub'), .35); add(sfx, T['time1'], bank('impact/punch'), .3)
for c in (T['sawaal2'] - .08, T['roz'] - .12, T['maths'] - .12): add(sfx, c - .2, bank('whoosh_fast/tight'), .32)
t = T['sawaal2'] + .12
while t < T['nikal'] + .3: add(sfx, t, bank('pro_hover_tick/glass'), .14); t += .12        # countdown
add(sfx, T['nikal'] + .3, bank('glitch/burst'), .22); add(sfx, T['nikal'] + .3, bank('impact/punch'), .25)
add(sfx, T['roz'] + .05, bank('swipe/paper'), .35); add(sfx, T['speed'] - .2, bank('swish/soft'), .3)
add(sfx, T['n99'] - .04, bank('pro_notify/ding_2167'), .45); add(sfx, T['n99'], bank('cut_hit/punch'), .25)
for a in (T['hindi'], T['teen'], T['poster']): add(sfx, a - .05, bank('pro_pop_in/round'), .3)
add(sfx, T['teen'] + .4, bank('ui_pop/step'), .3)
# ---- mix ----
os.makedirs('final/stems', exist_ok=True); os.makedirs('build', exist_ok=True)
L = int(END * SR); sfx, mus = sfx[:L], mus[:L]
vo = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', 'vo/vo_full.wav', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32)[:L]
vo = np.pad(vo, (0, L - len(vo)))
e = np.convolve(np.abs(vo), np.ones(4800) / 4800, 'same'); duck = 1 - np.clip(e / (e.max() * .2 + 1e-9), 0, 1) * .5
fade = np.ones(L); fo = int(.35 * SR); fade[-fo:] = np.linspace(1, 0, fo)
musd = mus / (np.abs(mus).max() + 1e-9) * .3 * duck[:, None] * fade[:, None]
sfxd = sfx * (1 - (1 - duck) * .5)[:, None] * .55
out = sfxd + musd + vo[:, None]; g = .95 / (np.abs(out).max() + 1e-9)
w = lambda arr, ch, f: subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', str(ch), '-i', '-', f], input=arr.astype(np.float32).tobytes())
w(out * g, 2, 'build/mix_raw.wav'); w(vo * g, 1, 'final/stems/vo.wav'); w(sfxd * g, 2, 'final/stems/sfx.wav'); w(musd * g, 2, 'final/stems/music.wav')
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', 'build/mix_raw.wav', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', '48000', 'build/mix.wav'])
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', VID, '-i', 'build/mix.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'slow',
                '-b:v', '10M', '-minrate', '10M', '-maxrate', '10M', '-bufsize', '10M', '-x264-params', 'nal-hrd=cbr', '-pix_fmt', 'yuv420p', '-r', '30',
                '-c:a', 'aac', '-b:a', '256k', '-shortest', '-movflags', '+faststart', NAME])
print('ok', NAME)

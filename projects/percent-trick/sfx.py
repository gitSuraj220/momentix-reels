"""Percent-trick reel: SFX cues (mirror reel.html), VO ducking, loudnorm, stems, mux."""
import sys, os, json, subprocess, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'engine'))
from earshot_bank import bank
os.chdir(os.path.dirname(os.path.abspath(__file__)))
TL = json.load(open('timeline.json')); T = TL['T']; END = T['end']; SR = 48000
n = int((END + 1) * SR); mix = np.zeros((n, 2))
def add(t, s, g=1.0, pan=0.0):
    i = max(0, int(t * SR)); s = np.asarray(s, float)[:n - i]
    l, r = np.cos((pan + 1) * np.pi / 4) * 1.414, np.sin((pan + 1) * np.pi / 4) * 1.414
    mix[i:i + len(s), 0] += s * g * l; mix[i:i + len(s), 1] += s * g * r
def tiles(t0, k, g=.13):
    for i in range(k): add(t0 + i * .06, bank('ui_pop/step'), g, pan=-.35 + .7 * i / max(1, k - 1))
def cut(t):  # ring flies (whoosh peaks on arrival) + slash
    add(t - .3, bank('whoosh_fast/tight'), .2); add(t, bank('cut_hit/punch'), .34); add(t + .02, bank('swish/soft'), .14)
def answer(t): add(t - .03, bank('pro_notify/ding_2167'), .26); add(t, bank('impact/punch'), .22)
# hook
add(0.0, bank('pro_riser/air_gate', dur=1.6), .08); add(T['gole'], bank('pro_pop_in/round'), .25)
add(T['zero0'] - .1, bank('whoosh_fast/tight'), .2); add(T['zero0'] + .25, bank('impact/punch'), .32)
add(T['m0'], bank('glitch/chirp'), .12)
# examples
EXS = [(T['e1'] - .15, 4, T['e1m'], [T['e1k1'], T['e1k2']], [T['e1a']]),
       (T['e2n'] - .25, 4, T['e2m'], [T['e2k1'], T['e2k2']], [T['e2a']]),
       (T['e3'] + .12, 4, T['e3m'], [T['e3k1'], T['e3k2']], [T['e3a'], T['e3f']]),
       (T['e4'] - .15, 4, T['e4m'], [T['e4k1']], [T['e4a'], T['e4f']]),
       (T['e5gst'] - .3, 4, T['e5m'], [T['e5k'] - .08, T['e5k'] + .14], [T['e5a']])]
for a, k, tm, cuts, ans in EXS:
    add(a - .15, bank('swish/soft'), .16); tiles(a, k)
    for c in cuts: cut(c)
    tiles(tm, 4, .1)
    for x in ans: answer(x)
for g in (T['e1z1'], T['e1z2'], T['e2g'], T['e3g'], T['e4g'], T['e5d']): add(g, bank('pro_hover_tick/glass'), .18)
add(T['done'], bank('pro_pop_in/knock'), .28)
# decimal point slides left
add(T['e4p'] - .05, bank('whoosh_fast/tight'), .15); add(T['e4p'] + .35, bank('pro_pop_in/round'), .2); add(T['e4l'], bank('swish/soft'), .2)
# Momo questions / stickers
for q in (T['m2'], T['m3'], T['m5']): add(q, bank('pro_pop_in/round'), .26)
for s in (T['m1'] + .1, T['m4'] + .4, T['m6'] + .5, T['m7'] + .3): add(s, bank('ui_pop/step'), .22)
add(T['m4'] + .4, bank('pro_impact/short'), .2)
# bill
add(T['e5'] - .15, bank('swipe/paper'), .3); add(T['m7'] + .2, bank('swipe/paper'), .25); add(T['m7'] + 1.85, bank('impact/punch'), .3)
# CTA: pop in, typing ticks, send
add(T['cta'] - .1, bank('whoosh_fast/tight'), .2); add(T['cta'] + .05, bank('pro_pop_in/round'), .25)
for i in range(5): add(T['comment'] + i * (T['trick'] - T['comment']) / 5, bank('pro_hover_tick/detent'), .16)
add(T['trick'] + .05, bank('pro_notify/ding_2167'), .28)
add(T['vo_end'] + .05, bank('whoosh_fast/tight'), .18); add(END - .2, bank('pro_pop_in/round'), .2)
# ---- mix ----
os.makedirs('final/stems', exist_ok=True); os.makedirs('build', exist_ok=True)
L = int(END * SR); sfx = mix[:L]
vo = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', 'vo/vo_full.wav', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32)[:L]
vo = np.pad(vo, (0, L - len(vo)))
e = np.convolve(np.abs(vo), np.ones(2400) / 2400, 'same'); duck = 1 - np.clip(e / (e.max() * .25 + 1e-9), 0, 1) * .4
sfxd = sfx * duck[:, None] * .7; out = sfxd + vo[:, None]; g = .95 / (np.abs(out).max() + 1e-9)
w = lambda arr, ch, f: subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', str(ch), '-i', '-', f], input=arr.astype(np.float32).tobytes())
w(out * g, 2, 'build/mix_raw.wav'); w(vo * g, 1, 'final/stems/vo.wav'); w(sfxd * g, 2, 'final/stems/sfx.wav')
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', 'build/mix_raw.wav', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', '48000', 'build/mix.wav'])
name = 'final/Percent_Trick.mp4'
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', 'build/video_only.mp4', '-i', 'build/mix.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'slow',
                '-b:v', '10M', '-minrate', '10M', '-maxrate', '10M', '-bufsize', '10M', '-x264-params', 'nal-hrd=cbr', '-pix_fmt', 'yuv420p', '-r', '30',
                '-c:a', 'aac', '-b:a', '256k', '-shortest', '-movflags', '+faststart', name])
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', 'build/video_only.mp4', '-c:v', 'copy', '-an', 'final/stems/video_only.mp4'])
print('ok', name)

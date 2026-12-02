"""Class 10 Maths plan reel: SFX cues (mirror reel.html), VO ducking, loudnorm, stems, mux."""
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
# S1 hook
add(0.0, bank('pro_riser/air_gate', dur=1.8), 0.10); add(T['n80'] - 0.05, bank('impact/punch'), 0.40); add(T['n80'], bank('cut_hit/sub'), 0.30)
add(T['galti'] - 0.05, bank('impact/punch'), 0.45); add(T['galti'] - 0.02, bank('cut_hit/punch'), 0.30)
# S2 calendar + countdown
add(T['paper'] - 0.1, bank('swipe/paper'), 0.30); add(T['n17'], bank('pro_zip/up'), 0.18)
t = T['n76'] - 0.8
while t < T['n76'] + 0.1: add(t, bank('pro_hover_tick/glass'), 0.16); t += 0.06
add(T['n76'] + 0.05, bank('pro_impact/short'), 0.35)
# S3 chapters + game over
for i in range(7): add(T['agar2'] - 0.1 + i * 0.06, bank('swipe/paper'), 0.08, pan=-.3 + .1 * i)
add(T['game'] - 0.05, bank('impact/deep'), 0.42); add(T['game'], bank('glitch/burst'), 0.25)
# S4 bars
for i in range(7): add(T['kyunki'] + i * 0.08, bank('ui_pop/step'), 0.12, pan=-.4 + .12 * i)
for k in ('alg', 'geo', 'trig'): add(T[k] - 0.1, bank('pro_pop_in/round'), 0.25)
# S5 plan
add(T['plan'] - 0.2, bank('whoosh_fast/tight'), 0.25)
for k, nn in (('dec', 2), ('jan', 2), ('phir', 3), ('last', 2)):
    add(T[k] - 0.15, bank('swish/soft'), 0.18)
    for j in range(nn): add(T[k] + 0.25 + j * 0.35, bank('pro_pop_in/knock'), 0.22, pan=-.3 + .3 * j)
for k in ('n32', 'n25', 'n23'): add(T[k] - 0.05, bank('pro_notify/ding_2167'), 0.24); add(T[k], bank('pro_riser/air_gate', dur=0.5), 0.06)
add(T['full'] - 0.05, bank('impact/punch'), 0.38)
# S6 clock
t = T['roz'] + 0.1
while t < T['roz'] + 1.2: add(t, bank('pro_hover_tick/detent'), 0.13); t += 0.09
add(T['roz'] + 1.2, bank('pro_notify/ding_2167'), 0.2)
# S7 sheet + DM
add(T['sabse2'] - 0.1, bank('swipe/paper'), 0.3); add(T['nahi'] - 0.2, bank('whoosh_fast/tight'), 0.22)
add(T['comment'], bank('pro_pop_in/round'), 0.3); add(T['comment'] + 0.7, bank('pro_pop_in/round'), 0.22); add(T['dm'] - 0.5, bank('pro_notify/ding_2167'), 0.3)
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
name = 'final/Class10_Maths_Plan.mp4'
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', 'build/video_only.mp4', '-i', 'build/mix.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'slow',
                '-b:v', '10M', '-minrate', '10M', '-maxrate', '10M', '-bufsize', '10M', '-x264-params', 'nal-hrd=cbr', '-pix_fmt', 'yuv420p', '-r', '30',
                '-c:a', 'aac', '-b:a', '256k', '-shortest', '-movflags', '+faststart', name])
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', 'build/video_only.mp4', '-c:v', 'copy', '-an', 'final/stems/video_only.mp4'])
print('ok', name)

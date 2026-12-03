"""Wi-Fi Detective: SFX only (no music), cues mirror reel.html; VO ducking, loudnorm, stems, mux."""
import sys, os, json, subprocess, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'engine'))
from earshot_bank import bank
os.chdir(os.path.dirname(os.path.abspath(__file__)))
T = json.load(open('timeline.json'))['T']; END = T['end']; SR = 48000
n = int((END + 1) * SR); mix = np.zeros((n, 2))
def add(t, s, g=1.0, pan=0.0):
    i = max(0, int(t * SR)); s = np.asarray(s, float)[:n - i]
    l, r = np.cos((pan + 1) * np.pi / 4) * 1.414, np.sin((pan + 1) * np.pi / 4) * 1.414
    mix[i:i + len(s), 0] += s * g * l; mix[i:i + len(s), 1] += s * g * r
A1, A2, A3, A4, A5 = T['kholo'] - .1, T['s1'] - .15, T['phir'] - .1, T['bhai2'] - .05, T['poora'] - .05
# hook: buffering ticks + dead stamp
t = 0.1
while t < T['dead'] - .1: add(t, bank('pro_hover_tick/glass'), .12); t += .25
add(T['dead'] - .05, bank('impact/punch'), .4); add(T['dead'], bank('glitch/burst'), .22)
add(T['chill'] - .25, bank('whoosh_fast/tight'), .22)
# scene cuts
for c in (A1, A2, A3, A4, A5): add(c - .2, bank('whoosh_fast/tight'), .28)
# typing in terminal
t = T['paste'] - .1
while t < T['jasoos']: add(t, bank('pro_hover_tick/detent'), .1, pan=np.sin(t * 7) * .3); t += .07
add(T['jasoos'], bank('pro_pop_in/round'), .3)
# board: cards flip, notes pinned
for i in range(3): add(A2 + .1 + i * .08, bank('swipe/paper'), .2, pan=-.4 + .4 * i)
for k in ('s1', 's2', 's3'): add(T[k], bank('pro_pop_in/knock'), .35)
for k in ('apps', 'auto', 'cloud', 'channel', 'photo', 'setting'): add(T[k] - .05, bank('ui_pop/step'), .25)
add(T['bro'] + .05, bank('cut_hit/punch'), .3); add(T['router1'], bank('glitch/chirp'), .15)
add(T['photo'] + .1, bank('pro_impact/short'), .2)
# checklist dings
for k in ('theek', 'backup', 'click'): add(T[k] - .1, bank('pro_notify/ding_2167'), .26)
# full speed + OP
add(A4, bank('pro_riser/air_gate', dur=.8), .12); add(T['op'], bank('pro_pop_in/round'), .3)
# CTA typing + send
for i in range(4): add(T['comment'] + i * (T['wifi'] + .3 - T['comment']) / 4, bank('pro_hover_tick/detent'), .16)
add(T['wifi'] + .3, bank('pro_notify/ding_2167'), .3); add(T['guide'] - .1, bank('swish/soft'), .22)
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
name = 'final/WiFi_Detective.mp4'
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', 'build/video_only.mp4', '-i', 'build/mix.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'slow',
                '-b:v', '10M', '-minrate', '10M', '-maxrate', '10M', '-bufsize', '10M', '-x264-params', 'nal-hrd=cbr', '-pix_fmt', 'yuv420p', '-r', '30',
                '-c:a', 'aac', '-b:a', '256k', '-shortest', '-movflags', '+faststart', name])
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', 'build/video_only.mp4', '-c:v', 'copy', '-an', 'final/stems/video_only.mp4'])
print('ok', name)

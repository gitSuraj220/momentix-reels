"""Trig 5 types reel: SFX only; each kind of moment its own sound, repeats rotated -> final/Trig_5_Types_Reel.mp4"""
import sys, os, json, subprocess, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'engine'))
from earshot_bank import bank
os.chdir(os.path.dirname(os.path.abspath(__file__)))
TL = json.load(open('timeline.json')); k = TL['T']; END = k['end']; SR = 48000
n = int((END + 1) * SR); mix = np.zeros((n, 2))
def add(t, sid, g=1.0, pan=0.0, **kw):
    s = np.asarray(bank(sid, **kw), float); i = max(0, int(t * SR)); s = s[:n - i]
    l, r = np.cos((pan + 1) * np.pi / 4) * 1.414, np.sin((pan + 1) * np.pi / 4) * 1.414
    mix[i:i + len(s), 0] += s * g * l; mix[i:i + len(s), 1] += s * g * r
# banner + hook
add(.02, 'pro_sub_drop/soft', .3); add(.05, 'knock/double', .3)
add(k['baarah'] - .05, 'cut_hit/kick', .38); add(k['baarah'] - .03, 'mallet/glock', .18)
add(k['paanch'] - .05, 'cut_hit/punch', .36); add(k['zaroor'], 'glitch/chirp', .18)
# each question: card drop (rotate whooshes), stamp (rotate knocks), peek pop, trick chip, student pop-up
drops = ['swish/blade', 'whoosh_fast/whip', 'swish/zing', 'whoosh_fast/crisp', 'swish/flick']
stamps = ['knock/snap', 'knock/double', 'knock/plastic', 'knock/snap', 'knock/double']
peeks = ['pro_pop/tink', 'pro_pop/boop', 'pro_pop/thup', 'pro_pop/tink', 'pro_pop/boop']
ups = ['swipe/glide', 'swipe/velvet', 'swipe/cloth', 'swipe/glide', 'swipe/velvet']
for i, (q, tk) in enumerate([('q1', 'triangle'), ('q2', None), ('q3', 'square'), ('q4', 'sin4'), ('q5', 'tan5')]):
    a = k[q]
    add(a - .12, drops[i], .26); add(a + .55, stamps[i], .4, pitch=['C4', 'D4', 'E4', 'G4', 'A4'][i]); add(a + .57, 'impact/punch', .12)
    add(a + .3, ups[i], .18, pan=-.5); add(a + .9, peeks[i], .24, pan=.5)
    if tk: add(k[tk] - .1 if tk != 'triangle' else k[tk], ['ui_pop/step', 'ui_pop/blip', 'ui_pop/boop', 'ui_pop/wide'][i % 4], .26, pan=-.3); add(k[tk] + .05 if tk != 'triangle' else k[tk] + .15, 'mallet/up4', .14)
# Q2 angle chips: a little rising tine each
for j, w in enumerate(['zero', 'tees', 'paint', 'saath', 'nabbe']): add(k[w] - .08, 'mallet/celesta', .16, pitch=['C5', 'D5', 'E5', 'G5', 'A5'][j], pan=-.4 + j * .2)
# Q5 sight line draw
add(k['elevation'] - .2, 'pro_zip/up', .2)
# CTA
add(k['cta'] - .12, 'whoosh_big/thump_airy', .26); add(k['cta'], 'swipe/paper', .24)
add(k['pure2'] - .1, 'pro_pop_in/round', .24, pan=.4); add(k['crash'] - .1, 'pro_pop_in/airy', .22, pan=.4)
add(k['sirf'] - .05, 'pro_impact/short', .36); add(k['sirf'] - .02, 'mallet/flourish', .2)
add(k['comment'] - .1, 'swipe/glide', .22)
for i in range(2): add(k['dus'] - .05 + i * .15, ['typing_key/crisp', 'typing_key/thock'][i], .26, seed=i)
add(k['dus'] + .35, 'pro_zip/up', .2)
add(k['dm'] - .3, 'pro_notify/ding_1930', .28); add(k['dm'] - .25, 'pro_pop/tink', .2, pan=.4)
L = int(END * SR); out = mix[:L]
vo = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', 'vo/vo_full.wav', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32)[:L]
vo = np.pad(vo, (0, L - len(vo)))
e = np.convolve(np.abs(vo), np.ones(2400) / 2400, 'same'); duck = 1 - np.clip(e / (e.max() * .25 + 1e-9), 0, 1) * .4
out = out * duck[:, None] * .6 + vo[:, None]; out *= .95 / (np.abs(out).max() + 1e-9)
os.makedirs('final', exist_ok=True); os.makedirs('build', exist_ok=True)
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-af', 'acompressor=threshold=-20dB:ratio=3:attack=5:release=90:makeup=4dB,alimiter=limit=0.8', '-ar', '48000', 'build/pre.wav'], input=out.astype(np.float32).tobytes())
r = subprocess.run(['ffmpeg', '-hide_banner', '-i', 'build/pre.wav', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
m = json.loads(r[r.rindex('{'):r.rindex('}') + 1])
af = f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true,alimiter=limit=0.84:level=false"
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', 'build/pre.wav', '-af', af, '-ar', '48000', 'build/mix.wav'])
if os.path.exists('build/video_only.mp4') and '--audio' not in sys.argv:
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', 'build/video_only.mp4', '-i', 'build/mix.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'slow', '-b:v', '10M', '-maxrate', '10M', '-bufsize', '20M',
                    '-pix_fmt', 'yuv420p', '-r', '30', '-c:a', 'aac', '-b:a', '256k', '-shortest', '-movflags', '+faststart', 'final/Trig_5_Types_Reel.mp4'])
print('ok')

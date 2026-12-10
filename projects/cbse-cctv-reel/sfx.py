"""CBSE CCTV reel: SFX only; each kind of moment its own sound, repeats rotated -> final/CBSE_CCTV_Reel.mp4"""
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
# scene cuts: a different transition each time
cuts = [k['aur'] - .02, k['par'] - .05, k['answer'] - .05, k['ek'] - .1, k['do2'] - .1, k['teen'] - .1, k['topper'] - .08, k['comment'] - .08]
wh = ['whoosh_fast/whip', 'swish/blade', 'shutter/quick', 'whoosh_fast/crisp', 'swish/zing', 'whoosh_fast/sleeve', 'reverse_swell/short', 'whoosh_big/thump_airy']
for t, w in zip(cuts, wh): add(t - .08, w, .26)
# S0 hook: CCTV, REC, timecode ticks, shutter on "camera", slam
add(.02, 'pro_sub_drop/soft', .35); add(.05, 'hover_tick/high', .18, pan=-.6)
add(.08, 'swish/soft', .2)
for i in range(1, 5): add(i, ['fit/tick/domino', 'hover_tick/detent'][i % 2], .13, pan=-.5)
add(k['khair'] - .08, 'cut_hit/punch', .42); add(k['khair'] - .06, 'glitch/mid', .22)
add(k['camera'] - .05, 'shutter/dslr', .4); add(k['camera'] - .02, 'pro_pop_in/round', .26, pan=.3)
# S1 recording: film shutter + kick, bar riser, month page flips, save stamp
add(k['recording'] - .1, 'shutter/film', .35); add(k['recording'] - .08, 'cut_hit/kick', .35)
add(k['result'] - .2, 'swipe/glide', .22)
add(k['result'], 'pro_riser/roll', .14, dur=round(k['save'] - k['result'], 2))
add(k['do'], 'swipe/paper', .3, pan=.1); add(k['mahine'] + .25, 'swipe/flick', .3, pan=.4)
add(k['save'] - .08, 'knock/double', .45); add(k['save'] - .05, 'mallet/glock', .24)
# S2 honest
add(k['imaan'] - .1, 'pro_pop/thup', .32); add(k['imaan'] - .05, 'shimmer/m2', .18)
# S3 confused
add(k['answer'], 'ui_pop/wide', .28, pan=-.3)
add(k['kat'] - .1, 'glitch/hit', .3); add(k['kat'] - .05, 'pro_sub_drop/quick', .32)
add(k['kyun'] - .05, 'drip/bloop', .3); add(k['kyun'], 'pro_pop/boop', .22, pan=.4)
# S4 tip 1: badge, cards, step-mark boxes (rotated takes), stamp
add(k['ek'] - .05, 'whoosh_fast/tight', .22)
add(k['step'] - .15, 'swipe/velvet', .28); add(k['step'] + .2, 'tap/knuckle', .3, pan=.4)
add(k['detail'] - .1, 'swipe/cloth', .28)
for i, sid in enumerate(['pro_typing_key/soft', 'hover_tick/ping', 'pro_typing_key/glass', 'fit/key/medium', 'pro_hover_tick/glass']): add(k['board'] - .05 + i * .2, sid, .22, pan=.3)
add(k['alag'] - .05, 'cut_hit/kick', .45); add(k['alag'] - .03, 'impact/punch', .2)
# S5 tip 2: wrong diagram chirp, right diagram chime, unit taps
add(k['do2'] - .05, 'whoosh_fast/sleeve', .2)
add(k['diagram'] - .15, 'swipe/paper', .26)
add(k['labels'] - .15, 'glitch/chirp', .24)
add(k['labels'] + .15, 'swish/flick', .22); add(k['labels'] + .45, 'mallet/celesta', .26)
add(k['answer2'] - .2, 'swipe/velvet', .26)
add(k['unit'] - .3, 'pro_tap/knock', .3, pan=.3); add(k['unit'] - .05, 'pro_tap/glass', .28, pan=-.2)
add(k['unit'] + .1, 'pro_pop_in/airy', .28)
# S6 tip 3: clock pop, ticking 10:15 -> 10:30, ding at reading time, table, chips
add(k['teen'] - .05, 'whoosh_fast/crisp', .2)
add(k['teen'] + .05, 'pro_pop_in/deep', .3, pan=-.4)
add(k['sawa'] - .1, 'ui_pop/step', .26, pan=.4)
tt = k['sawa']; i = 0
while tt < k['reading'] - .1: add(tt, ['fit/tick/domino', 'hover_tick/mid', 'pro_hover_tick/detent'][i % 3], .12, pan=-.4); tt += .22; i += 1
add(k['reading'], 'mallet/marimba', .26)
add(k['reading'] - .15, 'swipe/paper', .24); add(k['reading'] + .15, 'tap/table', .3)
add(k['aasaan'] - .05, 'ui_pop/blip', .26, pan=-.4); add(k['aasaan'] + .05, 'ui_pop/boop', .24, pan=.4)
# S7 PDF reveal: shimmer, page, galat knock / sahi chime, stamp, page fan, free chip
add(k['topper'] - .05, 'pro_shimmer/m1', .2); add(k['topper'], 'pro_pop_in/knock', .26)
add(k['same'] - .05, 'swipe/cloth', .28)
add(k['galat'] - .05, 'knock/plastic', .34, pan=-.4); add(k['sahi2'] - .05, 'mallet/up4', .26, pan=.4)
add(k['marks3'] - .05, 'knock/snap', .4); add(k['marks3'] - .03, 'cut_hit/air', .3)
for i, sid in enumerate(['swipe/paper', 'swipe/flick', 'swipe/velvet', 'swipe/paper']): add(k['sab'] + i * .07, sid, .2, pan=-.45 + i * .3, seed=i)
add(k['pdf'] - .1, 'pro_impact/short', .32); add(k['pdf'] - .05, 'mallet/flourish', .22)
# S8 CTA: slam, comment box, typing, send, DM ding
add(k['comment'] - .05, 'whoosh_big/thump', .3)
add(k['comment'] + .1, 'swish/stick', .2)
for i, sid in enumerate(['typing_key/crisp', 'typing_key/light', 'typing_key/thock']): add(k['pdf2'] - .2 + i * .15, sid, .26)
add(k['pdf2'] + .35, 'pro_zip/up', .24)
add(k['dm'] - .25, 'pro_notify/ding_1930', .28); add(k['dm'] - .2, 'pro_pop/tink', .2, pan=.4)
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
if os.path.exists('build/video_only.mp4'):
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', 'build/video_only.mp4', '-i', 'build/mix.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'slow', '-b:v', '10M', '-maxrate', '10M', '-bufsize', '20M',
                    '-pix_fmt', 'yuv420p', '-r', '30', '-c:a', 'aac', '-b:a', '256k', '-shortest', '-movflags', '+faststart', 'final/CBSE_CCTV_Reel.mp4'])
print('ok')

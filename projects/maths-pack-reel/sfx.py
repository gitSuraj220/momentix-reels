"""Maths pack reel: SFX only; each kind of moment its own sound, repeats rotated -> final/Maths_Pack_Reel.mp4"""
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
cuts = [k['ruk'] - .02, k['marks'] - .12, k['pdf'] - .1, k['nabbe'] - .1, k['chh'] - .1, k['practice'] - .1, k['itna'] - .1, k['chaudah'] - .1]
wh = ['cut_hit/punch', 'whoosh_fast/whip', 'reverse_swell/short', 'swish/blade', 'whoosh_fast/crisp', 'shutter/quick', 'swish/zing', 'whoosh_big/thump_airy']
for t, w in zip(cuts, wh): add(t - .08, w, .26)
# S0 hook: tag drop, MATHS slam, FAIL slam, ? pops
add(.02, 'pro_sub_drop/soft', .32); add(.08, 'swish/soft', .2)
add(k['board'] + .2, 'knock/double', .38)
add(k['fail'] - .1, 'glitch/hit', .3); add(k['fail'] - .08, 'pro_sub_drop/quick', .32)
for i, sid in enumerate(['drip/bloop', 'pro_pop/boop', 'ui_pop/wide']): add(k['kuch'] - .05 + i * .18, sid, .24, pan=[-.5, .5, .3][i])
# S1 RUK freeze
add(k['ruk'], 'shutter/dslr', .38); add(k['ruk'] + .45, 'pro_pop_in/round', .26)
# S2 chart: card, row slides, bar fills (rotated pops), chips, focus bracket, stamp
add(k['marks'] - .05, 'swipe/glide', .24); add(k['marks'] + .05, 'swipe/velvet', .24)
rows = ['bees', 'pandrah', 'barah', 'gyarah', 'das']; rs = ['ui_pop/step', 'ui_pop/blip', 'ui_pop/boop', 'ui_pop/step', 'ui_pop/blip']
for i, (r, sid) in enumerate(zip(rows, rs)): add(k[r] - .25, sid, .26, pan=-.3 + i * .15); add(k[r] - .15, 'pro_riser/roll', .08, dur=.45)
for i, c in enumerate(['poly', 'linear', 'quad', 'ap']): add(k[c] - .1, ['pro_typing_key/soft', 'hover_tick/ping', 'pro_typing_key/glass', 'fit/key/medium'][i], .22, pan=.35)
for i, c in enumerate(['triangles', 'circles']): add(k[c] - .1, ['pro_hover_tick/glass', 'hover_tick/high'][i], .22, pan=.35)
add(k['bas'] - .6, 'swipe/flick', .16); add(k['focus'] - .2, 'pro_zip/up', .22)
add(k['aadha'] - .1, 'cut_hit/kick', .42); add(k['aadha'] - .08, 'mallet/glock', .22)
# S3 pack: cover pop + shimmer, page fan, chip, stamp
add(k['pdf'] - .05, 'pro_shimmer/m1', .2); add(k['pdf'], 'pro_pop_in/knock', .26)
for i, sid in enumerate(['swipe/paper', 'swipe/flick', 'swipe/velvet', 'swipe/paper']): add(k['har'] + i * .07, sid, .2, pan=-.45 + i * .3, seed=i)
add(k['chapter'] - .05, 'swish/flick', .22)
add(k['imp'] - .15, 'knock/snap', .42); add(k['imp'] - .13, 'cut_hit/air', .28)
# S4 90+: pages slide, counter ticks, chime, chip
add(k['nabbe'] + .1, 'swipe/cloth', .26); add(k['solved'] - .05, 'swipe/paper', .26)
for i in range(8): add(k['nabbe'] + i * .075, ['fit/tick/domino', 'hover_tick/mid', 'pro_hover_tick/detent'][i % 3], .12, pan=-.4)
add(k['nabbe'] + .62, 'mallet/up4', .26)
add(k['repeat'] - .1, 'pro_pop/thup', .3, pan=.4)
# S5 46: counter, page, question highlight, step badges, stamp
for i in range(6): add(k['chh'] + i * .09, ['hover_tick/detent', 'fit/tick/domino'][i % 2], .12, pan=-.4)
add(k['chh'] + .55, 'mallet/marimba', .24)
add(k['sawaal'] - .2, 'swipe/velvet', .26); add(k['sawaal'], 'tap/knuckle', .26)
add(k['topper'] - .05, 'pro_pop/tink', .24)
for i in range(9): add(k['topper'] + i * .17, ['pro_tap/glass', 'ui_pop/step', 'pro_tap/knock'][i % 3], .18, pan=.4)
add(k['step'] + .05, 'knock/double', .42); add(k['step'] + .07, 'impact/punch', .18)
# S6 practice / key / tips / trap
add(k['practice'] - .05, 'swipe/paper', .26); add(k['practice'], 'pro_pop_in/airy', .24, pan=-.4)
add(k['answer'] - .05, 'swipe/cloth', .26); add(k['key'] - .1, 'pro_pop_in/deep', .24, pan=.4)
add(k['tips'] - .05, 'whoosh_fast/tight', .2); add(k['tips'] + .05, 'swipe/glide', .24)
add(k['tips'] + .25, 'glitch/chirp', .22)
add(k['galti'] - .3, 'tap/table', .24)
add(k['galti'] - .1, 'cut_hit/punch', .42); add(k['galti'] - .08, 'glitch/mid', .2)
add(k['galti'] + .15, 'knock/plastic', .3)
# S7 relieved
add(k['clear'] - .1, 'pro_pop/thup', .3); add(k['clear'] - .05, 'shimmer/m2', .2)
add(k['darr'] - .1, 'mallet/celesta', .24)
# S8 CTA: cover, chips, price slam, comment, typing, send, DM
add(k['chaudah'] - .05, 'swipe/velvet', .24)
add(k['chaudah'], 'ui_pop/wide', .26, pan=.4); add(k['sattar'] - .05, 'ui_pop/boop', .26, pan=.4); add(k['crash'] - .05, 'ui_pop/blip', .24, pan=.4)
add(k['sirf'] - .05, 'pro_impact/short', .36); add(k['sirf'] - .02, 'mallet/flourish', .22)
add(k['comment'] - .1, 'whoosh_big/thump', .28); add(k['comment'] + .05, 'swish/stick', .2)
for i, sid in enumerate(['typing_key/crisp', 'typing_key/light', 'typing_key/thock', 'typing_key/crisp', 'typing_key/light']): add(k['maths4'] - .15 + i * .1, sid, .24, seed=i)
add(k['maths4'] + .42, 'pro_zip/up', .22)
add(k['dm'] - .3, 'pro_notify/ding_1930', .28); add(k['dm'] - .25, 'pro_pop/tink', .2, pan=-.4)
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
                    '-pix_fmt', 'yuv420p', '-r', '30', '-c:a', 'aac', '-b:a', '256k', '-shortest', '-movflags', '+faststart', 'final/Maths_Pack_Reel.mp4'])
print('ok')

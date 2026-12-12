"""Science pack reel: SFX only; each kind of moment its own sound, repeats rotated -> final/Science_Pack_Reel.mp4"""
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
cuts = [k['ruk'] - .02, k['pdf'] - .1, k['heart'] - .05, k['eye'] - .08, k['numericals2'] - .1, k['practice'] - .1, k['bonus'] - .1, k['itna'] - .1, k['sci_pack'] - .1]
wh = ['cut_hit/punch', 'whoosh_fast/whip', 'reverse_swell/short', 'shutter/quick', 'swish/blade', 'whoosh_fast/crisp', 'swish/zing', 'whoosh_fast/sleeve', 'whoosh_big/thump_airy']
for t, w in zip(cuts, wh): add(t - .08, w, .26)
# S0 hook: tag, chapters raining (soft paper flicks), neon word slams, warning
add(.02, 'pro_sub_drop/soft', .3); add(.08, 'swish/soft', .2)
for i in range(9): add(.3 + i * .6, ['swipe/paper', 'swipe/flick', 'swish/flick'][i % 3], .1, pan=-.6 + (i % 5) * .3, seed=i)
add(k['reactions'] - .08, 'glitch/burst', .26, pan=-.3); add(k['diagrams'] - .08, 'glitch/mid', .24, pan=.3); add(k['numericals'] - .08, 'glitch/chirp', .26)
add(k['kahan'] - .1, 'cut_hit/kick', .38); add(k['kahan'] - .08, 'pro_sub_drop/quick', .3)
# S1 RUK + beakers filling (each a different liquid pour / bubble), 13 chapters, syllabus
add(k['ruk'], 'shutter/dslr', .36); add(k['ruk'] + .02, 'impact/punch', .2); add(k['dekh'] - .1, 'pro_pop_in/round', .24)
for i, (c, sid) in enumerate(zip(['chem', 'bio', 'light', 'elec'], ['drip/bloop', 'drip/plink', 'drip/bloop', 'drip/plink'])):
    add(k[c] - .05, sid, .3, pan=-.45 + i * .3, seed=i); add(k[c] + .05, 'pro_riser/roll', .07, dur=.6); add(k[c] + .1, ['ui_pop/step', 'ui_pop/blip', 'ui_pop/boop', 'ui_pop/wide'][i], .22, pan=-.45 + i * .3)
add(k['kul'] - .05, 'knock/double', .4); add(k['kul'] - .03, 'mallet/glock', .22)
add(k['naye'] - .05, 'pro_pop/thup', .28)
# S2 equations: bubbling bed, each equation a soft tine, counter ticks, page, check boxes
add(k['pdf'] - .05, 'pro_shimmer/m1', .2)
for i in range(7): add(k['pdf'] + .1 + i * .36, ['mallet/celesta', 'mallet/marimba', 'mallet/glock'][i % 3], .14, pan=(-.3 if i % 2 else .3), pitch=['C5', 'E5', 'G5', 'A5', 'C6', 'E5', 'G5'][i])
for i in range(8): add(k['chh'] - .1 + i * .085, ['fit/tick/domino', 'hover_tick/mid', 'pro_hover_tick/detent'][i % 3], .11, pan=-.4)
add(k['chh'] + .7, 'mallet/up4', .24)
add(k['atom'] - .15, 'swipe/velvet', .26); add(k['atom'], 'pro_pop_in/airy', .24)
for i in range(4): add(k['balance'] - .3 + i * .12, ['pro_tap/glass', 'ui_pop/step', 'pro_tap/knock', 'ui_pop/blip'][i], .18, pan=.4)
# S3 heart clip: hologram hum + chips
add(k['heart'] - .05, 'pro_shimmer/m1', .22)
for i, c in enumerate(['heart', 'nephron', 'neuron']): add(k[c] - .08, ['pro_pop/tink', 'pro_pop/boop', 'pro_pop/thup'][i], .26, pan=[-.4, .4, -.2][i])
# S4 hologram swaps (glitchy), stamp
add(k['eye'] - .1, 'glitch/chirp', .2); add(k['ray'] - .05, 'glitch/mid', .2); add(k['examiner'] - .1, 'glitch/burst', .18)
add(k['examiner'] - .05, 'knock/snap', .4); add(k['labels'] - .05, 'ui_pop/wide', .22, pan=.3)
# S5 numericals: page slide, step highlight, step badges, stamp
add(k['numericals2'], 'swipe/cloth', .26); add(k['step'] - .05, 'swish/flick', .2)
for i in range(3): add(k['har2'] + i * .2, ['pro_typing_key/soft', 'hover_tick/ping', 'pro_typing_key/glass'][i], .22, pan=.4)
add(k['marks'] - .1, 'cut_hit/kick', .4); add(k['marks'] - .08, 'mallet/glock', .2)
# S6 practice / board Qs / 13 openers flip / complete stamp
add(k['practice'] - .05, 'swipe/paper', .26); add(k['most'] - .1, 'swipe/velvet', .26); add(k['boards'] - .1, 'pro_pop_in/deep', .24, pan=.4)
for i in range(13): add(k['pura'] - .05 + i * .07, ['swipe/flick', 'swipe/paper'][i % 2], .1, pan=-.5 + (i % 4) * .33, seed=i)
add(k['complete'] - .05, 'knock/double', .42); add(k['complete'] - .03, 'impact/punch', .18)
# S7 bonus: gift sparkle, pages, chips
add(k['bonus'] - .05, 'mallet/flourish', .24); add(k['bonus'], 'pro_impact/short', .24)
add(k['study'] - .1, 'swipe/glide', .24); add(k['study'], 'ui_pop/step', .22, pan=-.4)
add(k['revision'] - .1, 'swipe/cloth', .24); add(k['revision'], 'ui_pop/boop', .22, pan=.4)
# S8 relieved
add(k['pdf2'] - .1, 'pro_pop/thup', .3); add(k['pdf2'] - .05, 'shimmer/m2', .2)
add(k['pakka'], 'mallet/up4', .2)
# S9 CTA: pedestal hum, chips, price slam, comment typing, send, DM
add(k['sci_pack'] - .05, 'reverse_swell/short', .2); add(k['sci_pack'] + .3, 'ui_pop/wide', .24)
add(k['sirf'] - .05, 'pro_impact/short', .36); add(k['sirf'] - .02, 'mallet/flourish', .2)
add(k['comment'] - .1, 'whoosh_big/thump', .28); add(k['comment'] + .05, 'swish/stick', .2)
for i in range(7): add(k['sci_kw'] - .1 + i * .07, ['typing_key/crisp', 'typing_key/light', 'typing_key/thock'][i % 3], .22, seed=i)
add(k['sci_kw'] + .45, 'pro_zip/up', .22)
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
                    '-pix_fmt', 'yuv420p', '-r', '30', '-c:a', 'aac', '-b:a', '256k', '-shortest', '-movflags', '+faststart', 'final/Science_Pack_Reel.mp4'])
print('ok')

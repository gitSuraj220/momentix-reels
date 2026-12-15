"""Class 12 PCM Pack reel: SFX only (Suraj adds BG music). Each kind of moment its own sound; repeats rotated.
-> final/C12_PCM_Pack_Reel.mp4"""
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
# ---- opening: phone typing under Anika's voice ----
add(0.0, 'reverse_swell/breath', .12)
add(.05, 'cut_hit/punch', .34); add(.06, 'glitch/burst', .12)                 # hook text slams in
add(k['jee1'] + .02, 'ui_pop/wide', .18, pan=.2); add(k['jee1'] + .03, 'knock/plastic', .12, pitch='A4')   # + JEE line
keys = ['fit/key/lubed', 'pro_typing_key/soft', 'typing_key/light', 'pro_typing_key/tick']
for i, (t, w) in enumerate(TL['msg']):
    add(t - .02, keys[i % 4], .10, pan=.15, seed=i)
    if len(w) > 4: add(t + .09, keys[(i + 2) % 4], .07, pan=.15, seed=i + 40)
add(4.7, 'pro_sub_drop/soft', .16)                                   # cut to close-up
send = k['karun_e'] + .02
add(send, 'pro_zip/up', .2); add(send + .05, 'whoosh_fast/sleeve', .16)
# ---- S1 message card ----
add(k['s1'], 'pro_pop_in/round', .24)
add(k['sirf'] - .05, 'swish/soft', .16)
# ---- S2 inbox flood ----
IBT = [k['roz'], k['roz'] + .4, k['roz'] + .85, k['kharab'] - .05, k['kharab'] + .45, k['kharab'] + .9, k['chhod'] - .3, k['chhod'] + .4, k['sabko'] + .05, k['marks'] - .3, k['marks'] + .25]
FEAT = {0: 'pro_notify/ding_1930', 3: 'pro_notify/ding_1822', 6: 'pro_notify/ding_2045', 9: 'pro_notify/ding_2296'}
plain = ['notify/m0', 'notify/mid_tine', 'notify/m2', 'notify/mid_wood', 'notify/m4', 'notify/m1', 'notify/m3', 'notify/m5']
pi = 0
for i, t in enumerate(IBT):
    if i in FEAT: add(t + .02, FEAT[i], .22, pan=-.2); add(t - .02, 'whoosh_fast/whistle', .08)   # ding + camera push
    else: add(t + .02, plain[pi % len(plain)], .14, pan=[-.4, .3, -.1, .4][pi % 4]); pi += 1
add(k['roz'] + .02, 'ui_pop/step', .16)                                # header chip
# ---- S3 critical ----
add(k['sach'] - .28, 'whoosh_fast/tight', .2)                         # inbox clears
add(k['sach'] + .1, 'fit/land.light/fingertip_book', .3, pan=-.4)       # DEC 16 calendar
add(k['time'] + .1, 'knock/wood', .24, pan=.4)                          # BOARDS calendar
add(k['time'], 'riser/tension', .12, dur=round(k['critical'] + .35 - k['time'], 2))
add(k['critical'] + .12, 'cut_hit/punch', .34); add(k['critical'] + .13, 'knock/desk', .2)   # CRITICAL stamp
add(k['decision'], 'swish/cane', .16)                                   # road draws
add(k['decision'] + .33, 'ui_pop/step', .18, pan=-.4); add(k['decision'] + .53, 'ui_pop/boop', .18, pan=.4)
add(k['result'] + .05, 'glitch/hit', .16, pan=-.4); add(k['result'] + .2, 'mallet/up4', .16, pan=.4)
# ---- S4 covers ----
add(k['isliye'] - .02, 'whoosh_fast/heavy', .16)                       # scene change
add(k['isliye'] + .12, 'fit/land.light/finger_wood', .3)                 # gift box lands
for j, tt in enumerate(np.arange(k['isliye'] + .4, k['physics'] - .2, .17)): add(tt, ['knock/plastic', 'knock/wood', 'knock/snap'][j % 3], .1, pan=[-.2, .2][j % 2], pitch=['E4', 'G4', 'D4'][j % 3])   # box rattles
add(k['isliye'] + .35, 'riser/snatch', .12, dur=round(k['physics'] - .18 - k['isliye'] - .35, 2))
add(k['physics'] - .16, 'pro_pop/double', .26); add(k['physics'] - .14, 'pro_shimmer/m1', .14); add(k['physics'] - .12, 'pro_sub_drop/quick', .2)   # lid pops
for t, sw, ld, p, pan in [(k['physics'], 'whoosh_fast/whip', 'knock/plastic', 'C4', -.4), (k['chemistry'], 'swish/zing', 'knock/snap', 'E4', 0), (k['maths'], 'whoosh_fast/crisp', 'knock/plastic', 'G4', .4)]:
    add(t - .06, sw, .18, pan=pan); add(t + .2, ld, .2, pan=pan, pitch=p)
add(k['pack'] + .1, 'pro_impact/short', .3); add(k['pack'] + .12, 'mallet/flourish', .14); add(k['pack'] + .1, 'sub_drop/punch', .12)
# ---- pages & chips ----
add(k['poora'] - .05, 'whoosh_big/thump_airy', .2); add(k['poora'] + .15, 'swipe/paper', .2, seed=1)
chips = ['ui_pop/blip', 'pro_pop/tink', 'ui_pop/boop', 'pro_pop/chirp', 'ui_pop/soft', 'pro_pop/bloop', 'ui_pop/blip', 'pro_pop/tink', 'ui_pop/boop']
for i, ct in enumerate([k['syllabus'], k['solutions'], k['papers'], k['sample'], k['marking'], k['derivations'], k['figures'], k['formula'], k['revision'] - .05]):
    add(ct + .04, chips[i], .15, pan=[-.3, .3][i % 2])
add(k['pichhle'], 'swipe/paper', .22, seed=2, pan=.4)                  # board paper slides in
add(k['sample'] - .05, 'swipe/cloth', .2, pan=.5)                        # sample paper slides over
add(k['solved'] + .13, 'knock/desk', .3); add(k['solved'] + .14, 'cut_hit/kick', .26)   # SOLVED stamp
add(k['har'] - .05, 'swipe/velvet', .16)
for i, p in enumerate(['C5', 'E5', 'G5', 'C6']): add(k['marking'] + i * .2 + .04, 'mallet/marimba', .15, pitch=p, pan=.35)
add(k['marking'] + .13, 'knock/snap', .26, pitch='D4'); add(k['marking'] + .14, 'cut_hit/air', .2)   # STEP MARKS stamp
add(k['saath'] - .05, 'swipe/paper', .2, seed=3, pan=-.3)
for i in range(6): add(k['important'] + i * .14 + .03, ['pro_tap/glass', 'hover_tick/ping'][i % 2], .12, pan=.3)
fa = k['derivations'] + .15
add(fa, 'shutter/snap', .2)                                              # figure card zooms in
add(fa + .05, 'pro_zip/arc', .12)                                        # prism draws
for i, (dt, sid) in enumerate([(0, 'fit/whoosh.short/bamboo_swish'), (.22, 'swish/flick'), (.4, 'swish/soft')]): add(k['figures'] + dt, sid, .14, pan=[-.4, 0, .4][i])
add(k['figures'] + .72, 'drip/plink', .14)                               # delta arc
add(k['formula'] - .08, 'pro_pop_in/deep', .2)                           # formula in
for i in range(3): add(k['formula'] + .5 + i * .1, 'swipe/paper', .14, seed=10 + i, pan=(i - 1) * .4)   # revision fan
add(k['formula'] + .55, 'shutter/quick', .12)
# ---- progress ----
add(k['taaki'] - .05, 'whoosh_fast/reverse', .14)
add(k['mahine'] + .02, 'toggle/latch', .2)
add(k['mahine'], 'riser/build', .12, dur=round(k['top'] + .1 - k['mahine'], 2))
add(k['top'] + .12, 'pro_logo_sting/taps_tone', .2); add(k['top'] + .13, 'cut_hit/kick', .2)
# ---- days ----
add(k['matlab'] - .05, 'pro_riser/nblips_hi', .1, dur=.65)
add(k['dec16'] + .02, 'drip/plink', .2, pan=-.4)
fill = np.linspace(k['dec16'] + .1, k['jan16'] + .2, 11)
for i, t in enumerate(fill): add(t, ['hover_tick/detent', 'hover_tick/mid', 'pro_hover_tick/soft'][i % 3], .08, pan=-.4 + .08 * i)
add(k['jan16'] + .02, 'drip/bubble', .2, pan=.4)
add(k['band'] - .25, 'reverse_swell/short', .12); add(k['band'] + .08, 'cut_hit/kick', .42); add(k['band'] + .09, 'impact/punch', .2)   # drum lands
for j in range(3):
    t = k['band'] + .11 + j * np.pi / 14 * 2
    if t < k['ready']: add(t, ['knock/double', 'knock/wood', 'knock/desk'][j], .2, pan=[-.3, .3, 0][j])
add(k['ready'] + .02, 'pro_logo_sting/sweep_hit', .2)
# ---- CTA ----
add(k['comment'] - .05, 'whoosh_fast/crisp', .16); add(k['comment'] + .02, 'swipe/glide', .14)
for i in range(3): add(k['pcm'] + i * .12, ['typing_key/clicky', 'typing_key/crisp', 'typing_key/thock'][i], .22, seed=i)
add(k['pcm'] + .55, 'pro_zip/up_hi', .16); add(k['pcm'] + .6, 'pro_pop/double', .16, pan=.3)
add(k['dm'] - .12, 'pro_notify/ding_2167', .26, pan=.3); add(k['dm'] - .1, 'toggle/on', .12, pan=.3)
e0 = k['dm'] + .75
add(e0 - .05, 'whoosh_big/swell', .16)
add(e0 + .33, 'cut_hit/punch', .3); add(e0 + .3, 'logo_sting/soft_bloom', .12)
add(e0 + .52, 'drip/drop', .16)
# ---- mix ----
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
                    '-pix_fmt', 'yuv420p', '-r', '30', '-c:a', 'aac', '-b:a', '256k', '-shortest', '-movflags', '+faststart', 'final/C12_PCM_Pack_Reel.mp4'])
print('ok')

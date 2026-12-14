"""Class 10 Maths 65-day plan (16:9 long video): SFX + optional music bed + VO -> final/Maths_65Day_Plan.mp4
Each kind of moment has its own sound family; repeats rotate takes/pitches (CLAUDE.md SFX variety rule)."""
import sys, os, json, subprocess, itertools, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'engine'))
from earshot_bank import bank
os.chdir(os.path.dirname(os.path.abspath(__file__)))
k = json.load(open('timeline.json'))['T']; END = k['end']; SR = 48000
n = int((END + 1) * SR); mix = np.zeros((n, 2))
MOVE = ('swipe/', 'swish/', 'whoosh_fast/', 'whoosh_big/', 'pro_zip/')
def add(t, sid, g=1.0, pan=0.0, **kw):
    s = np.asarray(bank(sid, **kw), float); e = np.abs(s)
    if sid.startswith(MOVE): t = t + .08 - e.argmax() / SR           # movement: loudest point lands mid-slide (t = slide start / cut - .08)
    elif not sid.startswith(('riser/', 'pro_riser/', 'pro_typing_run/', 'pro_sub_drop/')): t = t - np.argmax(e > e.max() * .1) / SR   # hits/pops: attack on t
    i = max(0, int(t * SR)); s = s[:n - i]
    l, r = np.cos((pan + 1) * np.pi / 4) * 1.414, np.sin((pan + 1) * np.pi / 4) * 1.414
    mix[i:i + len(s), 0] += s * g * l; mix[i:i + len(s), 1] += s * g * r
def rot(*ids): return itertools.cycle(ids)


# Every cue below is tied to an element's entrance in reel.html (el(..., a, an)):
#   'slam' lands at a+0.2 -> hit there;  'pop' grows from a -> pop at a+0.03;  'up'/'left' slide from a -> swish at a.
SLAM = lambda a: a + .2
# scene cuts: whoosh peak on the cut
wh = rot('whoosh_fast/whip', 'swish/blade', 'whoosh_fast/crisp', 'swish/zing', 'swish/flick')
for c in [k['s1_approx'] - .1, k['s1_itna'] - .1, k['s1_full'] - .1, k['s1_surprise'] - .25, k['s2'] - .1, k['s2_pattern'] - .2, k['s3'] - .1,
          k['s3_rule'] - .25, k['s4'] - .1, k['s5'] - .1, k['s6'] - .1, k['s7'] - .1, k['s7_free'] - .2, k['s7_important'] - .3]:
    add(c - .08, next(wh), .2)   # peak exactly on the cut

# ---- S1 HOOK
add(.02, 'pro_sub_drop/soft', .3); add(.05, 'swipe/velvet', .16, pan=-.4)                    # calendar rises in
a = k['s1_satrah'] - .2; ticks = rot('fit/tick/domino', 'pro_hover_tick/detent', 'pro_click/soft', 'hover_tick/mid')
for j in range(16):                                                                          # date pages flip 14 DEC -> 17 FEB (eased)
    q = j / 15; tt = a + 1.5 * (q * q * (3 - 2 * q)); add(tt, next(ticks), .14 + .1 * np.sin(q * np.pi), pan=-.4 + .3 * q, seed=j)
add(k['s1_satrah'] + 1.35, 'pro_zip/up', .2, pan=-.4)                                        # red circle draws round 17
add(k['s1_satrah'] + .2, 'swipe/glide', .12, pan=.3)                                         # CLASS 10 · BOARDS 2027 slides in
add(SLAM(k['s1_paper'] - .1), 'cut_hit/punch', .34); add(SLAM(k['s1_paper'] - .1) + .01, 'knock/double', .14)   # MATHS PAPER slam
add(k['s1_paper'] + .43, 'pro_pop/tink', .18, pan=.3)                                        # date/time line pops
add(k['s1_approx'] + .03, 'ui_pop/wide', .16)                                                # ring label
add(k['s1_approx'], 'pro_riser/nblips', .14, dur=k['s1_saath'] + .6 - k['s1_approx'])         # 0 -> 65 count
add(k['s1_saath'] + .6, 'mallet/glock', .2, pitch='E5')                                      # count lands on 65
add(k['s1_saath'] + .03, 'ui_pop/step', .18, pan=-.2); add(k['s1_bache'] + .03, 'ui_pop/boop', .2, pan=.5)
add(k['s1_itna'], 'swipe/cloth', .14, pan=-.4); add(k['s1_strategy'] - .07, 'pro_pop_in/round', .2, pan=-.4)
add(k['s1_full'] - .05, 'swipe/glide', .12, pan=-.4)                                         # THE FULL STRATEGY
for j in range(4): add(k['s1_full'] + .1 + j * .28, ['swish/flick', 'swish/zing', 'swish/flick', 'swish/zing'][j], .1, pan=-.6 + j * .4, seed=j)   # 4 phase cards rise
for j in range(4): add(k['s1_full'] + .28 + j * .28, 'mallet/glock', .09, pitch=['C5', 'E5', 'G5', 'C6'][j], pan=-.6 + j * .4)
add(SLAM(k['s1_eighty'] - .1), 'pro_impact/short', .3, pan=.5); add(SLAM(k['s1_eighty'] - .1) + .02, 'mallet/flourish', .14, pan=.5)   # 80/80 stamp
add(k['s1_surprise'] - .17, 'pro_pop_in/airy', .22)                                          # gift box pops
for j, p in enumerate(['A5', 'E6', 'A6']): add(k['s1_surprise'] + .05 + j * .12, 'mallet/celesta', .12, pitch=p, pan=-.2 + j * .2)   # sparkle as heading drops
add(SLAM(k['s1_skip'] - .1), 'knock/snap', .3, pitch='C4'); add(SLAM(k['s1_skip'] - .1), 'glitch/chirp', .1)   # SKIP MAT KARNA stamp

# ---- S2 MARKS
add(k['s2'] + .05, 'swipe/glide', .12, pan=-.4)
bars = rot('ui_pop/step', 'ui_pop/boop', 'ui_pop/blip')
for j, w in enumerate(['s2_algebra', 's2_geometry', 's2_trig', 's2_stats', 's2_mens', 's2_number', 's2_coord']):   # each row slides + bar grows
    add(k[w] - .14, next(bars), .18, pan=-.4); add(k[w] - .1, 'mallet/glock', .09, pitch=['C5', 'D5', 'E5', 'F5', 'G5', 'A5', 'B5'][j], pan=.3)
add(k['s2_matlab'] + .03, 'pro_pop/boop', .2, pan=-.4); add(k['s2_matlab'], 'riser/snatch', .1)   # top-3 chip + glow
add(k['s2_saint'] - .02, 'knock/double', .3, pan=.3); add(k['s2_saint'], 'mallet/up4', .14, pan=.3)  # 47/80
add(k['s2_aadhe'] - .07, 'pro_pop/thup', .2, pan=.2)
add(k['s2_pattern'] - .1, 'swipe/glide', .1, pan=-.4)
kn = rot('knock/snap', 'knock/plastic', 'knock/double')
for j, w in enumerate(['s2_one', 's2_two', 's2_three', 's2_five', 's2_case']):            # section card rises + stacked bar segment
    add(k[w] - .25, 'swish/flick', .08, pan=-.6 + j * .3, seed=j); add(k[w] - .08, next(kn), .24, pitch=['C4', 'D4', 'E4', 'G4', 'A4'][j], pan=-.6 + j * .3)
add(SLAM(k['s2_isliye']), 'cut_hit/kick', .28); add(SLAM(k['s2_isliye']) + .02, 'pro_click/mouse', .14)   # LIKHNE KI PRACTICE stamp

# ---- S3 PHASE 1
add(k['s3'] - .05, 'swipe/glide', .12, pan=-.4); add(k['s3'] + .3, 'swish/blade', .1)       # title + day strip
add(k['s3_real'] - .9, 'swipe/velvet', .12)                                                  # day card rises
CH = [('s3_real', 1, 1), ('s3_poly', 2, 3), ('s3_linear', 4, 5), ('s3_quad', 6, 7), ('s3_ap', 8, 9), ('s3_tri', 10, 11), ('s3_circ', 12, 13),
      ('s3_trig', 14, 15), ('s3_heights', 16, 17), ('s3_coord', 18, 19), ('s3_areas', 20, 20), ('s3_surface', 21, 22), ('s3_stats', 23, 24), ('s3_prob', 25, 25)]
cell = rot('pro_pop/tink', 'pro_pop/boop', 'pro_pop/thup', 'ui_pop/blip')
card = rot('swipe/paper', 'swipe/glide', 'swipe/velvet')
for w, d0, d1 in CH:
    add(k[w] - .9, next(card), .09)                                                          # chapter name swaps
    for d in range(d0, d1 + 1): add(k[w] - .9 + (d - d0) * .25, next(cell), .15, pan=-.6 + 1.2 * (d - 1) / 24, seed=d)   # day cell lights
add(k['s3_alg'] - .2, 'pro_zip/up', .14, pan=-.4); add(k['s3_alg'] + .03, 'ui_pop/wide', .18, pan=-.4)   # Algebra bracket + chip
add(k['s3_geo'] - .2, 'pro_zip/up', .14, pan=0); add(k['s3_geo'] + .03, 'ui_pop/boop', .18, pan=0)        # Geometry bracket + chip
add(k['s3_rule'] - .2, 'swipe/glide', .1, pan=-.4)
add(SLAM(k['s3_roz'] - .1), 'cut_hit/kick', .28, pan=-.4)                                   # ROZ 2-3 GHANTE stamp
for j, w in enumerate(['s3_ncert', 's3_exercise', 's3_board']):
    add(k[w] - .15, ['swish/flick', 'swish/zing', 'swish/flick'][j], .1, pan=-.6 + j * .4, seed=j); add(k[w] + .02, 'pro_pop/tink', .14, pan=-.6 + j * .4)   # step card
    if j < 2: add(k[w] + .23, 'ui_pop/blip', .14, pan=-.3 + j * .4)                          # arrow
add(k['s3_formulas'] - .1, 'swipe/paper', .24, pan=.5)                                       # formula page slides up
add(SLAM(k['s3_cheat'] - .05), 'knock/snap', .3, pitch='G4', pan=.5); add(SLAM(k['s3_cheat'] - .05) + .02, 'mallet/flourish', .14, pan=.5)   # CHEAT CODE stamp

# ---- S4 PHASE 2
add(k['s4'] - .05, 'swipe/glide', .12, pan=-.5); add(k['s4'] + .43, 'ui_pop/wide', .16, pan=-.5)
pc = rot('pro_pop_in/round', 'pro_pop/thup', 'pro_pop_in/airy', 'pro_pop/tink')
for i in range(20): add(k['s4_har'] - .1 + i * .08, next(pc), .1, pan=-.6 + i * .03, seed=i)   # paper/notebook cells pop
add(k['s4_sample'] + .03, 'pro_pop/boop', .16, pan=-.5)
add(k['s4_teen'] - .07, 'ui_pop/step', .2, pan=.5)                                          # timer pops
for j in range(8): add(k['s4_timer'] + j * .5, ['pro_click/mouse', 'pro_click/soft'][j % 2], .12, pan=.5)   # timer running
add(k['s4_galtiyon'] - .1, 'swipe/paper', .2, pan=-.5)                                       # notebook slides up
add(k['s4_notebook'] - .1, 'pro_typing_run/tick', .16, dur=2.5, pan=-.5)                     # mistakes typed in
add(k['s4_apne'], 'pro_riser/roll', .11, dur=1.0, pan=.5); add(k['s4_apne'] + 1.0, 'mallet/up4', .16, pan=.5)   # marks graph climbs

# ---- S5 PHASE 3
add(k['s5'] - .05, 'swipe/glide', .12, pan=-.4)
for j, w in enumerate(['s5_pehla', 's5_doosra', 's5_teesre']): add(k[w] - .1, ['swish/flick', 'swish/zing', 'swish/blade'][j], .1, pan=-.5, seed=j)   # checklist rows
for j, w in enumerate(['s5_subah', 's5_weak', 's5_total']):                                  # ticks
    add(k[w], ['knock/plastic', 'knock/snap', 'knock/double'][j], .22, pitch=['D4', 'F4', 'A4'][j], pan=-.5); add(k[w] + .03, 'mallet/celesta', .09, pitch=['D6', 'F6', 'A6'][j], pan=-.5)
ht = rot('pro_hover_tick/soft', 'pro_hover_tick/glass', 'hover_tick/air')
for i in range(15):
    add(k['s5_teesre'] + i * .06, next(ht), .1, pan=-.6 + i * .06, seed=i)
    if (i + 1) % 3 == 0: add(k['s5_teesre'] + i * .06 + .01, 'ui_pop/boop', .13, pan=-.6 + i * .06)   # timed-paper day turns green
add(SLAM(k['s5_pro'] - .1), 'cut_hit/punch', .26, pan=.5); add(SLAM(k['s5_pro'] - .1) + .03, 'pro_notify/ding_1930', .16, pan=.5)   # PRO TIP card

# ---- S6 PHASE 4
add(k['s6'] - .05, 'swipe/glide', .12, pan=-.5)
ch6 = rot('ui_pop/step', 'ui_pop/wide', 'ui_pop/blip', 'ui_pop/boop', 'pro_pop/tink')
for w in ['s6_naya', 's6_formula', 's6_mistake', 's6_aakhri', 's6_halke']: add(k[w] - .07, next(ch6), .18, pan=-.5)
add(SLAM(k['s6_solah'] - .1), 'knock/double', .26, pitch='C4', pan=.4); add(SLAM(k['s6_solah'] - .1) + .03, 'mallet/celesta', .1, pitch='G5', pan=.4)   # 7-8 HRS card

# ---- S7 SURPRISE + CTA
add(SLAM(k['s7_surprise'] - .05), 'pro_impact/short', .32, pan=.4); add(SLAM(k['s7_surprise'] - .05) + .02, 'mallet/flourish', .18, pan=.4)
add(k['s7_free'] - .15, 'swipe/paper', .22, pan=-.4); add(k['s7_free'], 'swipe/glide', .1, pan=.3)   # planner page up, title in
add(k['s7_pdf'] - .07, 'pro_pop_in/round', .2, pan=.3)
add(SLAM(k['s7_link'] - .1), 'cut_hit/kick', .28, pan=.3); add(SLAM(k['s7_link'] - .1) + .03, 'pro_notify/ding_1930', .14, pan=.3)   # LINK IN DESCRIPTION
add(k['s7_important'] - .2, 'swipe/paper', .2, pan=-.6); add(k['s7_classw'] - .2, 'swipe/glide', .12, pan=.3)   # Maths cover up, title in
ft = rot('pro_pop_in/round', 'pro_pop_in/airy', 'ui_pop/wide')
for a in [k['s7_important'], k['s7_agar'] + 4.9, k['s7_practice']]: add(a - .1, next(ft), .16, pan=.3)   # feature chips
add(SLAM(k['s7_rs1'] - .1), 'cut_hit/punch', .28, pan=.6); add(SLAM(k['s7_rs1'] - .1) + .02, 'mallet/glock', .12, pitch='G5', pan=.6)   # ₹99 badge
add(k['s7_science'] - .2, 'swipe/velvet', .16, pan=-.3); add(k['s7_science'] - .07, 'pro_pop/boop', .16, pan=.3)   # Science cover + chip
add(SLAM(k['s7_dono'] - .1), 'knock/snap', .26, pitch='A4', pan=.3); add(SLAM(k['s7_dono'] - .1) + .03, 'mallet/flourish', .12, pan=.3)   # LINKS IN DESCRIPTION

# ---- mix: VO + SFX (ducked under voice) + optional music bed (ducked harder, fades out)
L = int(END * SR); out = mix[:L]
import soundfile as _sf; _sf.write('build/sfx_stem.wav', out.astype(np.float32), SR)
def load(p, ch=1):
    x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', str(ch), '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32)
    x = x.reshape(-1, ch) if ch > 1 else x
    return x[:L] if len(x) >= L else np.pad(x, ((0, L - len(x)),) + (((0, 0),) if ch > 1 else ()))
vo = load('vo/vo_full.wav')
e = np.convolve(np.abs(vo), np.ones(4800) / 4800, 'same'); env = np.clip(e / (e.max() * .2 + 1e-9), 0, 1)
duck = 1 - env * .4
out = out * duck[:, None] * .6 + vo[:, None]
MUS = next((p for p in ['music/bed.mp3', 'music/bed.wav'] if os.path.exists(p)), None)
if MUS and '--nomusic' not in sys.argv:
    m = load(MUS, 2).astype(float); m /= (np.sqrt(np.mean(m ** 2)) + 1e-9)
    vr = np.sqrt(np.mean(vo[vo != 0] ** 2))
    g = vr * 10 ** (-17 / 20) * (1 - env * .55)                       # ~-17 dB under VO in gaps, ~-24 dB under speech
    t = np.arange(L) / SR; g *= np.clip(t / 1.2, 0, 1) * np.clip((END - t) / 2.5, 0, 1)
    out = out + m * g[:, None]
out *= .95 / (np.abs(out).max() + 1e-9)
os.makedirs('final', exist_ok=True); os.makedirs('build', exist_ok=True)
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-af', 'acompressor=threshold=-20dB:ratio=3:attack=5:release=90:makeup=4dB,alimiter=limit=0.8', '-ar', '48000', 'build/pre.wav'], input=out.astype(np.float32).tobytes())
r = subprocess.run(['ffmpeg', '-hide_banner', '-i', 'build/pre.wav', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
m = json.loads(r[r.rindex('{'):r.rindex('}') + 1])
af = f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true,alimiter=limit=0.84:level=false"
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', 'build/pre.wav', '-af', af, '-ar', '48000', 'build/mix.wav'])
if os.path.exists('build/video_only.mp4') and '--audio' not in sys.argv:
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', 'build/video_only.mp4', '-i', 'build/mix.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'slow', '-b:v', '10M', '-maxrate', '12M', '-bufsize', '20M',
                    '-pix_fmt', 'yuv420p', '-r', '30', '-c:a', 'aac', '-b:a', '256k', '-shortest', '-movflags', '+faststart', 'final/Maths_65Day_Plan.mp4'])
print('ok', 'music' if MUS else 'no music')

"""Class 10 Maths 65-day plan (16:9 long video): SFX + optional music bed + VO -> final/Maths_65Day_Plan.mp4
Each kind of moment has its own sound family; repeats rotate takes/pitches (CLAUDE.md SFX variety rule)."""
import sys, os, json, subprocess, itertools, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'engine'))
from earshot_bank import bank
os.chdir(os.path.dirname(os.path.abspath(__file__)))
k = json.load(open('timeline.json'))['T']; END = k['end']; SR = 48000
n = int((END + 1) * SR); mix = np.zeros((n, 2))
def add(t, sid, g=1.0, pan=0.0, **kw):
    s = np.asarray(bank(sid, **kw), float); i = max(0, int(t * SR)); s = s[:n - i]
    l, r = np.cos((pan + 1) * np.pi / 4) * 1.414, np.sin((pan + 1) * np.pi / 4) * 1.414
    mix[i:i + len(s), 0] += s * g * l; mix[i:i + len(s), 1] += s * g * r
def rot(*ids): return itertools.cycle(ids)

# scene changes: rotate whooshes (never the same one twice in a row)
wh = rot('whoosh_fast/whip', 'swish/blade', 'whoosh_fast/crisp', 'swish/zing', 'swish/flick')
for a in [k['s1_approx'], k['s1_itna'], k['s1_full'], k['s1_surprise'] - .15, k['s2'], k['s2_pattern'] - .1, k['s3'],
          k['s3_rule'] - .15, k['s4'], k['s5'], k['s6'], k['s7_free'] - .1, k['s7_important'] - .2]:
    add(a - .14, next(wh), .22)

# ---- S1 hook: calendar flip run (ticks ease in/out), red circle, ring count
add(.02, 'pro_sub_drop/soft', .32); add(.06, 'knock/double', .28)
a = k['s1_satrah'] - .2; ticks = rot('fit/tick/domino', 'pro_hover_tick/detent', 'pro_click/soft', 'hover_tick/mid')
for j in range(16):
    q = j / 15; tt = a + 1.5 * (q * q * (3 - 2 * q)); add(tt, next(ticks), .16 + .1 * np.sin(q * np.pi), pan=-.3 + .6 * q, seed=j)
add(k['s1_satrah'] + 1.33, 'pro_zip/up', .22); add(k['s1_satrah'] + 1.9, 'cut_hit/punch', .34)
add(k['s1_satrah'] + .15, 'swipe/velvet', .14, pan=.4)  # CLASS 10 · BOARDS 2027 line slides in
add(k['s1_approx'] - .02, 'pro_riser/nblips', .16, dur=k['s1_saath'] + .6 - k['s1_approx'])
add(k['s1_saath'] + .58, 'mallet/glock', .2, pitch='E5'); add(k['s1_saath'] + .6, 'cut_hit/kick', .3)
add(k['s1_itna'] + .1, 'swipe/cloth', .14)  # clip card
# phase cards + 80/80 badge
for j, p in enumerate(['C5', 'D5', 'E5', 'G5']): add(k['s1_full'] + .1 + j * .22, ['ui_pop/step', 'ui_pop/blip', 'ui_pop/boop', 'ui_pop/wide'][j], .22, pan=-.45 + j * .3)
add(k['s1_eighty'] - .08, 'pro_impact/short', .32); add(k['s1_eighty'] - .04, 'mallet/flourish', .18)
# surprise gift + skip mat karna
add(k['s1_surprise'] - .05, 'mallet/celesta', .2, pitch='A5')
add(k['s1_surprise'] + .12, 'mallet/celesta', .15, pitch='E6', pan=.3); add(k['s1_surprise'] + .26, 'mallet/celesta', .12, pitch='A6', pan=.5)
add(k['s1_skip'] - .06, 'glitch/chirp', .18)

# ---- S2 marks: unit bars grow (rising mallet ladder), highlight, 47/80, pattern bars
bars = rot('ui_pop/step', 'ui_pop/boop', 'ui_pop/blip')
for j, w in enumerate(['s2_algebra', 's2_geometry', 's2_trig', 's2_stats', 's2_mens', 's2_number', 's2_coord']):
    add(k[w] - .06, next(bars), .2, pan=-.3 + j * .1); add(k[w] - .03, 'mallet/glock', .1, pitch=['C5', 'D5', 'E5', 'F5', 'G5', 'A5', 'B5'][j])
add(k['s2_matlab'] - .1, 'riser/snatch', .18); add(k['s2_inhi'] - .05, 'swish/flick', .12)
add(k['s2_saint'] - .06, 'knock/double', .34); add(k['s2_saint'] - .02, 'mallet/up4', .16)
kn = rot('knock/snap', 'knock/plastic', 'knock/double')
for j, w in enumerate(['s2_one', 's2_two', 's2_three', 's2_five', 's2_case']):
    add(k[w] - .1, next(kn), .26, pitch=['C4', 'D4', 'E4', 'G4', 'A4'][j], pan=-.5 + j * .25)
add(k['s2_isliye'], 'swipe/glide', .14)
for j in range(4): add(k['s2_likhne'] + j * .11, ['typing_key/crisp', 'typing_key/thock'][j % 2], .2, seed=j)

# ---- S3 phase 1: banner, day cells light up (soft ticks, rotating), chapter card swaps, brackets
add(k['s3_phase'] + .05, 'cut_hit/kick', .3); add(k['s3_phase'] + .08, 'mallet/glock', .14, pitch='C6')
CH = [('s3_real', 1, 1), ('s3_poly', 2, 3), ('s3_linear', 4, 5), ('s3_quad', 6, 7), ('s3_ap', 8, 9), ('s3_tri', 10, 11), ('s3_circ', 12, 13),
      ('s3_trig', 14, 15), ('s3_heights', 16, 17), ('s3_coord', 18, 19), ('s3_areas', 20, 20), ('s3_surface', 21, 22), ('s3_stats', 23, 24), ('s3_prob', 25, 25)]
cell = rot('pro_pop/tink', 'pro_pop/boop', 'pro_pop/thup', 'ui_pop/blip')
card = rot('swipe/paper', 'swipe/glide', 'swipe/velvet')
for j, (w, d0, d1) in enumerate(CH):
    for d in range(d0, d1 + 1):
        add(k[w] - .9 + (d - d0) * .25, next(cell), .16, pan=-.6 + 1.2 * (d - 1) / 24, seed=d)
    add(k[w] - .92, next(card), .1)
add(k['s3_alg'] - .2, 'pro_zip/up', .16, pan=-.4); add(k['s3_geo'] - .2, 'pro_zip/up', .16, pan=.1)
# daily rule steps + formula page + cheat code
st = rot('ui_pop/wide', 'ui_pop/step', 'ui_pop/boop', 'ui_pop/blip')
for j, w in enumerate(['s3_roz', 's3_ncert', 's3_exercise', 's3_board']): add(k[w] - .08, next(st), .22, pan=-.5 + j * .33)
add(k['s3_formulas'] - .1, 'swipe/paper', .24, pan=.5)
add(k['s3_cheat'] - .06, 'knock/snap', .3, pitch='G4'); add(k['s3_cheat'] - .02, 'mallet/flourish', .16)

# ---- S4 phase 2: 20 paper/notebook cells, 3-hr timer, typed mistake notebook, graph up
add(k['s4_phase'] + .05, 'cut_hit/punch', .28)
pc = rot('pro_pop_in/round', 'pro_pop/thup', 'pro_pop_in/airy', 'pro_pop/tink')
for i in range(20): add(k['s4_har'] - .1 + i * .08, next(pc), .11, pan=-.5 + i * .05, seed=i)
for j in range(6): add(k['s4_timer'] + j * .5, ['pro_click/mouse', 'pro_click/soft'][j % 2], .14, pan=-.2)
add(k['s4_notebook'] - .1, 'pro_typing_run/tick', .18, dur=2.2)
add(k['s4_apne'], 'pro_riser/roll', .12, dur=1.0); add(k['s4_apne'] + 1.0, 'mallet/up4', .16)
add(k['s4_asli'] - .05, 'knock/double', .2, pitch='E4')

# ---- S5 phase 3: checklist ticks, strip with timed papers, pro tip, 12 marks
add(k['s5_phase'] + .05, 'cut_hit/kick', .28); add(k['s5_phase'] + .08, 'mallet/glock', .12, pitch='E6')
for j, w in enumerate(['s5_subah', 's5_weak', 's5_total']):
    add(k[w], ['knock/plastic', 'knock/snap', 'knock/double'][j], .24, pitch=['D4', 'F4', 'A4'][j]); add(k[w] + .03, 'mallet/celesta', .1, pitch=['D6', 'F6', 'A6'][j])
ht = rot('pro_hover_tick/soft', 'pro_hover_tick/glass', 'hover_tick/air')
for i in range(15):
    add(k['s5_teesre'] + i * .06, next(ht), .12, pan=-.5 + i * .07, seed=i)
    if (i + 1) % 3 == 0: add(k['s5_teesre'] + i * .06 + .02, 'ui_pop/boop', .14)
add(k['s5_pro'] - .1, 'pro_notify/ding_1930', .22); add(k['s5_baarah'] - .06, 'cut_hit/punch', .3)

# ---- S6 phase 4: chips, last paper, night
ch6 = rot('ui_pop/step', 'ui_pop/wide', 'ui_pop/blip', 'ui_pop/boop', 'pro_pop/tink')
for w in ['s6_naya', 's6_formula', 's6_mistake', 's6_aakhri', 's6_halke']: add(k[w] - .06, next(ch6), .2)
add(k['s6_solah'] - .1, 'whoosh_big/thump_airy', .18); add(k['s6_neend'] - .05, 'mallet/celesta', .12, pitch='G5')

# ---- S7 surprise + CTA
add(k['s7_surprise'] - .08, 'pro_impact/short', .34); add(k['s7_surprise'] - .04, 'mallet/flourish', .2)
add(k['s7_free'] - .1, 'swipe/paper', .24); add(k['s7_pdf'] - .05, 'pro_notify/ding_1930', .2, pan=.3)
add(k['s7_link'] + .2, 'pro_zip/up', .14)
add(k['s7_important'] - .2, 'whoosh_big/thump_airy', .2); add(k['s7_important'] + .05, 'knock/double', .2, pitch='C4')
ft = rot('pro_pop_in/round', 'pro_pop_in/airy', 'ui_pop/wide')
for a in [k['s7_important'], k['s7_agar'] + 4.9, k['s7_practice']]: add(a - .08, next(ft), .2, pan=.4)
add(k['s7_rs1'] - .06, 'cut_hit/punch', .3); add(k['s7_rs1'] - .03, 'mallet/glock', .14, pitch='G5')
add(k['s7_science'] - .1, 'swish/zing', .16); add(k['s7_rs2'] - .06, 'knock/snap', .28, pitch='A4')
add(k['s7_dono'] - .05, 'pro_zip/up', .16); add(END - 1.4, 'mallet/flourish', .14)

# ---- mix: VO + SFX (ducked under voice) + optional music bed (ducked harder, fades out)
L = int(END * SR); out = mix[:L]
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

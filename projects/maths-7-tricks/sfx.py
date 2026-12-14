"""Maths 7 illegal tricks (16:9 long video): SFX (no music) + VO -> final/Maths_7_Tricks.mp4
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

SLAM = lambda a: a + .2          # 'slam' lands 0.2 s after its start; 'pop' grows from start; 'up'/'left' slide from start
wh = rot('whoosh_fast/whip', 'swish/blade', 'whoosh_fast/crisp', 'swish/zing', 'swish/flick')
CUTS = [k['s1_saat'] - .45, k['s1_pen'] - .2, k['s2'] - .1, k['s2_subject'] - .35, k['s3_galti'] - .3, k['s3_rule'] - .3, k['s4_science'] - .3, k['s4_ek'] - .45,
        k['s5_question'] - .3, k['s6_mann'] - .3, k['s7_sirf'] - .3, k['s8_freeze'] - .45, k['s8_hafte'] - .3, k['s8_jab'] - .3, k['s9_main'] - .3, k['s10'] - .1]
for c in CUTS: add(c - .08, next(wh), .18)
# ---- trick title cards: each its own impact + a rising chord note, tracker dot pops
imp = rot('pro_impact/short', 'cut_hit/punch', 'cut_hit/kick')
NOTES = ['C5', 'D5', 'E5', 'F5', 'G5', 'A5', 'C6']
for i, seg in enumerate(['s3', 's4', 's5', 's6', 's7', 's8', 's9']):
    a = k[seg] - .1
    add(a - .1, 'whoosh_big/thump_airy', .16)                                   # card scene cut
    add(SLAM(a + .05), next(imp), .32); add(SLAM(a + .05) + .02, 'mallet/glock', .14, pitch=NOTES[i])
    add(k[seg] + .03, 'ui_pop/wide', .14, pan=.8)                              # tracker dot lights (top-right)
# ---- HOOK
add(.02, 'pro_sub_drop/soft', .3)
add(SLAM(k['s1_hard'] - .15), 'cut_hit/punch', .3, pan=.4); add(SLAM(k['s1_hard'] - .15), 'knock/double', .12, pan=.4)
add(SLAM(k['s1_kyun'] - .1), 'knock/snap', .26, pitch='E4', pan=.4)
add(SLAM(k['s1_galat'] - .1), 'pro_impact/short', .26, pan=.4); add(SLAM(k['s1_galat'] - .1) + .02, 'glitch/chirp', .1, pan=.4)   # red stamp
add(k['s1_saat'] - .4, 'swish/zing', .14)                                     # "7 ILLEGAL TRICKS" drops in
for i in range(7): add(k['s1_saat'] - .2 + i * .09 + .03, ['ui_pop/step', 'ui_pop/boop', 'ui_pop/blip'][i % 3], .16, pan=-.7 + i * .23); add(k['s1_saat'] - .17 + i * .09, 'mallet/celesta', .07, pitch=NOTES[i], pan=-.7 + i * .23)
add(k['s1_fast'] - .07, 'pro_pop_in/round', .18, pan=-.5)
add(k['s1_hack'] - .15, 'glitch/burst', .2, pan=.3); add(k['s1_hack'] + .1, 'glitch/mid', .12, pan=.3)   # BRAIN HACKED glitch
add(k['s1_pen'] - .1, 'swipe/glide', .14, pan=-.5); add(k['s1_darr'] - .07, 'pro_pop/thup', .18, pan=-.5); add(k['s1_darr'] + .35, 'pro_zip/up', .16, pan=-.5)   # DARR crossed out
add(SLAM(k['s1_maths3'] - .15), 'pro_impact/short', .3); add(SLAM(k['s1_maths3'] - .15) + .03, 'mallet/flourish', .16)   # "TU TOH GAYA" card
# ---- WHY
add(k['s2'] + .05, 'swipe/velvet', .12, pan=-.5)
add(SLAM(k['s2_atak'] - .1), 'knock/snap', .28, pitch='C4', pan=-.5)
add(k['s2_ghanta'] - .07, 'pro_pop_in/airy', .18, pan=-.5); [add(k['s2_ghanta'] + .3 + j * .67, 'pro_click/soft', .1, pan=-.5) for j in range(3)]   # hourglass flips
add(k['s2_formula'] - .1, 'swipe/paper', .18, pan=-.5)
add(SLAM(k['s2_gayab'] - .05), 'knock/plastic', .22, pitch='G4', pan=-.2); add(k['s2_gayab'] - .1, 'swish/flick', .12, pan=-.5)   # formula blows away
add(k['s2_subject'] - .17, 'pro_pop/boop', .2, pan=-.4); add(k['s2_subject'] + .35, 'pro_zip/up', .16, pan=-.4); add(k['s2_subject'] + .9, 'mallet/glock', .14, pitch='G5', pan=.2)   # SUBJECT ✗ → SKILL ✓
add(k['s2_gym'] - .1, 'swish/flick', .1, pan=-.4); add(k['s2_gym'] + .15, 'knock/plastic', .2, pitch='C4', pan=-.4)
add(k['s2_practice'] - .1, 'swish/zing', .1, pan=.4); add(k['s2_practice'] + .15, 'knock/plastic', .2, pitch='E4', pan=.4)
add(SLAM(k['s2_train'] - .1), 'cut_hit/kick', .28); add(SLAM(k['s2_train'] - .1) + .03, 'mallet/up4', .14)
# ---- TRICK 1
add(k['s3_galti'] - .15, 'swipe/glide', .12, pan=-.5)
for i in range(5): add(k['s3_paanch'] - .1 + i * .12 + .22, 'knock/double' if i % 2 else 'knock/snap', .2, pitch=['C4', 'D4', 'E4', 'F4', 'G4'][i], pan=-.6 + i * .15)   # books land
add(k['s3_overload'] - .15, 'glitch/burst', .2, pan=.5); add(k['s3_overload'] - .1, 'pro_pop_in/round', .18, pan=.5)
add(k['s3_overload'] + .63, 'pro_pop/thup', .16, pan=.5)
add(k['s3_rule'] - .2, 'swipe/glide', .12, pan=-.5); add(k['s3_ek4'] - .07, 'pro_pop/tink', .18, pan=-.7)
for i, w in enumerate(['s3_tees', 's3_paint', 's3_tees2']): add(k[w] - .1, 'pro_zip/up', .14, pan=-.3 + i * .3); add(k[w] + .12, ['ui_pop/step', 'ui_pop/boop', 'ui_pop/blip'][i], .14, pan=-.3 + i * .3)   # bar segment fills
add(k['s3_tees2'] + .93, 'mallet/up4', .14)
# ---- TRICK 2
add(k['s4_science'] - .2, 'swipe/glide', .12, pan=-.5); add(k['s4_science'], 'swish/flick', .1, pan=-.4)
add(k['s4_notes'] - .1, 'swipe/paper', .2, pan=-.4); add(k['s4_notes'] + .4, 'knock/snap', .26, pitch='C4', pan=-.4)   # notebook slams shut
for i, w in enumerate(['s4_notes', 's4_solve', 's4_atak']): add(k[w] - .02, ['pro_pop/boop', 'pro_pop/tink', 'pro_pop/thup'][i], .17, pan=.1)
add(k['s4_ek'] - .3, 'swish/zing', .1)
for i, w in enumerate(['s4_ek', 's4_teen', 's4_saat']): add(k[w] - .05, 'mallet/glock', .2, pitch=['C5', 'E5', 'G5'][i], pan=-.6 + i * .3); add(k[w] - .03, 'ui_pop/step', .12, pan=-.6 + i * .3)   # Day 1·3·7 light
add(SLAM(k['s4_active'] - .1), 'cut_hit/punch', .28); add(SLAM(k['s4_active'] - .1) + .03, 'mallet/flourish', .12)
add(k['s4_mahino'] - .02, 'pro_pop_in/airy', .16)
# ---- TRICK 3
add(k['s5_question'] - .2, 'swipe/glide', .12, pan=-.5)
for i in range(4):
    a = k[f's5_st{i + 1}']
    add(a - .1, ['swish/flick', 'swish/zing', 'swish/flick', 'swish/blade'][i], .1, pan=-.6 + i * .4, seed=i)   # step rises
    add(a + .02, 'pro_pop_in/airy', .16, pan=-.6 + i * .4)                       # hopper takes off
    add(a + .45, 'mallet/glock', .16, pitch=['C5', 'E5', 'G5', 'C6'][i], pan=-.6 + i * .4)                  # lands on the step
add(k['s5_st4'] + .45, 'mallet/flourish', .12, pan=.6)
add(k['s5_seedha'] - .07, 'glitch/chirp', .16, pan=-.4); add(k['s5_seedha'] + .05, 'knock/plastic', .16, pitch='C4', pan=.6)   # tough-first bonk
# ---- TRICK 4
add(k['s6_mann'] - .2, 'swipe/glide', .12, pan=-.5)
add(SLAM(k['s6_sirf2'] - .1), 'knock/double', .26, pan=-.5); add(k['s6_sirf2'] - .07, 'pro_pop_in/round', .18, pan=.5)
a, b = k['s6_timer'], k['s6_das3'] + .2
for j, tt in enumerate(np.arange(a, b, .25)): add(tt, ['pro_click/mouse', 'pro_click/soft'][j % 2], .11, pan=.5)   # countdown ticks
add(b, 'pro_notify/ding_1930', .2, pan=.5)
add(k['s6_garam'] - .2, 'pro_riser/roll', .1, dur=1.0, pan=-.5); add(k['s6_garam'] - .18, 'swish/flick', .1, pan=-.5)
add(k['s6_cont'] - .07, 'ui_pop/wide', .17); add(k['s6_procr'] - .07, 'pro_pop/thup', .16)
add(k['s6_khatam'] - .25, 'pro_zip/up', .16); add(SLAM(k['s6_khatam'] - .1), 'pro_impact/short', .26, pan=.4)
# ---- TRICK 5
add(SLAM(k['s7_sirf'] - .2), 'cut_hit/kick', .24, pan=-.5); add(SLAM(k['s7_sirf'] - .2) + .03, 'pro_notify/ding_1930', .12, pan=-.5)
add(k['s7_sirf'] + .48, 'pro_pop_in/round', .2, pan=-.5); add(k['s7_sirf'] + .63, 'pro_pop/boop', .14, pan=-.5); add(k['s7_ghanta'] + .05, 'mallet/glock', .12, pitch='C5', pan=-.5)
for i, w in enumerate(['s7_bees', 's7_tees', 's7_das']):
    add(k[w] - .1, ['swish/flick', 'swish/zing', 'swish/blade'][i], .1, pan=.3); add(k[w] - .08, 'pro_zip/up', .12, pan=-.5); add(k[w] + .5, 'mallet/glock', .12, pitch=['C5', 'E5', 'G5'][i], pan=-.5)   # pie slice + row
add(k['s7_syllabus'] - .2, 'swish/flick', .1, pan=.2); add(k['s7_syllabus'], 'pro_riser/nblips', .12, dur=k['s7_record'] + .3 - k['s7_syllabus'], pan=.2)
add(k['s7_record'] + .3, 'mallet/up4', .16, pan=.2)
# ---- TRICK 6
add(SLAM(k['s8_freeze'] - .1), 'pro_impact/short', .3, pan=-.5)
for j, p in enumerate(['C7', 'G6', 'E6']): add(SLAM(k['s8_freeze'] - .1) + .03 + j * .05, 'mallet/celesta', .1, pitch=p, pan=-.5)   # icy shimmer
add(k['s8_pressure'] - .07, 'pro_pop/thup', .16, pan=-.5)
add(k['s8_hafte'] - .2, 'swipe/glide', .12, pan=-.5); add(k['s8_hafte'], 'swish/zing', .1, pan=-.4); add(k['s8_hafte'] + .5, 'knock/snap', .22, pitch='G4', pan=-.1)   # Sunday lights
add(k['s8_paper'] - .2, 'swipe/paper', .2, pan=.6); add(k['s8_timer'] - .07, 'ui_pop/step', .18, pan=.4)
for j in range(6): add(k['s8_timer'] + .4 + j * .45, ['pro_click/mouse', 'pro_click/soft'][j % 2], .1, pan=.4)
add(k['s8_likho'] - .1, 'swish/flick', .1, pan=-.5)
add(k['s8_likho'] + .3, 'pro_typing_run/tick', .15, dur=.6, pan=-.5); add(k['s8_likho'] + 1.3, 'pro_typing_run/tick', .15, dur=.7, pan=-.5, seed=2)
add(k['s8_panic'] - .15, 'swipe/glide', .12, pan=.5); add(SLAM(k['s8_chill'] - .15), 'knock/double', .26, pitch='C4', pan=.5); add(SLAM(k['s8_chill'] - .15) + .03, 'mallet/up4', .14, pan=.5)
# ---- TRICK 7
add(k['s9_main'] - .12, 'pro_pop/thup', .18, pan=-.3); add(k['s9_band'], 'pro_zip/up', .18, pan=-.3)
add(k['s9_bolo'] + .2, 'pro_typing_run/tick', .15, dur=1.4, pan=-.3)
add(k['s9_galti'] - .15, 'swish/flick', .1); add(k['s9_galti'], 'pro_riser/roll', .1, dur=1.0); add(k['s9_galti'] + 1.0, 'mallet/glock', .14, pitch='A5')
add(SLAM(k['s9_weak2'] - .1), 'cut_hit/punch', .26); add(SLAM(k['s9_weak2'] - .1) + .03, 'mallet/flourish', .12)
# ---- OUTRO
add(k['s10'] - .05, 'swipe/glide', .12, pan=.5)
add(k['s10_plan'] + .03, 'pro_pop_in/round', .2, pan=.5); add(k['s10_plan'] + .05, 'mallet/flourish', .16, pan=.8)   # 7/7 unlocked + tracker glow
add(SLAM(k['s10_shuru'] - .1), 'cut_hit/kick', .26, pan=.5); add(k['s10_future'] - .07, 'ui_pop/wide', .16, pan=.5)
add(END - 1.2, 'mallet/celesta', .1, pitch='C6')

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
                    '-pix_fmt', 'yuv420p', '-r', '30', '-c:a', 'aac', '-b:a', '256k', '-shortest', '-movflags', '+faststart', 'final/Maths_7_Tricks.mp4'])
print('ok', 'music' if MUS else 'no music')

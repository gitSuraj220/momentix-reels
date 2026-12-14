"""Class 12 Integration 5 types reel: SFX only; each kind of moment its own sound, repeats rotated -> final/C12_Integration_Reel.mp4"""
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
# banner + hook (slam lands .2 s after its start; pop grows from start; drop/up land ~.2 s)
add(.02, 'pro_sub_drop/soft', .3); add(.05, 'knock/double', .3)
add(k['paintees'] + .15, 'cut_hit/kick', .38); add(k['paintees'] + .17, 'mallet/glock', .18, pitch='E5')      # 35/80 lands
add(k['calculus'] + .15, 'knock/snap', .3, pitch='G4')                                                       # SIRF CALCULUS lands
add(k['paanch'] + .15, 'cut_hit/punch', .36); add(k['paanch'] + .2, 'glitch/chirp', .14)                    # INTEGRATION: 5 MOST ASKED lands
# each question: card drop whoosh peaks on landing, student slides up, peek pops, trick chip pops
drops = ['swish/blade', 'whoosh_fast/whip', 'swish/zing', 'whoosh_fast/crisp', 'swish/flick']
lands = ['knock/snap', 'knock/double', 'knock/plastic', 'knock/snap', 'knock/double']
peeks = ['pro_pop/tink', 'pro_pop/boop', 'pro_pop/thup', 'pro_pop/tink', 'pro_pop/boop']
ups = ['swipe/glide', 'swipe/velvet', 'swipe/cloth', 'swipe/glide', 'swipe/velvet']
chips = ['ui_pop/step', 'ui_pop/blip', 'ui_pop/boop', 'ui_pop/wide', 'ui_pop/step']
for i, (q, tk) in enumerate([('q1', 'trakh'), ('q2', 'A'), ('q3', 'ilate'), ('q4', 'square'), ('q5', 'jodo')]):
    a = k[q]
    add(a - .12, drops[i], .24); add(a + .17, lands[i], .26, pitch=['C4', 'D4', 'E4', 'G4', 'A4'][i])
    add(a + .3, ups[i], .16, pan=-.5); add(a + .93, peeks[i], .22, pan=.5)
    t0 = k[tk] - (.1 if tk in ('square', 'jodo') else .05)
    add(t0 + .03, chips[i], .24, pan=-.3); (add(t0 + .12, 'mallet/up4', .13) if i % 2 == 0 else add(t0 + .12, 'mallet/glock', .13, pitch=['C6', 'D6', 'E6', 'G6', 'A6'][i]))
add(k['aadha'] + .15, 'pro_impact/short', .32); add(k['aadha'] + .18, 'mallet/flourish', .16)              # = π/4 stamp
# CTA
add(k['cta'] - .2, 'whoosh_big/thump_airy', .24); add(k['cta'] + .15, 'cut_hit/kick', .3)                   # MATHS PAPER 9 MARCH lands
add(k['paanchon'] - .1, 'swipe/paper', .26, pan=.4)                                                          # PDF cover slides up
add(k['solved'] - .07, 'pro_pop_in/round', .22, pan=-.4)
add(k['pdf'] + .15, 'pro_impact/short', .3, pan=.5); add(k['pdf'] + .17, 'mallet/celesta', .14, pitch='E6', pan=.5)   # FREE PDF badge
add(k['comment'] - .1, 'swipe/glide', .2)
for i in range(5): add(k['maths3'] - .05 + i * .1, ['typing_key/crisp', 'typing_key/thock'][i % 2], .24, seed=i)   # M-A-T-H-S typed
add(k['maths3'] + .5, 'pro_zip/up', .18)                                                                     # send
add(k['link'] - .1, 'pro_notify/ding_1930', .26, pan=.4); add(k['link'] - .07, 'pro_pop/tink', .18, pan=.4)  # DM bubble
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
                    '-pix_fmt', 'yuv420p', '-r', '30', '-c:a', 'aac', '-b:a', '256k', '-shortest', '-movflags', '+faststart', 'final/C12_Integration_Reel.mp4'])
print('ok')

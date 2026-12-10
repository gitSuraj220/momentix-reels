"""Thermite reel: SFX only; each kind of moment its own sound, repeats rotated -> final/Thermite_Reel.mp4"""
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
# camera cuts: a different transition each time
cuts = [4.7, 7.6, 13.0, 17.2, 20.3, 23.3, 31.2]
wh = ['whoosh_fast/whip', 'swish/blade', 'shutter/quick', 'whoosh_fast/crisp', 'swish/zing', 'whoosh_fast/sleeve', 'whoosh_big/thump_airy']
for t, w in zip(cuts, wh): add(t - .08, w, .22)
# opening: tag, gap ping, power-off "bina bijli", 20 SEC slam
add(.02, 'pro_sub_drop/soft', .3); add(.1, 'swish/soft', .18)
add(k['tukde'] - .1, 'hover_tick/ping', .26, pan=.3)
add(k['bijli'] - .1, 'toggle/off', .3, pan=-.3)
add(k['bees'] - .1, 'cut_hit/punch', .4); add(k['bees'] - .06, 'mallet/glock', .2)
# worker runs in: footsteps (rotated takes), bucket clank, GROUT slam
steps = ['fit/land.light/finger_wood', 'tap/soft', 'knock/wood', 'tap/finger']
tt = k['kaise'] - .5; i = 0
while tt < k['grout'] + .2: add(tt, steps[i % 4], .16, pan=.4 - i * .03); tt += .17; i += 1
add(k['grout'] + .15, 'knock/plastic', .3, pan=.2)
add(k['grout'] - .1, 'cut_hit/kick', .38); add(k['grout'] - .05, 'pro_pop/double', .2)
# "Nahi": buzz + drop, worker backs off
add(k['nahi'] - .05, 'glitch/hit', .3); add(k['nahi'], 'pro_sub_drop/quick', .3)
tt = k['nahi'] + .35; i = 0
while tt < k['nahi'] + 1.2: add(tt, steps[(i + 2) % 4], .13, pan=.5); tt += .2; i += 1
# mould halves + crucible lands
add(k['powder'] - .15, 'knock/desk', .3, pan=-.3); add(k['powder'] + .05, 'knock/desk', .26, pan=.3, seed=2)
add(k['powder'] - .25, 'whoosh_fast/heavy', .2); add(k['powder'] + .22, 'knock/double', .36)
# powders pour in: two different grain textures
for j in range(9): add(k['alu'] - .05 + j * .07, ['pro_typing_key/crackle', 'pro_typing_key/tick', 'drip/tiny'][j % 3], .1, pan=(j % 3 - 1) * .2)
for j in range(9): add(k['iron'] - .05 + j * .07, ['pro_typing_key/double', 'fit/tick/domino', 'pro_typing_key/soft'][j % 3], .1, pan=(1 - j % 3) * .2)
add(k['alu'], 'ui_pop/soft', .22, pan=-.4); add(k['iron'], 'ui_pop/step', .22, pan=.4)
# O jumps from Fe to Al
add(k['alu2'] - .1, 'swish/flick', .2); add(k['oxygen'], 'pro_zip/up', .24); add(k['chheen'] + .2, 'drip/bloop', .3)
# ignition: sparkler hiss, burst, roar, thermometer climb, ding at 2500
add(k['garmi'] - .45, 'riser/air', .2, dur=.5); add(k['garmi'] - .2, 'reverse_swell/short', .25)
add(k['garmi'] + .1, 'impact/blast', .42); add(k['garmi'] + .15, 'whoosh_big/gust', .3)
for j in range(6): add(k['garmi'] + .4 + j * .6, ['glitch/scramble', 'glitch/stutter', 'pro_glitch/crunchy'][j % 3], .1, pan=(j % 2 - .5) * .6)
add(k['taap'] - .2, 'swish/stick', .18); add(k['taap'], 'pro_riser/nblips', .16, dur=round(k['degree'] + .2 - k['taap'], 2))
add(k['degree'] + .2, 'mallet/marimba', .26)
# pour: sink + drops, mould knocked off, PATRI EK
add(k['pighla'], 'downlifter/sub_sink', .3); add(k['gap'], 'drip/drop', .24); add(k['bharta'], 'drip/plink', .2)
add(k['patri2'] - .1, 'knock/snap', .34, pan=-.4); add(k['patri2'] + .02, 'knock/snap', .3, pan=.4, seed=3)
add(k['ek2'] - .1, 'mallet/up4', .26); add(k['ek2'] - .08, 'cut_hit/air', .3); add(k['ek2'] + .35, 'notify/mid_wood', .22)
# equation card
add(k['thermite'] - .25, 'swish/bright', .2); add(k['thermite'], 'shimmer/m3', .18)
# board answer: card, three red rows, slots filled, strike, fixed ticks, 3/3
add(k['haan'] - .1, 'swipe/paper', .26)
for j, (key, sid) in enumerate([('liquid', 'pro_tap/knock'), ('heat', 'pro_tap/double'), ('reducing', 'tap/knuckle')]):
    add(k[key] - .15, sid, .3, pan=-.2 + j * .2)
add(k['liquid'] + .35, 'pro_pop_in/round', .26); add(k['heat'] + .35, 'pro_pop_in/double', .26)
add(k['galat'] - .1, 'glitch/dropout', .22)
for j in range(3): add(k['wo'] - .05 + j * .15, ['hover_tick/high', 'pro_hover_tick/ping', 'hover_tick/air'][j], .24, pan=-.3 + j * .3)
add(k['wo'] + .4, 'pro_notify/ding_2045', .26)
# CTA: sheet, FREE tag, typing SCIENCE, send, DM
add(k['saare'] - .05, 'swipe/glide', .24); add(k['sheet'] - .1, 'pro_impact/short', .32)
add(k['comment'] - .1, 'swish/soft', .18, seed=4)
keys = ['typing_key/crisp', 'typing_key/light', 'typing_key/thock', 'typing_key/laptop', 'typing_key/deep', 'typing_key/clicky', 'typing_key/crisp']
for j, sid in enumerate(keys): add(k['science'] - .1 + j * .08, sid, .2, seed=j)
add(k['science'] + .5, 'pro_zip/up_hi', .22); add(k['science'] + .55, 'pro_notify/ding_1822', .28); add(k['science'] + .6, 'pro_pop/tink', .2, pan=.4)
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
                    '-pix_fmt', 'yuv420p', '-r', '30', '-c:a', 'aac', '-b:a', '256k', '-shortest', '-movflags', '+faststart', 'final/Thermite_Reel.mp4'])
print('ok')

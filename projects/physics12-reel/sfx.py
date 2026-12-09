"""Physics pack reel: SFX only, each kind of moment its own sound, repeats rotated -> final/Physics_Pack_Reel.mp4"""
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
# scene cuts: rotate transition sounds
cuts = [k['ruk'] - .08, k['kyunki'] - .1, k['matlab'] - .15, k['haan'] - .08, k['abhi'] - .08, k['deriv2'] - .05, k['saare'] - .08, k['ek2'] - .1, k['ye2'] - .1, k['bas'] - .08]
wh = ['whoosh_fast/whip', 'swish/blade', 'whoosh_fast/crisp', 'swipe/glide', 'swish/zing', 'whoosh_big/thump_airy', 'swipe/paper', 'whoosh_fast/sleeve', 'shutter/quick', 'swish/flick']
for t, w in zip(cuts, wh): add(t - .08, w, .28)
# hook: tension, calendar slam, ticking clock, red alert
add(.03, 'pro_sub_drop/quick', .35)
add(.05, 'swish/soft', .2)
add(.15, 'cut_hit/punch', .4); add(.17, 'knock/desk', .25)
add(k['feb'], 'pro_zip/arc', .28)
for i in range(int((k['ruk'] - k['feb']) / .5)): add(k['feb'] + .2 + i * .5, ['fit/tick/domino', 'hover_tick/mid'][i % 2], .16, pan=.5)
add(k['padha'] - .1, 'glitch/mid', .28); add(k['padha'] + .05, 'cut_hit/kick', .35)
# ruk + chapter cascade + game over
add(k['ruk'] - .03, 'impact/punch', .4)
for i in range(14): add(k['ncert'] + .15 + i * .13, ['ui_pop/blip', 'ui_pop/boop', 'ui_pop/step'][i % 3], .12, pan=-.4 + (i % 5) * .2)
add(k['game'], 'shutter/snap', .45); add(k['game'] + .02, 'glitch/hit', .35)
for i, d in enumerate(['swipe/paper', 'swipe/flick', 'swipe/cloth', 'swipe/paper']): add(k['game'] + .1 + i * .08, d, .18, pan=(-1) ** i * .5)
add(k['game'] + .25, 'pro_sub_drop/low', .45)
# weightage bars
for i, (a, s) in enumerate([(k['atharah'], 'pro_pop_in/round'), (k['satrah'], 'pro_pop_in/airy'), (k['solah2'], 'pro_pop_in/deep'), (k['modern'] + .1, 'ui_pop/wide'), (k['semi'] + .1, 'ui_pop/blip')]):
    add(a - .25, 'swipe/glide', .14, pan=-.3); add(a - .02, s, .3, pan=-.4 + i * .2)
add(k['atharah'] + .1, 'mallet/glock', .25); add(k['satrah'] + .1, 'mallet/celesta', .25); add(k['solah2'] + .1, 'mallet/marimba', .25)
add(k['unnees'] - .05, 'knock/double', .45); add(k['unnees'], 'mallet/up4', .25)
# curious: thought bubble + question
add(k['optics2'] - .2, 'pro_tap/knock', .3)
add(k['deriv1'] - .1, 'drip/bloop', .3); add(k['deriv1'] + .1, 'pro_pop/boop', .25)
add(k['wahi'] - .1, 'glitch/chirp', .25)
# plan blocks
for i, (a, s) in enumerate([(k['bade'] - .2, 'knock/wood'), (k['bade'] + .1, 'knock/desk'), (k['bade'] + .4, 'pro_tap/knock'), (k['easy2'] - .1, 'knock/snap')]): add(a, s, .35, pan=-.3 + i * .2)
add(k['easy2'] + .2, 'pluck/kalimba', .25)
# relief
add(k['abhi'], 'shimmer/m2', .22); add(k['abhi'] + .05, 'pro_pop/thup', .3)
# cover reveal
add(k['deriv2'] + .05, 'reverse_swell/soft', .3) if False else add(k['deriv2'] + .05, 'swish/zing', .2)
add(k['boards'] - .1, 'pro_impact/short', .35); add(k['boards'], 'mallet/flourish', .22)
# contents / derivation badges
add(k['saare'] - .05, 'swipe/paper', .3); add(k['chaudah'] - .05, 'pro_pop/double', .3)
add(k['pachaas'], 'swipe/velvet', .3)
for i in range(6): add(k['har'] - .25 + i * .2, ['pro_typing_key/soft', 'hover_tick/ping', 'pro_typing_key/glass'][i % 3], .22, pan=.35)
add(k['deriv3'] - .1, 'cut_hit/kick', .3)
# practice / board marking / 70-70
add(k['ek2'] - .05, 'swipe/cloth', .3); add(k['practice'] - .05, 'ui_pop/boop', .3)
add(k['board'] - .05, 'swipe/paper', .28)
for i in range(7): add(k['marking'] - .2 + i * .1, ['fit/tick/domino', 'pro_hover_tick/glass'][i % 2], .15, pan=.4)
add(k['style'] + .05, 'cut_hit/kick', .55); add(k['style'] + .07, 'impact/punch', .3)
# where to get it
add(k['ye2'], 'pro_tap/glass', .25); add(k['ye2'] + .05, 'knock/snap', .3)
# price + CTA
add(k['bas'], 'pro_pop_in/round', .3); add(k['ninyanve'], 'mallet/glock', .3); add(k['ninyanve'] + .03, 'knock/double', .35)
add(k['comment'] - .1, 'pro_impact/air', .3)
for i in range(3): add(k['pdf2'] - .25 + i * .15, ['pro_typing_key/soft', 'pro_typing_key/glass'][i % 2], .22)
add(k['pdf2'] + .3, 'pro_zip/down', .25); add(k['link'] - .3, 'pro_notify/ding_2045', .28); add(k['link'] - .2, 'shimmer/m2', .15)
L = int(END * SR); out = mix[:L]
vo = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', 'vo/vo_full.wav', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32)[:L]
vo = np.pad(vo, (0, L - len(vo)))
e = np.convolve(np.abs(vo), np.ones(2400) / 2400, 'same'); duck = 1 - np.clip(e / (e.max() * .25 + 1e-9), 0, 1) * .4
out = out * duck[:, None] * .6 + vo[:, None]; out *= .95 / (np.abs(out).max() + 1e-9)
os.makedirs('final', exist_ok=True); os.makedirs('build', exist_ok=True)
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-af', 'acompressor=threshold=-20dB:ratio=3:attack=5:release=90:makeup=4dB,alimiter=limit=0.8,loudnorm=I=-14:TP=-1.5:LRA=11,alimiter=limit=0.84', '-ar', '48000', 'build/mix.wav'], input=out.astype(np.float32).tobytes())
if os.path.exists('build/video_only.mp4'):
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', 'build/video_only.mp4', '-i', 'build/mix.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'slow', '-b:v', '10M', '-maxrate', '10M', '-bufsize', '20M',
                    '-pix_fmt', 'yuv420p', '-r', '30', '-c:a', 'aac', '-b:a', '256k', '-shortest', '-movflags', '+faststart', 'final/Physics_Pack_Reel.mp4'])
print('ok')

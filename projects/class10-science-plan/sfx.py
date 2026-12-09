"""Science plan reel: SFX only (no music), every kind of moment has its own sound, repeats rotate.
-> final/Class10_Science_Plan.mp4"""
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
# scene changes: rotate whooshes
cuts = [k['paper'] - .12, k['agar'] - .12, k['chem'] - .15, k['toh'] - .1, k['jan'] - .1, k['poora'] - .1, k['comment'] - .35]
wh = ['whoosh_fast/whip', 'whoosh_fast/crisp', 'swish/blade', 'swipe/glide', 'whoosh_fast/sleeve', 'swish/zing', 'whoosh_big/thump_airy']
for t, w in zip(cuts, wh): add(t - .1, w, .3)
# hook
add(.05, 'pro_sub_drop/quick', .35)
add(k['suno'] - .1, 'swish/flick', .2); add(k['suno'] + .25, 'knock/desk', .3)
add(k['assi'] - .15, 'swipe/paper', .25)
for i in range(8): add(k['assi'] + i * .17, 'hover_tick/mid', .1, pan=-.3)
add(k['band'], 'cut_hit/kick', .55); add(k['band'] + .02, 'impact/punch', .3)          # dhol hit
add(k['band'] + .3, 'knock/double', .45); add(k['band'] + .3, 'cut_hit/sub', .3)       # 80/80 stamp
add(k['galti'] - .1, 'glitch/mid', .25); add(k['galti'] + .2, 'pro_tap/knock', .3)
# calendar + countdown
add(k['paper'] + .1, 'cut_hit/punch', .35)
add(k['baais'], 'pro_zip/arc', .3)
for i in range(7): add(k['tih'] - .3 + i * .085, 'fit/tick/domino', .25)
add(k['tih'] + .32, 'pro_pop/thup', .35)
# equal tubes + crack
add(k['barabar'] - .1, 'swish/soft', .2); add(k['barabar'] + .2, 'knock/wood', .3)
for i, d in enumerate(['drip/bubble', 'drip/drop', 'drip/plink', 'drip/bloop']): add(k['agar'] + i * .1, d, .25, pan=-.6 + i * .4)
for i in range(5): add(k['barabar'] + i * .14, 'drip/tiny', .12, pan=(-1) ** i * .4)
add(k['game'], 'shutter/snap', .45); add(k['game'] + .02, 'pro_click/glass', .4)
for i, d in enumerate(['tap/glass', 'pro_tap/glass', 'tap/glass', 'pro_hover_tick/glass']): add(k['game'] + .12 + i * .09, d, .2, pan=(-1) ** i * .5)
add(k['game'] + .05, 'glitch/hit', .3); add(k['game'] + .25, 'pro_sub_drop/low', .45)
# weightage beakers
for i, (a, pop) in enumerate([(k['chem'], 'pro_pop_in/round'), (k['bio'], 'pro_pop_in/airy'), (k['phy'], 'pro_pop_in/deep')]): add(a - .1, pop, .3, pan=-.5 + i * .5)
for i, (a, b) in enumerate([(k['chem'], k['p1']), (k['bio'], k['p2']), (k['phy'], k['p3'])]):
    for j in range(4): add(a + j * (b - a) / 4, ['drip/bubble', 'drip/tiny', 'drip/bloop', 'drip/tiny'][j], .1, pan=-.5 + i * .5)
add(k['p1'] + .15, 'mallet/glock', .3); add(k['p2'] + .15, 'mallet/celesta', .3); add(k['p3'] + .15, 'mallet/marimba', .35)
add(k['env'] - .2, 'swipe/cloth', .25); add(k['paanch'], 'pluck/kalimba', .3)
add(k['paanch'] + .18, 'pro_impact/short', .35)
# December notebook
add(k['toh'] - .05, 'swipe/paper', .3); add(k['toh'] + .3, 'fit/land.light/fingertip_book', .4)
add(k['dec'], 'shutter/quick', .25)
for i in range(5): add(k['react'] - .1 + i * .32, ['swipe/paper', 'swipe/flick', 'swipe/cloth', 'swipe/paper', 'swipe/flick'][i], .12, pan=.2)
add(k['react'] + .17, 'pro_pop/double', .3)
add(k['p4'] + .18, 'knock/double', .45); add(k['p4'] + .18, 'mallet/up4', .25)
# January notebook
add(k['jan'] - .05, 'swipe/velvet', .3); add(k['jan'] + .3, 'fit/land.light/finger_wood', .35)
for i in range(4): add(k['bio2'] + i * .32, 'pro_zip/up_hi', .08, pan=(-1) ** i * .3)
add(k['diag'] + .3, 'hover_tick/ping', .2); add(k['roz'] + .17, 'pro_pop/boop', .3)
add(k['p5'] + .18, 'knock/snap', .45); add(k['p5'] + .2, 'mallet/flourish', .25)
# locked plan + sheet pages
add(k['poora'] + .4, 'toggle/latch', .35)
for a, s in zip([k['poora'] + .3, k['react2'], k['formulas'], k['diagrams']], ['ui_pop/blip', 'ui_pop/boop', 'ui_pop/wide', 'ui_pop/step']): add(a - .05, s, .28)
# CTA
add(k['comment'] - .1, 'pro_impact/air', .3)
for i in range(7): add(k['kw'] - .2 + i * .09, ['pro_typing_key/soft', 'pro_typing_key/glass'][i % 2], .2)
add(k['kw'] + .5, 'pro_zip/down', .25); add(k['dm'] - .3, 'pro_notify/ding_2045', .25); add(k['dm'] - .2, 'shimmer/m2', .15)
L = int(END * SR); out = mix[:L]
vo = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', 'vo/vo_full.wav', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32)[:L]
vo = np.pad(vo, (0, L - len(vo)))
e = np.convolve(np.abs(vo), np.ones(2400) / 2400, 'same'); duck = 1 - np.clip(e / (e.max() * .25 + 1e-9), 0, 1) * .4
out = out * duck[:, None] * .6 + vo[:, None]; out *= .95 / (np.abs(out).max() + 1e-9)
os.makedirs('final', exist_ok=True); os.makedirs('build', exist_ok=True)
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-af', 'acompressor=threshold=-20dB:ratio=3:attack=5:release=90:makeup=4dB,alimiter=limit=0.8,loudnorm=I=-14:TP=-1.5:LRA=11,volume=1.3dB', '-ar', '48000', 'build/mix.wav'], input=out.astype(np.float32).tobytes())
if os.path.exists('build/video_only.mp4'):
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', 'build/video_only.mp4', '-i', 'build/mix.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'slow', '-b:v', '10M', '-maxrate', '10M', '-bufsize', '20M',
                    '-pix_fmt', 'yuv420p', '-r', '30', '-c:a', 'aac', '-b:a', '256k', '-shortest', '-movflags', '+faststart', 'final/Class10_Science_Plan.mp4'])
print('ok')

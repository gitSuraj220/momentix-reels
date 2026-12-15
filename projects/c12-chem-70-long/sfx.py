"""Chemistry 70/70 long video: SFX from page events (events.json), varied per kind; no music. -> final/C12_Chemistry_70_Long.mp4"""
import sys, os, json, subprocess, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'engine'))
from earshot_bank import bank
os.chdir(os.path.dirname(os.path.abspath(__file__)))
END = json.load(open('timeline.json'))['T']['end']; SR = 48000
EV = sorted(json.load(open('events.json')))
n = int((END + 1) * SR); mix = np.zeros((n, 2))
def add(t, sid, g=1.0, pan=0.0, **kw):
    s = np.asarray(bank(sid, **kw), float); i = max(0, int(t * SR)); s = s[:n - i]
    l, r = np.cos((pan + 1) * np.pi / 4) * 1.414, np.sin((pan + 1) * np.pi / 4) * 1.414
    mix[i:i + len(s), 0] += s * g * l; mix[i:i + len(s), 1] += s * g * r
ROT = {
 'write': (['swish/soft', 'swish/stick', 'fit/whoosh.short/bamboo_swish'], .08),
 'writeBig': (['whoosh_fast/tight', 'swish/zing', 'whoosh_fast/crisp'], .11),
 'year': (['hover_tick/ping', 'pro_hover_tick/glass', 'hover_tick/high', 'pro_tap/glass'], .08),
 'pop': (['pro_pop_in/round', 'ui_pop/boop', 'pro_pop/thup', 'ui_pop/wide'], .13),
 'chip': (['ui_pop/step', 'pro_pop/tink'], .11),
 'page': (['swipe/paper'], .12), 'card': (['swipe/glide', 'swipe/velvet'], .1),
 'clue': (['shutter/snap', 'knock/snap', 'shutter/quick', 'knock/plastic'], .14),
 'bubble': (['notify/mid_wood', 'notify/mid_tine'], .1), 'pdfpage': (['swipe/paper'], .14),
 'scene': (['whoosh_fast/sleeve', 'whoosh_fast/whip'], .1), 'row': (['knock/plastic', 'knock/wood', 'knock/snap'], .1),
 'rule': (['knock/double'], .14),
}
cnt = {}; NOTES = ['C5', 'D5', 'E5', 'G5', 'A5', 'C6', 'D6', 'E6']
scores = [e for e in EV if e[1] == 'score']; last_score = max(e[0] for e in scores)
for t, k, x in EV:
    c = cnt.get(k, 0); cnt[k] = c + 1
    if k in ROT:
        ids, g = ROT[k]; sid = ids[c % len(ids)]
        kw = {'seed': c} if sid in ('swipe/paper',) else {}
        if k in ('row',): kw = {'pitch': ['C4', 'E4', 'G4', 'A4'][c % 4]}
        add(t + (.02 if k != 'write' else 0), sid, g, pan=[-.25, .25, 0][c % 3], **kw)
    elif k == 'node': add(t + .02, 'mallet/marimba', .06, pan=-.3 + .1 * (x % 7), pitch=NOTES[x % 8])
    elif k == 'stamp': add(t + .12, 'knock/desk', .2); add(t + .13, 'cut_hit/kick', .16)
    elif k == 'chapter': add(t - .1, 'whoosh_big/thump_airy', .12); add(t + .3, 'knock/wood', .08, pitch='C4')
    elif k == 'trick': add(t + .05, 'pro_impact/short', .14); add(t + .08, 'pro_shimmer/m2', .05)
    elif k == 'score':
        if t == last_score: add(t, 'pro_logo_sting/taps_tone', .2); add(t + .02, 'cut_hit/punch', .2)
        else: add(t, ['pro_notify/ding_1822', 'pro_notify/ding_2045', 'pro_notify/ding_2296', 'pro_notify/ding_1930'][c % 4], .13, pan=.6); add(t + .05, 'mallet/up4', .06, pan=.6)
    elif k == 'gift':
        add(t + .1, 'fit/land.light/finger_wood', .2)
        for j, tt in enumerate(np.arange(t + .6, t + 1.7, .18)): add(tt, ['knock/plastic', 'knock/wood', 'knock/snap'][j % 3], .08, pitch=['E4', 'G4', 'D4'][j % 3])
    elif k == 'giftopen': add(t - .5, 'riser/snatch', .09, dur=.5); add(t, 'pro_pop/double', .2); add(t + .05, 'pro_shimmer/m1', .1)
    elif k == 'zoom': add(t, 'shutter/dslr', .1)
    elif k == 'covers':
        for j in range(3): add(t + j * .2, ['whoosh_fast/whip', 'swish/zing', 'whoosh_fast/crisp'][j], .12, pan=[-.5, 0, .5][j])
    elif k == 'filmout': add(t - .2, 'reverse_swell/short', .1)
    elif k == 'filmin': add(t, 'whoosh_fast/reverse', .1)
    elif k == 'endcard': add(t + .1, 'cut_hit/punch', .22); add(t + .12, 'logo_sting/soft_bloom', .1)
add(0.0, 'reverse_swell/breath', .1)
L = int(END * SR); out = mix[:L]
vo = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', 'vo/vo_full.wav', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32)[:L]
vo = np.pad(vo, (0, L - len(vo)))
e = np.convolve(np.abs(vo), np.ones(2400) / 2400, 'same'); duck = 1 - np.clip(e / (e.max() * .25 + 1e-9), 0, 1) * .45
out = out * duck[:, None] * .6 + vo[:, None]; out *= .95 / (np.abs(out).max() + 1e-9)
os.makedirs('final', exist_ok=True); os.makedirs('build', exist_ok=True)
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-af', 'acompressor=threshold=-20dB:ratio=3:attack=5:release=90:makeup=4dB,alimiter=limit=0.8', '-ar', '48000', 'build/pre.wav'], input=out.astype(np.float32).tobytes())
r = subprocess.run(['ffmpeg', '-hide_banner', '-i', 'build/pre.wav', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
m = json.loads(r[r.rindex('{'):r.rindex('}') + 1])
af = f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true,alimiter=limit=0.84:level=false"
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', 'build/pre.wav', '-af', af, '-ar', '48000', 'build/mix.wav'])
if os.path.exists('build/video_only.mp4') and '--audio' not in sys.argv:
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', 'build/video_only.mp4', '-i', 'build/mix.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'medium', '-b:v', '10M', '-maxrate', '12M', '-bufsize', '20M',
                    '-pix_fmt', 'yuv420p', '-r', '30', '-c:a', 'aac', '-b:a', '256k', '-shortest', '-movflags', '+faststart', 'final/C12_Chemistry_70_Long.mp4'])
print('ok')

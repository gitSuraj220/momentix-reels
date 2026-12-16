"""Chemistry 70/70 long video: SFX from page events (events.json), varied per kind; no music. -> final/C12_Chemistry_70_Long.mp4"""
import sys, os, json, subprocess, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'engine'))
from earshot_bank import bank
os.chdir(os.path.dirname(os.path.abspath(__file__)))
END = json.load(open('timeline.json'))['T']['end']; SR = 48000
EV = sorted(json.load(open('events.json')))
n = int((END + 1) * SR); mix = np.zeros((n, 2)); L = int(END * SR)
vo = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', 'vo/vo_full.wav', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32)[:L]
vo = np.pad(vo, (0, L - len(vo))); fr = vo[:L // 2400 * 2400].reshape(-1, 2400); fr = np.sqrt((fr.astype(float) ** 2).mean(1))
VREF = 20 * np.log10(np.sqrt(np.mean(fr[fr > fr.max() * .1] ** 2)))   # speech RMS (dBFS)
# target loudness of each kind of moment, dB relative to speech RMS (big moments loud, ticks light)
TGT = dict(stamp=-3, chapter=-4, endcard=-2, score=-6, gift=-6, giftopen=-4, trick=-6, scene=-5, covers=-5, pdfpage=-7, page=-8,
           card=-9, bubble=-9, pop=-9, chip=-9, clue=-7, writeBig=-9, write=-9, node=-8, year=-9, appear=-9, paper=-5, ring=-8, slide=-6, tick=-9, price=-4, row=-9, rule=-7, zoom=-8,
           filmin=-8, filmout=-8, hook=-4)
buf = []
def add(t, sid, g=1.0, pan=0.0, **kw):
    s = np.asarray(bank(sid, **kw), float) * g; i = max(0, int(t * SR)); s = s[:n - i]
    l, r = np.cos((pan + 1) * np.pi / 4) * 1.414, np.sin((pan + 1) * np.pi / 4) * 1.414
    buf.append((i, np.stack([s * l, s * r], 1)))
def commit(k):
    global buf
    if not buf: return
    i0 = min(i for i, _ in buf); i1 = max(i + len(a) for i, a in buf); ev_ = np.zeros((i1 - i0, 2))
    for i, a in buf: ev_[i - i0:i - i0 + len(a)] += a
    m = ev_.mean(1); w = int(.05 * SR); pk = max(np.sqrt(np.mean(m[j:j + w] ** 2)) for j in range(0, max(1, len(m) - w), w // 2))
    gain = 10 ** ((VREF + TGT.get(k, -10) - 20 * np.log10(pk + 1e-9)) / 20)
    mix[i0:i1] += ev_ * gain; buf = []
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
    commit(PK) if 'PK' in dir() else None; PK = k
    c = cnt.get(k, 0); cnt[k] = c + 1
    if k in ROT:
        ids, g = ROT[k]; sid = ids[c % len(ids)]
        kw = {'seed': c} if sid in ('swipe/paper',) else {}
        if k in ('row',): kw = {'pitch': ['C4', 'E4', 'G4', 'A4'][c % 4]}
        add(t + (.02 if k != 'write' else 0), sid, g, pan=[-.25, .25, 0][c % 3], **kw)
    elif k == 'node': add(t + .02, 'mallet/marimba', .06, pan=-.3 + .1 * (x % 7), pitch=NOTES[x % 8])
    elif k == 'stamp': add(t - .35, 'reverse_swell/short', .05, dur=.45) if False else None; add(t + .12, 'knock/desk', .2); add(t + .13, 'cut_hit/kick', .16)
    elif k == 'chapter': add(t - .7, 'riser/snatch', .05, dur=.6); add(t - .1, 'whoosh_big/thump_airy', .12); add(t + .02, 'cut_hit/kick', .1); add(t + .3, 'knock/wood', .08, pitch='C4')
    elif k == 'trick': add(t + .05, 'pro_impact/short', .14); add(t + .08, 'pro_shimmer/m2', .05)
    elif k == 'score':
        if t == last_score: add(t, 'pro_logo_sting/taps_tone', .2); add(t + .02, 'cut_hit/punch', .2)
        else: add(t, ['pro_notify/ding_1822', 'pro_notify/ding_2045', 'pro_notify/ding_2296', 'pro_notify/ding_1930'][c % 4], .13, pan=.6); add(t + .05, 'mallet/up4', .06, pan=.6)
    elif k == 'gift':
        add(t + .1, 'fit/land.light/finger_wood', .2)
        for j, tt in enumerate(np.arange(t + .6, t + 1.7, .18)): add(tt, ['knock/plastic', 'knock/wood', 'knock/snap'][j % 3], .08, pitch=['E4', 'G4', 'D4'][j % 3])
    elif k == 'giftopen': add(t - .5, 'riser/snatch', .09, dur=.5); add(t, 'pro_pop/double', .2); add(t + .05, 'pro_shimmer/m1', .1)
    elif k == 'zoom': add(t, 'shutter/dslr', .1)
    elif k == 'paper': add(t - .1, 'whoosh_fast/whip', .1); add(t + .25, 'swipe/paper', .14, seed=7); add(t + .45, 'knock/desk', .08)
    elif k == 'ring': add(t, 'swish/stick', .1); add(t + .45, 'cut_hit/kick', .1)
    elif k == 'slide': add(t - .05, ['whoosh_fast/crisp', 'swish/zing', 'whoosh_fast/tight', 'whoosh_fast/whip', 'swish/soft'][c % 5], .12); add(t + .3, 'swipe/paper', .08, seed=c + 20)
    elif k == 'tick': add(t, 'mallet/marimba', .1, pitch=['C5', 'D5', 'E5', 'G5', 'A5', 'C6'][c % 6]); add(t + .02, 'ui_pop/step', .06)
    elif k == 'price': add(t - .3, 'riser/snatch', .06, dur=.35); add(t, 'pro_logo_sting/taps_tone', .15); add(t + .02, 'pro_pop/double', .12)
    elif k == 'appear': add(t, ['ui_pop/boop', 'swish/soft', 'pro_pop/tink', 'knock/wood', 'ui_pop/wide', 'whoosh_fast/tight', 'drip/plink'][c % 7], .1)
    elif k == 'covers':
        for j in range(3): add(t + j * .2, ['whoosh_fast/whip', 'swish/zing', 'whoosh_fast/crisp'][j], .12, pan=[-.5, 0, .5][j])
    elif k == 'filmout': add(t - .2, 'reverse_swell/short', .1)
    elif k == 'filmin': add(t, 'whoosh_fast/reverse', .1)
    elif k == 'endcard': add(t + .1, 'cut_hit/punch', .22); add(t + .12, 'logo_sting/soft_bloom', .1)
commit(PK)
add(0.0, 'reverse_swell/breath', .1); add(.55, 'cut_hit/punch', .2); commit('hook')
for t, k, x in EV:
    if k == 'scene': add(t - .25, 'whoosh_big/thump_airy', .12); add(t, ['glitch/mid', 'shutter/dslr', 'glitch/burst', 'shutter/snap', 'glitch/chirp'][cnt.setdefault('sc', 0) % 5], .1); cnt['sc'] += 1; commit('scene')
out = mix[:L]
e = np.convolve(np.abs(vo), np.ones(2400) / 2400, 'same'); duck = 1 - np.clip(e / (e.max() * .25 + 1e-9), 0, 1) * .2
np.save('build/sfx_stem.npy', (out * duck[:, None]).mean(1).astype(np.float32)); np.save('build/vo_stem.npy', vo.astype(np.float32))
out = out * duck[:, None] + vo[:, None]; out *= .95 / (np.abs(out).max() + 1e-9)
os.makedirs('final', exist_ok=True); os.makedirs('build', exist_ok=True)
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-af', 'acompressor=threshold=-20dB:ratio=3:attack=5:release=90:makeup=4dB,alimiter=limit=0.8', '-ar', '48000', 'build/pre.wav'], input=out.astype(np.float32).tobytes())
r = subprocess.run(['ffmpeg', '-hide_banner', '-i', 'build/pre.wav', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
m = json.loads(r[r.rindex('{'):r.rindex('}') + 1])
af = f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true,alimiter=limit=0.84:level=false"
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', 'build/pre.wav', '-af', af, '-ar', '48000', 'build/mix.wav'])
if os.path.exists('build/video_only.mp4') and '--audio' not in sys.argv:
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', 'build/video_only.mp4', '-i', 'build/mix.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'medium', '-b:v', '10M', '-minrate', '8M', '-maxrate', '12M', '-bufsize', '20M', '-x264-params', 'nal-hrd=vbr',
                    '-pix_fmt', 'yuv420p', '-r', '30', '-c:a', 'aac', '-b:a', '256k', '-shortest', '-movflags', '+faststart', 'final/C12_Chemistry_70_Long.mp4'])
print('ok')

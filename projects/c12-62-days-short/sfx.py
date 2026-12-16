"""60-din Short: SFX from events.json, every cue leveled vs speech RMS, + soft ticking-clock bed. -> final/C12_60_Din_Plan_Short.mp4"""
import sys, os, json, subprocess, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'engine'))
from earshot_bank import bank
os.chdir(os.path.dirname(os.path.abspath(__file__)))
END = json.load(open('timeline.json'))['T']['end']; SR = 48000; n = int((END + 1) * SR); L = int(END * SR)
EV = sorted(json.load(open('events.json')))
vo = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', 'vo/vo_full.wav', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32).astype(float)[:L]
vo = np.pad(vo, (0, L - len(vo))); fr = vo[:L // 2400 * 2400].reshape(-1, 2400); fr = np.sqrt((fr ** 2).mean(1)); VREF = 20 * np.log10(np.sqrt(np.mean(fr[fr > fr.max() * .1] ** 2)))
mix = np.zeros((n, 2)); buf = []
def add(t, sid, g=1.0, pan=0.0, **kw):
    s = np.asarray(bank(sid, **kw), float) * g; i = max(0, int(t * SR)); s = s[:n - i]
    l, r = np.cos((pan + 1) * np.pi / 4) * 1.414, np.sin((pan + 1) * np.pi / 4) * 1.414; buf.append((i, np.stack([s * l, s * r], 1)))
def commit(tgt):
    global buf
    if not buf: return
    i0 = min(i for i, _ in buf); i1 = max(i + len(a) for i, a in buf); e = np.zeros((i1 - i0, 2))
    for i, a in buf: e[i - i0:i - i0 + len(a)] += a
    m = e.mean(1); w = 2400; pk = max(np.sqrt(np.mean(m[j:j + w] ** 2)) for j in range(0, max(1, len(m) - w), w // 2))
    mix[i0:i1] += e * 10 ** ((VREF + tgt - 20 * np.log10(pk + 1e-9)) / 20); buf = []
R = lambda lst, c: lst[c % len(lst)]
cnt = {}
for t, k, x in EV:
    c = cnt.get(k, 0); cnt[k] = c + 1; pan = [-.2, .2, 0][c % 3]
    if k == 'slam': add(t - .12, R(['whoosh_fast/whip', 'whoosh_fast/crisp'], c), .5); add(t, 'cut_hit/punch', 1); tg = -3
    elif k == 'pop': add(t, R(['ui_pop/boop', 'pro_pop/thup', 'ui_pop/wide', 'pro_pop_in/round', 'pro_pop/tink'], c), 1, pan); tg = -8
    elif k == 'glitch': add(t, R(['glitch/burst', 'glitch/mid', 'glitch/chirp'], c), 1); add(t, 'shutter/snap', .4); tg = -6
    elif k == 'cut': add(t, 'shutter/quick', 1); tg = -10
    elif k == 'cutcode': add(t - .08, R(['whoosh_fast/tight', 'swish/soft', 'whoosh_fast/sleeve'], c), 1); tg = -9
    elif k == 'tick': add(t, 'mallet/marimba', 1, pitch=['C5', 'D5', 'E5', 'F5', 'G5', 'A5', 'B5', 'C6'][c % 8]); tg = -11
    elif k == 'day': add(t, 'mallet/marimba', 1, pan=-.4 + .08 * c, pitch=['C5', 'D5', 'E5', 'G5', 'A5', 'C6', 'D6', 'E6', 'G6', 'A6'][c % 10]); tg = -11
    elif k == 'type': add(t, R(['knock/snap', 'knock/plastic'], c), 1, pitch=R(['E5', 'G5', 'D5', 'A5'], c)); tg = -12
    elif k == 'whoosh': add(t - .1, R(['whoosh_fast/crisp', 'swish/zing', 'whoosh_fast/whip'], c), 1); tg = -7
    elif k == 'chip': add(t - .08, R(['whoosh_fast/whip', 'swish/zing', 'whoosh_fast/tight'], c), .6, [-.5, .5, -.5][c % 3]); add(t + .14, 'knock/desk', 1); tg = -5
    elif k == 'card': add(t - .1, 'swish/zing', .6); add(t + .05, 'cut_hit/kick', 1); tg = -5
    elif k == 'slot': add(t, 'ui_pop/step', .7); add(t + .02, 'mallet/marimba', .6, pitch=['E5', 'G5', 'C6'][c % 3]); tg = -8
    elif k == 'flip': add(t, 'swipe/paper', 1, seed=c + 3); tg = -7
    elif k == 'boom': add(t - .45, 'riser/snatch', .35, dur=.45); add(t, 'whoosh_big/thump_airy', .6); add(t, 'cut_hit/punch', 1); tg = -2
    elif k == 'stamp': add(t + .1, 'knock/desk', 1); add(t + .11, 'cut_hit/kick', .8); tg = -3
    elif k == 'ring': add(t, 'swish/stick', 1); tg = -8
    elif k == 'flipgood': add(t, 'pro_shimmer/m1', .6); add(t, 'mallet/up4', 1); tg = -6
    elif k == 'fill': add(t, 'riser/snatch', 1, dur=.8); tg = -10
    elif k == 'timer': add(t, 'pro_tap/glass', 1); add(t + .15, 'pro_tap/glass', 1); tg = -8
    elif k == 'strike': add(t, 'swish/zing', 1); tg = -7
    elif k == 'notify': add(t, 'pro_notify/ding_2045', 1); add(t + .05, 'pro_logo_sting/taps_tone', .6); tg = -4
    else: add(t, 'ui_pop/boop', 1); tg = -9
    commit(tg)
add(0.0, 'reverse_swell/breath', 1); commit(-8)
# ticking clock bed: tick-tock every 0.5 s, very soft, under the whole Short
tick = np.zeros((n, 2))
tk = [np.asarray(bank('knock/plastic', pitch='A5'), float), np.asarray(bank('knock/plastic', pitch='E5'), float)]
for j, t in enumerate(np.arange(.25, END - .3, .5)):
    s = tk[j % 2]; i = int(t * SR); s = s[:n - i]; tick[i:i + len(s), 0] += s * (1 if j % 2 else .8); tick[i:i + len(s), 1] += s * (.8 if j % 2 else 1)
tm = tick.mean(1); tr = 20 * np.log10(np.sqrt(np.mean(tm[tm != 0] ** 2)) + 1e-9); mix += tick * 10 ** ((VREF - 26 - tr) / 20)
out = mix[:L]; e = np.convolve(np.abs(vo), np.ones(2400) / 2400, 'same'); duck = 1 - np.clip(e / (e.max() * .25 + 1e-9), 0, 1) * .2
out = out * duck[:, None] + vo[:, None]; out *= .95 / (np.abs(out).max() + 1e-9)
os.makedirs('final', exist_ok=True); os.makedirs('build', exist_ok=True)
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-af', 'acompressor=threshold=-20dB:ratio=3:attack=5:release=90:makeup=4dB,alimiter=limit=0.8', '-ar', '48000', 'build/pre.wav'], input=out.astype(np.float32).tobytes())
r = subprocess.run(['ffmpeg', '-hide_banner', '-i', 'build/pre.wav', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
m = json.loads(r[r.rindex('{'):r.rindex('}') + 1])
af = f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true,alimiter=limit=0.84:level=false"
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', 'build/pre.wav', '-af', af, '-ar', '48000', 'build/mix.wav'])
if '--audio' not in sys.argv:
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', 'build/video_only.mp4', '-i', 'build/mix.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'slow', '-crf', '16', '-maxrate', '12M', '-bufsize', '24M',
                    '-pix_fmt', 'yuv420p', '-r', '30', '-c:a', 'aac', '-b:a', '256k', '-shortest', '-movflags', '+faststart', 'final/C12_60_Din_Plan_Short.mp4'])
print('ok')

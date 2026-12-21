"""Life Processes long: SFX on on-screen actions only (no section-switch sounds, no music) -> final/Life_Processes_OneShot.mp4"""
import sys, os, json, subprocess, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'engine'))
from earshot_bank import bank
os.chdir(os.path.dirname(os.path.abspath(__file__)))
END = json.load(open('timeline.json'))['end']; SR = 48000; EV = sorted(json.load(open('events.json')))
L = int(END * SR); n = L + SR * 2; mix = np.zeros((n, 2))
vo = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', 'vo/vo_full.wav', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32)[:L]
vo = np.pad(vo, (0, L - len(vo))).astype(float); fr = vo[:L // 2400 * 2400].reshape(-1, 2400); fr = np.sqrt((fr ** 2).mean(1))
VREF = 20 * np.log10(np.sqrt(np.mean(fr[fr > fr.max() * .1] ** 2)))
def add(t, sid, tgt, pan=0.0, **kw):  # tgt = peak level vs speech RMS (dB)
    s = np.asarray(bank(sid, **kw), float); w = 2400
    pk = max(np.sqrt(np.mean(s[j:j + w] ** 2)) for j in range(0, max(1, len(s) - w), w // 2))
    s *= 10 ** ((VREF + tgt - 20 * np.log10(pk + 1e-9)) / 20); i = max(0, int(t * SR)); s = s[:n - i]
    l, r = np.cos((pan + 1) * np.pi / 4) * 1.414, np.sin((pan + 1) * np.pi / 4) * 1.414; mix[i:i + len(s), 0] += s * l; mix[i:i + len(s), 1] += s * r
SILENT = {'stop', 'cardin', 'travel'}  # section/sub-section starts: no sound (Suraj, 20 Dec)
ROT = {  # kind: ([ids rotated], level dB vs voice)
 'chip': (['ui_pop/step', 'pro_pop/tink', 'ui_pop/boop', 'pro_pop/thup'], -13), 'chip2': (['pro_pop_in/round', 'ui_pop/wide', 'pro_pop/bloop'], -13),
 'card': (['swipe/glide', 'swipe/velvet', 'swipe/cloth'], -13), 'pop': (['pro_pop_in/airy', 'pop/2', 'pro_pop/boop'], -12),
 'step': (['knock/snap', 'knock/plastic', 'knock/wood'], -12), 'row': (['knock/wood', 'knock/plastic'], -13),
 'lab': (['pro_tap/glass', 'tap/soft'], -14), 'lab2': (['pro_tap/finger', 'tap/glass'], -14), 'lab3': (['hover_tick/ping', 'pro_hover_tick/glass'], -14),
 'draw': (['swish/stick'], -14), 'draw2': (['fit/whoosh.short/bamboo_swish'], -14), 'draw3': (['swish/cane'], -14),
 'opt': (['toggle/on', 'toggle/latch', 'toggle/micro'], -13), 'unlock': (['toggle/latch', 'click/snap'], -11), 'flag': (['click/soft'], -15),
 'whoosh': (['whoosh_fast/sleeve', 'whoosh_fast/crisp'], -12), 'char': (['fit/pop/mouth_plop', 'fit/pop/lip_pop', 'pro_pop/chirp'], -11),
 'buzz': (['glitch/mid'], -11), 'page': (['swipe/paper'], -15), 'coin': (['mallet/glock'], -15), 'seat': (['drip/plink'], -16),
 'snip': (['shutter/quick'], -12), 'split': (['pro_pop/double'], -11), 'dots': (['drip/tiny'], -16), 'crunch': (['fit/key/thock', 'fit/key/medium', 'fit/hit/bamboo_tok'], -11),
}
cnt = {}; LAD = ['C5', 'D5', 'E5', 'G5', 'A5', 'C6']
for t, k in EV:
    c = cnt.get(k, 0); cnt[k] = c + 1; pan = [-.2, .2, 0][c % 3]
    if k in SILENT or (k == 'chest' and t > 600): continue
    if k in ROT:
        ids, g = ROT[k]; sid = ids[c % len(ids)]; kw = {'seed': c} if sid in ('drip/tiny', 'swipe/paper') else {}
        if sid in ('mallet/glock', 'drip/plink'): kw = {'pitch': LAD[c % 6]}
        add(t + .02, sid, g, pan, **kw)
    elif k == 'eqpop': add(t, 'knock/plastic', -11, pan, pitch=['E4', 'G4', 'C5', 'E5', 'G5'][c % 5]); add(t + .05, 'ui_pop/boop', -16)
    elif k == 'eqsm': add(t, 'hover_tick/mid', -16)
    elif k == 'stamp': add(t + .1, 'knock/desk', -6); add(t + .11, 'cut_hit/kick', -9)
    elif k == 'stamp2': add(t + .05, 'pro_pop/double', -8); add(t + .07, 'cut_hit/punch', -10)
    elif k == 'bigpop': add(t, 'pro_pop_in/deep', -8); add(t + .03, 'cut_hit/air', -12)
    elif k == 'slam': [add(t + i * .035, 'knock/snap', -14, pan=-.5 + i * .08, pitch=['C4', 'D4', 'E4', 'G4'][i % 4]) for i in range(13)]; add(t + .42, 'impact/punch', -7)
    elif k == 'tick': add(t, 'mallet/marimba', -13, pan, pitch=LAD[c % 6]); add(t + .02, 'ui_pop/step', -18)
    elif k == 'trick': add(t + .03, 'pro_impact/short', -11); add(t + .08, 'pro_shimmer/m2', -16)
    elif k == 'clock': add(t, 'pro_hover_tick/detent', -9); add(t + .5, 'hover_tick/detent', -14)
    elif k == 'correct': add(t, ['pro_notify/ding_2045', 'pro_notify/ding_1822', 'pro_notify/ding_2167', 'pro_notify/ding_1930'][c % 4], -9)
    elif k == 'clear': add(t, 'mallet/up4', -10); add(t + .05, 'pro_pop/double', -12)
    elif k == 'confetti': add(t, 'mallet/flourish', -9); add(t + .1, 'pro_shimmer/m4', -13)
    elif k == 'chest': add(t, 'pluck/kalimba_ring', -12)
    elif k == 'bead' or k == 'bead2': add(t, 'pluck/kalimba_soft', -15, pan, pitch=['C5', 'E5', 'G5'][c % 3] if k == 'bead' else ['D5', 'F5', 'A5'][c % 3])
    elif k == 'drip': add(t, 'drip/drop', -13); add(t + .25, 'drip/bubble', -16)
    elif k == 'fill': add(t, 'pro_zip/up', -13)
    elif k == 'shine': add(t, 'shimmer/m1', -14)
    elif k == 'glow': add(t, 'pro_shimmer/m0', -15)
    elif k == 'twist': add(t, 'glitch/chirp', -10)
    elif k == 'swell': add(t, 'pro_zip/up_hi', -13)
    elif k == 'shrink': add(t, 'pro_zip/down', -13)
    elif k == 'vine': add(t, 'swipe/cloth', -14)
    elif k == 'stretch': add(t, 'pro_zip/arc', -14)
    elif k == 'gulp': add(t, 'drip/bloop', -11)
    elif k == 'spit': add(t, 'fit/pop/lip_pop', -12)
    elif k == 'wave': add(t, 'swish/soft', -14)
    elif k == 'bubble': [add(t + i * .18, 'drip/bubble', -17, pan=-.3 + i * .2, seed=i) for i in range(4)]
    elif k == 'shield': add(t, 'pro_shimmer/m3', -14)
    elif k == 'boss': add(t, 'glitch/hit', -11)
    elif k == 'grow': [add(t + i * .06, 'ui_pop/soft', -18, pan=-.6 + i * .15) for i in range(9)]
    elif k == 'cramp': add(t, 'glitch/crush', -12)
    elif k == 'spend': add(t, 'pro_zip/arc', -13)
    elif k == 'block': add(t, 'tap/knuckle', -12)
    elif k == 'ring': add(t, 'mallet/celesta', -13, pitch='E6')
    elif k == 'exchange': add(t, 'drip/bubble', -14)
    elif k == 'spread': add(t, 'swish/bright', -13)
    elif k == 'court': add(t, 'click/thock', -11)
    elif k == 'seal': add(t, 'toggle/rocker', -12)
    elif k == 'lap': add(t, 'mallet/marimba', -10, pitch='G5'); add(t + .12, 'mallet/marimba', -12, pitch='C6')
    elif k == 'valve': add(t, 'toggle/off', -13)
    elif k in ('arrow', 'arrow2'): add(t, 'pro_zip/up' if k == 'arrow' else 'pro_zip/down_warm', -14)
    elif k == 'flow': add(t, 'swipe/velvet', -14)
    elif k == 'steam': add(t, 'swish/soft', -15)
    elif k == 'zoom': add(t, 'shutter/snap', -12)
    elif k == 'count': add(t, 'pro_typing_run/tick', -15, dur=1.2)
    else: print('unmapped', k)
out = mix[:L]; e = np.convolve(np.abs(vo), np.ones(2400) / 2400, 'same'); duck = 1 - np.clip(e / (e.max() * .25 + 1e-9), 0, 1) * .25
out = out * duck[:, None] + vo[:, None]; out *= .95 / (np.abs(out).max() + 1e-9)
os.makedirs('final', exist_ok=True)
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-af', 'acompressor=threshold=-20dB:ratio=3:attack=5:release=90:makeup=4dB,alimiter=limit=0.8', '-ar', '48000', 'build/pre.wav'], input=out.astype(np.float32).tobytes())
r = subprocess.run(['ffmpeg', '-hide_banner', '-i', 'build/pre.wav', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
m = json.loads(r[r.rindex('{'):r.rindex('}') + 1])
af = f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true,alimiter=limit=0.84:level=false"
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', 'build/pre.wav', '-af', af, '-ar', '48000', 'build/mix.wav'])
if os.path.exists('build/video_only.mp4') and '--audio' not in sys.argv:
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', 'build/video_only.mp4', '-i', 'build/mix.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'veryfast', '-b:v', '10M', '-minrate', '8M', '-maxrate', '12M', '-bufsize', '20M', '-x264-params', 'nal-hrd=vbr',
                    '-pix_fmt', 'yuv420p', '-r', '30', '-c:a', 'aac', '-b:a', '256k', '-shortest', '-movflags', '+faststart', 'final/Life_Processes_OneShot.mp4'])
print('ok', cnt)

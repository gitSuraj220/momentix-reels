"""Maths 80/80 long: SFX on on-screen actions only (no section-switch sounds, no music) -> final/C12_Maths_80_Analysis.mp4"""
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
ROT = {  # kind: ([sound ids rotated], level dB vs voice)
 'chip': (['ui_pop/step', 'pro_pop/tink', 'ui_pop/boop', 'pro_pop/thup'], -12), 'pop': (['pro_pop_in/round', 'ui_pop/wide'], -11),
 'card': (['swipe/glide', 'swipe/velvet'], -12), 'shelf': (['swipe/glide', 'swipe/velvet'], -13), 'tiles': (['drip/tiny'], -16),
 'bar': (['swish/zing', 'whoosh_fast/tight', 'swish/flick'], -13), 'bar2': (['whoosh_fast/crisp'], -12), 'fill': (['swish/cane'], -12),
 'buzz': (['glitch/mid', 'glitch/hit'], -10), 'tick2': (['hover_tick/ping', 'pro_tap/glass'], -13), 'step': (['knock/snap', 'knock/plastic'], -12),
 'draw': (['swish/stick'], -14), 'draw2': (['fit/whoosh.short/bamboo_swish'], -14), 'draw3': (['swish/cane'], -14), 'whoosh': (['whoosh_fast/sleeve'], -11),
 'avatar': (['notify/mid_wood', 'notify/mid_tine'], -12), 'door': (['knock/double'], -12), 'scan': (['glitch/chirp'], -15),
}
cnt = {}; LAD = ['C5', 'D5', 'E5', 'G5', 'A5', 'C6']
for t, k in EV:
    c = cnt.get(k, 0); cnt[k] = c + 1; pan = [-.2, .2, 0][c % 3]
    if k == 'clipin': continue  # clip start = section-like change: stay silent (Suraj, 20 Dec)
    if k in ROT:
        ids, g = ROT[k]; sid = ids[c % len(ids)]; kw = {'seed': c} if k in ('tiles',) else {}
        add(t + .02, sid, g, pan, **kw)
    elif k == 'eqpop': add(t, 'knock/plastic', -11, pan, pitch=['E4', 'G4', 'C5'][c % 3]); add(t + .05, 'ui_pop/boop', -15)
    elif k == 'stamp': add(t + .1, 'knock/desk', -6); add(t + .11, 'cut_hit/kick', -9)
    elif k == 'stamp2': add(t + .05, 'pro_pop/double', -8); add(t + .07, 'cut_hit/punch', -10)
    elif k == 'bigpop': add(t, 'pro_pop_in/deep', -8); add(t + .03, 'cut_hit/air', -12)
    elif k in ('paper', 'paper2'): add(t - .08, 'whoosh_fast/whip' if k == 'paper' else 'whoosh_fast/crisp', -12, pan); add(t + .3, 'swipe/paper', -13, seed=c + (7 if k == 'paper' else 19))
    elif k == 'page': add(t, 'swipe/paper', -15, pan=[-.4, -.2, 0, .2, .4][c % 5], seed=c + 40)
    elif k == 'tick': add(t, 'mallet/marimba', -13, pan, pitch=LAD[c % 6]); add(t + .02, 'ui_pop/step', -18)
    elif k == 'row': add(t, 'knock/wood', -13, pitch=['C4', 'E4', 'G4', 'A4'][c % 4])
    elif k == 'cellpop': add(t, 'drip/plink', -19, pan=-.3 + .15 * (c % 5), seed=c)
    elif k == 'success': add(t, ['pro_notify/ding_2045', 'pro_notify/ding_1822'][c % 2], -10); add(t + .06, 'mallet/up4', -14)
    elif k == 'trick': add(t + .03, 'pro_impact/short', -11); add(t + .06, 'pro_shimmer/m2', -16)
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
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', 'build/video_only.mp4', '-i', 'build/mix.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'medium', '-b:v', '10M', '-minrate', '8M', '-maxrate', '12M', '-bufsize', '20M', '-x264-params', 'nal-hrd=vbr',
                    '-pix_fmt', 'yuv420p', '-r', '30', '-c:a', 'aac', '-b:a', '256k', '-shortest', '-movflags', '+faststart', 'final/C12_Maths_80_Analysis.mp4'])
print('ok', cnt)

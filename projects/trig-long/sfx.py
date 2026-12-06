"""Sound for the Trig Tricks long video: chalk/pop/stamp SFX from cues.json + code-made lo-fi study bed, VO ducking, loudnorm, mux.
usage: python3 sfx.py   (needs build/video_only.mp4 for the mux step)"""
import sys, os, json, subprocess, numpy as np
from scipy.signal import butter, sosfilt
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'engine'))
from earshot_bank import bank
CU = json.load(open('cues.json')); TL = json.load(open('timeline.json')); END = TL['T']['end']
SR = 48000; n = int((END + 1) * SR); mix = np.zeros((n, 2)); R = np.random.default_rng(11)
def add(t, s, g=1.0, pan=0.0, buf=None):
    buf = mix if buf is None else buf
    i = max(0, int(t * SR)); s = np.asarray(s, float)
    if s.ndim == 2: s = s.mean(1)
    s = s[:max(0, n - i)]
    l, r = np.cos((pan + 1) * np.pi / 4) * 1.414, np.sin((pan + 1) * np.pi / 4) * 1.414
    buf[i:i + len(s), 0] += s * g * l; buf[i:i + len(s), 1] += s * g * r
bp = lambda x, lo, hi: sosfilt(butter(4, [lo, hi], 'band', fs=SR, output='sos'), x)
lp = lambda x, f: sosfilt(butter(4, f, 'low', fs=SR, output='sos'), x)
hp = lambda x, f: sosfilt(butter(2, f, 'high', fs=SR, output='sos'), x)
def chalk(d):
    d = max(0.08, min(d, 1.6)); m = int(d * SR); t = np.arange(m) / SR; x = bp(R.standard_normal(m), 1800, 7000)
    grit = (R.random(m) > 0.85) * R.random(m); x = x * (0.55 + 0.9 * grit); env = np.zeros(m); pos = 0
    while pos < m:
        L = int(R.uniform(0.06, 0.16) * SR); a = np.sin(np.linspace(0, np.pi, min(L, m - pos))) ** 0.6; env[pos:pos + len(a)] = a * R.uniform(0.6, 1); pos += L + int(R.uniform(0.0, 0.04) * SR)
    x = x * env; k = int(0.01 * SR); x[:k] += bp(R.standard_normal(k), 800, 4000) * np.hanning(k) * 2
    return x / (np.abs(x).max() + 1e-9) * np.minimum(1, t * 40) * np.minimum(1, (d - t) * 25)
def rub(d):
    m = int(d * SR); t = np.arange(m) / SR; x = lp(R.standard_normal(m), 1400) * (0.6 + 0.4 * np.abs(np.sin(2 * np.pi * 6 * t)))
    return x / (np.abs(x).max() + 1e-9) * np.sin(np.pi * t / d) ** 0.5
def buzz():
    m = int(0.4 * SR); t = np.arange(m) / SR; x = lp(np.sign(np.sin(2 * np.pi * 180 * t)) * 0.4 + np.sin(2 * np.pi * 360 * t) * 0.5, 1800)
    return x * np.minimum(1, t * 80) * np.minimum(1, (0.4 - t) * 30) * 0.7
E = CU['E']
# ---------- writes / strokes ----------
for e in E:
    k = e['kind']; t = e['t']; pan = (e['x'] - 960) / 1400
    if k == 'write': add(t, chalk(e['dur']), 0.09 if e['nohand'] else 0.24, pan)
    elif k == 'chip': add(t, bank('ui_pop/soft'), 0.30, pan)
    elif k == 'card': add(t - 0.04, bank('swish/soft'), 0.16, pan); add(t + 0.05, bank('pro_pop_in/round'), 0.26, pan)
    elif k == 'stamp':
        add(t, bank('impact/punch'), 0.42, pan * 0.5); add(t + 0.01, bank('cut_hit/sub'), 0.22)
        if any(w in e['txt'] for w in ('ANSWER', 'PROVED', '27', '34.6', '= 1')): add(t + 0.28, bank('pro_notify/ding_2045'), 0.22)
    if e.get('strike'): add(e['strike'], bank('swish/soft'), 0.25); add(e['strike'] + 0.05, buzz(), 0.12)
for s in CU['S']: add(s['t'], chalk(s['dur']), 0.22 if s['pen'] else 0.14)
# ---------- wipes, chapters, photos ----------
for w0, w1 in CU['WIPES']: add(w0, rub(w1 - w0), 0.22)
for c in CU['CH'][1:]:
    if c['k']: add(c['t'] - 0.25, bank('whoosh_fast/crisp'), 0.30); add(c['t'] + 0.05, bank('pro_shimmer/m2'), 0.16); add(c['t'] + 0.02, bank('cut_hit/sub'), 0.18)
add(CU['HPH'] - 0.3, bank('whoosh_fast/tight'), 0.32); add(CU['HPH'], bank('shutter/dslr'), 0.25)
add(CU['HD1'] - 0.45, bank('whoosh_fast/crisp'), 0.25)
notes = ['C5', 'D5', 'E5', 'G5', 'A5', 'C6']; ph = CU['PHS']
for i, (t, nm) in enumerate(ph[1:]): add(t, bank('mallet/marimba', pitch=notes[min(i, 5)]) if i >= 2 else bank('ui_pop/step'), 0.2 if i >= 2 else 0.28)
# trap cards: soft error buzz
for e in E:
    if e['kind'] == 'card' and e['txt'].startswith('#'): add(e['t'] + 0.12, buzz(), 0.10)
# ---------- lo-fi study bed ----------
def bed():
    bpm = 78; beat = 60 / bpm; bar = 4 * beat; N = int((END + 2) * SR); y = np.zeros(N)
    ch = [[57, 60, 64, 67], [53, 57, 60, 64], [48, 52, 55, 59], [55, 59, 62, 65]]  # Am7 Fmaj7 Cmaj7 G7
    f = lambda m: 440 * 2 ** ((m - 69) / 12)
    def ep(freq, d):  # soft electric piano
        m = int(d * SR); t = np.arange(m) / SR; env = np.exp(-t * 1.6) * np.minimum(1, t * 200)
        return (np.sin(2 * np.pi * freq * t) + 0.25 * np.sin(4 * np.pi * freq * t) * np.exp(-t * 4) + 0.08 * np.sin(6 * np.pi * freq * t) * np.exp(-t * 6)) * env
    def kick():
        m = int(0.35 * SR); t = np.arange(m) / SR; fr = 50 + 70 * np.exp(-t * 30); return np.sin(2 * np.pi * np.cumsum(fr) / SR) * np.exp(-t * 9)
    def hat(): m = int(0.06 * SR); return hp(R.standard_normal(m), 7000) * np.exp(-np.arange(m) / SR * 60)
    def put(t, s, g):
        i = int(t * SR); s = s[:max(0, N - i)]; y[i:i + len(s)] += s * g
    b = 0; t = 0.0
    while t < END + 1:
        c = ch[b % 4]
        for j, m in enumerate(c): put(t + j * 0.012, ep(f(m), bar * 1.05), 0.10)
        put(t, ep(f(c[0] - 12), bar), 0.12)
        put(t + 2.5 * beat, ep(f(c[2]), beat * 1.5), 0.05)
        for k in range(4):
            if k in (0, 2): put(t + k * beat, kick(), 0.35)
            put(t + k * beat + beat / 2 + 0.03 * (k % 2), hat(), 0.05)
        b += 1; t += bar
    y = lp(y, 3200); crack = (R.random(N) > 0.9993) * R.standard_normal(N) * 0.25; y += hp(crack, 1500) + lp(R.standard_normal(N), 900) * 0.004
    return y / (np.abs(y).max() + 1e-9)
music = bed()[:n]
os.makedirs('final/stems', exist_ok=True); L = int(END * SR)
sfx = mix[:L]
vo = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', 'vo/vo_full.wav', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32)[:L]
vo = np.pad(vo, (0, L - len(vo)))
e = np.convolve(np.abs(vo), np.ones(4800) / 4800, 'same'); act = np.clip(e / (np.percentile(e, 95) * 0.35 + 1e-9), 0, 1)
duckS = 1 - act * 0.35; duckM = 1 - act * 0.45
vrms = np.sqrt((vo[np.abs(vo) > 0.02] ** 2).mean()); mrms = np.sqrt((music[:L] ** 2).mean())
mus = music[:L] * (vrms / mrms) * 10 ** (-17 / 20) * duckM
fade = np.minimum(1, np.arange(L) / SR / 1.5) * np.minimum(1, (END - np.arange(L) / SR) / 2.5); mus = mus * fade
sfxd = sfx * duckS[:, None]
out = sfxd + vo[:, None] + mus[:, None]; g = .95 / (np.abs(out).max() + 1e-9)
w = lambda arr, ch, f: subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', str(ch), '-i', '-', f], input=arr.astype(np.float32).tobytes())
os.makedirs('build', exist_ok=True)
w(out * g, 2, 'build/mix_raw.wav'); w(vo * g, 1, 'final/stems/vo.wav'); w(sfxd * g, 2, 'final/stems/sfx.wav'); w(mus * g, 1, 'final/stems/music.wav')
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', 'build/mix_raw.wav', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', '48000', 'build/mix.wav'])
print('mix ok')
if os.path.exists('build/video_only.mp4') and '--mux' in sys.argv:
    name = 'final/Trig_Tricks_Class10.mp4'
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', 'build/video_only.mp4', '-i', 'build/mix.wav', '-map', '0:v', '-map', '1:a',
                    '-c:v', 'libx264', '-preset', 'slow', '-b:v', '10M', '-maxrate', '12M', '-bufsize', '16M', '-pix_fmt', 'yuv420p', '-r', '30',
                    '-c:a', 'aac', '-b:a', '256k', '-shortest', '-movflags', '+faststart', name])
    print('ok', name)

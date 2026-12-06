"""Sound for the Pythagoras bridge short: code-made playful music + SFX, silence before the final drop. Writes build/mix.wav; --mux muxes final."""
import sys, os, json, subprocess, numpy as np
from scipy.signal import butter, sosfilt
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'engine'))
from earshot_bank import bank
T = json.load(open('cues.json')); END = T['end']; SR = 48000; N = int((END + 1) * SR)
mix = np.zeros((N, 2)); mus = np.zeros(N); R = np.random.default_rng(5)
lp = lambda s, f: sosfilt(butter(4, f, 'low', fs=SR, output='sos'), s)
hp = lambda s, f: sosfilt(butter(2, f, 'high', fs=SR, output='sos'), s)
bp = lambda s, a, b: sosfilt(butter(3, [a, b], 'band', fs=SR, output='sos'), s)
def add(t, s, g=1.0, pan=0.0):
    i = max(0, int(t * SR)); s = np.asarray(s, float); s = s.mean(1) if s.ndim == 2 else s; s = s[:max(0, N - i)]
    mix[i:i + len(s), 0] += s * g * np.cos((pan + 1) * np.pi / 4) * 1.414; mix[i:i + len(s), 1] += s * g * np.sin((pan + 1) * np.pi / 4) * 1.414
def env(n, a=0.005, d=0.2):
    t = np.arange(n) / SR; return np.minimum(1, t / a) * np.exp(-t / d)
def creak(d=0.5):
    n = int(d * SR); t = np.arange(n) / SR; f = 180 + 90 * np.sin(2 * np.pi * 1.3 * t) + R.normal(0, 4, n)
    s = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * (R.random(n) > 0.35); s = bp(s, 300, 2400)
    return s / (np.abs(s).max() + 1e-9) * np.sin(np.pi * t / d) ** 0.7
def splash(d=1.4):
    n = int(d * SR); t = np.arange(n) / SR; s = lp(R.standard_normal(n), 3500) * np.exp(-t * 3.2) * np.minimum(1, t / 0.01)
    s += lp(R.standard_normal(n), 600) * np.exp(-t * 2) * 0.8
    for k in range(9): st = int((0.25 + k * 0.09) * SR); m = int(0.06 * SR); tt = np.arange(m) / SR; f = 500 + k * 70; s[st:st + m] += np.sin(2 * np.pi * (f + 2000 * tt) * tt) * np.exp(-tt * 40) * 0.25
    return s / np.abs(s).max()
def pencil(d):
    n = int(max(0.1, d) * SR); t = np.arange(n) / SR; s = bp(R.standard_normal(n), 2500, 7000) * (0.6 + 0.4 * np.sin(2 * np.pi * 9 * t) ** 2)
    return s / np.abs(s).max() * np.minimum(1, t * 30) * np.minimum(1, (d - t) * 20)
def tone(f, d, g=1, shape='sine'):
    n = int(d * SR); t = np.arange(n) / SR; s = np.sin(2 * np.pi * f * t) + 0.3 * np.sin(4 * np.pi * f * t)
    return s * env(n, 0.004, d / 3) * g
def honk():
    n = int(0.45 * SR); t = np.arange(n) / SR; s = (np.sign(np.sin(2 * np.pi * 420 * t)) + np.sign(np.sin(2 * np.pi * 530 * t))) * 0.5
    s = lp(s, 2500) * np.minimum(1, t / 0.01) * np.minimum(1, (0.45 - t) / 0.03); return s * 0.6
def engine(d, f0=55, f1=70):
    n = int(d * SR); t = np.arange(n) / SR; f = np.linspace(f0, f1, n); s = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * 0.5 + np.sin(2 * np.pi * np.cumsum(f * 2) / SR) * 0.3
    s = lp(s, 600); return s * np.minimum(1, t / 0.2) * np.minimum(1, (d - t) / 0.2)
def whistle(d):
    n = int(d * SR); t = np.arange(n) / SR; f = np.linspace(1400, 380, n); return np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.5 * np.minimum(1, t / 0.05) * np.minimum(1, (d - t) / 0.05)
def skid(d):
    n = int(d * SR); t = np.arange(n) / SR; s = bp(R.standard_normal(n), 1500, 4000) * (1 + 0.4 * np.sin(2 * np.pi * 30 * t)); return s / np.abs(s).max() * np.minimum(1, t / 0.03) * np.minimum(1, (d - t) / 0.1)
def rumble(d):
    n = int(d * SR); t = np.arange(n) / SR; return lp(R.standard_normal(n), 180) * 3 * np.sin(np.pi * t / d)
# ---------------- SFX ----------------
for ph, gb in ((T['d1'], 0.06), (T['d2'], 0.06), (T['d3'], 0.06)):
    for seg_ in ((ph[0], ph[1]), (ph[2], ph[3])):
        t = seg_[0]
        while t < seg_[1]: add(t, bank('ui_pop/step'), gb, 0); t += 0.24
    add(ph[0], bank('ui_pop/soft'), 0.25)
    add((ph[0] + ph[1]) / 2, creak(0.4), 0.08)
    add(ph[1] + 0.05, bank('mallet/marimba', pitch='E5'), 0.15)           # market "ding"
add(T['carIn'], bank('ui_pop/soft'), 0.25); add(T['carIn'] + 0.4, engine(T['snap'] - T['carIn'] - 0.4, 50, 42), 0.35); add(T['carIn'] + 0.7, honk(), 0.35)
for k in range(6): add(T['carRope'] + 0.2 + k * 0.42, creak(0.55), 0.22 + k * 0.03, 0.1)
add(T['snap'], bank('impact/punch'), 0.5); add(T['snap'] + 0.02, bank('whoosh_fast/crisp'), 0.3); add(T['snap'] + 0.1, whistle(0.75), 0.18)
add(T['splash1'], splash(1.6), 0.65); add(T['popUp'], bank('drip/rise') if False else tone(700, 0.25), 0.15); add(T['popUp'] + 0.95, bank('ui_pop/soft'), 0.2)
add(T['measure'], bank('whoosh_fast/crisp'), 0.25)
for i in range(13): add(T['measure'] + i * 0.07, tone(1800, 0.05), 0.05)
add(T['pillars'], rumble(0.9), 0.35); add(T['deck'], bank('whoosh_fast/tight'), 0.3); add(T['deck'] + 0.95, bank('cut_hit/sub'), 0.4); add(T['deck'] + 0.95, bank('knock/desk') if False else tone(160, 0.3), 0.3)
add(T['carWet'], engine(T['carStop'] - T['carWet'], 50, 48), 0.28); add(T['carStop'] - 0.15, skid(0.3), 0.1); add(T['huh'], bank('ui_pop/soft'), 0.3)
add(T['exitCar'], bank('ui_pop/step'), 0.2)
for t0, p in ((T['pinA'], 'C5'), (T['pinB'], 'E5'), (T['pinC'], 'G5')): add(t0, bank('mallet/marimba', pitch=p), 0.28)
add(T['runAB'][0], pencil(T['runAB'][1] - T['runAB'][0]), 0.18); add(T['riseBC'][0], pencil(T['riseBC'][1] - T['riseBC'][0]), 0.18); add(T['hyp'][0], pencil(T['hyp'][1] - T['hyp'][0]), 0.18)
add(T['runAB'][1] + 0.1, bank('ui_pop/soft'), 0.2); add(T['riseBC'][1] + 0.1, bank('ui_pop/soft'), 0.2)
add(T['rightAngle'], tone(2200, 0.12), 0.18); add(T['rightAngle'] + 0.02, bank('ui_pop/step'), 0.25)
add(T['qmark'], bank('ui_pop/soft'), 0.25)
for k, t0 in enumerate((T['eq1'], T['eq2'], T['eq3'])): add(t0, bank('mallet/marimba', pitch=['C5', 'D5', 'E5'][k]), 0.22)
add(T['eq4'], bank('pro_notify/ding_2045'), 0.3); add(T['eq4'] + 0.4, bank('pro_pop/thup'), 0.25)
add(T['ramp'], bank('pro_shimmer/m2'), 0.3); add(T['ramp'] + 0.85, bank('cut_hit/sub'), 0.35); add(T['cheer'], bank('pro_pop/thup'), 0.2)
add(T['hopIn'], bank('ui_pop/step'), 0.2); add(T['backUp'][0], engine(T['edge'] - T['backUp'][0], 50, 72), 0.3)
add(T['climb'][1] - 0.1, bank('pro_notify/ding_2296'), 0.3)
for i in range(10): add(T['climb'][1] + i * 0.05, bank('ui_pop/soft'), 0.06, (i % 2) * 0.6 - 0.3)
add(T['brake'], skid(T['edge'] - T['brake'] + 0.1), 0.25)
add(T['fall'][0], whistle(T['fall'][1] - T['fall'][0] + 0.1), 0.2); add(T['fall'][1], bank('impact/punch'), 0.4)
add(T['splash2'], splash(1.8), 0.75)
add(T['ending'], tone(700, 0.25), 0.15); add(T['ending'] + 0.2, bank('ui_pop/soft'), 0.2); add(T['ending'] + 0.8, bank('ui_pop/soft'), 0.2); add(T['ending'] + 1.4, bank('ui_pop/soft'), 0.2)
add(T['endQ'], bank('mallet/marimba', pitch='G5'), 0.25)
for k in range(3): add(T['think'][0] + k * (T['think'][1] - T['think'][0]) / 3, tone(880, 0.12), 0.15)
for k, t0 in enumerate((T['eq5'], T['eq6'])): add(t0, bank('mallet/marimba', pitch=['C5', 'E5'][k]), 0.22)
add(T['eq7'], bank('pro_notify/ding_2045'), 0.3); add(T['eq7'] + 0.4, bank('pro_pop/thup'), 0.25)
add(T['ramp2'], bank('pro_shimmer/m2'), 0.3); add(T['ramp2'] + 0.85, bank('cut_hit/sub'), 0.35)
add(T['nextDay'], bank('ui_pop/soft'), 0.25); add(T['nextDay'] + 0.2, engine(T['j4'][1] - T['nextDay'] - 0.2, 50, 75), 0.3)
add(T['j4'][1] - 0.2, skid(0.3), 0.08); add(T['outCar'], bank('ui_pop/step'), 0.2)
add(T['finale'], bank('pro_notify/ding_2296'), 0.3)
for i in range(12): add(T['finale'] + i * 0.05, bank('ui_pop/soft'), 0.06, (i % 2) * 0.6 - 0.3)
# ---------------- playful music (C major, 112 bpm) ----------------
bpm = 112; beat = 60 / bpm; f = lambda m: 440 * 2 ** ((m - 69) / 12)
prog = [[60, 64, 67], [55, 59, 62], [57, 60, 64], [53, 57, 60]]
mel = [72, 74, 76, 79, 76, 74, 72, 67, 69, 72, 74, 76, 74, 72, 71, 67]
def pluck(freq, d, g):
    n = int(d * SR); t = np.arange(n) / SR; return (np.sin(2 * np.pi * freq * t) + 0.4 * np.sin(4 * np.pi * freq * t) + 0.15 * np.sin(6 * np.pi * freq * t)) * np.exp(-t * 7) * np.minimum(1, t / 0.003) * g
def kick():
    n = int(0.25 * SR); t = np.arange(n) / SR; return np.sin(2 * np.pi * np.cumsum(55 + 90 * np.exp(-t * 35)) / SR) * np.exp(-t * 12)
def put(t, s, g):
    i = int(t * SR); s = s[:max(0, N - i)]; mus[i:i + len(s)] += s * g
def section(t0, t1, mel_on=True):
    t, b = t0, 0
    while t < t1:
        ch = prog[(b // 4) % 4]
        put(t, pluck(f(ch[0] - 12), beat * 1.2, 0.5), 1); put(t, kick(), 0.45 if b % 2 == 0 else 0.2)
        put(t + beat / 2, pluck(f(ch[1]), beat, 0.22), 1); put(t + beat / 2, pluck(f(ch[2]), beat, 0.18), 1)
        if mel_on: put(t, pluck(f(mel[b % 16]), beat * 0.9, 0.28), 1)
        put(t + beat * 0.5, hp(R.standard_normal(int(0.04 * SR)), 6000) * np.exp(-np.arange(int(0.04 * SR)) / SR * 80), 0.05)
        t += beat; b += 1
section(T['hook'], T['snap'] - 0.1)                  # walk + car (music stops at the snap)
section(T['buildCam'], T['eq1'], mel_on=False)       # building: lighter
section(T['eq1'], T['musicCut'])                     # maths + climb: full
# tiny ending sting after the final splash
for k, m in enumerate([67, 72, 76]): put(T['endQ'] - 0.3 + k * 0.12, pluck(f(m), 0.6, 0.35), 1)
section(T['eq5'], T['nextDay'], mel_on=False)
section(T['nextDay'], T['loop'][0])
for k, m in enumerate([72, 76, 79, 84]): put(T['finale'] + k * 0.1, pluck(f(m), 0.7, 0.35), 1)
fade = np.ones(N); i0 = int(T['musicCut'] * SR); fade[i0:i0 + 2400] = np.linspace(1, 0, 2400)
mus = lp(mus, 5000) * np.where(np.arange(N) < i0 + 2400, fade, np.where(np.arange(N) > (T['endQ'] - 0.4) * SR, 1, 0))
mus *= np.minimum(1, (T['loop'][0] + 0.3 - np.arange(N) / SR) / 1.5).clip(0)
# loop rewind: tape-rewind chatter that speeds up, then cuts to silence on the seam
def rewind(d):
    n = int(d * SR); t = np.arange(n) / SR; fr = 6 + 40 * (t / d) ** 1.5
    s = bp(R.standard_normal(n), 900, 5000) * (0.55 + 0.45 * np.sign(np.sin(2 * np.pi * np.cumsum(fr) / SR)))
    return s / np.abs(s).max() * np.minimum(1, t / 0.05) * np.minimum(1, (d - t) / 0.12)
add(T['loop'][0], rewind(T['loop'][1] - T['loop'][0] - 0.15), 0.22); add(T['loop'][0], bank('whoosh_fast/crisp'), 0.25)
# ---------------- mix ----------------
sfx_r = np.sqrt((mix ** 2).mean()); m_r = np.sqrt((mus ** 2).mean())
out = mix + (mus * (sfx_r / m_r) * 0.9)[:, None]
out = out[:int(END * SR)]; out /= np.abs(out).max() / 0.95
os.makedirs('build', exist_ok=True)
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', 'build/mix_raw.wav'], input=out.astype(np.float32).tobytes())
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', 'build/mix_raw.wav', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', '48000', 'build/mix.wav'])
print('mix ok')
if '--mux' in sys.argv:
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', 'build/video_only.mp4', '-i', 'build/mix.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'slow',
                    '-b:v', '10M', '-maxrate', '12M', '-bufsize', '16M', '-pix_fmt', 'yuv420p', '-r', '30', '-c:a', 'aac', '-b:a', '256k', '-shortest', '-movflags', '+faststart', 'final/Pythagoras_Bridge.mp4'])
    print('ok final/Pythagoras_Bridge.mp4')

"""Insert a 3 s pause before the cue word for 'pause & try' questions. Originals kept in scenes/raw/."""
import json, os, shutil, numpy as np, soundfile as sf
T = {'q4': ('zeroes', 2), 'q13': ('ab', 1), 'q15': ('hour', 2), 'q19': ('leap', 1), 'q23': ('centre', 2), 'q30': ('radius', 1)}
os.makedirs('scenes/raw', exist_ok=True); D = 3.0
for q, (w, n) in T.items():
    if not os.path.exists(f'scenes/{q}.json'): continue
    for ext in ('json', 'wav'):
        if not os.path.exists(f'scenes/raw/{q}.{ext}'): shutil.copy(f'scenes/{q}.{ext}', f'scenes/raw/{q}.{ext}')
    d = json.load(open(f'scenes/raw/{q}.json')); a, sr = sf.read(f'scenes/raw/{q}.wav', dtype='float32')
    k = 0; t = None
    for x in d['words']:
        if x['w'] == w:
            k += 1
            if k == n: t = round(x['s'] - .12, 2); break
    assert t is not None, (q, w, n)
    for x in d['words']:
        if x['s'] >= t: x['s'] = round(x['s'] + D, 2); x['e'] = round(x['e'] + D, 2)
    d['end'] = round(d['end'] + D, 2); d['timer'] = t
    i = int(t * sr); a = np.concatenate([a[:i], np.zeros(int(D * sr), np.float32), a[i:]])
    json.dump(d, open(f'scenes/{q}.json', 'w')); sf.write(f'scenes/{q}.wav', a, sr); print(q, t, d['end'])

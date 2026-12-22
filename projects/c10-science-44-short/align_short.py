import json, re, subprocess, numpy as np, soundfile as sf
from ctc_forced_aligner import AlignmentSingleton, generate_emissions, preprocess_text, get_alignments, get_spans, postprocess_results
A = AlignmentSingleton(); model, tok = A.alignment_model, A.alignment_tokenizer
SR = 48000; LEAD = .15; TAIL = .7
clean = lambda s: re.sub(r'\s+', ' ', re.sub(r"[^A-Za-z0-9' ]", ' ', s)).strip()
from vo_text import SEGS
TX = {k: re.sub('twenty-six','twenty six',v[1] if isinstance(v, tuple) else v) for k, v in SEGS.items()}
SP = 1.1
def squeeze(x, mx=.2):  # shorten long pauses
    h = 480; e = np.array([np.sqrt((x[i:i+h]**2).mean()) for i in range(0, len(x), h)]); q = e < 10**(-42/20); out = []; i = 0
    while i < len(e):
        j = i
        while j < len(e) and q[j] == q[i]: j += 1
        s = x[i*h:j*h]
        if q[i] and len(s) > mx*SR: k = int(mx*SR/2); s = np.concatenate([s[:k], s[-k:]])
        out.append(s); i = j
    y = np.concatenate(out); nz = np.where(np.abs(y) > .01)[0]; return y[max(0, nz[0]-480):nz[-1]+1800]
def load(f):
    r = lambda i, af, sr, inp=None: np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error'] + i + ['-af', af, '-ac', '1', '-ar', str(sr), '-f', 'f32le', '-'], input=inp, capture_output=True).stdout, np.float32).copy()
    y = squeeze(r(['-i', f'vo/{f}.mp3'], 'anull', SR)); y = y / np.abs(y).max() * .89
    P = ['-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-']
    y = r(P, f'atempo={SP}', SR, y.tobytes()); return y, r(P, 'anull', 16000, y.tobytes())
def align(y16, text):
    em, st = generate_emissions(model, y16, batch_size=1); ts, tx = preprocess_text(clean(text), romanize=True, language='eng'); sg, sc, bl = get_alignments(em, ts, tok); sp = get_spans(ts, sg, bl)
    return [{'w': w['text'].lower(), 's': w['start'], 'e': w['end']} for w in postprocess_results(tx, sp, st, sc)]
D = {}
for k in TX: y, y16 = load(k); D[k] = (y, align(y16, TX[k])); print(k, len(y)/SR, flush=True)
def write(name, ks):
    aud = [np.zeros(int(LEAD*SR), np.float32)]; words = []; t = LEAD
    for k in ks:
        y, ws = D[k]; aud += [y, np.zeros(int(.14*SR), np.float32)]; words += [{'p': k[0], 'w': x['w'], 's': round(t+x['s'], 3), 'e': round(t+x['e'], 3)} for x in ws]; t += len(y)/SR + .14
    aud.append(np.zeros(int(TAIL*SR)+SR//10, np.float32)); sf.write(f'scenes/{name}.wav', np.concatenate(aud), SR)
    json.dump({'end': round(t+TAIL, 2), 'words': words}, open(f'scenes/{name}.json', 'w')); print(name, round(t+TAIL, 2))
write('ig', ['main', 'ig']); write('yt', ['main', 'yt'])

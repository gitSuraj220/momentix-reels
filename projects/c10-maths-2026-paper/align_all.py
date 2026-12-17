"""Trim + speed each voice file, align words, cut into scenes.
Writes scenes/<id>.json {end, words[{w,s,e}]} and scenes/<id>.wav (48k mono, voice placed at LEAD)."""
import json, re, os, subprocess, numpy as np, soundfile as sf
from ctc_forced_aligner import AlignmentSingleton, generate_emissions, preprocess_text, get_alignments, get_spans, postprocess_results
from vo_text import SEGS
os.makedirs('scenes', exist_ok=True); os.makedirs('build/vo', exist_ok=True)
A = AlignmentSingleton(); model, tok = A.alignment_model, A.alignment_tokenizer
SR = 48000; LEAD = 0.35; TAIL = 0.8
clean = lambda s: re.sub(r'\s+', ' ', re.sub(r"[^A-Za-z0-9' ]", ' ', s)).strip()
TEMPO = {'hook': 1.06}
FILES = {'hook': 'hook', 'structure': 'structure', 'pitch': 'pitch', 'secA': 'secA', 'secB': 'secB', 'secC': 'secC', 'secD': 'secD', 'secE': 'secE', 'q37': 'q37'}
def load(f, tempo):
    af = f'silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,atempo={tempo}'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'vo/{f}.mp3', '-af', af, '-ac', '1', '-ar', str(SR), f'build/vo/{f}.wav'])
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'build/vo/{f}.wav', '-ar', '16000', f'build/vo/{f}_16k.wav'])
    return sf.read(f'build/vo/{f}.wav', dtype='float32')[0], sf.read(f'build/vo/{f}_16k.wav', dtype='float32')[0]
import sys
ONLY = sys.argv[1:]
for key, f in FILES.items():
    if ONLY and key not in ONLY: continue
    voice, text = SEGS[key]
    if key == 'secE': text = text + '\n#OUTRO ' + SEGS['outro'][1]
    full, y16 = load(f, TEMPO.get(key, 1.08))
    # chunks
    parts = re.split(r'#(Q\d+|DONE|OUTRO)\s', text)
    chunks = [] if parts[0].strip() == '' else [(key, parts[0])]
    if parts[0].strip() == '': parts = parts[1:]
    else: parts = parts[1:]
    for i in range(0, len(parts), 2):
        tag = parts[i]; name = tag.lower() if tag.startswith('Q') else (f'{key}_done' if tag == 'DONE' else 'outro')
        chunks.append((name, parts[i + 1]))
    alltxt = ' '.join(clean(c[1]) for c in chunks)
    em, stride = generate_emissions(model, y16, batch_size=1)
    ts, tx = preprocess_text(alltxt, romanize=True, language='eng'); sg, sc, blank = get_alignments(em, ts, tok); sp = get_spans(ts, sg, blank)
    WS = [{'w': w['text'].lower(), 's': w['start'], 'e': w['end']} for w in postprocess_results(tx, sp, stride, sc)]
    k = 0; out = []
    for ci, (name, ctext) in enumerate(chunks):
        n = len(clean(ctext).split()); ws = WS[k:k + n]; k += n
        t0 = max(0, ws[0]['s'] - .06); t1 = ws[-1]['e'] + .12
        if ci + 1 < len(chunks): t1 = min(t1, WS[k]['s'] - .02)
        seg = full[int(t0 * SR):int(t1 * SR)]
        end = round(LEAD + (t1 - t0) + TAIL, 2)
        a = np.zeros(int(end * SR) + SR // 10, np.float32); a[int(LEAD * SR):int(LEAD * SR) + len(seg)] = seg
        sf.write(f'scenes/{name}.wav', a, SR)
        json.dump({'end': end, 'words': [{'w': x['w'], 's': round(LEAD + x['s'] - t0, 2), 'e': round(LEAD + x['e'] - t0, 2)} for x in ws]}, open(f'scenes/{name}.json', 'w'))
        out.append((name, end))
    assert k == len(WS), (key, k, len(WS))
    print(key, ' '.join(f'{n}:{e}' for n, e in out), flush=True)

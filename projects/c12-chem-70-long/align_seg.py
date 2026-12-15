"""Force-align each VO segment separately (memory-safe) -> words.json (global times)."""
import json, re, subprocess, numpy as np, soundfile as sf
from ctc_forced_aligner import AlignmentSingleton, generate_emissions, preprocess_text, get_alignments, get_spans, postprocess_results
from segs import SEGS
ones='zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split()
tens='_ _ twenty thirty forty fifty sixty seventy eighty ninety'.split()
def n2w(n):
    n=int(n)
    if n<20: return ones[n]
    if n<100: return tens[n//10]+('' if n%10==0 else ' '+ones[n%10])
    if n==100: return 'hundred'
    if 2010<=n<2100: return 'twenty '+n2w(n-2000)
    return str(n)
A = AlignmentSingleton(); model, tok = A.alignment_model, A.alignment_tokenizer
full, sr = sf.read('vo/vo_full.wav', dtype='float32'); assert sr == 48000
segs = json.load(open('vo/segs.json')); T = {s: t for s, _, t in SEGS}; W = []
for s in segs:
    y = full[int(s['s']*sr):int(s['e']*sr)+2400]
    y16 = np.interp(np.arange(0, len(y), 3), np.arange(len(y)), y).astype(np.float32)
    em, stride = generate_emissions(model, y16, batch_size=1)
    txt = re.sub(r'\d+', lambda m: n2w(m.group()), T[s['id']])
    clean = re.sub(r'\s+', ' ', re.sub(r"[^A-Za-z0-9' ]", ' ', txt)).strip()
    ts, tx = preprocess_text(clean, romanize=True, language='eng')
    sg, sc, blank = get_alignments(em, ts, tok); sp = get_spans(ts, sg, blank)
    for w in postprocess_results(tx, sp, stride, sc):
        W.append({'w': w['text'].lower(), 's': round(s['s']+w['start'], 2), 'e': round(s['s']+w['end'], 2), 'seg': s['id']})
    print(s['id'], len(W), flush=True)
json.dump(W, open('words.json', 'w')); print('done', len(W))

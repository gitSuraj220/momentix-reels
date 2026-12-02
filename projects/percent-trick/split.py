"""Force-align each take with its lines, cut every line, assemble dialogue in order -> vo/comb.wav + vo_text.txt + vo/order.json"""
import json, re, subprocess, numpy as np, sys
from ctc_forced_aligner import AlignmentSingleton, load_audio, generate_emissions, preprocess_text, get_alignments, get_spans, postprocess_results
SR = 48000; Lj = json.load(open('lines.json')); TAKE = {'G': sys.argv[1], 'M': sys.argv[2]}
CH = 'highpass=f=80,equalizer=f=250:t=q:w=1:g=-2.5,equalizer=f=3000:t=q:w=1.2:g=4,highshelf=f=7000:g=2,acompressor=threshold=-24dB:ratio=4:attack=4:release=70:makeup=3'
A = AlignmentSingleton(); model, tok = A.alignment_model, A.alignment_tokenizer
clean = lambda s: re.sub(r'\s+', ' ', re.sub(r"[^A-Za-z0-9' ]", ' ', s)).strip()
def load(f, af=None):
    cmd = ['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', str(SR)] + (['-af', af] if af else []) + ['-f', 'f32le', '-']
    return np.frombuffer(subprocess.run(cmd, capture_output=True).stdout, np.float32).copy()
segs = {}
for sp in ('G', 'M'):
    f = f'vo/{TAKE[sp]}.mp3'; x = load(f, CH if sp == 'G' else None)
    v = x[np.abs(x) > 0.02]; x = x / np.sqrt((v ** 2).mean()) * 0.1
    a = load_audio(f); em, stride = generate_emissions(model, a, batch_size=4)
    lines = Lj[sp]; txt = ' '.join(clean(l) for l in lines)
    ts, tx = preprocess_text(txt, romanize=True, language='eng'); seg, sc, blank = get_alignments(em, ts, tok)
    W = postprocess_results(tx, get_spans(ts, seg, blank), stride, sc); k = 0
    for i, l in enumerate(lines):
        n = len(clean(l).split()); s, e = W[k]['start'], W[k + n - 1]['end']; k += n
        segs[f'{sp}{i}'] = x[max(0, int((s - 0.06) * SR)):int((e + 0.12) * SR)]
    assert k == len(W), (sp, k, len(W))
out = []; text = []
for key in Lj['order']:
    out += [segs[key], np.zeros(int(0.16 * SR), np.float32)]; text.append(Lj[key[0]][int(key[1:])])
y = np.concatenate(out).astype(np.float32)
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', 'vo/comb.wav'], input=y.tobytes())
open('vo_text.txt', 'w').write(' '.join(text)); json.dump({'takes': TAKE, 'order': Lj['order']}, open('vo/order.json', 'w')); print('comb', round(len(y) / SR, 2))

import json, re, sys, numpy as np
from ctc_forced_aligner import AlignmentSingleton, load_audio, generate_emissions, preprocess_text, get_alignments, get_spans, postprocess_results
sp = sys.argv[1]; Lj = json.load(open('lines.json'))
clean = lambda s: re.sub(r'\s+', ' ', re.sub(r"[^A-Za-z0-9' ]", ' ', s)).strip()
A = AlignmentSingleton(); model, tok = A.alignment_model, A.alignment_tokenizer
a = load_audio(f'vo/{sp}.mp3'); print('audio', len(a)/16000, flush=True)
em, stride = generate_emissions(model, a, batch_size=1); print('em', em.shape, flush=True)
ts, tx = preprocess_text(' '.join(clean(l) for l in Lj[sp]), romanize=True, language='eng'); print('tok', len(ts), flush=True)
seg, sc, blank = get_alignments(em, ts, tok); print('aligned', flush=True)
W = [{'w':w['text'].lower(),'s':round(w['start'],2),'e':round(w['end'],2)} for w in postprocess_results(tx, get_spans(ts, seg, blank), stride, sc)]
json.dump(W, open(f'vo/{sp}_ctc.json','w')); print(len(W))

import json, re, sys
from ctc_forced_aligner import AlignmentSingleton, load_audio, generate_emissions, preprocess_text, get_alignments, get_spans, postprocess_results
take = sys.argv[1]; Lj = json.load(open('lines.json'))
clean = lambda s: re.sub(r'\s+', ' ', re.sub(r"[^A-Za-z0-9' ]", ' ', s)).strip()
lines = open(f'vo/{take}.txt').read().strip().split('\n')
A = AlignmentSingleton(); model, tok = A.alignment_model, A.alignment_tokenizer
a = load_audio(f'vo/{take}.mp3'); em, stride = generate_emissions(model, a, batch_size=1)
ts, tx = preprocess_text(' '.join(clean(l) for l in lines), romanize=True, language='eng')
seg, sc, blank = get_alignments(em, ts, tok)
W = [{'w':w['text'].lower(),'s':round(w['start'],2),'e':round(w['end'],2)} for w in postprocess_results(tx, get_spans(ts, seg, blank), stride, sc)]
json.dump(W, open(f'vo/{take}_ctc.json','w')); print(take, len(W))

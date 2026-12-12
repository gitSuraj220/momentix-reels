"""Force-align the spoken text to vo/vo_full.wav (MMS CTC) -> words.json"""
import json, re
from ctc_forced_aligner import AlignmentSingleton, load_audio, generate_emissions, preprocess_text, get_alignments, get_spans, postprocess_results
TXT = open('vo_text.txt').read()
A = AlignmentSingleton(); model, tok = A.alignment_model, A.alignment_tokenizer
a = load_audio('vo/vo_full.wav'); em, stride = generate_emissions(model, a, batch_size=4)
clean = re.sub(r'\s+', ' ', re.sub(r"[^A-Za-z0-9' ]", ' ', TXT)).strip()
ts, tx = preprocess_text(clean, romanize=True, language='eng')
seg, sc, blank = get_alignments(em, ts, tok); sp = get_spans(ts, seg, blank)
W = [{'w': w['text'].lower(), 's': round(w['start'], 2), 'e': round(w['end'], 2)} for w in postprocess_results(tx, sp, stride, sc)]
json.dump(W, open('words.json', 'w')); print(len(W)); print(' '.join(f"{w['w']}@{w['s']}" for w in W))

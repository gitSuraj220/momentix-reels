import json, re, numpy as np, soundfile as sf, subprocess
from ctc_forced_aligner import AlignmentSingleton, generate_emissions, preprocess_text, get_alignments, get_spans, postprocess_results
TXT = "Question one. Nine sixty aur four thirty two ka HCF. Prime factorisation karo. Four thirty two equals two power four into three cube. Nine sixty equals two power six into three into five. Ab common factors lo chhoti power ke saath two power four into three equals forty eight. Answer option A."
LEAD = 0.5
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'vo/q1_16k.wav', '-af', f'adelay={int(LEAD*1000)},apad=pad_dur=4.5', '-ar', '48000', 'vo/q1_full.wav'])
y, sr = sf.read('vo/q1_16k.wav', dtype='float32')
A = AlignmentSingleton(); model, tok = A.alignment_model, A.alignment_tokenizer
em, stride = generate_emissions(model, y, batch_size=1)
clean = re.sub(r'\s+', ' ', re.sub(r"[^A-Za-z0-9' ]", ' ', TXT)).strip()
ts, tx = preprocess_text(clean, romanize=True, language='eng'); sg, sc, blank = get_alignments(em, ts, tok); sp = get_spans(ts, sg, blank)
W = [{'w': w['text'].lower(), 's': round(LEAD + w['start'], 2), 'e': round(LEAD + w['end'], 2)} for w in postprocess_results(tx, sp, stride, sc)]
json.dump(W, open('q1/words.json', 'w')); print(' '.join(f"{w['w']}@{w['s']}" for w in W))

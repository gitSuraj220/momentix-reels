import json, re, subprocess, numpy as np, soundfile as sf
from ctc_forced_aligner import AlignmentSingleton, generate_emissions, preprocess_text, get_alignments, get_spans, postprocess_results
A = AlignmentSingleton(); model, tok = A.alignment_model, A.alignment_tokenizer
SR = 48000; LEAD = .3; TAIL = .7
clean = lambda s: re.sub(r'\s+', ' ', re.sub(r"[^A-Za-z0-9' ]", ' ', s)).strip()
MAIN = """Yeh potato wala question CBSE Board twenty twenty six mein aaya tha. Kya tum solve kar paoge? Ek bucket hai. Bucket se five metre door pehla potato, phir har three metre pe ek potato. Total ten potato. Har potato uthake bucket mein daalna hai. Toh total kitna daudna padega? Pehla potato: five jaana, five aana, ten metre. Doosra eight metre door, toh sixteen metre. Har baar six metre zyada. Jab har baar same number badhe, use kehte hain AP, Arithmetic Progression. Yahan d equals six. Aakhri potato ke liye sixty four metre. AP ka sum formula: n by two into, pehla plus aakhri. Toh ten by two into, ten plus sixty four. Five into seventy four, teen sau sattar metre. Answer: teen sau sattar metre. Poora twenty twenty six ka maths paper solved dekhna hai, proper solution ke saath? Comment karo MATHS."""
YT = "Poora twenty twenty six ka maths paper solved dekhna hai, proper solution ke saath? Neeche related video pe click karo."
def load(f):
    af = 'silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,atempo=1.08'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'vo/{f}.mp3', '-af', af, '-ac', '1', '-ar', str(SR), f'build/{f}.wav'])
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'build/{f}.wav', '-ar', '16000', f'build/{f}_16k.wav'])
    return sf.read(f'build/{f}.wav', dtype='float32')[0], sf.read(f'build/{f}_16k.wav', dtype='float32')[0]
def align(y16, text):
    em, st = generate_emissions(model, y16, batch_size=1); ts, tx = preprocess_text(clean(text), romanize=True, language='eng'); sg, sc, bl = get_alignments(em, ts, tok); sp = get_spans(ts, sg, bl)
    return [{'w': w['text'].lower(), 's': w['start'], 'e': w['end']} for w in postprocess_results(tx, sp, st, sc)]
m, m16 = load('main'); WM = align(m16, MAIN)
y, y16 = load('yt_end'); WY = align(y16, YT)
k = [i for i, w in enumerate(WM) if w['w'] == 'poora'][0]
def write(name, segs):
    aud = [np.zeros(int(LEAD * SR), np.float32)]; words = []; t = LEAD
    for a, ws, t0, t1 in segs:
        aud.append(a[int(t0 * SR):int(t1 * SR)]); words += [{'w': x['w'], 's': round(t + x['s'] - t0, 2), 'e': round(t + x['e'] - t0, 2)} for x in ws]; t += t1 - t0
    aud.append(np.zeros(int(TAIL * SR) + SR // 10, np.float32)); sf.write(f'scenes/{name}.wav', np.concatenate(aud), SR)
    json.dump({'end': round(t + TAIL, 2), 'words': words}, open(f'scenes/{name}.json', 'w')); print(name, round(t + TAIL, 2))
write('ig', [(m, WM, 0, WM[-1]['e'] + .1)])
cut = WM[k]['s'] - .05
write('yt', [(m, WM[:k], 0, cut), (y, WY, max(0, WY[0]['s'] - .05), WY[-1]['e'] + .1)])

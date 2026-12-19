import json, re, subprocess, numpy as np, soundfile as sf
from ctc_forced_aligner import AlignmentSingleton, generate_emissions, preprocess_text, get_alignments, get_spans, postprocess_results
A = AlignmentSingleton(); model, tok = A.alignment_model, A.alignment_tokenizer
SR = 48000; LEAD = .3; TAIL = .7
clean = lambda s: re.sub(r'\s+', ' ', re.sub(r"[^A-Za-z0-9' ]", ' ', s)).strip()
MAIN = """Class ten walo, ye five diagrams kisi bhi haal mein skip mat karna. Board mein baar baar aate hain, aur last wala? Sabse important. Number five: Neuron. Dendrite, cell body, axon aur nerve ending. Ye four labels? Non-negotiable. Number four: Ray diagram. Convex lens ho ya concave mirror, minimum two rays, aur har ray pe arrow. Arrow bhool gaye? Mark gaya, no cap. Number three: Human eye. Cornea, iris, pupil, lens, retina aur optic nerve. Myopia aur hypermetropia ke diagrams bhi isi se bante hain, toh ek baar mein three kaam. Number two: Nephron. Bowman's capsule, glomerulus, tubule aur collecting duct. Four labels, two marks. Simple maths. Aur number one: Human heart. Four chambers aur double circulation. Right side mein bina oxygen wala khoon, left side mein oxygen wala. Flow arrows se dikhao, examiner impressed. All five diagrams, step by step, Class ten Science Pack mein hain. Comment karo SCIENCE."""
YT = "Save kar lo, revision mein kaam aayega. Poora Class ten paper solved video, related video mein hai."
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
k = [i for i, w in enumerate(WM) if w['w'] == 'all'][0]
def write(name, segs):
    aud = [np.zeros(int(LEAD * SR), np.float32)]; words = []; t = LEAD
    for a, ws, t0, t1 in segs:
        aud.append(a[int(t0 * SR):int(t1 * SR)]); words += [{'w': x['w'], 's': round(t + x['s'] - t0, 2), 'e': round(t + x['e'] - t0, 2)} for x in ws]; t += t1 - t0
    aud.append(np.zeros(int(TAIL * SR) + SR // 10, np.float32)); sf.write(f'scenes/{name}.wav', np.concatenate(aud), SR)
    json.dump({'end': round(t + TAIL, 2), 'words': words}, open(f'scenes/{name}.json', 'w')); print(name, round(t + TAIL, 2))
write('ig', [(m, WM, 0, WM[-1]['e'] + .1)])
cut = WM[k]['s'] - .05
write('yt', [(m, WM[:k], 0, cut), (y, WY, max(0, WY[0]['s'] - .05), WY[-1]['e'] + .1)])

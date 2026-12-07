"""Cut per-line clips from the takes (gap-squeezed, sped), assemble vo/vo_full.wav with chapter pauses, write words.json + vo/marks.json"""
import json, re, subprocess, numpy as np
from ctc_forced_aligner import AlignmentSingleton, generate_emissions, preprocess_text, get_alignments, get_spans, postprocess_results
SR = 48000; SPEED = 1.07; MAXGAP = 0.26; Lj = json.load(open('lines.json'))
clean = lambda s: re.sub(r'\s+', ' ', re.sub(r"[^A-Za-z0-9' ]", ' ', s)).strip()
def load(f, sr):
    return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
def align(a16, text):
    em, stride = generate_emissions(model, a16, batch_size=2)
    ts, tx = preprocess_text(text, romanize=True, language='eng'); seg, sc, blank = get_alignments(em, ts, tok)
    return [{'w':w['text'].lower(),'s':w['start'],'e':w['end']} for w in postprocess_results(tx, get_spans(ts, seg, blank), stride, sc)]
def squeeze(x):
    hop = 480; e = np.array([np.sqrt((x[i:i+hop]**2).mean()) for i in range(0,len(x),hop)]); q = e < 10**(-42/20); out=[]; i=0; cuts=[]; n=0
    while i < len(e):
        j = i
        while j < len(e) and q[j] == q[i]: j += 1
        s = x[i*hop:j*hop]
        if q[i] and (j-i)*hop/SR > MAXGAP: k = int(MAXGAP*SR/2); cuts.append(((i*hop+k)/SR, (len(s)-2*k)/SR)); s = np.concatenate([s[:k], s[-k:]])
        out.append(s); i = j
    def tmap(tt):   # original clip time -> squeezed time
        r = tt
        for c0, L in cuts:
            if tt > c0 + L: r -= L
            elif tt > c0: r -= tt - c0
        return r
    return np.concatenate(out), tmap
def tempo(x):
    return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af',f'atempo={SPEED}','-f','f32le','-'],input=x.tobytes(),capture_output=True).stdout,np.float32).copy()
ch = Lj['chapter']; mk = lambda sp: [f'{sp}{i}' for i in range(len(Lj[sp]))]
takes = {'F': mk('F'), 'M_a': [k for k in mk('M') if ch[k] <= 4], 'M_b': [k for k in mk('M') if ch[k] > 4]}
clips = {}; WL = {}
for take, keys in takes.items():
    x = load(f'vo/{take}.mp3', SR); v = x[np.abs(x) > 0.02]; x = x/np.sqrt((v**2).mean())*0.1
    W = json.load(open(f'vo/{take}_ctc.json')); k0 = 0
    for key in keys:
        line = Lj[key[0]][int(key[1:])]; n = len(clean(line).split()); s0, e0 = W[k0]['s'], W[k0+n-1]['e']; k0 += n
        a0 = max(0, s0 - 0.05); y, tm = squeeze(x[int(a0*SR):int((e0+0.14)*SR)]); clips[key] = tempo(y)
        WL[key] = [(W[k0-n+i]['w'], tm(W[k0-n+i]['s'] - a0) / SPEED, tm(W[k0-n+i]['e'] - a0) / SPEED) for i in range(n)]
    assert k0 == len(W), (take, k0, len(W))
out = [np.zeros(int(0.5*SR), np.float32)]; marks=[]; t = 0.5; prev = None
for key in Lj['order']:
    if prev is not None and ch[key] != ch[prev]: out.append(np.zeros(int(0.9*SR), np.float32)); t += 0.9   # chapter breath
    c = clips[key]; marks.append([key, round(t,3), round(t+len(c)/SR,3), ch[key]]); out.append(c); t += len(c)/SR
    out.append(np.zeros(int(0.22*SR), np.float32)); t += 0.22; prev = key
out.append(np.zeros(int(2.0*SR), np.float32)); y = np.concatenate(out); y = y/np.abs(y).max()*0.89
subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','vo/vo_full.wav'], input=y.tobytes())
words = [{'w':ww,'s':round(s+a,2),'e':round(s+b,2),'k':key} for key, s, e, c in marks for ww, a, b in WL[key]]
json.dump(words, open('words.json','w')); json.dump(marks, open('vo/marks.json','w'))
print('total', round(len(y)/SR,2), 'words', len(words))

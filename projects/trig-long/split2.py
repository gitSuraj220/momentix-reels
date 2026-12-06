"""Cut each take into its lines at the longest pauses (paragraph breaks), check lengths vs text, assemble -> vo/comb.wav + vo_text.txt"""
import json, subprocess, numpy as np
SR = 48000; Lj = json.load(open('lines.json'))
def load(f):
    return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
segs = {}
for sp in ('F','M'):
    x = load(f'vo/{sp}.mp3'); v = x[np.abs(x) > 0.02]; x = x/np.sqrt((v**2).mean())*0.1
    hop = 480; e = np.array([np.sqrt((x[i:i+hop]**2).mean()) for i in range(0,len(x)-hop,hop)])
    q = e < 10**(-40/20); runs = []; i = 0
    while i < len(q):
        j = i
        while j < len(q) and q[j] == q[i]: j += 1
        if q[i] and i > 0 and j < len(q): runs.append((j-i, i, j))
        i = j
    n = len(Lj[sp]); cut = sorted(sorted(runs, reverse=True)[:n-1], key=lambda r: r[1])
    bounds = [0] + [ (a+b)//2*hop for _,a,b in cut ] + [len(x)]
    tot = sum(len(l) for l in Lj[sp]); dur = len(x)/SR
    for k in range(n):
        s = x[bounds[k]:bounds[k+1]]; nz = np.where(np.abs(s) > 10**(-40/20))[0]
        s = s[max(0,nz[0]-1200):nz[-1]+3600]; segs[f'{sp}{k}'] = s
        print(sp, k, round(len(s)/SR,2), 'exp', round(len(Lj[sp][k])/tot*dur,2), 'gap', round(cut[k][0]*hop/SR,2) if k < n-1 else '')
out = []; text = []
for key in Lj['order']:
    out += [segs[key], np.zeros(int(0.22*SR), np.float32)]; text.append(Lj[key[0]][int(key[1:])])
y = np.concatenate(out).astype(np.float32)
subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','vo/comb.wav'], input=y.tobytes())
open('vo_text.txt','w').write(' '.join(text)); json.dump({'order': Lj['order']}, open('vo/order.json','w')); print('comb', round(len(y)/SR,2))

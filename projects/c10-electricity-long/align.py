"""voice parts + script -> build/vo.wav (48k mono) + timeline.json {end, lines:{id:{s,e,w:[[word,s,e]]}}}. HOLD = extra seconds after a line."""
import json,re,subprocess,base64,os,sys,numpy as np,soundfile as sf
from ctc_forced_aligner import AlignmentSingleton, generate_emissions, preprocess_text, get_alignments, get_spans, postprocess_results
P='/mnt/user-data/uploads/Downloads/c10_electricity_voice.json'
if os.path.exists(P):
    for k,v in json.load(open(P)).items(): open(f'vo/{k}.mp3','wb').write(base64.b64decode(v))
T=json.load(open('vo_text.json')); SR=48000; SP=1.06; GAP=.42
FILES={'a_hook':['hook','map'],'b_cur':['cur'],'c_volt':['volt'],'d_ohm':['ohm','rho'],'e_pull':['pull'],'f_ser':['ser','par'],'g_mix':['mix','home'],'h_heat':['heat'],'i_pow':['pow'],'j_end':['end']}
HOLD=json.load(open('holds.json')) if os.path.exists('holds.json') else {}
clean=lambda s:re.sub(r'\s+',' ',re.sub(r"[^A-Za-z0-9' ]",' ',s)).strip()
r=lambda i,af,sr,inp=None:np.frombuffer(subprocess.run(['ffmpeg','-v','error']+i+['-af',af,'-ac','1','-ar',str(sr),'-f','f32le','-'],input=inp,capture_output=True).stdout,np.float32).copy()
def squeeze(x,mx=.42):
    h=480;e=np.array([np.sqrt((x[i:i+h]**2).mean()) for i in range(0,len(x),h)]);q=e<10**(-42/20);out=[];i=0
    while i<len(e):
        j=i
        while j<len(e) and q[j]==q[i]: j+=1
        s=x[i*h:j*h]
        if q[i] and len(s)>mx*SR: k=int(mx*SR/2); s=np.concatenate([s[:k],s[-k:]])
        out.append(s); i=j
    return np.concatenate(out)
CA='build/align.json'
if '--fresh' in sys.argv or not os.path.exists(CA):
    A=AlignmentSingleton(); model,tok=A.alignment_model,A.alignment_tokenizer; C={}
    for f,secs in FILES.items():
        y=r(['-i',f'vo/{f}.mp3'],'anull',SR); y=squeeze(y); fr=y[:len(y)//2400*2400].reshape(-1,2400); rm=np.sqrt((fr**2).mean(1)); y*=.11/np.sqrt((rm[rm>rm.max()*.1]**2).mean())
        P_=['-f','f32le','-ar',str(SR),'-ac','1','-i','-']; y=r(P_,f'atempo={SP}',SR,y.tobytes()); y16=r(P_,'anull',16000,y.tobytes())
        ids=[(f'{s}{i+1}',clean(l)) for s in secs for i,l in enumerate(T[s])]
        em,st=generate_emissions(model,y16,batch_size=1);ts,tx=preprocess_text(' '.join(x for _,x in ids),romanize=True,language='eng');sg,sc,bl=get_alignments(em,ts,tok);sp=get_spans(ts,sg,bl)
        W=[[w['text'].lower(),w['start'],w['end'],round(float(w.get('score',0)),2)] for w in postprocess_results(tx,sp,st,sc)]; k=0; L=[]
        for i,x in ids: n=len(x.split()); L.append([i,W[k:k+n]]); k+=n
        assert k==len(W),(f,k,len(W)); sf.write(f'build/{f}.wav',y,SR); C[f]=L; print(f,round(len(y)/SR,1),'s  low-score:',[w[0]+'@%.1f'%w[1] for w in W if w[3]<-6][:8],flush=True)
    json.dump(C,open(CA,'w'))
C=json.load(open(CA)); t=.15; out=[np.zeros(int(t*SR),np.float32)]; TL={}
for f,L in C.items():
    y=sf.read(f'build/{f}.wav',dtype='float32')[0]
    def cut(a,b):
        h=960; a=int(max(0,a)*SR); b=min(len(y)-h,int(b*SR)); return a+h//2 if b<=a else min(range(a,b,240),key=lambda k:(y[k:k+h]**2).sum())+h//2
    for i,(id,w) in enumerate(L):
        a=cut(w[0][1]-.25 if not i else L[i-1][1][-1][2]-.02,w[0][1]+.02); b=cut(w[-1][2]-.02,L[i+1][1][0][1]+.02) if i+1<len(L) else min(len(y),int((w[-1][2]+.35)*SR))
        a=max(a,int((w[0][1]-.12)*SR)); b=min(b,int((w[-1][2]+.25)*SR)); s=y[a:b].copy(); s[:240]*=np.linspace(0,1,240); s[-480:]*=np.linspace(1,0,480); o=t-a/SR
        TL[id]={'s':round(t,3),'e':round(t+len(s)/SR,3),'w':[[x[0],round(x[1]+o,3),round(x[2]+o,3)] for x in w]}
        g=GAP+HOLD.get(id,0)-.15; out+= [s,np.zeros(int(g*SR),np.float32)]; t+=len(s)/SR+int(g*SR)/SR
end=round(t+.3,2); out.append(np.zeros(int(.5*SR),np.float32)); v=np.concatenate(out); sf.write('build/vo.wav',v,SR); json.dump({'end':end,'lines':TL},open('timeline.json','w')); print('END',end,len(v)/SR)
for k,l in TL.items(): print(k,l['s'],l['e'],' '.join(f"{w[0]}@{w[1]:.1f}" for w in l['w'][::4]))

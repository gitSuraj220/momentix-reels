"""voice json -> build/vo_<sub>_<ver>.wav + timeline_<sub>.json. python3 align.py sub take"""
import json,re,subprocess,base64,os,sys,numpy as np,soundfile as sf
from ctc_forced_aligner import AlignmentSingleton, generate_emissions, preprocess_text, get_alignments, get_spans, postprocess_results
from vo_text import V
P='/mnt/user-data/uploads/Downloads/c12_topics_voice.json'
if os.path.exists(P) and not os.path.exists('vo/maths0.mp3'):
    for k,v in json.load(open(P)).items(): open(f'vo/{k}.mp3','wb').write(base64.b64decode(v))
SR=48000
cl=lambda x:re.sub(r"[^A-Za-z ]",' ',x.replace("Van't",'Vant').replace('-',' ')).split()
r=lambda i,af,sr,inp=None:np.frombuffer(subprocess.run(['ffmpeg','-v','error']+i+['-af',af,'-ac','1','-ar',str(sr),'-f','f32le','-'],input=inp,capture_output=True).stdout,np.float32).copy()
A=AlignmentSingleton(); model,tok=A.alignment_model,A.alignment_tokenizer
def do(sub,tk,SP=float(os.environ.get("SP","1.12"))):
    L0=[]
    for id,tx in V[sub]:
        ps=[p for p in re.split(r'(?<=[.?!])\s+',tx) if p]
        for i,p in enumerate(ps): L0.append((id,i,cl(p)))
    y=r(['-i',f'vo/{sub}{tk}.mp3'],'anull',SR); fr=y[:len(y)//2400*2400].reshape(-1,2400); rm=np.sqrt((fr**2).mean(1)); y*=.11/np.sqrt((rm[rm>rm.max()*.1]**2).mean())
    I=['-f','f32le','-ar',str(SR),'-ac','1','-i','-']; y=r(I,f'atempo={SP}',SR,y.tobytes()); y16=r(I,'anull',16000,y.tobytes())
    em,st=generate_emissions(model,y16,batch_size=1); ts,tx=preprocess_text(' '.join(w for _,_,p in L0 for w in p),romanize=True,language='eng'); sg,sc,bl=get_alignments(em,ts,tok); sp=get_spans(ts,sg,bl)
    W=[[w['text'].lower(),w['start'],w['end'],float(w.get('score',0))] for w in postprocess_results(tx,sp,st,sc)]
    low=[f'{w[0]}@{w[1]:.1f}:{w[3]:.0f}' for w in W if w[3]/max(3,len(w[0]))<-4.5]; print(sub,tk,round(len(y)/SR,1),'mean',round(np.mean([w[3] for w in W]),2),'low',low)
    return L0,y,W
if __name__=='__main__':
    if len(sys.argv)<3:
        for f in sorted(os.listdir('vo')) or []: do(f[:-5],f[-5])
        sys.exit()
    sub,tk=sys.argv[1:3]; L0,y,W=do(sub,tk)
    def cut(a,b):
        h=960; a=int(max(0,a)*SR); b=min(len(y)-h,int(b*SR)); return a+h//2 if b<=a else min(range(a,b,240),key=lambda k:(y[k:k+h]**2).sum())+h//2
    k=0; Ls=[]
    for id,i,p in L0: Ls.append((id,i,W[k:k+len(p)])); k+=len(p)
    OUT={}
    for ver,skip in(('yt','ig'),('ig','yt')):
        t=.10; out=[np.zeros(int(t*SR),np.float32)]; TL={}
        for i,(id,j,w) in enumerate(Ls):
            if id==skip: continue
            a=cut(w[0][1]-.25 if not i else Ls[i-1][2][-1][2]-.02,w[0][1]+.02); b=cut(w[-1][2]-.02,Ls[i+1][2][0][1]+.02) if i+1<len(Ls) else min(len(y),int((w[-1][2]+.35)*SR))
            a=max(a,int((w[0][1]-.1)*SR)); b=min(b,int((w[-1][2]+.2)*SR)); s=y[a:b].copy(); s[:240]*=np.linspace(0,1,240); s[-480:]*=np.linspace(1,0,480); o=t-a/SR
            q=TL.setdefault(id,{'s':round(t,3),'w':[],'p':[]}); q['p'].append(round(t,3)); q['e']=round(t+len(s)/SR,3); q['w']+=[[z[0],round(z[1]+o,3),round(z[2]+o,3)] for z in w]
            last=i+1==len(Ls) or Ls[i+1][0]!=id; g=.55 if id==('yt' if ver=='yt' else 'ig') and last else (.13 if last else .05)
            out+=[s,np.zeros(int(g*SR),np.float32)]; t+=len(s)/SR+int(g*SR)/SR
        v=np.concatenate(out); sf.write(f'build/vo_{sub}_{ver}.wav',v,SR); OUT[ver]={'end':round(len(v)/SR,2),'lines':TL}
    json.dump(OUT,open(f'timeline_{sub}.json','w')); print(sub,{k:v['end'] for k,v in OUT.items()})
    for k,l in OUT['yt']['lines'].items(): print(k,l['s'],l['e'],l['p'],' '.join(f"{w[0]}@{w[1]:.2f}" for w in l['w']))

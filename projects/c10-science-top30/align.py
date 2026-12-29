"""python3 align.py q14 -> build/vo_q14.wav, timeline_q14.json (word times, silence trimmed, atempo SP)"""
import json,re,subprocess,sys,os,numpy as np,soundfile as sf
from ctc_forced_aligner import AlignmentSingleton,generate_emissions,preprocess_text,get_alignments,get_spans,postprocess_results
from vo_text import V
sub=sys.argv[1]; SP=float(os.environ.get('SP','1.12')); SR=48000
r=lambda i,af,sr,inp=None:np.frombuffer(subprocess.run(['ffmpeg','-v','error']+i+['-af',af,'-ac','1','-ar',str(sr),'-f','f32le','-'],input=inp,capture_output=True).stdout,np.float32).copy()
cl=lambda x:re.sub(r"[^A-Za-z ]",' ',x).split()
y=r(['-i',f'vo/{sub}.mp3'],f'atempo={SP}',SR); y16=r(['-f','f32le','-ar',str(SR),'-ac','1','-i','-'],'anull',16000,y.tobytes())
A=AlignmentSingleton(); L=[(i,p) for i,tx in V[sub] for p in re.split(r'(?<=[.?!])\s+',tx) if p]
em,st=generate_emissions(A.alignment_model,y16,batch_size=1); ts,tx=preprocess_text(' '.join(w for _,p in L for w in cl(p)),romanize=True,language='eng'); sg,sc,bl=get_alignments(em,ts,A.alignment_tokenizer); W=postprocess_results(tx,get_spans(ts,sg,bl),st,sc)
k=0; t=.35; out=[np.zeros(int(t*SR),np.float32)]; T=[]; gap=json.load(open('gaps.json')).get(sub,{}) if os.path.exists('gaps.json') else {}
G=[W[sum(len(cl(q)) for _,q in L[:i]):][:len(cl(p))] for i,(_,p) in enumerate(L)]
for i,(id,p) in enumerate(L):
    g=G[i]; a=max(0,g[0]['start']-.10,(G[i-1][-1]['end']+.02) if i else 0); b=min(len(y)/SR,g[-1]['end']+.22,(G[i+1][0]['start']-.02) if i+1<len(L) else 1e9)
    s=y[int(a*SR):int(b*SR)].copy(); s[:240]*=np.linspace(0,1,240); s[-700:]*=np.linspace(1,0,700); T.append({'id':id,'p':p,'s':round(t,3),'e':round(t+len(s)/SR,3),'w':[[w['text'],round(w['start']-a+t,3),round(w['end']-a+t,3)] for w in g]})
    h=gap.get(str(i),.16); out+= [s,np.zeros(int(h*SR),np.float32)]; t+=len(s)/SR+int(h*SR)/SR
o=np.concatenate(out); sf.write(f'build/vo_{sub}.wav',o,SR); json.dump({'end':round(len(o)/SR,3),'L':T},open(f'timeline_{sub}.json','w'),indent=0)
print('low',[(w['text'],round(float(w.get('score',0)),1)) for w in W if float(w.get('score',0))/max(3,len(w['text']))<-4]); print(round(len(o)/SR,2)); [print(q['s'],q['e'],q['p']) for q in T]

"""all takes -> per-question wav + TL.json {q:{end,L:[{s,e,p,w}]}}. local time; .35 s lead-in, 2.1 s tail for the answer glow"""
import json,re,subprocess,sys,os,base64,numpy as np,soundfile as sf
from ctc_forced_aligner import AlignmentSingleton,generate_emissions,preprocess_text,get_alignments,get_spans,postprocess_results
from vo_text import Q,G
SP=1.12; SR=48000; U='/mnt/user-data/uploads/Downloads/c10_top30_voice.json'
if not os.path.exists('vo/g1.mp3'):
    for k,v in json.load(open(U)).items(): open(f'vo/{k}.mp3','wb').write(base64.b64decode(v))
if not os.path.exists('vo/gq14.mp3'): os.link('vo/q14.mp3','vo/gq14.mp3')
QE={'hook':-1,'q1':1,'q2':3,'q3':1,'q4':1,'q5':3,'q6':0,'q7':2,'q8':1,'q9':1,'q10':1,'q11':2,'q12':2,'q13':1,'q14':3,'q15':3,'q16':1,'q17':2,'q18':1,'q19':4,'q20':1,'q21':0,'q22':0,'q23':2,'q24':4,'q25':1,'q26':1,'q27':0,'q28':1,'q29':0,'q30':1}
r=lambda i,af,sr,inp=None:np.frombuffer(subprocess.run(['ffmpeg','-v','error']+i+['-af',af,'-ac','1','-ar',str(sr),'-f','f32le','-'],input=inp,capture_output=True).stdout,np.float32).copy()
cl=lambda x:re.sub(r"[^A-Za-z ]",' ',x).split(); sp=lambda t:[p for p in re.split(r'(?<=[.?!])\s+',t) if p]
A=AlignmentSingleton(); TL={}
for g,qs in list(G.items())+[('gq14',['q14'])]:
    y=r(['-i',f'vo/{g}.mp3'],f'atempo={SP}',SR); f=y[:len(y)//2400*2400].reshape(-1,2400); rm=np.sqrt((f**2).mean(1)); y*=.11/np.sqrt((rm[rm>rm.max()*.1]**2).mean()); y16=r(['-f','f32le','-ar',str(SR),'-ac','1','-i','-'],'anull',16000,y.tobytes())
    L=[(q,p) for q in qs for p in sp(Q[q])]
    em,st=generate_emissions(A.alignment_model,y16,batch_size=4); ts,tx=preprocess_text(' '.join(w for _,p in L for w in cl(p)),romanize=True,language='eng'); sg,sc,bl=get_alignments(em,ts,A.alignment_tokenizer); W=postprocess_results(tx,get_spans(ts,sg,bl),st,sc)
    k=0; S=[]
    for q,p in L: n=len(cl(p)); S.append(W[k:k+n]); k+=n
    low=[(L[i][0],w['text'],round(float(w.get('score',0))/max(3,len(w['text'])),1)) for i,s in enumerate(S) for w in s if float(w.get('score',0))/max(3,len(w['text']))<-5]; print(g,round(len(y)/SR,1),'low',low)
    for q in qs:
        t=.35; out=[np.zeros(int(t*SR),np.float32)]; T=[]; j0=[i for i,l in enumerate(L) if l[0]==q]
        for n,i in enumerate(j0):
            s=S[i]; a=max(0,s[0]['start']-.10,S[i-1][-1]['end']+.02 if i else 0); a=min(a,s[0]['start']); b=min(len(y)/SR,s[-1]['end']+.22,S[i+1][0]['start']-.02 if i+1<len(L) else 1e9); b=max(b,s[-1]['end'])
            z=y[int(a*SR):int(b*SR)].copy(); z[:240]*=np.linspace(0,1,240); z[-700:]*=np.linspace(1,0,700); d=len(z)/SR
            T.append({'s':round(t,3),'e':round(t+d,3),'p':L[i][1],'w':[[w['text'],round(w['start']-a+t,3),round(w['end']-a+t,3)] for w in s]}); last=n==len(j0)-1
            h=(.55 if q=='hook' else 2.1) if last else (.8 if n==QE[q] else .34 if re.match('(Galti|Ab |Part|Doosra|Example do|Fifteen)',L[i+1][1]) else .14); out+=[z,np.zeros(int(h*SR),np.float32)]; t+=d+int(h*SR)/SR
        o=np.concatenate(out); sf.write(f'build/v_{q}.wav',o,SR); TL[q]={'end':round(len(o)/SR,3),'L':T}
O=['hook']+[f'q{i}' for i in range(1,31)]; t=0
for q in O: TL[q]['t0']=round(t,3); TL[q]['end']=round(round(TL[q]['end']*30)/30,4); t+=TL[q]['end']
json.dump({'order':O,'total':round(t,3),'Q':{q:TL[q] for q in O}},open('TL.json','w')); print('total',round(t/60,2),'min',{q:round(TL[q]['end'],1) for q in O})
D=json.load(open('TL.json')); D['Q']['end']={'end':12.0,'t0':D['total'],'L':[{'s':.3,'e':1.2,'p':'','w':[]}]}; D['order'].append('end'); D['total']=round(D['total']+12,3); json.dump(D,open('TL.json','w'))

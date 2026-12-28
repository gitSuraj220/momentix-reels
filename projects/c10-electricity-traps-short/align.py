"""take t0/t1 -> build/vo_<ver>.wav + timeline.json {yt:{end,lines},ig:{...}}. python3 align.py [take]"""
import json,re,subprocess,base64,os,sys,numpy as np,soundfile as sf
from ctc_forced_aligner import AlignmentSingleton, generate_emissions, preprocess_text, get_alignments, get_spans, postprocess_results
P='/mnt/user-data/uploads/Downloads/electricity_traps_voice.json'
if os.path.exists(P):
    for k,v in json.load(open(P)).items(): open(f'vo/{k}.mp3','wb').write(base64.b64decode(v))
SR=48000; SP=1.08
LINES=[('a','Last year ke board paper mein is ek chapter se seven marks aaye the'),('b','Count karte jao'),
('w1','Trap one'),('w2','Wire ko kheench kar length double ki'),('w3','Resistance double'),('w4','Galat'),('w5','Chaar guna'),
('p1','Trap two'),('p2','Parallel mein one by R nikal kar ruk gaye'),('p3','Aakhir mein ulta karna mat bhoolo'),
('l1','Trap three'),('l2','Bulb par likha hai two hundred twenty volt hundred watt'),('l3','One hundred ten volt par chalaya'),('l4','Power kitni'),('l5','Fifty watt'),('l6','Galat'),('l7','Sahi jawab comment karo'),
('t1','Trap four'),('t2','Time minute mein diya hai'),('t3','Pehle second mein badlo'),('t4','phir I equals Q by t'),
('y','Poora chapter nine minute mein related video mein hai'),('i1','Poora chapter chahiye'),('i2','Current likho link D M mein aa jayega')]
GAP={'a':.12,'b':.2,'w1':.1,'w2':.14,'w3':.16,'w4':.1,'w5':.24,'p1':.1,'p2':.16,'p3':.22,'l1':.1,'l2':.14,'l3':.14,'l4':.2,'l5':.16,'l6':.16,'l7':.24,'t1':.1,'t2':.14,'t3':.1,'t4':.26,'y':.5,'i1':.12,'i2':.6}
r=lambda i,af,sr,inp=None:np.frombuffer(subprocess.run(['ffmpeg','-v','error']+i+['-af',af,'-ac','1','-ar',str(sr),'-f','f32le','-'],input=inp,capture_output=True).stdout,np.float32).copy()
A=AlignmentSingleton(); model,tok=A.alignment_model,A.alignment_tokenizer; res={}
for tk in ('t0','t1'):
    y=r(['-i',f'vo/{tk}.mp3'],'anull',SR); fr=y[:len(y)//2400*2400].reshape(-1,2400); rm=np.sqrt((fr**2).mean(1)); y*=.11/np.sqrt((rm[rm>rm.max()*.1]**2).mean())
    I=['-f','f32le','-ar',str(SR),'-ac','1','-i','-']; y=r(I,f'atempo={SP}',SR,y.tobytes()); y16=r(I,'anull',16000,y.tobytes())
    em,st=generate_emissions(model,y16,batch_size=1);ts,tx=preprocess_text(' '.join(x for _,x in LINES),romanize=True,language='eng');sg,sc,bl=get_alignments(em,ts,tok);sp=get_spans(ts,sg,bl)
    W=[[w['text'].lower(),w['start'],w['end'],float(w.get('score',0))] for w in postprocess_results(tx,sp,st,sc)]; res[tk]=(y,W)
    print(tk,round(len(y)/SR,1),'mean score',round(np.mean([w[3] for w in W]),2),'low',[f'{w[0]}@{w[1]:.1f}:{w[3]:.0f}' for w in W if w[3]<-5])
tk=sys.argv[1] if len(sys.argv)>1 else 't0'; y,W=res[tk]
def cut(a,b):
    h=960; a=int(max(0,a)*SR); b=min(len(y)-h,int(b*SR)); return a+h//2 if b<=a else min(range(a,b,240),key=lambda k:(y[k:k+h]**2).sum())+h//2
k=0;L=[]
for id,x in LINES: n=len(x.split()); L.append((id,W[k:k+n])); k+=n
OUT={}
for ver,skip in(('yt',('i1','i2')),('ig',('y',))):
    t=.12; out=[np.zeros(int(t*SR),np.float32)]; TL={}
    for i,(id,w) in enumerate(L):
        if id in skip: continue
        a=cut(w[0][1]-.25 if not i else L[i-1][1][-1][2]-.02,w[0][1]+.02); b=cut(w[-1][2]-.02,L[i+1][1][0][1]+.02) if i+1<len(L) else min(len(y),int((w[-1][2]+.35)*SR))
        a=max(a,int((w[0][1]-.1)*SR)); b=min(b,int((w[-1][2]+.2)*SR)); s=y[a:b].copy(); s[:240]*=np.linspace(0,1,240); s[-480:]*=np.linspace(1,0,480); o=t-a/SR
        TL[id]={'s':round(t,3),'e':round(t+len(s)/SR,3),'w':[[q[0],round(q[1]+o,3),round(q[2]+o,3)] for q in w]}
        g=max(0,GAP[id]-.06); out+=[s,np.zeros(int(g*SR),np.float32)]; t+=len(s)/SR+int(g*SR)/SR
    v=np.concatenate(out); sf.write(f'build/vo_{ver}.wav',v,SR); OUT[ver]={'end':round(len(v)/SR,2),'lines':TL}; print(ver,OUT[ver]['end'])
json.dump(OUT,open('timeline.json','w'))
for ver in OUT:
    for k,l in OUT[ver]['lines'].items():
        if ver=='yt' or k[0]=='i': print(ver,k,l['s'],l['e'],' '.join(f"{w[0]}@{w[1]:.2f}" for w in l['w']))

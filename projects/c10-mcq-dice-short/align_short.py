"""voice -> scenes/{yt,ig}.wav+json : tighten pauses, insert the 2 s guess timer and the rewind beat"""
import json, re, subprocess, numpy as np, soundfile as sf
from ctc_forced_aligner import AlignmentSingleton, generate_emissions, preprocess_text, get_alignments, get_spans, postprocess_results
A=AlignmentSingleton(); model,tok=A.alignment_model,A.alignment_tokenizer
SR=48000; SP=1.08; LEAD=.12; TAIL=.8; TIMER=2.15; REW=1.0
MAIN="Do dice phenko. Dono numbers ka difference three aaye, iska chance kitna? CBSE twenty twenty three mein ye one mark ka question aaya tha. Chalo ginte hain. One four, two five, three six. Teen ho gaye. Total thirty six mein se three, yaani one by twelve. Option D. Easy na? Galat! Yahi trap hai. Ulta bhi toh aa sakta hai. Four one, five two, six three. Ab hue six. Six by thirty six, yaani one by six. Option C. Aise fifty board MCQ important question, full solution ke saath. Related video mein hain. Dekho, fifty mein se kitne solve kar pate ho."
IG="Aise fifty board MCQ important question, full solution ke saath. Comment karo MCQ, video ka link DM mein aa jayega. Dekho, fifty mein se kitne solve kar pate ho."
clean=lambda s:re.sub(r'\s+',' ',re.sub(r"[^A-Za-z0-9' ]",' ',s)).strip()
def squeeze(x,mx=.22):
    h=480;e=np.array([np.sqrt((x[i:i+h]**2).mean()) for i in range(0,len(x),h)]);q=e<10**(-42/20);out=[];i=0
    while i<len(e):
        j=i
        while j<len(e) and q[j]==q[i]: j+=1
        s=x[i*h:j*h]
        if q[i] and len(s)>mx*SR: k=int(mx*SR/2); s=np.concatenate([s[:k],s[-k:]])
        out.append(s); i=j
    y=np.concatenate(out);nz=np.where(np.abs(y)>.01)[0];return y[max(0,nz[0]-480):nz[-1]+1800]
def load(f):
    r=lambda i,af,sr,inp=None:np.frombuffer(subprocess.run(['ffmpeg','-v','error']+i+['-af',af,'-ac','1','-ar',str(sr),'-f','f32le','-'],input=inp,capture_output=True).stdout,np.float32).copy()
    y=squeeze(r(['-i',f'vo/{f}.mp3'],'anull',SR)); y=y/np.abs(y).max()*.89; P=['-f','f32le','-ar',str(SR),'-ac','1','-i','-']
    y=r(P,f'atempo={SP}',SR,y.tobytes()); return y,r(P,'anull',16000,y.tobytes())
def align(y16,text):
    em,st=generate_emissions(model,y16,batch_size=1);ts,tx=preprocess_text(clean(text),romanize=True,language='eng');sg,sc,bl=get_alignments(em,ts,tok);sp=get_spans(ts,sg,bl)
    return [{'w':w['text'].lower(),'s':w['start'],'e':w['end'],'sc':w.get('score')} for w in postprocess_results(tx,sp,st,sc)]
def quiet(y,a,b):  # quietest 20 ms between two times
    h=int(.02*SR);i=range(int(a*SR),max(int(a*SR)+1,int(b*SR)-h),h//4);return min(i,key=lambda k:(y[k:k+h]**2).sum())+h//2
ym,m16=load('main');wm=align(m16,MAIN);yi,i16=load('ig');wi=align(i16,IG)
ix=lambda w,n=1:[k for k,x in enumerate(wm) if x['w']==w][n-1]
def cut(k): return quiet(ym,wm[k-1]['e']-.05,wm[k]['s']+.05)
c1,c2,c3=cut(ix('chalo')),cut(ix('ulta')),cut(ix('aise'))
parts=[(ym[:c1],0,wm[:ix('chalo')],0),(ym[c1:c2],c1/SR,wm[ix('chalo'):ix('ulta')],TIMER),(ym[c2:c3],c2/SR,wm[ix('ulta'):ix('aise')],REW)]
end={'yt':(ym[c3:],c3/SR,wm[ix('aise'):],.12),'ig':(yi,0,wi,.12)}
for q in end:
    aud=[np.zeros(int(LEAD*SR),np.float32)];t=LEAD;W=[];marks=[]
    for n,(y,o,ws,gap) in enumerate(parts+[end[q]]):
        if gap: marks.append(round(t,3)); aud.append(np.zeros(int(gap*SR),np.float32)); t+=int(gap*SR)/SR
        f=y.copy();k=240;f[:k]*=np.linspace(0,1,k);f[-k:]*=np.linspace(1,0,k)
        W+=[{'p':'m' if n<3 else 'e','w':x['w'],'s':round(t+x['s']-o,3),'e':round(t+x['e']-o,3)} for x in ws];aud.append(f);t+=len(f)/SR
    aud.append(np.zeros(int((TAIL+.1)*SR),np.float32));sf.write(f'scenes/{q}.wav',np.concatenate(aud),SR)
    json.dump({'end':round(t+TAIL,2),'timer':marks[0],'rewind':marks[1],'words':W},open(f'scenes/{q}.json','w'));print(q,round(t+TAIL,2),marks)
print(' '.join(f"{x['w']}@{x['s']}" for x in W)); d=json.load(open('scenes/yt.json'));print(' '.join(f"{x['w']}@{x['s']}" for x in d['words']))

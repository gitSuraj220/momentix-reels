"""python3 align.py take speed -> build/vo.wav + film/words.json. Cuts long pauses, keeps every sentence whole."""
import json,re,subprocess,sys,numpy as np,soundfile as sf
from ctc_forced_aligner import AlignmentSingleton, generate_emissions, preprocess_text, get_alignments, get_spans, postprocess_results
TX="""Ye cone aapko five number dilwayega, dhyan se dekho. | Cone poora paani se bhara hua hai. | Ab isme chhoti chhoti goliyan daali, aur ek chauthai paani bahar gir gaya. | Batao, kitni goliyan daali? | Cone ki height eight centimetre hai, radius five. | Aur ek goli ka radius, zero point five. | Concept sirf ek hai. | Jitna paani bahar gira, utna hi saari goliyon ka volume hai. | Toh pehle paani nikaalo. | Cone ka volume, one third pi r square h. | Yaani two hundred pi by three. | Iska ek chauthai, fifty pi by three. | Ab ek goli ka volume. | Four third pi r cube. | Yaani, pi by six. | Ab paani ko, ek goli se divide karo. | Pi cancel ho gaya. | Answer, poori hundred goliyan! | Galti kahan hoti hai? | Ek chauthai lena bhool gaye, toh answer four hundred aa jaata hai. | Aise thirty sawaal ki free PDF chahiye? | MATHS comment karo."""
SR=48000; cl=lambda x:re.sub(r"[^A-Za-z ]",' ',x.replace('PDF','pee dee eff')).split(); L=[cl(p) for p in TX.split('|')]
r=lambda i,af,sr,inp=None:np.frombuffer(subprocess.run(['ffmpeg','-v','error']+i+['-af',af,'-ac','1','-ar',str(sr),'-f','f32le','-'],input=inp,capture_output=True).stdout,np.float32).copy()
A=AlignmentSingleton(); model,tok=A.alignment_model,A.alignment_tokenizer
def do(tk,sp):
    y=r(['-i',f'vo/cone_v{tk}.mp3'],f'atempo={sp}',SR); y16=r(['-f','f32le','-ar',str(SR),'-ac','1','-i','-'],'anull',16000,y.tobytes())
    em,st=generate_emissions(model,y16,batch_size=1); ts,tx=preprocess_text(' '.join(w for p in L for w in p),romanize=True,language='eng'); sg,sc,bl=get_alignments(em,ts,tok); W=[[w['text'].lower(),w['start'],w['end'],float(w.get('score',0))] for w in postprocess_results(tx,get_spans(ts,sg,bl),st,sc)]
    print(tk,sp,round(len(y)/SR,1),'mean',round(np.mean([w[3] for w in W]),2),'low',[f'{w[0]}@{w[1]:.1f}:{w[3]:.0f}' for w in W if w[3]/max(3,len(w[0]))<-3.5]); return y,W
if len(sys.argv)<2:
    for k in(1,2):
        y,W=do(k,1.0); k0=0
        for p in L: q=W[k0:k0+len(p)]; k0+=len(p); print(f'  {q[0][1]:5.2f}-{q[-1][2]:5.2f} {sum(map(len,p))/(q[-1][2]-q[0][1]):4.1f} ch/s',' '.join(p))
    sys.exit()
y,W=do(int(sys.argv[1]),float(sys.argv[2])); GAP={0:.22,1:.12,2:.25,3:.9,4:.15,5:.3,6:.12,7:.35,8:.12,9:.2,10:.2,11:.35,12:.12,13:.15,14:.35,15:.2,16:.3,17:.55,18:.12,19:.5,20:.12,21:.7}
def q0(a,b): # quietest point
    a,b=int(a*SR),int(b*SR); h=480; return a if b-a<h*2 else min(range(a,b-h,120),key=lambda k:(y[k:k+h]**2).sum())+h//2
k0=0; S=[]
for p in L: S.append(W[k0:k0+len(p)]); k0+=len(p)
t=.12; out=[np.zeros(int(t*SR),np.float32)]; J=[]
for i,w in enumerate(S):
    lo=S[i-1][-1][2] if i else max(0,w[0][1]-.3); hi=S[i+1][0][1] if i+1<len(S) else len(y)/SR
    a=max(q0(lo,w[0][1]),int((w[0][1]-.12)*SR)); b=min(q0(w[-1][2],hi) if hi-w[-1][2]>.03 else int(hi*SR),int((w[-1][2]+.28)*SR)); s=y[a:b].copy(); f=int(.006*SR); s[:f]*=np.linspace(0,1,f); s[-f*3:]*=np.linspace(1,0,f*3)
    o=t-a/SR; J.append([[z[0],round(z[1]+o,3),round(z[2]+o,3)] for z in w]); out.append(s); t+=len(s)/SR; g=max(.02,GAP[i]-(b/SR-w[-1][2])); out.append(np.zeros(int(g*SR),np.float32)); t+=int(g*SR)/SR
v=np.concatenate(out); sf.write('build/vo.wav',v,SR); json.dump({'l':J,'end':round(len(v)/SR,3)},open('film/words.json','w')); print('end',len(v)/SR)
for l in J: print(l[0][1],l[-1][2],' '.join(w[0] for w in l))

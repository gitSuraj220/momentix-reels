"""python3 align_hook.py [take speed] -> build/vo.wav + film/words.json"""
import json,re,subprocess,sys,numpy as np,soundfile as sf
from ctc_forced_aligner import AlignmentSingleton, generate_emissions, preprocess_text, get_alignments, get_spans, postprocess_results
TX="""Class ten Maths ka ek sawaal | thirty three mein se | thirty two board papers mein aaya | Aur aise hi thirty sawaal hain | jo boards mein sabse zyada repeat hote hain | Ye list humne see bee es ee ke past board papers aur sample paper analyze karke banayi hai | Inke bina | aapko exam center nahi jaana hai | Pen paper khol lo | Question aayega | dhyan se samjho | Solution analyze karo | Aur apni boards ki preparation | strong kar lo"""
SR=48000; L=[p.split() for p in TX.split('|')]
r=lambda i,af,sr,inp=None:np.frombuffer(subprocess.run(['ffmpeg','-v','error']+i+['-af',af,'-ac','1','-ar',str(sr),'-f','f32le','-'],input=inp,capture_output=True).stdout,np.float32).copy()
A=AlignmentSingleton(); model,tok=A.alignment_model,A.alignment_tokenizer
def do(tk,sp):
    y=r(['-i',f'vo/m30_hook_{tk}.mp3'],f'atempo={sp}',SR); y16=r(['-f','f32le','-ar',str(SR),'-ac','1','-i','-'],'anull',16000,y.tobytes())
    em,st=generate_emissions(model,y16,batch_size=1); ts,tx=preprocess_text(' '.join(w for p in L for w in p),romanize=True,language='eng'); sg,sc,bl=get_alignments(em,ts,tok); W=[[w['text'].lower(),round(w['start'],3),round(w['end'],3),float(w.get('score',0))] for w in postprocess_results(tx,get_spans(ts,sg,bl),st,sc)]
    print(tk,len(y)/SR,'mean',round(np.mean([w[3] for w in W]),2),'low',[f'{w[0]}@{w[1]:.1f}:{w[3]:.0f}' for w in W if w[3]/max(3,len(w[0]))<-3]); k=0
    for p in L: q=W[k:k+len(p)]; k+=len(p); a,b=int(q[0][1]*SR),int(q[-1][2]*SR); print(f'  {q[0][1]:5.2f}-{q[-1][2]:5.2f} {20*np.log10(np.sqrt((y[a:b]**2).mean())):5.1f}dB',' '.join(p))
    return y,W
if len(sys.argv)<2: [do(k,1.0) for k in(1,2)]; sys.exit()
y,W=do(int(sys.argv[1]),float(sys.argv[2])); sf.write('build/vo.wav',np.concatenate([y,np.zeros(int(.6*SR),np.float32)]),SR); end=round(W[-1][2]+.95,3)
json.dump({'w':[w[:3] for w in W],'end':end},open('film/words.json','w')); print('end',end)

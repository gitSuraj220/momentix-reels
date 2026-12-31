"""python3 hear.py file a b ... : what the speech model hears, letter by letter with times (checks a word's pronunciation)"""
import sys,subprocess,numpy as np
from ctc_forced_aligner import AlignmentSingleton, generate_emissions
A=AlignmentSingleton(); m,t=A.alignment_model,A.alignment_tokenizer; V=t.get_vocab() if hasattr(t,'get_vocab') else t.vocab; I={v:k for k,v in V.items()}
for f in sys.argv[1:]:
    y=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
    em,st=generate_emissions(m,y,batch_size=1); k=np.asarray(em)[:,:31].argmax(-1); o='';p=-1
    for i,c in enumerate(k):
        if c!=p and I.get(int(c),'') not in('<blank>','<pad>','<s>','</s>'): o+=I.get(int(c),'?') if len(I.get(int(c),''))==1 else ' '
        p=c
        if i%50==49: o+=f' [{(i+1)*st/1000:.0f}s] '
    print(f,'\n ',o[:260])

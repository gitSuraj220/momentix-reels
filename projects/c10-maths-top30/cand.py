import subprocess,numpy as np
from ctc_forced_aligner import AlignmentSingleton, generate_emissions, preprocess_text, get_alignments, get_spans, postprocess_results
A=AlignmentSingleton(); model,tok=A.alignment_model,A.alignment_tokenizer
def al(f,tx):
    y=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32).copy(); em,st=generate_emissions(model,y,batch_size=1); ts,x=preprocess_text(tx,romanize=True,language='eng'); sg,sc,bl=get_alignments(em,ts,tok); return y,[(w['text'],w['start'],w['end'],w['score']) for w in postprocess_results(x,get_spans(ts,sg,bl),st,sc)]
B="Class ten Maths ka ek sawaal thirty three mein se %sthirty two board papers mein aaya aur aise hi thirty sawaal hain"
if __name__=='__main__':
    for f in ['m30_hook_1','m30_hook_2']+[f'm30_t{i}' for i in range(1,7)]:
        y,W=al(f'vo/{f}.mp3',(B%('poore ' if f in('m30_t1','m30_t2','m30_t3') else ''))+(' jo boards mein sabse zyada repeat hote hain' if 'hook' in f else '')); i=[k for k,w in enumerate(W) if w[0]=='two'][0]
        db=lambda a,b:20*np.log10(np.sqrt((y[int(a*16000):int(b*16000)]**2).mean())+1e-9)
        print(f,'33',[round(w[3],1) for w in W[6:8]],'32',[(w[0],round(w[1],2),round(w[2],2),round(w[3],1)) for w in W[i-1:i+2]],'lev32 %.1f board %.1f aaya end %.2f aur %.2f'%(db(W[i-1][1],W[i][2]),db(W[i+1][1],W[i+1][2]),W[i+4][2],W[i+5][1]))

import json,re,sys
from ctc_forced_aligner import AlignmentSingleton, load_audio, generate_emissions, preprocess_text, get_alignments, get_spans, postprocess_results
A=AlignmentSingleton();m,tok=A.alignment_model,A.alignment_tokenizer
a=load_audio(sys.argv[1]);txt=re.sub(r'\s+',' ',re.sub(r"[^A-Za-z0-9' ]",' ',open(sys.argv[2]).read())).strip()
em,st=generate_emissions(m,a,batch_size=1)
print('emis',em.shape,flush=True)
ts,tx=preprocess_text(txt,romanize=True,language='eng');seg,sc,bl=get_alignments(em,ts,tok)
W=postprocess_results(tx,get_spans(ts,seg,bl),st,sc)
json.dump([{'w':w['text'].lower(),'s':round(w['start'],3),'e':round(w['end'],3)} for w in W],open(sys.argv[3],'w'));print('ok',len(W))

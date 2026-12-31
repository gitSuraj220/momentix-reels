"""python3 vo_join.py -> build/vo.wav + film/words.json. Take t5 for the first line (clear 'thirty two'), hook 1 for the rest."""
import json,subprocess,numpy as np,soundfile as sf
from cand import al
SR=48000; rd=lambda f:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
a,b=rd('vo/m30_t5.mp3'),rd('vo/m30_hook_1.mp3'); vr=lambda y:np.sqrt(np.sort(y[:len(y)//2400*2400].reshape(-1,2400).std(1)**2)[-40:].mean())
a*=vr(b[int(.1*SR):int(5.2*SR)])/vr(a[:int(5*SR)])
g=np.interp(np.arange(len(a))/SR,[3.6,3.68,4.30,4.36],[1,1.35,1.35,1]); a*=g
def q(y,s,e): s,e=int(s*SR),int(e*SR); return min(range(s,e-960,120),key=lambda k:(y[k:k+960]**2).sum())+480
i,j=q(a,5.22,5.7),q(b,5.3,5.8); f=int(.03*SR); A=a[:i].copy(); B=b[j:].copy(); A[-f:]*=np.linspace(1,0,f); B[:f]*=np.linspace(0,1,f); pause=max(0,.62-(i/SR-5.16)-(5.84-j/SR)); v=np.concatenate([A,np.zeros(int(pause*SR),np.float32),B,np.zeros(int(.6*SR),np.float32)]); sf.write('build/vo.wav',v,SR); sf.write('build/first.wav',v[:int(8*SR)],SR)
import re; tx=re.search(r'TX="""(.*?)"""',open('align_hook.py').read(),re.S).group(1).replace('|',' '); y,W=al('build/vo.wav',' '.join(tx.split())); end=round(W[-1][2]+.95,3)
json.dump({'w':[[w[0].lower(),round(w[1],3),round(w[2],3)] for w in W],'end':end},open('film/words.json','w')); print('cut',i/SR,j/SR,'pause',pause,'end',end,[(w[0],round(w[1],2),round(w[3],1)) for w in W[4:18]])

"""python3 align_q.py            -> score both takes of every question in SAY (word scores, slow or unclear words)
python3 align_q.py 1:2 4:1 6:2  -> build/q.wav + film/tl.json {q:{n:{s,e,w:[[word,s,e]..]}},end}: chosen takes, long pauses kept, .5 s before, 1 s hold after each"""
import json,sys,re,subprocess,os,numpy as np,soundfile as sf
from cand import al
SAY={
1:"Pehla sawaal | Cone poora paani se bhara hai | Goliyan daali toh ek chauthai paani bahar gir gaya | Kitni goliyan daali | Height eight radius five | Goli ka radius zero point five | Cone ka volume one third pi r square h | Two hundred pi by three | Iska ek chauthai fifty pi by three | Yahi saari goliyon ka volume hai | Ek goli four third pi r cube | Pi by six | Divide karo | Answer hundred goliyan | Galti | Ek chauthai lena bhool gaye toh four hundred aa jaata hai",
4:"Trig identity | thirty three mein se | thirty three papers mein aayi | Aur ye wali dono saal | Sab kuch sine aur cos mein likho | LHS ban jaata hai | sine cube minus cos cube | upon sine cos into sine minus cos | Ab a cube minus b cube ka formula lagao | Sine minus cos cancel | Bacha one plus sine cos | upon sine cos | Yaani one plus sec cosec | Proved | Galti | One minus tan ka sign palatna bhool jaana",
6:"Lighthouse ke dono taraf ek ek ship | Depression ke angle sixty aur forty five | Height | Height h maano | forty five wali ship h door | Sixty wali h by root three | Dono ko jodo aur di hui doori ke barabar rakho | Answer hundred metre | Galti | Depression ka angle tower ke andar likh dena | Wo upar horizontal line se banta hai"}
SR=48000; rd=lambda f:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
sp=lambda q:' '.join(SAY[q].replace('|',' ').replace('LHS','ell aitch ess').split())
if len(sys.argv)<2:
    for q in SAY:
        for t in(1,2):
            f=f'vo/m30_q{q}_{t}.mp3'
            if os.path.exists(f):
                y,W=al(f,sp(q)); print(q,t,'mean',round(np.mean([w[3]/max(3,len(w[0])) for w in W]),2),'low',[f'{w[0]}@{w[1]:.1f}:{w[3]:.0f}' for w in W if w[3]/max(3,len(w[0]))<-2.6])
    sys.exit()
PRE,HOLD=.45,1.0; out=[]; t=0; Q={}
for a in sys.argv[1:]:
    q,k=a.split(':'); q=int(q); y,W=al(f'vo/m30_q{q}_{k}.mp3',sp(q)); y=rd(f'vo/m30_q{q}_{k}.mp3'); v=np.sqrt(np.sort((y[:len(y)//2400*2400].reshape(-1,2400)**2).mean(1))[-60:].mean()); y*=.11/v
    i,j=max(0,int((W[0][1]-.1)*SR)),min(len(y),int((W[-1][2]+.35)*SR)); s=y[i:j]; s[:480]*=np.linspace(0,1,480); s[-4800:]*=np.linspace(1,0,4800); o=t+PRE-i/SR
    seg=np.concatenate([np.zeros(int(PRE*SR),np.float32),s]); need=int((PRE+(W[-1][2]-i/SR)+HOLD)*SR); seg=np.pad(seg,(0,max(0,need-len(seg)))); out.append(seg); Q[q]={'s':round(t,3),'e':round(t+len(seg)/SR,3),'w':[[w[0].lower(),round(w[1]+o,3),round(w[2]+o,3)] for w in W]}; t+=len(seg)/SR
x=np.concatenate(out); sf.write('build/q.wav',x,SR); json.dump({'q':Q,'end':round(t,3)},open('film/tl.json','w'))
for q in Q:
    k=0
    for p in SAY[q].replace('LHS','ell aitch ess').split('|'): n=len(p.split()); w=Q[q]['w'][k:k+n]; k+=n; print(q,f'{w[0][1]:6.2f}-{w[-1][2]:6.2f}',p.strip())
print('end',t)

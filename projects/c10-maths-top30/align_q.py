"""python3 align_q.py            -> score both takes of every question in SAY (word scores, slow or unclear words)
python3 align_q.py 1:2 4:1 6:2  -> build/q.wav + film/tl.json {q:{n:{s,e,w:[[word,s,e]..]}},end}: chosen takes, long pauses kept, .5 s before, 1 s hold after each"""
import json,sys,re,subprocess,os,numpy as np,soundfile as sf
from cand import al as _al
def al(f,x):
    import hashlib; c='build/al_'+os.path.basename(f)[:-4]+'_'+hashlib.md5(x.encode()).hexdigest()[:8]+'.json'
    if os.path.exists(c): return None,json.load(open(c))
    y,W=_al(f,x); W=[[w[0],float(w[1]),float(w[2]),float(w[3])] for w in W]; json.dump(W,open(c,'w')); return y,W
SAY={ # phrase >extra pause in seconds, so that the pen can finish the step
1:"Pehla sawaal | Cone poora paani se bhara hai | Goliyan daali toh ek chauthai paani bahar gir gaya | Kitni goliyan daali >.6 | Height eight | Radius five | Aur goli ka radius zero point five >.8 | Sabse pehle cone ka volume >1.5 | One third pi r square h >.8 | Values rakho | One third into pi into five square into eight >.4 | Ye aaya two hundred pi by three >.6 | Iska ek chauthai paani bahar gira >.6 | Yaani fifty pi by three >1.6 | Dhyan do | Yahi saari goliyon ka volume hai >.4 | Ab ek goli ka volume >.3 | Four third pi r cube >.3 | Radius ki jagah zero point five >.5 | Ye aaya pi by six >.5 | Ab total volume ko ek goli ke volume se divide karo >1.2 | Answer hundred goliyan >.5 | Galti kahan hoti hai | Ek chauthai lena bhool gaye toh four hundred aa jaata hai",
4:"Trig identity | thirty three mein se | thirty three papers mein aayi | Aur ye wali dono saal >1.2 | Pehle ell aitch ess likho >1.0 | Tan ko likho sine by cos | Aur cot ko cos by sine >1.4 | Ab neeche ka ell see emm lekar simplify karo >1.2 | Doosre term mein sign palta isliye beech mein minus aaya >.5 | Phir se ell see emm lo | Upar sine cube minus cos cube | Neeche sine cos into sine minus cos >.9 | Ab formula yaad karo | a cube minus b cube >1.0 | Isse upar wala hissa khol do >2.4 | Sine minus cos upar neeche cancel >.4 | Sine square plus cos square one hota hai >.3 | Toh bacha one plus sine cos upon sine cos >.5 | Dono ko alag karo | One upon sine cos plus one >.4 | Yaani one plus sec cosec >.6 | Proved >.7 | Galti kahan hoti hai | One minus tan ka sign palatna bhool jaana",
6:"Lighthouse ke dono taraf ek ek ship >.9 | Depression ke angle sixty aur forty five | Lighthouse ki height kitni >.6 | Pehle figure banao >.2 | Ye lighthouse A B >.5 | Height h maano >1.4 | Ek taraf ship P >.6 | Doosri taraf ship Q >.6 | Upar se horizontal line >.6 | Depression ke angle yahin bante hain | Sixty aur forty five >.4 | Yahi angle neeche ship par bhi aate hain >.5 | Ab triangle A B Q >.2 | Tan forty five equals h by B Q >.7 | Tan forty five one hota hai | Toh B Q equals h >.3 | Ab triangle A B P >.2 | Tan sixty equals h by P B >.7 | Tan sixty root three hota hai | Toh P B equals h by root three >.5 | Ab dono ko jodo >.5 | Yahi dono ships ki doori hai >.3 | Isse di hui doori ke barabar rakho >2.0 | Dono taraf same cheez cancel >.6 | Answer hundred metre >.8 | Galti kahan hoti hai | Depression ka angle tower ke andar likh dena | Wo upar horizontal line se banta hai"}
import re
GAP={q:[float((re.search(r'>([.\d]+)',p) or [0,0])[1]) for p in v.split('|')] for q,v in SAY.items()}; SAY={q:'|'.join(re.sub(r'>[.\d]+','',p) for p in v.split('|')) for q,v in SAY.items()}
import say as _s
SAY.update(_s.SAY); GAP.update(_s.GAPS)
SR=48000; rd=lambda f:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
sp=lambda q:' '.join(SAY[q].replace('|',' ').split())
if len(sys.argv)<2:
    for q in SAY:
        for t in(3,4):
            f=f'vo/m30_q{q}_{t}.mp3'
            if os.path.exists(f):
                y,W=al(f,sp(q)); print(q,t,'mean',round(np.mean([w[3]/max(3,len(w[0])) for w in W]),2),'low',[f'{w[0]}@{w[1]:.1f}:{w[3]:.0f}' for w in W if w[3]/max(3,len(w[0]))<-2.6])
    sys.exit()
PRE,HOLD=.45,1.0; out=[]; t=0; Q={}
NAME=sys.argv[1]
for a in sys.argv[2:]:
    q,k=a.split(':'); q=int(q); y,W=al(f'vo/m30_q{q}_{k}.mp3',sp(q)); y=rd(f'vo/m30_q{q}_{k}.mp3'); v=np.sqrt(np.sort((y[:len(y)//2400*2400].reshape(-1,2400)**2).mean(1))[-60:].mean()); y*=.11/v
    i,j=max(0,int((W[0][1]-.1)*SR)),min(len(y),int((W[-1][2]+.35)*SR)); s=y[i:j]; s[:480]*=np.linspace(0,1,480); s[-4800:]*=np.linspace(1,0,4800); o=t+PRE-i/SR
    P=[]; k=0
    for p in SAY[q].split('|'): n=len(p.split()); P.append((k,k+n)); k+=n
    # cut at the quietest point between phrases and add the pause there
    out.append(np.zeros(int(PRE*SR),np.float32)); t+=PRE; cur=i; ww=[]; pp=[]
    for n,(u,v2) in enumerate(P):
        e=W[v2-1][2]
        if n+1<len(P):
            lo=int(e*SR); hi=max(lo+1200,int(W[P[n+1][0]][1]*SR)); c=min(range(lo,hi-900,120),key=lambda z:(y[z:z+960]**2).sum())+480 if hi-lo>1000 else (lo+hi)//2
        else: c=j
        o=t-cur/SR; pp.append([round(W[u][1]+o,3),round(e+o,3)]); ww+=[[w[0].lower(),round(w[1]+o,3),round(w[2]+o,3)] for w in W[u:v2]]
        z=y[cur:c].copy(); f=240; z[:f]*=np.linspace(0,1,f); z[-f*3:]*=np.linspace(1,0,f*3); g=GAP[q][n] if n+1<len(P) else max(0,HOLD-(c/SR-e)); out+=[z,np.zeros(int(g*SR),np.float32)]; t+=len(z)/SR+int(g*SR)/SR; cur=c
    Q[q]={'s':round(pp[0][0]-(W[0][1]-i/SR)-PRE,3),'e':round(t,3),'w':ww,'p':pp,'c':next((i for i,x in enumerate(_s.S.get(q,'').split('|')) if '[calm]' in x),1)}
x=np.concatenate(out); sf.write(f'build/{NAME}.wav',x,SR); json.dump({'q':Q,'end':round(t,3)},open(f'film/tl_{NAME}.json','w'))
for q in Q:
    for n,(p,g) in enumerate(zip(SAY[q].split('|'),GAP[q])): print(q,n,'%6.2f-%6.2f'%tuple(Q[q]['p'][n]),p.strip(),'>%.1f'%g if g else '')
print('end',t)

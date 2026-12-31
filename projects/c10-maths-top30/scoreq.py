"""word scores of every new take: low = slow or unclear words"""
import sys,os,numpy as np
from cand import al
import say
for q in say.SAY:
    f=f'vo/m30_q{q}_1.mp3'
    if not os.path.exists(f): print('missing',q); continue
    y,W=al(f,' '.join(say.SAY[q].replace('|',' ').split()))
    print(q,round(float(np.mean([w[3]/max(3,len(w[0])) for w in W])),2),'low',[f'{w[0]}@{w[1]:.1f}:{w[3]:.0f}' for w in W if w[3]/max(3,len(w[0]))<-2.2],'long',[f'{w[0]}@{w[1]:.1f}={w[2]-w[1]:.1f}' for w in W if w[2]-w[1]>1.3],flush=True)

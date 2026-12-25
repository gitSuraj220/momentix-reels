"""script_v1.md -> vo_text.py. Digits become English words so the clone reads them right."""
import re
from num2words import num2words as nw
S='pgRz5COLMSBlaG5Fezay'
def num(m):
    s=m[0]
    if '.' in s:
        a,b=s.split('.'); return nw(int(a))+' point '+' '.join(nw(int(c)) for c in b)
    n=int(s)
    if 2020<=n<=2029: return 'twenty twenty '+nw(n-2020)
    return nw(n).replace(' and ',' ').replace('-',' ')
def sp(t):
    t=re.sub(r'(\d)([a-zA-Z])',r'\1 \2',t); t=re.sub(r'\bac\b','a c',t)
    t=t.replace(' A 1.41 hai',' Option A 1.41 hai')
    t=re.sub(r'\d+\.\d+|\d+',num,t)
    t=re.sub(r'\b([A-Z]{2,3})\b',lambda m:m[0] if m[0] in('MCQ','CBSE','HCF','LCM','AP','BPT') else ' '.join(m[0]),t)
    return re.sub(r'\s+',' ',t).strip()
t=open('script_v1.md').read()
hook=re.search(r'## HOOK\n\*\*VO:\*\* (.*)',t)[1]; rules=re.search(r'## RULES\n\*\*VO:\*\* (.*)',t)[1]
pack=re.search(r'## PACK.*\n\*\*VO:\*\* (.*)',t)[1]; end=re.search(r'## END\n\*\*VO:\*\* (.*)',t)[1]
link=re.findall(r'\*\*VO \(link\):\*\* (.*)',t)
q={int(a):b for a,b in re.findall(r'\*\*Q(\d+) ·.*\n\*\*VO:\*\* (.*)',t)}; assert len(q)==50
SEG={'hook':'#T1 '+sp(hook)+'\n#T2 '+sp(rules),'misc':'\n'.join(f'#T{i} {sp(x)}' for i,x in((3,pack),(4,link[0]),(5,link[1]),(6,end)))}
for a,b in((1,8),(9,16),(17,22),(23,29),(30,37),(38,46),(47,50)): SEG[f'b{a:02d}']='\n'.join(f'#Q{i} {sp(q[i])}' for i in range(a,b+1))
open('vo_text.py','w').write(f"S='{S}'\nSEGS={{\n"+''.join(f"{k!r}:(S,{v!r}),\n" for k,v in SEG.items())+'}\n')
print(sum(len(v) for v in SEG.values()),'chars')
for k,v in SEG.items(): print(f'== {k} {len(v)}\n'+re.sub(r'#Q\d+ ','',v))

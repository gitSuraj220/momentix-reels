"""script_v2.md -> vo_text.json: {seg:[line,...]} with digits as English words for the clone."""
import re,json
from num2words import num2words as nw
def num(m):
    s=m[0]
    if '.' in s: a,b=s.split('.'); return nw(int(a))+' point '+' '.join(nw(int(c)) for c in b)
    n=int(s)
    if n==2026: return 'twenty twenty six'
    return nw(n).replace(' and ',' ').replace('-',' ').replace(',','')
def sp(t):
    t=t.replace('bant-ta','bantta').replace('kat-te','kat te').replace('rho l by A','rho L by A').replace('Rho equals R A by l','Rho equals R A by L')
    t=re.sub(r'\bR1\b','R one',t); t=re.sub(r'\bR2\b','R two',t); t=re.sub(r'\bR3\b','R three',t)
    t=re.sub(r'\d+\.\d+|\d+',num,t); t=re.sub(r'\bAC\b','A C',t); return re.sub(r'\s+',' ',t).strip()
S={}; cur=None
KEY=[('0:00','hook'),('CITY MAP','map'),('LIGHT 1','cur'),('LIGHT 2','volt'),("### Ohm",'ohm'),('### Resistance kis','rho'),('### Trap: wire','pull'),('### Series','ser'),('### Parallel','par'),('### Mix','mix'),('### Ghar','home'),('LIGHT 5','heat'),('LIGHT 6','pow'),('RECAP','end')]
for l in open('script_v2.md'):
    if l.startswith('#'):
        for a,b in KEY:
            if a in l: cur=b; S[cur]=[]
    if l.startswith('VO:'): S[cur].append(sp(l[3:]))
json.dump(S,open('vo_text.json','w'),indent=1,ensure_ascii=False)
for k,v in S.items(): print(f'=={k} {len(v)} lines {sum(map(len,v))}'); print('\n'.join(v))
print(sum(len(x) for v in S.values() for x in v))

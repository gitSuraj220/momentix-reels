"""Resolve every cue of every spec against the aligned words. Run inside a project folder."""
import json, re, subprocess, sys, os
JS="const fs=require('fs');eval(fs.readFileSync('meta.js','utf8')+';'+fs.readFileSync('specs.js','utf8')+';process.stdout.write(JSON.stringify([META,SPECS]))')"
META, specs = json.loads(subprocess.run(['node','-e',JS],capture_output=True,text=True,check=True).stdout)
def cue(c, W):
    if isinstance(c,(int,float)) or re.match(r'^[\d.]+$',c): return float(c)
    m=re.match(r'^([^:+\-]+)(?::(\d+))?([+-][\d.]+)?$',c); w,n,off=m[1].lower(),int(m[2] or 1),float(m[3] or 0); k=0
    for x in W:
        if x['w']==w:
            k+=1
            if k==n: return x['s']+off
VAL=lambda s: sum((.5 if v=='½' else float(v[:-1])+.5 if v.endswith('½') else float(v)) for v in s.split('+') if v)
tot=0
for q,S in specs.items():
    if sys.argv[1:] and q not in sys.argv[1:]: continue
    D=json.load(open(f'scenes/{q}.json')); W=D['words']; bad=[]; ms=0; last={}
    pages=[cue(c,W) for c in S.get('pages',[])]
    if None in pages: bad.append('MISS page')
    for s in S.get('steps',[]):
        t=cue(s['at'],W); p=s.get('pg',0)
        if t is None: bad.append(f"MISS step {s['at']}"); continue
        if t<2.75: bad.append(f"early {s['at']}@{t:.1f}")
        if p in last and t<last[p]-.05: bad.append(f"order {s['at']}@{t:.1f}<{last[p]:.1f}")
        last[p]=t
        if pages and None not in pages:
            lo=pages[p-1] if p else -1; hi=pages[p] if p<len(pages) else 1e9
            if not lo-.05<=t<=hi: bad.append(f"page {s['at']}@{t:.1f} not in {lo:.1f}-{hi:.1f}")
        if s.get('mark') and (p==0 or S.get('pgMark')):
            ms+=VAL(s['mark'])
            if s.get('markAt'):
                tm=cue(s['markAt'],W)
                if tm is None: bad.append(f"MISS markAt {s['markAt']}")
                elif tm<t-.05 or tm>t+16: bad.append(f"markAt {s['markAt']}@{tm:.1f} vs step {t:.1f}")
    for a in ([S['ans']] if isinstance(S.get('ans'),dict) else S.get('ans') or []):
        if a.get('mark') and (S.get('pgMark') or not a.get('pg')):
            ms+=VAL(a['mark'])
            if cue(a['markAt'],W) is None: bad.append('MISS ans markAt')
    if S.get('opts'): ms=1; (cue(S.get('okAt','option'),W) is None) and bad.append('MISS okAt')
    elif abs(ms-S['m'])>.01 and not S.get('part'): bad.append(f"marks {ms} != {S['m']}")
    for k in ('notes','ans','pack','verdicts','paper','rows'):
        v=S.get(k) or []; 
        for a in ([v] if isinstance(v,dict) else v):
            if cue(a.get('at',0),W) is None: bad.append(f"MISS {k} {a['at']}")
    f=S.get('fig') or []
    for g in ([f] if isinstance(f,dict) else f):
        for a in re.findall(r'data-(?:at|out)="([^"]+)"',g['svg'])+[g.get('at',0)]:
            if cue(a,W) is None: bad.append(f'MISS fig {a}')
    if not os.path.exists(f"assets/paper/{S.get('img') or 'q'+str(S['n'])}.png") and not S.get('noPaper'): bad.append('no paper crop')
    tot+=S['m']; print(q,f"{D['end']}s",'OK' if not bad else bad)
print('total marks',tot)

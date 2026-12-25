"""Even timings from the script text, only for look tests until the real voice is aligned."""
import re,json,os
from vo_text import SEGS
c=lambda s:re.sub(r'\s+',' ',re.sub(r"[^A-Za-z0-9' ]",' ',s)).strip().lower().split()
for k,(v,t) in SEGS.items():
    p=re.split(r'#([QT]\d+)\s',t)[1:]
    for i in range(0,len(p),2):
        f=f'scenes/{p[i].lower()}.json'
        if os.path.exists(f): continue
        w=c(p[i+1]); json.dump({'end':round(.35+len(w)*.34+.8,2),'mock':1,'words':[{'w':x,'s':round(.35+j*.34,2),'e':round(.35+j*.34+.3,2)} for j,x in enumerate(w)]},open(f,'w'))

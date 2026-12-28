"""vertical copies of the long film's core.js + engine.js, 3D letter outlines, small.json (fonts + thumbnail)"""
import re,json,base64,io
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import DecomposingRecordingPen
L='../c10-electricity-long/'
s=open(L+'film/core.js').read()
def r(a,b,n=None):
    global s
    k=s.count(a); assert k>=1 and (n is None or k==n),(a[:80],k); s=s.replace(a,b)
r('Wd=Math.round(1920*SS),Hd=Math.round(1080*SS)','Wd=Math.round(1080*SS),Hd=Math.round(1920*SS)',1)
r('vec2(1./1920.,1./1080.)*15.','vec2(1./1080.,1./1920.)*13.',1); r('vec2(1920.,1080.)','vec2(1080.,1920.)')
open('film/core.js','w').write(s)
s=open(L+'film/engine.js').read()
r("import TL from '../timeline.json';","import TLA from '../timeline.json';const TL=TLA[window.VER||'yt'];",1)
r('(v.x+1)*960,(1-v.y)*540','(v.x+1)*540,(1-v.y)*960',1); r('Math.min(1890-w/2','Math.min(1050-w/2',1); r('Math.min(1050-h/2','Math.min(1890-h/2',1)
r('glc.width/1920','glc.width/1080',1); r('Math.min(1920,X+w+p)','Math.min(@,X+w+p)',1); r('Math.min(1080,Y+h+p)','Math.min(1920,Y+h+p)',1); r('Math.min(@','Math.min(1080',1)
r('x.drawImage(glc,0,0,1920,1080)','x.drawImage(glc,0,0,1080,1920)',1)
# hard cuts instead of one long flight
i=s.index('const kf=t=>{'); j=s.index('// fly():'); s=s[:i]+"""const SHOTS=[],SHK=[],shot=(t0,s,a,b,o={})=>SHOTS.push({t0,s,a:[...W(s,...a[0]).toArray(),...W(s,...a[1]).toArray(),a[2]],b:[...W(s,...b[0]).toArray(),...W(s,...b[1]).toArray(),b[2]],o});
const cur=t=>{let i=0;while(i<SHOTS.length-1&&SHOTS[i+1].t0<=t+1e-4)i++;return[SHOTS[i],SHOTS[i+1]?SHOTS[i+1].t0:END]};
const kf=t=>{const[S0,t1]=cur(t),u=cl((t-S0.t0)/(t1-S0.t0)),q=S0.o.ease==='in'?u*u:S0.o.ease==='io'?eio(u):S0.o.ease==='lin'?u:u*.55+.45*(1-Math.pow(1-u,2.4)),v=S0.a.map((p,i)=>mix(p,S0.b[i],q));for(const[ts,am]of SHK)if(t>=ts&&t<ts+.7){const e=am*Math.exp(-(t-ts)*8);v[0]+=e*Math.sin((t-ts)*71);v[1]+=e*Math.cos((t-ts)*83);v[3]+=e*.4*Math.sin((t-ts)*64)}return[...v,S0.o.ap??.3,S0.o.fd??0]};
"""+s[j:]
i=s.index('const setUp='); j=s.index('const mesh=(g,geo'); s=s[:i]+"const setUp=(o,t)=>{for(const[a,b,s]of o.wins)if(t>=a-1e-4&&t<b-1e-4)return[1,s];return[0,0]};\n"+s[j:]
r('return{C,TL,END,','return{shot,SHOTS,SHK,cur,C,TL,END,',1)
open('film/engine.js','w').write(s)
# letters
A=json.loads(open(L+'build/gpu/small.json').read()); f=TTFont(io.BytesIO(base64.b64decode(A['fonts']['anton']))); cm=f.getBestCmap(); gs=f.getGlyphSet(); G={}
for c in '0123456789MARKSWV?=ΩLTPX':
    if ord(c) not in cm: print('no glyph',c); continue
    p=DecomposingRecordingPen(gs); gs[cm[ord(c)]].draw(p); q=[]
    for op,a in p.value:
        if op=='qCurveTo':
            a=list(a); 
            for k in range(len(a)-1):
                e=a[k+1] if k==len(a)-2 else ((a[k][0]+a[k+1][0])/2,(a[k][1]+a[k+1][1])/2); q.append(['Q',*a[k],*e])
        elif op=='curveTo': q.append(['C',*[v for t in a for v in t]])
        elif op in('moveTo','lineTo'): q.append([op[0].upper(),*a[0]])
    G[c]=[gs[cm[ord(c)]].width,q]
json.dump({'cap':f['OS/2'].sCapHeight or 1400,'g':G},open('film/glyphs.json','w'))
A={'fonts':A['fonts'],'thumb':base64.b64encode(open('build/long_thumb.jpg','rb').read()).decode()}
import os; os.makedirs('build/gpu',exist_ok=True); json.dump(A,open('build/gpu/small.json','w')); open('build/assets.js','w').write('window.AS='+json.dumps(A))
print('ok',os.path.getsize('build/gpu/small.json'))

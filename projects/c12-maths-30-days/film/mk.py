"""builds film/stage.js from the electricity engine (renderer, post, 2D layer) without the city; glyphs.json; fonts.json"""
import json,base64,io
from fontTools.ttLib import TTFont
from fontTools import subset
from fontTools.pens.recordingPen import DecomposingRecordingPen
D='../c10-electricity-traps-short/film/'
c=open(D+'core.js').read(); e=open(D+'engine.js').read()
def cut(s,a,b): i=s.index(a); return s[i:s.index(b,i)]
A=c[:c.index('// ---- table + slab')]
A=A.replace('export async function core(){','import TLS from "../timeline_SUB.json";\nexport async function stage(W0){')
i=A.index('// sky'); j=A.index('// lights'); A=A[:i]+"""const SK={a:{value:new THREE.Color(W0.sky[0])},b:{value:new THREE.Color(W0.sky[1])},c:{value:new THREE.Color(W0.sky[2])}};
sc.add(new THREE.Mesh(new THREE.SphereGeometry(200,48,24),new THREE.ShaderMaterial({side:THREE.BackSide,depthWrite:false,fog:false,uniforms:SK,vertexShader:'varying vec3 p;void main(){p=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:'varying vec3 p;uniform vec3 a,b,c;void main(){vec3 d=normalize(p);float y=d.y;vec3 k=mix(b,a,smoothstep(0.,.55,y));k=mix(k,c,smoothstep(.02,-.25,y));k+=b*.6*exp(-dot(d-vec3(0.,.12,-1.),d-vec3(0.,.12,-1.))*2.6);gl_FragColor=vec4(k,1.);}'})));sc.fog.color.set(W0.fog||W0.sky[1]);sc.fog.near=26;sc.fog.far=95;
"""+A[j:]
A=A.replace("moon.position.set(-28,42,8);moon.target.position.set(0,0,-19)","moon.position.set(-9,20,12);moon.target.position.set(0,2,0)").replace("{left:-48,right:48,top:42,bottom:-42,near:1,far:130}","{left:-13,right:13,top:15,bottom:-13,near:1,far:60}").replace("HL=[-1.8,0,1.8]","HL=[]")
mats=cut(c,"const body=real(","\nfor(const a of[-1.05")
gl=cut(c,"const glass=(tint","\nconst strands")
post=cut(c,"// ---- post","return{THREE,RoundedBoxGeometry")
E1=cut(e,"const END=TL.end","// ---------- stations")
E2=cut(e,"const mesh=(g,geo","// ---------- props")
E3=cut(e,"const arrow3=(g","const trunk=")+cut(e,"const dial=(g","// ---------- 2D layer")
E4=cut(e,"// ---------- 2D layer","// ---------- main loop")
s=A+mats+'\n'+gl+'\nconst q90=Math.PI/2;\n'+post+"const C={glass,fin,bloom};const TL=TLS[window.VER||'yt'];\n"+E1+E2+E3+E4
s=s.replace('A,"Helvetica Neue"','A,Y,"Helvetica Neue"').replace('P,"Helvetica Neue"','P,Y,"Helvetica Neue"')
s+=open('film/stage_tail.js').read()
open('film/stage.tpl.js','w').write(s)
F='/usr/share/fonts/truetype/google-fonts/'
def font(p,chars):
    f=TTFont(p); o=subset.Options(); o.flavor='woff2'; o.layout_features=['kern','liga']; z=subset.Subsetter(o); z.populate(text=chars); z.subset(f); b=io.BytesIO(); f.flavor='woff2'; f.save(b); return base64.b64encode(b.getvalue()).decode()
ch=''.join(chr(i) for i in range(32,127))+'°²³⁰¹⁴⁵⁶⁷⁸⁹⁺⁻₀₁₂₃₄₅₆₇₈₉₊₋×÷−±≤≥≠→←↔⇌•…–—’‘“”√∞∫∂Δλμπθφψαβγεσρων₹½¼¾·∈∪∩∝✓✗ℓ′°ₑₐₒ'
fo={'p800':font(F+'Poppins-Bold.ttf',ch),'p700':font(F+'Poppins-Bold.ttf',ch),'anton':font(F+'ofl/anton/Anton-Regular.ttf',ch)}
import glob
dj=[p for p in glob.glob('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf')]; fo['sym']=font(dj[0],ch) if dj else ''
json.dump(fo,open('build/fonts.json','w'))
f=TTFont(F+'ofl/anton/Anton-Regular.ttf'); cm=f.getBestCmap(); gs=f.getGlyphSet(); G={}
for h in '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ+=?%-':
    p=DecomposingRecordingPen(gs); gs[cm[ord(h)]].draw(p); q=[]
    for op,a in p.value:
        if op=='qCurveTo':
            a=list(a)
            for k in range(len(a)-1):
                z=a[k+1] if k==len(a)-2 else ((a[k][0]+a[k+1][0])/2,(a[k][1]+a[k+1][1])/2); q.append(['Q',*a[k],*z])
        elif op=='curveTo': q.append(['C',*[v for t in a for v in t]])
        elif op in('moveTo','lineTo'): q.append([op[0].upper(),*a[0]])
    G[h]=[gs[cm[ord(h)]].width,q]
json.dump(G,open('film/glyphs.json','w'))
miss=lambda p:''.join(x for x in ch if ord(x) not in TTFont(p).getBestCmap()); print('poppins lacks',miss(F+'Poppins-Bold.ttf')); print('anton lacks',miss(F+'ofl/anton/Anton-Regular.ttf')); print({k:len(v) for k,v in fo.items()},f['OS/2'].sCapHeight,f['head'].unitsPerEm)

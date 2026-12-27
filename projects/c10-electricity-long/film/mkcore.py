"""sample/s.js -> film/core.js : same look, bigger city (72x62), 6 station plazas, no timeline."""
import re
s=open('sample/s.js').read()
def r(a,b,c=1):
    global s
    assert s.count(a)>=1,a[:90]; s=s.replace(a,b)
i=s.index("(async()=>{"); j=s.index("// ---- camera: one continuous move")
head=s[:i]; s=s[i+len("(async()=>{"):j]
r("await Promise.all(['800 40px P','700 40px P','400 60px A'].map(f=>document.fonts.load(f,'Aa0')));","")
s=re.sub(r"const T=\{.*?\};","",s,1)
r("getElementById('gl')","getElementById('gl')"); r("samples:4,depthTexture","samples:4,depthTexture")
# supersampling: 3D buffers can be larger than the 1080p output
r("const Wd=1920,Hd=1080","const SS=+(window.SS||1),Wd=Math.round(1920*SS),Hd=Math.round(1080*SS)"); r("new THREE.WebGLRenderTarget(960,540","new THREE.WebGLRenderTarget(Wd/2,Hd/2"); r("vec2 e=1./vec2(1920.,1080.)","vec2 e=1./vec2(textureSize(tD,0))")
r("Fog('#10151f',40,120)","Fog('#10151f',55,170)")
# slab + ground
r("RoundedBoxGeometry(44,1.3,38,5,.35)","RoundedBoxGeometry(74,1.3,64,5,.35)"); r(",1.5,.3),0,-.66,-7)",",1.5,.3),0,-.66,-19)"); r("-1.35,-7,0)","-1.35,-19,0)")
r("const gt=ctex(2816,2432,g=>{const k=64,X=x=>(x+22)*k,Y=z=>(z+26)*k;g.fillStyle='#2b2c2f';g.fillRect(0,0,2816,2432);","const gt=ctex(4032,3472,g=>{const k=56,X=x=>(x+36)*k,Y=z=>(z+50)*k;g.fillStyle='#2b2c2f';g.fillRect(0,0,4032,3472);")
r("for(let i=-4;i<4;i++)for(let j=-5;j<2;j++){const x=i*PX+.62","for(let i=-7;i<7;i++)for(let j=-10;j<0;j++){const x=i*PX+.62")
r("for(let i=-3;i<=3;i++)if(i%3){g.beginPath();g.moveTo(X(i*PX),Y(-23));g.lineTo(X(i*PX),Y(9));g.stroke()}for(const j of[-4.5,-9,-13.5,4.5]){g.beginPath();g.moveTo(X(-18.6),Y(j));g.lineTo(X(18.6),Y(j));g.stroke()}","for(let i=-6;i<=6;i++){g.beginPath();g.moveTo(X(i*PX),Y(-45));g.lineTo(X(i*PX),Y(0));g.stroke()}for(let j=-45;j<0;j+=4.5){g.beginPath();g.moveTo(X(-32.6),Y(j));g.lineTo(X(32.6),Y(j));g.stroke()}")
a=s.index(" g.setLineDash([]);g.fillStyle='#66625b'"); b=s.index("g.fillStyle='rgba(235,232,220,.7)';for(const i of")
s=s[:a]+""" g.setLineDash([]);for(const[x0,x1,z0,z1]of PL){g.fillStyle='#66625b';g.beginPath();g.roundRect(X(x0),Y(z0),(x1-x0)*k,(z1-z0)*k,50);g.fill();g.strokeStyle='#a9a498';g.lineWidth=9;g.stroke();g.strokeStyle='rgba(30,28,25,.5)';g.lineWidth=3;for(let x=Math.ceil(x0+.5);x<x1-.3;x++){g.beginPath();g.moveTo(X(x),Y(z0)+6);g.lineTo(X(x),Y(z1)-6);g.stroke()}for(let z=Math.ceil(z0+.5);z<z1-.3;z++){g.beginPath();g.moveTo(X(x0)+6,Y(z));g.lineTo(X(x1)-6,Y(z));g.stroke()}}
 """+s[b:]
r("for(const i of[-3,-2,2,3])for(const j of[-13.5,-9,-4.5,4.5])","for(const i of[-4,-3,-2,-1,1,2,3,4])for(let j=-31.5;j<-4;j+=4.5)")
r("PlaneGeometry(43.2,37.2)","PlaneGeometry(72,62)"); r("{map:gt}),2.2,.38,.22),0,.001,-7,0)","{map:gt}),2.2,.38,.22),0,.001,-19,0)"); s=re.sub(r"gt\.repeat\.set\(.*?\);gt\.offset\.set\(.*?\);","",s)
r("const SX=20,","const PL=[[-34.5,34.5,-4.2,11],[22.8,34.5,-33,-4.6],[-34.5,34.5,-49.2,-36.4],[-34.5,-22.8,-33,-4.6]],SX=20,")
# road loop
a=s.index("const rp=["); b=s.index("const road=new")
s=s[:a]+"const q=Math.PI/2,LX=28,LZ=-40.5,rp=[V3(7.4,.3,0),V3(14,.3,0),V3(20,.3,0)],arc=(cx,cz,a0,a1)=>{for(let i=0;i<=8;i++){const a=mix(a0,a1,i/8);rp.push(V3(cx+1.6*Math.cos(a),.3,cz+1.6*Math.sin(a)))}},ln=(...p)=>p.forEach(v=>rp.push(V3(v[0],.3,v[1])));arc(LX-1.6,-1.6,q,0);ln([LX,-10],[LX,-20],[LX,-30]);arc(LX-1.6,LZ+1.6,0,-q);ln([18,LZ],[8,LZ],[0,LZ],[-8,LZ],[-18,LZ]);arc(-LX+1.6,LZ+1.6,-q,-2*q);ln([-LX,-30],[-LX,-20],[-LX,-10]);arc(-LX+1.6,-1.6,-2*q,-3*q);ln([-20,0],[-14,0],[-7.4,0]);\n"+s[b:]
r("[road,700]","[road,1500]"); r("strands(road,3,.055,.05,2.6,420)","strands(road,3,.055,.05,2.0,900)"); r("(road,700,.27,24)","(road,1500,.27,20)"); r("const n=70,m=new","const n=130,m=new")
# districts = nearest station
a=s.index("const D=x=>"); b=s.index("uL={value:")
s=s[:a]+"const DC=[[19.5,-8],[24,-20],[14,-32],[-14,-32],[0,-10],[-24,-14]],dist=(x,z)=>{let b=0,m=1e9;DC.forEach((c,i)=>{const d=Math.hypot(x-c[0],z-c[1]);if(d<m){m=d;b=i}});return b},"+s[b:]
r("*.13-h*.45","*.085-h*.45")
r("const free=(x,z)=>!(z>-4.6&&Math.abs(x)<9.4)&&!(z<-13.4&&Math.abs(x)<4.7)&&z<9;","const free=(x,z)=>z<-4.6&&z>-36.2&&Math.abs(x)<22.8;")
r("for(let i=-4;i<4;i++)for(let j=-5;j<2;j++){const x0","for(let i=-5;i<5;i++)for(let j=-8;j<-1;j++){const x0"); r("back=cl((-z-2)/16)","back=1-cl(Math.hypot(x/22,(z+20)/16))")
r("(1.2+back*4.2);if(z>-1)h=Math.min(h,1.7);","(1.2+back*5.2);")
r("for(let i=0;i<22;i++){const a=i%11,s=i<11?-1:1;tr.push([s*(8.3),-3+a*1.1,.26+rnd()*.12])}","for(let i=0;i<30;i++)for(const s of[-1,1]){tr.push([s*(9.6),-3.6+(i%4)*.9,.24+rnd()*.12]);if(i<26){tr.push([-31+i*2.45,-4.35,.2+rnd()*.1]);tr.push([-31+i*2.45,-36.2,.2+rnd()*.1])}if(i<11)tr.push([s*22.6,-6.5-i*2.6,.2+rnd()*.1])}")
a=s.index("const lp=[];"); b=s.index("inst(new THREE.CylinderGeometry(.022")
s=s[:a]+"const lp=[];for(let i=-4;i<=4;i++)for(let j=0;j<14;j++)lp.push([i*PX+.72,-6-j*2.25]);for(let i=0;i<13;i++){lp.push([-30+i*5,-3.9]);lp.push([-30+i*5,-36.7])}for(let i=0;i<6;i++)for(const s of[-1,1])lp.push([s*23.2,-7-i*5]);\n"+s[b:]
# old battery out, sign stays
a=s.index("// battery tower"); b=s.index("// neon sign"); s=s[:a]+s[b:]
r("{left:-27,right:27,top:24,bottom:-24,near:1,far:75}","{left:-48,right:48,top:42,bottom:-42,near:1,far:130}"); r("moon.position.set(-16,24,12);moon.target.position.set(0,0,-7)","moon.position.set(-28,42,8);moon.target.position.set(0,0,-19)"); r("mapSize.set(4096,4096)","mapSize.set(window.SM||4096,window.SM||4096)")
# lens: 2D fuse/other layers are drawn later on a 2D canvas
r("vec2 px=vec2(1./1920.,1./1080.)*15.","vec2 px=vec2(1./1920.,1./1080.)*15."); r("vec2 e=vec2(1./1920.,1./1080.);vec3 bl","vec2 e=1./vec2(textureSize(tDiffuse,0));vec3 bl"); r("vec2(960.,540.)).x;ao","vec2(textureSize(tA,0))).x;ao")
r("DC=[[19.5,-8]","DC=[[17,-8]")
a=s.index("strands(road,3"); b=s.index("for(const s of[-1,1]){add(new THREE.CylinderGeometry(.115")
s=s[:a]+"""const STN=[[17,0],[28,-20.25],[14,-40.5],[-14,-40.5],[-17,0],[-28,-20.25]],near=p=>STN.findIndex(c=>Math.hypot(p.x-c[0],p.z-c[1])<8.5),plain=STN.map(()=>[]);
{const N=1600,P=road.getSpacedPoints(N);let run=[P[0]],k=near(P[0]);const flush=()=>{if(run.length<4)return;const c=new THREE.CatmullRomCurve3(run),n=run.length,go=(g,m,o)=>{const x=add(g,m,0,0,0,m===cu);x.renderOrder=o;if(k>=0)plain[k].push(x)};go(new THREE.TubeGeometry(c,n,.27,20),pvcR,3);go(new THREE.TubeGeometry(c,n,.085,8),cu,0)};for(let i=1;i<=N;i++){const j=near(P[i]);run.push(P[i]);if(j!==k){flush();run=[P[i]];k=j}}flush()}
"""+s[b:]
r("new THREE.DepthTexture(Wd,Hd)","new THREE.DepthTexture(Wd,Hd,THREE.FloatType)"); r("Wd/Hd,.1,260)","Wd/Hd,.3,260)"); r("new THREE.Vector2(.1,260)","new THREE.Vector2(.3,260)"); r("CircleGeometry(150,64)","CircleGeometry(196,96)")
r("gl_FragColor=vec4(vec3(clamp(1.-o/14.*2.3,0.,1.)),1.);","gl_FragColor=vec4(vec3(mix(clamp(1.-o/14.*2.3,0.,1.),1.,smoothstep(38.,60.,-p.z))),1.);")
r("steel=real(std('#c9ccd2',.24,1),12,.12,.12)","steel=real(std('#c3c6cc',.30,.95),12,.05,.05)")
r("brass=real(std('#c9973f',.28,1),9,.25,.15)","brass=real(std('#cfa24e',.30,.95),9,.06,.05)")
s=head+"export async function core(){\n"+s+"\nreturn{THREE,RoundedBoxGeometry,V3,cl,lin,eo,eio,mix,rnd,R,sc,cam,ctex,moon,hemi,HL,std,real,add,steel,brass,cer,body,cu,pvc,pvcR,glass,strands,coilC,cordR,cordL,road,poly,L,TOT,at,uH,uT,uL,uC,LITF,NOI,balls,NB,bo,sw,sign,signM,sgb,SG,frost,dust,rt,comp,bloom,fin,aoM,aoS,aoC,aoT,DC,STN,near,plain,rings,inst,mo,pts,CY,q,Wd,Hd,SS}}\n"


s=open('film/core.js').read() if False else s
import re as _r
x=s.index("{const n=130,m=new THREE.InstancedMesh"); y=s.index("}\n",x)
s=s[:x]+"let rings;{const n=130,m=rings=new THREE.InstancedMesh"+s[x+len("{const n=130,m=new THREE.InstancedMesh"):]
s=s.replace('m.setMatrixAt(i,o.matrix)}m.castShadow=true;sc.add(m)}','if(near(o.position)>=0)o.matrix.makeScale(0,0,0);m.setMatrixAt(i,o.matrix)}m.castShadow=true;sc.add(m)}',1)
open('film/core.js','w').write(s)
# NaN guard: one bad pixel would spread through the bloom as a black box
s=open('film/core.js').read()
a='pow(1.-d,'; assert a in s; s=s.replace(a,'pow(max(0.,1.-d),')
b="comp.addPass(new TexturePass(rt.texture));"; assert b in s
s=s.replace(b,"""comp.addPass(new TexturePass(rt.texture));comp.addPass(new ShaderPass({uniforms:{tDiffuse:{value:null}},vertexShader:'varying vec2 v;void main(){v=uv;gl_Position=vec4(position.xy,0.,1.);}',fragmentShader:`varying vec2 v;uniform sampler2D tDiffuse;bool bad(vec3 c){uvec3 u=floatBitsToUint(c)&uvec3(0x7fffffffu);return u.x>=0x7f800000u||u.y>=0x7f800000u||u.z>=0x7f800000u;}void main(){vec3 c=texture2D(tDiffuse,v).rgb;if(bad(c)){vec2 e=2./vec2(textureSize(tDiffuse,0));vec3 s=vec3(0.);float n=0.;for(int i=-2;i<=2;i++)for(int j=-2;j<=2;j++){vec3 k=texture2D(tDiffuse,v+vec2(float(i),float(j))*e).rgb;if(!bad(k)){s+=k;n+=1.;}}c=n>0.?s/n:vec3(0.);}gl_FragColor=vec4(clamp(c,0.,40.),1.);}`}));""")
open('film/core.js','w').write(s)

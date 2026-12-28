import {engine} from './engine.js';import GL from './glyphs.json';
(async()=>{const AS=window.AS;await Promise.all([['P','800','p800'],['P','700','p700'],['A','400','anton']].map(async([n,w,k])=>{const f=new FontFace(n,Uint8Array.from(atob(AS.fonts[k]),c=>c.charCodeAt(0)),{weight:w});await f.load();document.fonts.add(f)}));
const th=await new Promise((r,j)=>{const i=new Image();i.onload=()=>r(i);i.onerror=j;i.src='data:image/jpeg;base64,'+AS.thumb});
const E0=await engine(),{shot,SHOTS,SHK,cur,C,TL,END,ev,c,S,E,win,pop,W,set,mesh,rod,pipe,wire,em,GOLD,flow,arrow3,stand,trunk,tunnel,jitter,dial,glow,bulb,box,sph,cyl,x,COL,bx,rr,glassP,ov,at2,P2,chip,big,card,UPD,spot,fillL,fnt}=E0,{THREE,V3,cl,lin,eo,eio,mix,rnd,std,real,steel,brass,body,cu,pvc,pvcR,ctex}=C;
const IG=(window.VER||'yt')==='ig',tt=new THREE.Texture(th);tt.colorSpace=THREE.SRGBColorSpace;tt.anisotropy=8;tt.needsUpdate=true;
// ---------- 3D letters
const K=1/1760,letter=(ch,h,d,bev)=>{const sp=new THREE.ShapePath();for(const[o,...p]of GL.g[ch][1]){const q=p.map(v=>v*K*h);o==='M'?sp.moveTo(...q):o==='L'?sp.lineTo(...q):o==='Q'?sp.quadraticCurveTo(...q):sp.bezierCurveTo(...q)}return new THREE.ExtrudeGeometry(sp.toShapes(),{depth:d,bevelEnabled:true,bevelThickness:bev,bevelSize:bev,bevelSegments:4,curveSegments:14})};
const T3=(g,s,h,mats,d=.5,o={})=>{const G=new THREE.Group();g.add(G);let X=0;const L=[],gap=(o.gap??.05)*h;for(const ch of s){if(ch===' '){X+=h*.3;continue}const m=mesh(G,letter(ch,h,d,o.bev??.035*h),mats);m.position.set(X,0,-d/2);L.push(m);X+=GL.g[ch][0]*K*h+gap}L.forEach(m=>m.position.x-=(X-gap)/2);G.L=L;G.w=X;return G};
const MY=[std('#ffc91f',.34,.12,{emissive:'#ff9d00',emissiveIntensity:.20}),std('#8f5a08',.42,.3)],MW=[std('#f2f3f6',.38,.05,{emissive:'#ffffff',emissiveIntensity:.05}),std('#5d6675',.45,.3)],MR=[std('#f0352b',.36,.08,{emissive:'#ff1a10',emissiveIntensity:.18}),std('#701410',.45,.25)],MG=[std('#35d97a',.36,.08,{emissive:'#12b455',emissiveIntensity:.18}),std('#0d5a30',.45,.25)];
// ---------- 2D helpers for a phone screen
const word=(a,b,s,Y,z,o={})=>{if(o.snd)ev(a,o.snd,o.g||0);ov(a,b,t=>{const f=o.f||'A',B=bx(s,z,COL[o.c||'w'],f),pd=o.bg?z*.3:0,k=Math.min(1,(o.w||980)/(B.w+pd*2)),sc=(o.soft?pop(t,a):mix(1.65,1,eo(lin(t,a,a+.15))))*k*(1+.010*Math.sin(t*5));at2(o.X||540,Y,sc,win(t,a,b,.07),o.r||0,()=>{x.shadowColor='rgba(0,0,0,.85)';x.shadowBlur=36;x.shadowOffsetY=8;if(o.bg){x.fillStyle=o.bg;rr(-B.w/2-pd,-B.u*.5-z*.22,B.w+pd*2,B.u+z*.44,z*.16);x.fill();x.shadowColor='transparent'}else if(f==='A'){x.lineJoin='round'}B.dr(-B.w/2,B.u*.5-(B.u>z?z*.0:0))})})};
const cross=(a,b,X,Y,w,h)=>{ev(a,'slash');ov(a,b,t=>{const q=eo(lin(t,a,a+.13)),p=eo(lin(t,a+.08,a+.2));x.globalAlpha*=win(t,a-.1,b,.07);x.lineCap='round';x.lineWidth=26;x.strokeStyle='#ff2d23';x.shadowColor='rgba(0,0,0,.6)';x.shadowBlur=20;x.beginPath();x.moveTo(X-w/2,Y-h/2);x.lineTo(X-w/2+w*q,Y-h/2+h*q);x.stroke();if(p>0){x.beginPath();x.moveTo(X+w/2,Y-h/2);x.lineTo(X+w/2-w*p,Y-h/2+h*p);x.stroke()}})};
const galat=(a,b,Y)=>{SHK.push([a,.16]);word(a,b,'GALAT!',Y,230,{bg:'#e5281f',r:-.07,snd:'galat'});ov(a,a+.35,t=>{x.fillStyle=`rgba(255,30,20,${.34*(1-lin(t,a,a+.35))})`;x.fillRect(0,0,1080,1920)})};
const t=TL.lines,G={};
// ---------- times
const s2=c('a','is')-.04,s3=c('a','seven')-.12,s4=S('b')-.05,w1=S('w1'),kh=c('w2','kheench')-.08,ln=c('w2','length')-.02,db=c('w2','double'),w3=S('w3')-.04,w4=S('w4')-.02,w5=S('w5')-.02,
p1=S('p1')-.05,pn=c('p2','one')-.1,rk=c('p2','ruk')-.12,p3=S('p3')-.05,ul=c('p3','ulta')-.05,mb=c('p3','mat')-.06,l1=S('l1')-.06,l2=c('l2','likha')-.05,l22=c('l2','hundred',2)-.12,l3=S('l3')-.04,ch=c('l3','chalaya')-.12,l4=S('l4')-.05,l5=S('l5')-.05,l6=S('l6')-.02,l7=S('l7')-.05,cm=c('l7','comment')-.08,
q1=S('t1')-.05,q2=S('t2')-.05,q3=S('t3')-.05,q4=S('t4')-.05,qi=c('t4','i')-.08,e1=IG?S('i1')-.05:S('y')-.05,e2=IG?S('i2')-.05:c('y','related')-.25;
// ---------- HOOK: 7 MARKS drops into the city
const LT=[.42,.78];
set('seven','H',[[0,s2],[s3,s4]],9,g=>{const B=T3(g,'MARKS',1.62,MW,.8),A=T3(g,'7',5.6,MY,1.25),N=90,m=new THREE.InstancedMesh(new THREE.DodecahedronGeometry(1,0),std('#6b665e',.9,0),N),o=new THREE.Object3D(),P=[...Array(N)].map((_,i)=>[rnd()*6.283,1.5+rnd()*4.5,2+rnd()*5.5,.03+rnd()*.09,i%2,rnd()*9]);m.castShadow=true;m.frustumCulled=false;g.add(m);const ring=[0,1].map(()=>{const r=mesh(g,new THREE.RingGeometry(.86,1,64).rotateX(-Math.PI/2),new THREE.MeshBasicMaterial({color:'#ffd9a0',transparent:true,depthWrite:false}),0,.06,7,0);return r});const lp=new THREE.PointLight('#ffb84a',0,16,1.6);lp.position.set(0,4,10.5);g.add(lp);
 return t=>{const f=(L,h,d)=>{if(t<L){const u=cl((t-L+d)/d);return h*(1-u*u)}return .22*Math.exp(-(t-L)*9)*Math.abs(Math.sin((t-L)*17))};B.position.set(0,f(LT[0],3.2,.42)+.05,7);A.position.set(0,1.95+f(LT[1],4.6,.5),7);const sq=1-.10*Math.exp(-Math.max(0,t-LT[1])*12)*(t>LT[1]?1:0);A.scale.y=sq;A.rotation.y=.10*Math.sin(t*1.1);
 for(let i=0;i<N;i++){const[a,v,u,r,w,k]=P[i],T0=LT[w],d=t-T0;if(d<0||d>1.6){o.scale.setScalar(1e-5);o.position.set(0,-9,0)}else{o.position.set(Math.cos(a)*(1.2+v*d)*1.2,Math.max(.05,.2+u*d*(w?1:.7)-6.5*d*d),7+Math.sin(a)*(.6+v*d));o.rotation.set(d*k,d*k*1.3,0);o.scale.setScalar(r*(1-lin(d,1.2,1.6)))}o.updateMatrix();m.setMatrixAt(i,o.matrix)}m.instanceMatrix.needsUpdate=true;ring.forEach((r,i)=>{const d=t-LT[i];r.visible=d>0&&d<.6;r.scale.setScalar(1.5+eo(cl(d/.6))*7);r.material.opacity=.5*(1-cl(d/.6))});lp.intensity=3+16*Math.exp(-Math.max(0,t-LT[1])*5)*(t>LT[1]?1:0)}});
ev(.02,'fall');ev(LT[0],'land');ev(LT[1],'slam');ev(LT[1]+.12,'debris');SHK.push([LT[0],.10],[LT[1],.30]);
shot(0,'H',[[-2.4,2.4,27],[0,4.5,6],38],[[-1.0,2.0,24],[0,4.2,6],38],{ap:.12});
shot(s2,'H',[[-2.1,2.9,2.2],[-1.0,2.3,0],40],[[.6,2.75,2.0],[.9,2.3,0],40],{ap:.5,ease:'lin'});
shot(s3,'H',[[9.5,6.4,23.5],[0,4.3,6],37],[[6.6,4.8,22],[0,4.2,6],37],{ap:.12});
shot(s4,'H',[[0,37,27],[0,0,-15],48],[[0,30,21],[0,0,-15],48],{ap:0,ease:'lin'});
word(.90,s2,'LAST YEAR KA BOARD PAPER',290,88,{bg:'#101626',c:'w',snd:'paper'});
word(s2+.05,s3,'ELECTRICITY',470,210,{c:'i',snd:'pop'});word(s2+.3,s3,'SIRF 1 CHAPTER',1330,96,{bg:'#101626',soft:1,snd:'pop'});
word(s3+.08,s4,'1 CHAPTER = {i:7 MARKS}',330,120,{f:'A',snd:'ding'});
word(s4+.05,w1-.05,'4 TRAP',560,330,{c:'i',snd:'hit'});word(c('b','jao')-.05,w1-.05,'COUNT KARTE JAO',820,110,{bg:'#e5281f',soft:1,snd:'pop'});
// ---------- counter, always at the top
const TR=[w1-.05,p1,l1,q1];
ov(s4+.3,e1,t=>{const n=TR.filter(a=>t>=a).length,al=win(t,s4+.3,e1,.12);x.globalAlpha=al;const w=430,X=540-w/2,Y=172;glassP(X,Y,w,84,42,'#ffffff44');const B=bx(`TRAP {i:${n}}/4`,46);B.dr(X+34,Y+58);for(let i=0;i<4;i++){const on=n>i,p=on?1+.8*Math.exp(-(t-TR[i])*5):1;x.fillStyle=on?COL.i:'rgba(255,255,255,.22)';if(on){x.shadowColor=COL.i;x.shadowBlur=18}x.beginPath();x.arc(X+w-150+i*38,Y+42,12*p,0,7);x.fill();x.shadowBlur=0}});
const tag=(a,b,n)=>word(a+.02,b,'TRAP '+n,400,250,{bg:'#e5281f',r:-.04});
// ---------- TRAP 1: the wire is pulled
const PU=t=>eio(lin(t,kh+.05,db+.15));
const wset=(g)=>{mesh(g,box(11.5,.5,3,.1),body,0,.25,0);mesh(g,box(10.8,.1,.5,.03),steel,0,.55,0);const cop=real(std('#c98058',.40,.85),5,.07,.05),b=rod(g,cop),J=[-1,1].map(()=>{const q=new THREE.Group();g.add(q);mesh(q,box(1.0,2.6,1.7,.1),steel,0,1.3,0);mesh(q,box(.5,.5,2.1,.08),std('#c8392e',.4,.2),0,2.4,0);const bo=mesh(q,new THREE.CylinderGeometry(.16,.16,.2,6).rotateX(Math.PI/2),brass,0,1.55,.92);return q}),a=[-1,1].map(()=>arrow3(g,'#ffc52e',1.4)),dm=arrow3(g,'#ffffff',1,1),gh=arrow3(g,'#9fd8ff',1,1);
 return t=>{const u=PU(t),L=mix(3.4,6.8,u),r=mix(.66,.66/Math.SQRT2,u),y=2.0,wb=.02*Math.sin(t*60)*(u>0&&u<1?1:0);b.to(V3(-L/2,y+wb,0),V3(L/2,y+wb,0),r);J.forEach((q,i)=>{const s=i?1:-1;q.position.set(s*(L/2+.35),.45,0)});const w=win(t,kh-.05,db+.35,.12);a.forEach((q,i)=>{const s=i?1:-1;q.to(V3(s*(L/2+1.1),y,0),V3(s*(L/2+1.1+1.1*w),y,0),.12,w)});dm.to(V3(-L/2,3.35,0),V3(L/2,3.35,0),.05,t>ln-.02&&t<w3-.01?1:0);gh.to(V3(-1.7,.95,1.3),V3(1.7,.95,1.3),.04,t>ln+.1&&t<w3-.01?1:0)}};
set('wire','S3',[[w1-.05,w5]],8,wset);
shot(w1-.05,'S3',[[-5.0,3.4,4.4],[-.6,2.4,0],48],[[-2.4,2.9,5.8],[-.2,2.4,0],48],{ap:.4});
SHOTS.sort((a,b)=>a.t0-b.t0);shot(kh,'S3',[[5.4,3.2,5.2],[.2,2.1,0],50],[[7.6,3.6,7.0],[.1,2.1,0],50],{ap:.25});
shot(ln,'S3',[[0,5.6,17.5],[0,2.4,0],44],[[0,6.4,21],[0,2.4,0],44],{ap:.1});
shot(w3,'S3',[[-9.6,3.6,4.2],[-1.2,2.7,0],44],[[-8.8,3.4,4.9],[-1.0,2.7,0],42],{ap:.35});
const wk=S('w2')-.03,bp=S('l2')-.03;shot(wk,'S3',[[1.9,5.0,6.6],[.3,2.2,0],50],[[3.4,3.6,6.0],[.3,2.3,0],50],{ap:.3});tag(w1-.05,wk,1);word(wk+.02,kh,'COPPER WIRE',400,170,{c:'i',snd:'pop'});ev(kh+.05,'stretch');
word(kh+.02,ln,'KHEENCHO!',400,190,{c:'i',snd:'pop'});
chip(ln+.1,w3-.02,'ℓ',()=>{const p=P2(W('S3',0,.95,1.3));return[p[0],p[1]+75]},{z:60,snd:'tick'});chip(db-.05,w3-.02,'{i:2ℓ}',()=>{const p=P2(W('S3',0,3.35,0));return[p[0],p[1]-80]},{z:84,c:'i',snd:'ding'});
word(db-.05,w3-.02,'LENGTH DOUBLE',420,150,{snd:0});
word(w3+.05,w5-.02,'RESISTANCE',400,150,{c:'w',snd:'hit'});word(c('w3','double')-.05,w5-.02,'2 GUNA?',600,230,{c:'i',snd:'why'});cross(w4,w5-.02,540,600,640,210);galat(w4+.03,w5-.02,1270);
// 4 guna
set('four','S3',[[w5,p1]],8,g=>{const f=T3(g,'4R',4.6,MG,1.1),r=T3(g,'R',1.7,MR,.6);return t=>{const q=pop(t,w5,.28);f.scale.setScalar(Math.max(.001,q));f.position.set(.2,.05,1.2);f.rotation.y=-.25+.3*lin(t,w5,p1);r.position.set(-3.3,.05,3.0);r.rotation.y=.3}});
shot(w5,'S3',[[1.6,1.6,14.5],[0,3.4,0],42],[[.4,1.8,16.5],[0,3.4,0],42],{ap:.15});SHK.push([w5+.05,.14]);
word(w5+.02,p1,'4 GUNA',400,240,{c:'g',snd:'slam'});chip(w5+.16,p1,'{i:ℓ} ×2',()=>[330,1330],{c:'i',z:64,snd:'tick'});chip(w5+.32,p1,'A ÷2',()=>[750,1330],{z:64,snd:'tick'});
// ---------- TRAP 2: parallel
const YM=3.4,O=1.75,lane=s=>[V3(-3.4,YM,0),V3(-2.5,YM+s*O,0),V3(2.5,YM+s*O,0),V3(3.4,YM,0)],RK=new THREE.Color('#8a4a38');
set('par','S4',[[p1,pn],[mb,l1]],9,g=>{const A=[V3(-9,YM,0),V3(-3.4,YM,0)],B=[V3(3.4,YM,0),V3(9,YM,0)];for(const q of[A,B]){pipe(g,q,pvcR,.36);wire(g,q,.04)}for(const s of[1,-1]){pipe(g,lane(s),pvcR,.33);wire(g,lane(s),.035)}const tn=[tunnel(g),tunnel(g)];flow(g,A,2.4,{r:.2,sp:.75});flow(g,B,2.4,{r:.2,sp:.75});flow(g,lane(1),.9,{r:.2,sp:.75,n:14,jit:jitter(-1.5,1.5,.24)});flow(g,lane(-1),1.8,{r:.2,sp:.75,n:14,jit:jitter(-.9,.9,.24)});for(const X of[-5,5])stand(g,X,YM,0,.36);return t=>{tn[0].set({x:0,y:YM+O,L:3.0,r:.62,col:RK,t,on:1});tn[1].set({x:0,y:YM-O,L:1.7,r:.62,col:RK,t,on:1})}});
shot(p1,'S4',[[-6.4,5.2,9.6],[-.6,4.3,0],50],[[-3.6,4.9,12],[-.1,4.5,0],50],{ap:.25});
tag(p1,c('p2','parallel')-.03,2);word(c('p2','parallel'),pn,'PARALLEL',400,190,{c:'i',snd:'pop'});
chip(p1+.25,pn,'{r:6 Ω}',W('S4',0,YM+O,.6),{line:0,dy:-110,c:'r',z:54,snd:'tick'});chip(p1+.4,pn,'{r:3 Ω}',W('S4',0,YM-O,.6),{line:0,dy:110,c:'r',z:54,snd:'tick'});
// the answer sheet
const paper=(a,b,Y,h,L)=>{ev(a,'paper');ov(a,b,t=>{const q=eo(lin(t,a,a+.22));at2(540,Y+(1-q)*160,mix(.9,1,q),win(t,a,b,.08),-.02,()=>{const w=900;x.save();x.shadowColor='rgba(0,0,0,.6)';x.shadowBlur=50;x.shadowOffsetY=18;x.fillStyle='#fbf8ee';rr(-w/2,-h/2,w,h,16);x.fill();x.restore();x.strokeStyle='#bcd0ea';x.lineWidth=2;for(let y=-h/2+96;y<h/2-20;y+=78){x.beginPath();x.moveTo(-w/2+20,y);x.lineTo(w/2-20,y);x.stroke()}x.strokeStyle='#e99';x.beginPath();x.moveTo(-w/2+80,-h/2);x.lineTo(-w/2+80,h/2);x.stroke();L.forEach(([ts,s,z,y,col])=>{if(t<ts)return;const B=bx(s,z,col||'#1c2f7a'),k=eio(lin(t,ts,ts+.3));x.save();x.beginPath();x.rect(-w/2,-h/2,w/2-B.w/2-30+(B.w+60)*k,h);x.clip();B.dr(-B.w/2+20,-h/2+y);x.restore()})})})};
paper(pn,p3,830,760,[[pn+.05,'\\f{1}{R} = \\f{1}{6} + \\f{1}{3}',112,230],[c('p2','r')-.1,'\\f{1}{R} = \\f{1}{2}',140,520]]);ev(pn+.08,'write');ev(c('p2','r')-.08,'write');
shot(pn,'S4',[[-1.0,3.6,7.4],[-1.0,3.2,0],50],[[1.0,3.6,6.6],[1.0,3.2,0],50],{ap:.9,ease:'lin'});shot(rk,'S4',[[2.6,4.2,8.6],[.6,3.2,0],50],[[1.6,4.0,7.6],[.4,3.2,0],50],{ap:.9,ease:'lin'});
E0.SETS.find(s=>s.name==='par').wins=[[p1,p3,'S4'],[mb,l1,'S4']];
word(rk+.02,p3,'YAHIN RUK GAYE?',1330,130,{bg:'#e5281f',r:-.03,snd:'why'});ov(rk,p3,t=>{const q=eo(lin(t,rk,rk+.3));x.globalAlpha=win(t,rk,p3,.07);x.strokeStyle='#ff2d23';x.lineWidth=12;x.lineCap='round';x.beginPath();x.ellipse(560,935,330,150,-.03,-1.9,-1.9+6.5*q);x.stroke()});
// the fraction turns over
set('flip','S4',[[p3,mb]],9,g=>{mesh(g,box(8.8,.45,4.4,.1),body,0,.22,0);const LQ=new THREE.Group(),RQ=new THREE.Group();g.add(LQ,RQ);LQ.position.set(-1.95,4.0,0);RQ.position.set(1.95,4.0,0);const mk=(Q,a,b,ma,mb2)=>{const A=T3(Q,a,2.2,ma,.6),B=T3(Q,b,2.2,mb2,.6),D=mesh(Q,box(2.0,.24,.6,.06),MW[0],0,0,0);return{A,B,D}},l=mk(LQ,'1','R',MW,MR),r=mk(RQ,'1','2',MW,MG),eq=T3(g,'=',2.0,MW,.6);eq.position.set(0,3.1,0);return t=>{const q=eio(lin(t,ul,ul+.55)),a=q*Math.PI,k=1-eo(lin(t,ul+.6,ul+.85));for(const[o,Q]of[[l,LQ],[r,RQ]]){const p=(m,s)=>{m.position.set(0,Math.cos(a)*1.75*s-1.1,Math.sin(a)*2.2*s)};p(o.A,1);p(o.B,-1);o.D.rotation.x=a;const z=mix(1,.001,1-k);o.A.scale.setScalar(Math.max(.001,z));o.D.scale.setScalar(Math.max(.001,z));const e=1-k;o.B.position.y=mix(o.B.position.y,-1.55,e);o.B.scale.setScalar(1+.42*e)}}});
shot(p3,'S4',[[-3.0,3.4,18],[0,4.6,0],42],[[1.6,4.6,18.6],[0,4.7,0],42],{ap:.15,ease:'lin'});
word(p3+.03,ul-.02,'AAKHIRI STEP',420,150,{snd:'pop'});word(ul,mb,'ULTA KARO!',420,210,{c:'i',snd:'flip'});ev(ul+.55,'clunk');
shot(mb,'S4',[[5.6,5.2,9.8],[.6,4.5,0],50],[[3.4,4.9,12],[.1,4.7,0],50],{ap:.25});word(mb+.02,l1,'{g:R = 2 Ω}',430,250,{snd:'win',f:'A'});word(c('p3','bhoolo')-.05,l1,'MAT BHOOLO',1330,130,{bg:'#12803f',soft:1,snd:'pop'});
// ---------- TRAP 3: the bulb
const lab=ctex(1024,512,g=>{g.clearRect(0,0,1024,512);g.fillStyle='#ffffff';g.textAlign='center';g.font='800 190px P';g.fillText('220 V',512,220);g.fillText('100 W',512,430)});
const BR=t=>t<ch?.45:mix(.45,.20,eio(lin(t,ch,ch+.35)));
set('bulb','S6',[[l1,l3],[ch,q1]],9,g=>{mesh(g,new THREE.CylinderGeometry(1.7,1.95,.5,64),body,0,.25,0);mesh(g,new THREE.CylinderGeometry(.95,1.1,.5,48),std('#1d1e22',.5,.1),0,.7,0);const b=bulb(g,2.0);b.G.position.y=1.25;const s=mesh(b.G,new THREE.SphereGeometry(1.012,48,24,Math.PI*.5-.62,1.24,1.74,.62),new THREE.MeshBasicMaterial({map:lab,transparent:true,depthWrite:false}),0,1.55,0,0);s.renderOrder=6;s.visible=true;G.lab=s;return t=>{b.set(BR(t),t);s.visible=t>=l2&&t<l3;s.rotation.y=Math.atan2(C.cam.position.x-W('S6',0,0,0).x,C.cam.position.z-W('S6',0,0,0).z)-g.rotation.y;s.material.color.setScalar(1.0)}});
shot(l1,'S6',[[-3.4,2.2,6.6],[0,4.4,0],50],[[-1.4,3.0,8.6],[0,4.5,0],50],{ap:.5});
shot(l2,'S6',[[1.5,4.0,7.6],[0,3.9,0],44],[[.7,4.0,6.4],[0,3.9,0],44],{ap:.3});
shot(l22,'S6',[[-3.0,3.0,8.4],[0,3.9,0],46],[[-1.8,3.2,7.8],[0,3.9,0],46],{ap:.3});
shot(bp,'S6',[[3.4,6.4,6.4],[0,4.2,0],50],[[2.0,5.0,7.8],[0,4.1,0],50],{ap:.3});tag(l1,bp,3);word(bp+.02,l2,'BULB',420,250,{c:'i',snd:'pop'});word(c('l2','two')-.05,l3,'{v:220 V}',400,230,{X:300,w:470,snd:'pop'});word(l22+.05,l3,'{i:100 W}',400,230,{X:790,w:470,snd:'pop'});
set('meter','S6',[[l3,ch]],9,g=>{mesh(g,box(6.6,.5,3.4,.1),body,0,.25,0);const d=dial(g,'V','#2a7fe0',['0','55','110','165','220']);d.G.scale.setScalar(2.5);d.G.position.set(0,3.6,0);mesh(g,box(1.4,1.2,1,.08),steel,0,.9,-.3);return t=>d.set(mix(1,.5,eio(lin(t,c('l3','hundred')-.05,c('l3','volt')+.05)))+.004*Math.sin(t*40))});
shot(l3,'S6',[[2.4,4.6,14.6],[0,5.0,0],42],[[.4,4.7,13.2],[0,5.0,0],42],{ap:.2});word(l3+.05,ch,'AB SIRF',330,110,{snd:0});word(c('l3','ten')-.1,ch,'{v:110 V}',520,250,{snd:'down'});
shot(ch,'S6',[[1.4,4.2,9.6],[0,4.0,0],46],[[.6,4.0,8.8],[0,4.0,0],46],{ap:.3});ev(ch+.05,'dim');chip(ch+.1,l4,'{v:110 V} PAR',()=>[540,420],{c:'v',z:84,snd:0});
shot(l4,'S6',[[-3.4,2.0,8.4],[0,4.0,0],46],[[-2.4,2.2,7.6],[0,4.0,0],46],{ap:.3});word(l4+.03,l5,'POWER KITNI?',420,190,{snd:'why'});
shot(l5,'S6',[[0,4.4,10.4],[0,4.3,0],46],[[0,4.4,9.6],[0,4.3,0],46],{ap:.3});word(l5+.03,l7,'50 W?',430,330,{c:'i',snd:'hit'});cross(l6,l7,540,430,600,260);galat(l6+.03,l7,1290);
shot(l7,'S6',[[2.8,5.6,7.6],[0,4.0,0],48],[[1.6,5.0,8.8],[0,3.7,0],48],{ap:.5,ease:'lin'});
word(l7+.03,q1,'SAHI JAWAB?',430,210,{c:'g',snd:'ding'});
// comment box, no brand look
const cbox=(a,b,Y,txt,ta,ts,o={})=>{ev(a,'pop');ov(a,b,t=>{const q=pop(t,a,.3);at2(540,Y,q,win(t,a,b,.08),0,()=>{x.save();x.shadowColor='rgba(0,0,0,.6)';x.shadowBlur=50;x.fillStyle='#ffffff';rr(-470,-85,940,170,85);x.fill();x.restore();x.fillStyle='#d5dae6';x.beginPath();x.arc(-385,0,55,0,7);x.fill();x.fillStyle='#8a93a8';x.beginPath();x.arc(-385,-14,20,0,7);x.fill();x.beginPath();x.ellipse(-385,34,34,20,0,Math.PI,0);x.fill();const n=Math.floor(txt.length*lin(t,ta,ta+ts)+.001),s=txt.slice(0,n);if(n){const B=bx(s,66,'#141821');B.dr(-305,24);if(Math.sin(t*14)>0){x.fillStyle='#2a7fe0';x.fillRect(-295+B.w,-36,6,72)}}else bx('Comment...',60,'#9aa3b5','P').dr(-305,22);const on=o.send&&t>o.send;x.fillStyle=on?'#12a150':'#2a7fe0';x.beginPath();x.arc(385,0,55*(on?pop(t,o.send,.25):1),0,7);x.fill();x.fillStyle='#fff';x.beginPath();x.moveTo(365,-26);x.lineTo(412,0);x.lineTo(365,26);x.closePath();x.fill()})});for(let i=0;i<txt.length;i++)if(txt[i]!==' ')ev(ta+ts*(i+1)/txt.length,'key')};
cbox(cm,q1,1240,'Power = ? W',cm+.05,.4);
// ---------- TRAP 4: time
const face=ctex(1024,1024,g=>{g.fillStyle='#f6f3ea';g.beginPath();g.arc(512,512,512,0,7);g.fill();g.translate(512,512);for(let i=0;i<60;i++){g.save();g.rotate(i*Math.PI/30);g.fillStyle='#1b1d22';g.fillRect(-(i%5?4:9),-480,i%5?8:18,i%5?34:64);g.restore()}g.fillStyle='#1b1d22';g.textAlign='center';g.textBaseline='middle';g.font='800 92px P';for(let i=1;i<=12;i++){const a=i*Math.PI/6;g.fillText(i*5,Math.sin(a)*352,-Math.cos(a)*352)}});
set('watch','S5',[[q1,q3]],9,g=>{const D=new THREE.Group();g.add(D);D.position.set(0,3.9,0);mesh(D,new THREE.CylinderGeometry(2.75,2.75,.9,96).rotateX(Math.PI/2),steel);mesh(D,new THREE.TorusGeometry(2.72,.2,20,96),brass,0,0,.42);mesh(D,new THREE.CircleGeometry(2.6,96),std('#8f8c86',.7,0,{map:face}),0,0,.47,0);mesh(D,new THREE.CylinderGeometry(.3,.3,.7,28),steel,0,3.1,0);mesh(D,new THREE.CylinderGeometry(.5,.5,.42,36),brass,0,3.55,0);const h=new THREE.Group();D.add(h);h.position.z=.56;mesh(h,box(.10,2.5,.05,.02),std('#e0281e',.4,.1),0,.95,0);mesh(D,new THREE.CylinderGeometry(.2,.2,.16,28).rotateX(Math.PI/2),std('#17181b',.4,.4),0,0,.58);mesh(g,new THREE.CylinderGeometry(1.6,1.9,.6,64),body,0,.3,0);mesh(g,box(.5,1.0,.5,.06),steel,0,.9,0);return t=>{h.rotation.z=-(t-q1)*5.2;D.rotation.y=.10*Math.sin(t*2)}});
shot(q1,'S5',[[-3.6,3.0,9.8],[0,4.9,0],50],[[-1.6,3.4,12],[0,5.0,0],50],{ap:.25});shot(q2,'S5',[[1.6,4.6,7.2],[.4,4.9,0],50],[[.6,4.6,9.4],[0,4.8,0],50],{ap:.3});
tag(q1,q2,4);for(let i=0;i<9;i++)ev(q1+.1+i*.24,i%2?'tock':'tic');
word(q2+.03,q3,'TIME MINUTE MEIN?',400,130,{snd:'pop'});word(c('t2','minute')-.03,q3,'t = {r:2 min}',1300,170,{bg:'#101626',f:'P',snd:'hit',w:940});
// flip board
const bt=(a,b,col,bg)=>ctex(1536,900,g=>{g.fillStyle=bg;g.fillRect(0,0,1536,900);g.fillStyle='rgba(255,255,255,.06)';g.fillRect(0,0,1536,450);g.fillStyle='rgba(0,0,0,.5)';g.fillRect(0,446,1536,8);g.textAlign='center';g.fillStyle=col;g.font='400 560px A';g.fillText(a,b?560:768,655);if(b){g.font='800 200px P';g.fillText(b,1130,655)}});
set('board','S5',[[q3,q4]],9,g=>{mesh(g,box(7.4,.5,3,.1),body,0,.25,0);for(const s of[-3.45,3.45])mesh(g,box(.32,5.6,.5,.06),steel,s,3.0,0);const F=new THREE.Group();g.add(F);F.position.set(0,3.7,0);mesh(F,box(6.4,3.8,.32,.08),std('#15171c',.5,.2));const fm=m=>std('#7d7d7d',.6,0,{map:m,emissive:'#ffffff',emissiveMap:m,emissiveIntensity:.30});mesh(F,new THREE.PlaneGeometry(6.1,3.57),fm(bt('2','min','#ff6a5e','#1b1f2b')),0,0,.175,0);const bk=mesh(F,new THREE.PlaneGeometry(6.1,3.57),fm(bt('120','sec','#5cf09a','#12251b')),0,0,-.175,0);bk.rotation.x=Math.PI;rod(F,steel).to(V3(-3.5,0,0),V3(3.5,0,0),.12);const f0=c('t3','second')-.12;return t=>{const q=lin(t,f0,f0+.42),e=q>=1?1+.05*Math.exp(-(t-f0-.42)*9)*Math.sin((t-f0-.42)*26):eio(q);F.rotation.x=e*Math.PI}});
const fb=c('t3','second')-.12;ev(fb,'flip');ev(fb+.42,'clunk');shot(q3,'S5',[[-4.6,5.6,17],[0,4.4,0],42],[[-1.0,4.8,18.8],[0,4.4,0],42],{ap:.2});
word(q3+.03,q4,'PEHLE {g:SECOND}',420,190,{snd:0});word(fb+.4,q4,'2 × 60 = {g:120 s}',1290,130,{bg:'#101626',f:'P',snd:'ding'});
// gate of charge
set('gate','S5',[[q4,e1]],9,g=>{const Y=2.2,T=[V3(-10,Y,0),V3(10,Y,0)];wire(g,T,.07);const r=mesh(g,new THREE.TorusGeometry(1.25,.13,20,72),brass,0,Y,0);r.rotation.y=Math.PI/2;const r2=mesh(g,new THREE.TorusGeometry(1.25,.05,12,72),em('#ffd23f',1.5),.12,Y,0,0);r2.rotation.y=Math.PI/2;mesh(g,box(.4,1.0,1.2,.06),steel,0,.5,0);flow(g,T,3.4,{r:.33,sp:1.15,n:20})});
shot(q4,'S5',[[-6.8,4.0,6.6],[-.4,3.4,0],50],[[-4.4,3.8,8.2],[0,3.6,0],50],{ap:.3,ease:'lin'});
word(qi,e1,'{i:I} = \\f{Q}{t}',470,250,{f:'A',snd:'slam'});word(c('t4','t')-.05,e1,'t HAMESHA {g:SECOND} MEIN',1300,110,{bg:'#101626',snd:'ding'});
// ---------- END
shot(e1,'H',[[0,4.5,20],[0,5.4,0],50],[[0,8,25],[0,5.4,0],50],{ap:.05,ease:'io'});
if(!IG)set('nine','H',[[e1,IG?e2:e2]],9,g=>{const A=T3(g,IG?'4':'9',4.6,MY,1.1);return t=>{A.visible=!IG;A.position.set(0,.05+3.2*(1-eo(lin(t,c('y','nine')-.12,c('y','nine')+.12))),6.5);A.visible=!IG&&t>c('y','nine')-.12;A.rotation.y=.5*(1-eo(lin(t,c('y','nine')-.1,c('y','nine')+.5)))}});
word(e1+.03,e2,'POORA CHAPTER',420,190,{});
if(!IG){word(c('y','nine')-.03,e2,'{i:9 MINUTE} MEIN',620,150,{snd:'hit'});
 set('bill','H',[[e2,99]],9,g=>{const w=8.96,h=5.04,Y=6.2;mesh(g,box(w+.44,h+.46,.35,.08),body,0,Y,7);mesh(g,new THREE.PlaneGeometry(w,h),std('#6a6a6a',.7,0,{map:tt,emissive:'#ffffff',emissiveMap:tt,emissiveIntensity:.62}),0,Y,7.185,0);for(const s of[-3.2,3.2])mesh(g,new THREE.CylinderGeometry(.16,.2,Y-h/2,20),steel,s,(Y-h/2)/2,7);for(const s of[-3,0,3])mesh(g,box(.8,.14,.3,.04),em('#ffe2b0',1.6),s,Y+h/2+.55,7.5,0)});
 shot(e2,'H',[[-3.2,3.6,27],[0,5.4,6],44],[[-.8,4.4,31],[0,5.2,6],44],{ap:.1});
 word(e2+.05,99,'POORA VIDEO YAHAN',420,150,{c:'w',snd:'pop'});word(c('y','related')-.03,99,'RELATED VIDEO',1250,150,{bg:'#e5281f',snd:'stamp'});ov(c('y','related')+.1,99,t=>{const a=c('y','related')+.1,y=26*Math.sin(t*9);at2(250,1420+y,pop(t,a),1,0,()=>{x.fillStyle='#ffd23f';x.strokeStyle='#101626';x.lineWidth=10;x.lineJoin='round';x.beginPath();x.moveTo(-34,-90);x.lineTo(34,-90);x.lineTo(34,0);x.lineTo(82,0);x.lineTo(0,96);x.lineTo(-82,0);x.lineTo(-34,0);x.closePath();x.stroke();x.fill()})});ev(c('y','related')+.12,'pop')}
else{word(c('i1','chahiye')-.03,e2,'CHAHIYE?',620,190,{c:'i',snd:'hit'});
 const cw=c('i2','current'),lk=c('i2','link'),dm=c('i2','d');shot(e2,'H',[[-2.4,2.95,3.6],[-.4,2.4,0],48],[[1.6,3.0,4.6],[.3,2.4,0],48],{ap:.6,ease:'lin'});
 word(cw-.02,99,'{i:CURRENT}',430,270,{snd:'slam'});word(c('i2','likho')-.02,99,'COMMENT KARO',650,120,{bg:'#e5281f',soft:1,snd:'pop'});cbox(e2+.02,99,900,'CURRENT',cw+.08,.5,{send:lk-.12});ev(lk-.12,'send');
 ov(dm-.08,99,t=>{const a=dm-.08;at2(540,1200,pop(t,a,.32),1,0,()=>{x.save();x.shadowColor='rgba(0,0,0,.6)';x.shadowBlur=46;x.fillStyle='#2a7fe0';x.beginPath();x.roundRect(-440,-120,880,240,[60,60,60,16]);x.fill();x.restore();x.drawImage(th,-405,-85,302,170);bx('DM',44,'#cfe3ff').dr(-70,-36);bx('Poora chapter',62).dr(-70,28);bx('LINK →',54,'#ffe58a').dr(-70,88)})});ev(dm-.06,'notify')}
// ---------- world
const lit=(window.LIT||0);let spotT=V3();
UPD.push((t,k,busy)=>{C.uH.value=1;C.HL.forEach((l,i)=>l.intensity=4.2*(1+.02*Math.sin(t*9+i)));C.sw.material.emissiveIntensity=1.6;const run=t*2.2+9;
 for(let i=0;i<C.NB;i++){const[p,q]=C.at(i*C.TOT/C.NB+run);let r=[.042,.098,.16,.098][q];if(q===2){const n=C.near(p);if(n>=0&&busy[n])r=0;r*=1.12}C.bo.position.copy(p);C.bo.scale.setScalar(Math.max(r,1e-4));C.bo.updateMatrix();C.balls.setMatrixAt(i,C.bo.matrix)}C.balls.instanceMatrix.needsUpdate=true;C.frost.material.uniforms.a.value=0;C.dust.material.uniforms.a.value=0;C.SG.visible=C.sign.visible=C.sgb.visible=false;
 C.uL.value=[0,1,2,3,4,5].map(i=>t<s2?Math.max(.0,(t-LT[1])*9+2.2):60);C.moon.intensity=.85;C.hemi.intensity=.46;C.sc.environmentIntensity=.55;
 const s=cur(t)[0].s,H=s==='H',a=W(s,-5.5,10.5,H?16:9.5);spot.position.copy(a);spot.target.position.copy(W(s,0,H?4:2.6,H?7:0));spot.intensity=H?(t>=s2&&t<s3||IG&&t>=e2?60:t<s4?120:260):t>=p3&&t<mb?130:310;spot.shadow.camera.updateProjectionMatrix();fillL.position.copy(W(s,7,5,H?17:8));fillL.intensity=H?60:42;C.fin.uniforms.sh.value.w=0});
E0.EV.sort((a,b)=>a[0]-b[0]);window.F={render:E0.render,EV:E0.EV,MISS:E0.MISS,END,SHOTS:SHOTS.map(s=>+s.t0.toFixed(2))};SHOTS.sort((a,b)=>a.t0-b.t0);window.CORE=C;E0.render(0);window.READY=1})().catch(e=>{console.error(e.stack||e);window.ERR=String(e.stack||e)});

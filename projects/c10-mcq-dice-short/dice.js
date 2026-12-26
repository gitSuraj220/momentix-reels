import * as THREE from 'three';
import { RoundedBoxGeometry } from 'three/examples/jsm/geometries/RoundedBoxGeometry.js';
(async()=>{
await Promise.all(['700 40px P','800 40px P','400 60px A'].map(f=>document.fonts.load(f,'Aa0')));
const Q=new URLSearchParams(location.search).get('q')||'yt',W=await(await fetch(`scenes/${Q}.json`)).json(),HOOKN=+(document.body.dataset.hook||0),MISS=[],END=W.end;
const c=(w,n=1,p='m',o=0)=>{let k=0;for(const x of W.words)if(x.p===p&&x.w===w&&++k===n)return x.s+o;MISS.push(p+w+n);return 0};
const cl=x=>Math.max(0,Math.min(1,x)),lin=(t,a,b)=>cl((t-a)/(b-a)),eo=q=>1-Math.pow(1-q,3),ei=q=>q*q*q,eio=q=>q<.5?4*q*q*q:1-Math.pow(-2*q+2,3)/2,mix=(a,b,q)=>a+(b-a)*q;
const pop=(t,a,d=.3)=>{const q=lin(t,a,a+d),k=2;return 1+(k+1)*Math.pow(q-1,3)+k*Math.pow(q-1,2)},win=(t,a,b,f=.1)=>Math.min(lin(t,a,a+f),1-lin(t,b-f,b));
const CY='#3ff0ff',YE='#ffd23f',GR='#3ee07a',RD='#ff4d6d',PK='#ff6fae';
// ---- timeline
const T={land:c('three')-.02,q:c('cbse')-.08,tim:W.timer,g1:c('chalo')-.06,cnt:c('total')-.06,opt:c('option')-.08,frz:c('galat')-.02,rew:W.rewind,sw:c('ulta')-.06,g2:c('four',2)-.22,six:c('ab')-.04,ans:c('option',2)-.1,end:c('aise',1,'e')-.08};
const vt=t=>t<T.frz?t:t<T.rew?T.frz-.02:t<T.sw?mix(T.frz-.02,T.g1+.75,eio(lin(t,T.rew,T.sw))):t;
// ---- 3D
const cv=document.getElementById('gl'),R=new THREE.WebGLRenderer({canvas:cv,antialias:true,preserveDrawingBuffer:true});R.setPixelRatio(1);R.setSize(1080,1920,false);R.toneMapping=THREE.ACESFilmicToneMapping;R.toneMappingExposure=1.15;
const sc=new THREE.Scene();sc.background=new THREE.Color('#07132e');sc.fog=new THREE.Fog('#07132e',16,42);const cam=new THREE.PerspectiveCamera(42,1080/1920,.1,100);
sc.add(new THREE.HemisphereLight('#bcd4ff','#0a1540',1.5));const key=new THREE.DirectionalLight('#ffffff',2.6);key.position.set(4,9,5);sc.add(key);const rim=new THREE.PointLight('#3ff0ff',50,30);rim.position.set(-6,4,-5);sc.add(rim);
const ctex=(w,h,f)=>{const k=document.createElement('canvas');k.width=w;k.height=h;f(k.getContext('2d'));const x=new THREE.CanvasTexture(k);x.colorSpace=THREE.SRGBColorSpace;x.anisotropy=8;return x};
const PIP={1:[[0,0]],2:[[-1,-1],[1,1]],3:[[-1,-1],[0,0],[1,1]],4:[[-1,-1],[1,-1],[-1,1],[1,1]],5:[[-1,-1],[1,-1],[0,0],[-1,1],[1,1]],6:[[-1,-1],[1,-1],[-1,0],[1,0],[-1,1],[1,1]]};
const face=(n,bg)=>ctex(256,256,g=>{g.fillStyle=bg;g.fillRect(0,0,256,256);g.fillStyle='#0a1734';for(const[x,y]of PIP[n]){g.beginPath();g.arc(128+x*62,128+y*62,n===1?36:27,0,7);g.fill()}});
const ORD=[2,5,1,6,3,4],geo=new RoundedBoxGeometry(1,1,1,5,.13);
const dieMat=bg=>ORD.map(n=>new THREE.MeshStandardMaterial({map:face(n,bg),roughness:.28,metalness:.05}));const M1=dieMat('#6fe9f7'),M2=dieMat('#ffd95a');
const X=new THREE.Vector3(1,0,0),Yv=new THREE.Vector3(0,1,0),Z=new THREE.Vector3(0,0,1),qa=(v,a)=>new THREE.Quaternion().setFromAxisAngle(v,a),H=Math.PI/2;
const UP={1:qa(X,0),6:qa(X,Math.PI),2:qa(Z,H),5:qa(Z,-H),3:qa(X,-H),4:qa(X,H)};
const die=m=>{const d=new THREE.Mesh(geo,m);sc.add(d);return d};
const glowT=ctex(256,256,g=>{const r=g.createRadialGradient(128,128,0,128,128,128);r.addColorStop(0,'rgba(255,255,255,.9)');r.addColorStop(.35,'rgba(255,255,255,.35)');r.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=r;g.fillRect(0,0,256,256)});
const shT=ctex(128,128,g=>{const r=g.createRadialGradient(64,64,10,64,64,64);r.addColorStop(0,'rgba(0,0,0,.75)');r.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=r;g.fillRect(0,0,128,128)});
const flat=(w,h,mat,y=0)=>{const m=new THREE.Mesh(new THREE.PlaneGeometry(w,h),mat);m.rotation.x=-H;m.position.y=y;return m};
// floor
const floorG=new THREE.GridHelper(80,80,'#1c3d86','#122a60');floorG.position.y=-.32;sc.add(floorG);
// board 6x6 : row i = cyan die (z), column j = yellow die (x)
const board=new THREE.Group();sc.add(board);const cells={},P=(i,j)=>[(j-3.5)*1.12,(i-3.5)*1.12];
const cg=new RoundedBoxGeometry(1.03,.28,1.03,3,.07);
for(let i=1;i<=6;i++)for(let j=1;j<=6;j++){const[x,z]=P(i,j);const m=new THREE.Mesh(cg,new THREE.MeshStandardMaterial({color:'#17336f',roughness:.45,metalness:.15,emissive:'#000000'}));m.position.set(x,-.15,z);board.add(m);
 const lb=flat(.92,.46,new THREE.MeshBasicMaterial({map:ctex(256,128,g=>{g.font='800 78px P';g.textAlign='center';g.textBaseline='middle';g.fillStyle='#8fb1f0';g.fillText(`${i},${j}`,128,68)}),transparent:true,depthWrite:false,fog:true}),0);lb.position.set(x,.005,z);board.add(lb);cells[i+','+j]={m,lb,x,z}}
for(let n=1;n<=6;n++){const a=new THREE.Mesh(geo,M1),b=new THREE.Mesh(geo,M2);a.scale.setScalar(.62);b.scale.setScalar(.62);a.quaternion.copy(UP[n]);b.quaternion.copy(UP[n]);a.position.set(-4.0,.05,P(n,1)[1]);b.position.set(P(1,n)[0],.05,-4.0);board.add(a,b)}
// pairs
const PAIRS=[[1,4,c('one',2),CY],[2,5,c('two'),CY],[3,6,c('three',3),CY],[4,1,c('four',2),PK],[5,2,c('five',2),PK],[6,3,c('six',3),PK]].map(([i,j,t,col],k)=>{const o={i,j,t,col,k,C:cells[i+','+j]};o.a=die(M1);o.b=die(M2);for(const d of[o.a,o.b])d.scale.setScalar(.45);
 o.ring=flat(1,1,new THREE.MeshBasicMaterial({map:ctex(256,256,g=>{g.strokeStyle='#fff';g.lineWidth=16;g.beginPath();g.arc(128,128,112,0,7);g.stroke()}),color:col,transparent:true,depthWrite:false,blending:THREE.AdditiveBlending}));sc.add(o.ring);
 o.gl=flat(2.6,2.6,new THREE.MeshBasicMaterial({map:glowT,color:col,transparent:true,depthWrite:false,blending:THREE.AdditiveBlending}));sc.add(o.gl);
 o.beam=new THREE.Mesh(new THREE.CylinderGeometry(.5,.5,7,24,1,true),new THREE.MeshBasicMaterial({color:col,transparent:true,depthWrite:false,side:THREE.DoubleSide,blending:THREE.AdditiveBlending,alphaMap:ctex(4,128,g=>{const r=g.createLinearGradient(0,0,0,128);r.addColorStop(0,'#000');r.addColorStop(1,'#999');g.fillStyle=r;g.fillRect(0,0,4,128)})}));sc.add(o.beam);return o});
// hero dice
const h1=die(M1),h2=die(M2),s1=flat(2.2,2.2,new THREE.MeshBasicMaterial({map:shT,transparent:true,depthWrite:false})),s2=s1.clone();s2.material=s1.material.clone();sc.add(s1,s2);
const spin=(k,s)=>qa(new THREE.Vector3(.6,.5,.62).normalize(),k*s);
const drop=(d,sh,x,z,sz,v,t,l,h0,seed)=>{const q=lin(t,l-.45,l),b=lin(t,l,l+.32);let y=sz/2+(1-q*q)*h0+(q>=1?Math.sin(b*Math.PI)*.32*sz*(1-b*.4):0);d.visible=t>l-.45;d.position.set(x,y-.3,z);d.scale.setScalar(sz);d.quaternion.copy(UP[v]).premultiply(qa(Yv,seed*.25)).premultiply(spin((1-q)*(1-q)*9,seed>0?1:-1));if(q>=1&&b<1)d.quaternion.premultiply(qa(X,Math.sin(b*Math.PI)*.13*seed));sh.visible=d.visible;sh.position.set(x,-.29,z);sh.material.opacity=.9*q;sh.scale.setScalar(sz*.75)};
const camTo=(p,l,f=42)=>{cam.fov=f;cam.position.set(...p);cam.lookAt(...l);cam.updateProjectionMatrix()};
const smooth=(k,A,B)=>A.map((v,i)=>mix(v,B[i],k));
function three(v){
 const hero=v<T.g1||(v>=T.opt&&v<T.frz)||(v>=T.sw&&v<T.g2)||v>=T.ans,grid=!hero;board.visible=grid;h1.visible=h2.visible=s1.visible=s2.visible=false;for(const p of PAIRS){p.a.visible=p.b.visible=p.ring.visible=p.gl.visible=p.beam.visible=false}
 if(grid){
  const all=v>=T.six;
  for(const k in cells){const o=cells[k];o.m.position.y=-.15+.06*Math.sin(v*2.2+o.x*.9+o.z*.7);o.lb.position.y=o.m.position.y+.146;o.m.material.color.set('#17336f');o.m.material.emissive.set('#000');o.lb.material.opacity=1}
  for(const p of PAIRS){const l=p.t+.03;if(v<l-.38)continue;const q=lin(v,l-.38,l),on=v>=l,r=lin(v,l,l+.5),b=lin(v,l,l+.28),col=all?GR:p.col,C=p.C,up=on?.16*eo(lin(v,l,l+.2)):0;if(on){C.m.material.color.set(col);C.m.material.color.multiplyScalar(.55);C.m.material.emissive.set(col).multiplyScalar(.16);C.m.position.y=-.15+up-(1-r)*Math.sin(r*9)*.1;C.lb.position.y=C.m.position.y+.146;C.lb.material.opacity=0}
   [[p.a,p.i,-.25,1],[p.b,p.j,.25,-1]].forEach(([d,n,dx,s])=>{d.visible=true;d.position.set(C.x+dx,C.m.position.y+.365+(1-q*q)*6+(on?Math.sin(b*Math.PI)*.16:0),C.z);d.quaternion.copy(UP[n]).premultiply(spin((1-q)*7,s))});
   if(on){p.ring.visible=r<1;p.ring.position.set(C.x,.12,C.z);p.ring.scale.setScalar(1+4*eo(r));p.ring.material.opacity=1-r;p.gl.visible=true;p.gl.position.set(C.x,.03,C.z);p.gl.material.color.set(col);p.gl.material.opacity=.3+.12*Math.sin(v*6+p.k);p.beam.visible=true;p.beam.position.set(C.x,3.5,C.z);p.beam.material.color.set(col);p.beam.material.opacity=.10+.5*(1-r)}}
  // camera: fly-over -> top view -> fly from other side -> top view
  const TOP=[[-.4,20.9,3.4],[-.4,0,.1]];
  if(v<T.cnt){const k=eio(lin(v,T.g1-.2,PAIRS[0].t+.1)),m=lin(v,PAIRS[0].t,T.cnt);camTo(smooth(k,[-7,1.6,9.5],[mix(-1.4,3.4,m),mix(6.4,7.4,m),mix(5.6,6.8,m)]),smooth(k,[0,0,-2],[mix(.4,1.7,m),0,mix(-2.6,-1.0,m)]),40)}
  else if(v<T.opt){const k=eio(lin(v,T.cnt,T.cnt+.7));camTo(smooth(k,[3.4,7.4,6.8],[TOP[0][0],TOP[0][1]-lin(v,T.cnt,T.opt)*.8,TOP[0][2]]),smooth(k,[1.7,0,-1],TOP[1]),42)}
  else if(v<T.six){const k=eio(lin(v,T.g2-.1,PAIRS[3].t+.08)),m=lin(v,PAIRS[3].t,T.six);camTo(smooth(k,[7,1.9,11],[mix(1.2,-1.6,m),mix(6.2,7.4,m),mix(8.0,9.6,m)]),smooth(k,[0,0,0],[mix(-2.1,-.9,m),0,mix(.5,2.2,m)]),40)}
  else{const k=eio(lin(v,T.six,T.six+.55));camTo(smooth(k,[-1.6,7.4,9.6],[TOP[0][0],TOP[0][1]-lin(v,T.six,T.ans)*.8,TOP[0][2]]),smooth(k,[-.9,0,2.2],TOP[1]),42)}
 }else if(v<T.q){ // landing close-up 1 and 4
  drop(h1,s1,-.92,.75,1.32,1,v,T.land+.02,6,1);drop(h2,s2,.92,.85,1.32,4,v,T.land+.12,7,-1);const m=lin(v,T.land-.4,T.q);camTo([mix(.8,-.5,m),mix(9.4,8.6,m),mix(6.2,5.4,m)],[0,0,-.1],38)
 }else if(v>=T.sw&&v<T.g2){ // values exchange
  const L=c('ulta')+.62,q=lin(v,L-.55,L),b=lin(v,L,L+.25);[[h1,s1,-.95,1,4,1],[h2,s2,.95,4,1,-1]].forEach(([d,s,x,a,z,sg])=>{d.visible=s.visible=true;d.scale.setScalar(1.35);const y=Math.sin(q*Math.PI)*1.0+Math.sin(b*Math.PI)*.18;d.position.set(x+Math.sin(q*Math.PI)*sg*-.2,.45+y,0);d.quaternion.copy(UP[a]).slerp(UP[z],eio(q)).premultiply(qa(Yv,.2*sg)).premultiply(qa(X,eio(q)*Math.PI*2*sg));s.position.set(x,-.29,0);s.scale.setScalar(1.15);s.material.opacity=.9-.6*Math.sin(q*Math.PI)});
  const m=lin(v,T.sw,T.g2);camTo([mix(-.9,.7,m),mix(9.4,8.6,m),mix(6.2,5.4,m)],[0,.2,-.1],38)
 }else{ // cards: two dice floating low
  for(const[d,x,s]of[[h1,-1.15,1],[h2,1.15,-1]]){d.visible=true;d.scale.setScalar(1.25);d.position.set(x,-3.05+Math.sin(v*2+s)*.14,0);d.quaternion.copy(spin(v*1.5+s,s)).multiply(UP[s>0?1:4])}
  camTo([0,1.2,11.5],[0,0,0],38);if(v>=T.end)h1.visible=h2.visible=false}
 floorG.visible=grid||v<T.q||(v>=T.sw&&v<T.g2);R.render(sc,cam)}
// ---- 2D overlay
const stage=document.getElementById('stage'),items=[],EV=[],SH=[],PU=[],ev=(t,k)=>EV.push([+t.toFixed(3),k]);
const item=(h,u,real)=>{const d=document.createElement('div');d.innerHTML=h.trim();const e=d.firstChild;stage.appendChild(e);items.push({e,u,real});return e};
const S=(e,o)=>{if(e._d===undefined)e._d=e.style.display;e.style.opacity=o.o;e.style.display=o.o<=.002?'none':e._d;if(o.o>.002)e.style.transform=`translate(${o.x||0}px,${o.y||0}px) rotate(${o.r||0}deg) scale(${o.s===undefined?1:o.s})`};
function el(h,a,b,y,o={}){const e=item(h,(e,t)=>S(e,{o:t<a?0:win(t,a-.001,b,o.f||.08),x:(o.x===undefined?540:o.x)-e._w/2,y:y+(o.dy?(1-eo(lin(t,a,a+.35)))*o.dy:0),r:o.r||0,s:(o.slam?mix(1.8,1,eo(lin(t,a,a+.16))):o.np?1:pop(t,a))*(o.pulse&&t>a+.4?1+.03*Math.sin(t*9):1)}),o.real);if(o.snd)ev(a,o.snd);if(o.sh)SH.push(a);if(o.pu)PU.push(a);return e}
const F=(a,b)=>`<span class="fr"><span>${a}</span><span>${b}</span></span>`;
// S1 hook
if(HOOKN){const im=[...Array(HOOKN)].map((_,i)=>{const x=new Image();x.src=`assets/hook/${String(i+1).padStart(3,'0')}.jpg`;return x});await Promise.all(im.map(x=>x.decode()));const k=document.createElement('canvas');k.width=1080;k.height=1920;k.className='L';stage.appendChild(k);const g=k.getContext('2d');items.push({e:k,u:(e,t)=>{const L=T.land-.4;S(e,{o:t<L?1:0});if(t<L){const i=Math.min(HOOKN-1,72+Math.floor(t*30*1.3)),z=1+.06*t;g.drawImage(im[i],540-540*z,960-960*z,1080*z,1920*z);const r=g.createLinearGradient(0,0,0,900);r.addColorStop(0,'rgba(5,11,28,.8)');r.addColorStop(1,'rgba(5,11,28,0)');g.fillStyle=r;g.fillRect(0,0,1080,900)}}})}
el(`<div class="L big" style="font-size:230px">2 DICE</div>`,-1,c('dono')-.03,270,{np:1});
el(`<div class="L big" style="font-size:150px">DIFFERENCE</div>`,c('dono'),T.q-.02,250,{slam:1,snd:'pop'});
el(`<div class="L big y" style="font-size:300px">= 3</div>`,c('three')-.02,T.q-.02,410,{slam:1,sh:1});
el(`<div class="L tip" style="font-size:66px">4 − 1 = <span class="g">3 ✓</span></div>`,c('aaye')+.1,c('chance')+.0,1420,{snd:'tick'});
el(`<div class="L big" style="font-size:150px;background:${RD};padding:18px 44px 6px;border-radius:26px;text-shadow:none">CHANCE KITNA?</div>`,c('chance'),T.q-.02,1420,{slam:1,r:-3,snd:'hit',pu:1});ev(T.land+.02,'dice');ev(T.land+.12,'dice');ev(T.land+.34,'dices');
// S2/S3/S6 question card
const OPT=[['A',F(1,9)],['B',F(2,9)],['C',F(1,6)],['D',F(1,12)]],card=(a,b,first,mark)=>{
 el(`<div class="L badge">CBSE 2023 · 1 MARK</div>`,first?a+.02:a-.02,b,215,{slam:first,r:-2,np:!first,snd:first?'stamp':0});
 el(`<div class="L qn">Two dice are thrown.<br>Probability that the<br><span class="y">difference is 3</span>?</div>`,first?a+.35:a-.02,b,345,{np:!first,dy:first?80:0,f:.12});if(first)ev(a+.35,'paper');
 OPT.forEach(([l,f],i)=>{const s=first?a+.95+i*.24:a-.4,x=290+(i%2)*500,y=760+(i>>1)*235;if(first)ev(s,'opt');
  item(`<div class="L op"><b>${l}</b>${f}</div>`,(e,t)=>{const on=mark&&t>=mark[1]&&mark[0]===l,dim=mark&&t>=mark[1]&&!on;e.style.borderColor=on?mark[2]:'rgba(63,240,255,.55)';e.style.background=on?mark[2]+'44':'rgba(9,22,56,.94)';e.style.boxShadow=on?`0 0 70px ${mark[2]}`:'0 0 24px rgba(63,240,255,.18)';S(e,{o:(t<Math.max(s,a-.02)?0:win(t,s,b,.08))*(dim?.35:1),x:x-230,y:y-100,s:pop(t,s)*(on?1+.12*pop(t,mark[1],.25):1)})})})};
card(T.q,T.g1,true);
{const a=T.tim+.05;item(`<div class="L" style="width:300px;height:300px"><svg width="300" height="300" viewBox="0 0 300 300"><circle cx="150" cy="150" r="126" fill="rgba(5,11,28,.93)" stroke="rgba(255,255,255,.18)" stroke-width="22"/><circle class="arc" cx="150" cy="150" r="126" fill="none" stroke="${YE}" stroke-width="22" stroke-linecap="round" transform="rotate(-90 150 150)" stroke-dasharray="792"/></svg><div class="n"></div></div>`,(e,t)=>{const u=t-a;e.querySelector('.arc').style.strokeDashoffset=792*lin(t,a,a+2);const n=e.querySelector('.n');n.textContent=u<1?'2':'1';n.style.transform=`scale(${mix(1.5,1,eo(cl((u%1)/.25)))})`;S(e,{o:win(t,a-.02,T.g1,.08),x:390,y:1235,s:pop(t,a)})});
 el(`<div class="L tip y" style="font-size:52px">Socho, kaunsa option?</div>`,a,T.g1,1570);[0,.5,1,1.5].forEach((o,i)=>ev(a+o,i%2?'tock':'tic'))}
// S4 grid count
const count=(a,b,from,col,arr)=>item(`<div class="L cnt"><span></span></div>`,(e,t)=>{let n=from,l=a;for(const p of arr)if(t>=p.t+.03){n++;l=p.t+.03}const s=e.firstChild;s.textContent=n;s.style.color=col;s.style.transform=`scale(${mix(1.45,1,eo(lin(t,l,l+.25)))})`;S(e,{o:win(t,a,b),x:390,y:225})});
el(`<div class="L leg"><i style="background:#6fe9f7"></i>Dice 1 &nbsp; <i style="background:#ffd95a"></i>Dice 2</div>`,T.g1+.05,T.cnt+.6,1580,{f:.1});
const tag=(p,s)=>{el(`<div class="L big" style="font-size:170px;color:${p.col};background:rgba(5,11,28,.9);border:5px solid ${p.col};border-radius:36px;padding:18px 56px 2px">${s}</div>`,p.t+.02,p===PAIRS[2]?T.cnt-.02:p===PAIRS[5]?T.six-.02:PAIRS[p.k+1].t+.0,1290,{slam:1,f:.05});ev(p.t+.03,'slam');SH.push(p.t+.03)};
count(T.g1+.1,T.cnt,0,CY,PAIRS.slice(0,3));tag(PAIRS[0],'1 , 4');tag(PAIRS[1],'2 , 5');tag(PAIRS[2],'3 , 6');
// S5
el(`<div class="L tip" style="font-size:58px">Total boxes = <span class="c">36</span></div>`,c('total'),T.opt-.02,215,{snd:'row'});
el(`<div class="L big" style="font-size:150px">${F('3','36')}</div>`,c('three',4)-.05,T.opt-.02,1370,{x:350,slam:1,snd:'pop'});
el(`<div class="L big y" style="font-size:150px">= ${F('1','12')}</div>`,c('one',3)-.05,T.opt-.02,1370,{x:690,slam:1,snd:'hit'});
// S6 trap answer
card(T.opt,T.frz+.02,false,['D',c('d')-.05,GR]);ev(c('d')-.05,'yes');
el(`<div class="L big g" style="font-size:140px">EASY NA? 😎</div>`,c('easy'),T.frz+.02,1290,{slam:1,snd:'easy'});
// S7 freeze (real time)
item(`<div class="L" style="inset:0;width:1080px;height:1920px;background:radial-gradient(circle at 70% 52%,rgba(255,77,109,0) 130px,rgba(60,0,14,.72) 620px)"></div>`,(e,t)=>S(e,{o:t>=T.frz&&t<T.rew?1:0}),1);
item(`<div class="L" style="width:1080px;height:1920px;background:#fff"></div>`,(e,t)=>S(e,{o:t>=T.frz&&t<T.frz+.22?.85*(1-lin(t,T.frz,T.frz+.22)):0}),1);
el(`<div class="L big" style="font-size:290px;color:${RD};text-shadow:0 0 70px rgba(255,77,109,.8),0 10px 0 #3b0010">GALAT!</div>`,T.frz+.04,T.rew,345,{x:575,slam:1,r:-5,real:1,snd:'reject',sh:1});
el(`<div class="L big" style="font-size:132px;background:${YE};color:#0b1430;padding:22px 44px 8px;border-radius:24px;text-shadow:none">YAHI TRAP HAI</div>`,c('yahi'),T.rew,1330,{x:575,slam:1,r:3,real:1,snd:'trap',pu:1});
// S8 rewind
item(`<div class="L" style="width:1080px;height:1920px;overflow:hidden"><div class="vhs"></div><div class="bar" style="top:0"></div><div class="bar b2"></div></div>`,(e,t)=>{S(e,{o:t>=T.rew&&t<T.sw?1:0});e.children[0].style.transform=`translateY(${(t*900)%12}px)`;e.children[1].style.transform=`translateY(${1920-(t*2600)%2100}px)`;e.children[2].style.transform=`translateY(${1920-(t*1700+800)%2100}px)`},1);
el(`<div class="L big" style="font-size:130px;background:rgba(5,11,28,.85);padding:26px 50px 10px;border-radius:26px">◀◀ REWIND</div>`,T.rew,T.sw,860,{np:1,real:1});ev(T.rew+.02,'rewind');ev(T.rew+.5,'rewind');
// S9
el(`<div class="L big" style="font-size:170px">ULTA BHI <span style="color:${PK}">AA SAKTA HAI</span></div>`.replace('ULTA BHI <span','ULTA BHI<br><span'),c('ulta'),T.g2,250,{slam:1,snd:'hit'});
{const L=c('ulta')+.62;ev(L-.5,'fly');ev(L,'dice');ev(L+.07,'dice');item(`<div class="L big" style="width:1080px;text-align:center;font-size:210px"><span></span></div>`,(e,t)=>{const o=t<L-.05;e.firstChild.innerHTML=o?`<span style="color:#6fe9f7">1</span> , <span style="color:#ffd95a">4</span>`:`<span style="color:#6fe9f7">4</span> , <span style="color:#ffd95a">1</span>`;S(e,{o:win(t,T.sw,T.g2),y:1280,s:o?1:mix(1.4,1,eo(lin(t,L-.05,L+.2)))})})}
// S10
count(T.g2+.02,T.six,3,PK,PAIRS.slice(3));tag(PAIRS[3],'4 , 1');tag(PAIRS[4],'5 , 2');tag(PAIRS[5],'6 , 3');
// S11
el(`<div class="L big g" style="font-size:190px;background:rgba(5,11,28,.9);border-radius:36px;padding:14px 50px 0">6 <span style="font-size:120px;color:#fff">TAREEKE</span></div>`,c('six',4)-.03,T.ans,150,{slam:1,snd:'big',sh:1,pu:1});
el(`<div class="L big" style="font-size:150px">${F('6','36')}</div>`,c('six',5)-.05,T.ans,1370,{x:350,slam:1,snd:'pop'});
el(`<div class="L big g" style="font-size:150px">= ${F('1','6')}</div>`,c('one',5)-.05,T.ans,1370,{x:690,slam:1,snd:'hit'});
// S12
const OK=c('c')-.04;card(T.ans,T.end,false,['C',OK,GR]);ev(OK,'win');SH.push(OK);
el(`<div class="L big g" style="font-size:190px">1/6 ✓</div>`,OK+.05,T.end,1290,{slam:1});
item(`<svg class="L" width="1080" height="1920">${[...Array(46)].map((_,i)=>`<rect width="20" height="30" rx="4" fill="${[CY,YE,GR,PK][i%4]}"/>`).join('')}</svg>`,(e,t)=>{const u=t-OK;S(e,{o:u>0&&t<T.end?1:0});if(u<0||t>T.end)return;[...e.children].forEach((k,i)=>{const a=i*2.399,v=500+(i*97%500);k.setAttribute('transform',`translate(${290+Math.cos(a)*v*u*1.3} ${995+Math.sin(a)*v*u*1.1+900*u*u}) rotate(${u*600+i*40})`)})});
// S13 end
const E=T.end,w=(a,n=1)=>c(a,n,'e'),CTA=Q==='yt'?w('related'):w('comment'),DK=w('dekho');
item(`<div class="L" style="width:1000px;height:1130px">${[...Array(50)].map((_,i)=>`<div class="tl" style="left:${(i%5)*200+8}px;top:${Math.floor(i/5)*113}px">Q${i+1}</div>`).join('')}</div>`,(e,t)=>{S(e,{o:win(t,E,CTA),x:40,y:560});if(t<E||t>CTA)return;const f=w('full');[...e.children].forEach((k,i)=>{const a=E+.05+i*.016,s=pop(t,a,.22),g=lin(t,f+i*.012,f+i*.012+.08);k.style.transform=`scale(${t<a?0:s})`;k.style.background=g>.5?'rgba(62,224,122,.9)':'rgba(14,34,82,.95)';k.style.color=g>.5?'#06210f':'#fff';k.style.fontSize=g>.5?'70px':'44px';k.textContent=g>.5?'✓':'Q'+(i+1)})});
[0,.2,.4,.6].forEach(o=>ev(E+.08+o,'tile'));ev(w('full'),'fill');
el(`<div class="L big" style="font-size:172px"><span class="y">50</span> BOARD MCQ</div>`,w('fifty'),CTA,190,{slam:1,snd:'hit'});
el(`<div class="L big" style="font-size:96px">IMPORTANT QUESTIONS</div>`,w('important'),w('full')-.01,425);el(`<div class="L big g" style="font-size:96px">FULL SOLUTION KE SAATH</div>`,w('full'),CTA,425);
if(Q==='yt'){
 item(`<div class="L vid"><div style="font:400 210px/1 A;color:${YE}">50 MCQ</div><div style="font:400 84px/1.15 A;color:#fff">CLASS 10 MATHS<br>FULL SOLUTIONS</div><svg style="position:absolute;right:50px;bottom:50px" width="150" height="150"><circle cx="75" cy="75" r="75" fill="${RD}"/><path d="M56 40 L112 75 L56 110 Z" fill="#fff"/></svg></div>`,(e,t)=>S(e,{o:t<CTA?0:1,x:80,y:480+(1-eo(lin(t,CTA,CTA+.35)))*600,r:-2+Math.sin(t*1.8)}));ev(CTA,'card');
 el(`<div class="L cta">👇 Related video</div>`,CTA+.3,99,1130,{snd:'cta',pulse:1});
 item(`<svg class="L" width="1080" height="260"><path d="M540 10 V190 M460 120 L540 205 L620 120" fill="none" stroke="${YE}" stroke-width="30" stroke-linecap="round" stroke-linejoin="round"/></svg>`,(e,t)=>S(e,{o:t<CTA+.5?0:1,y:1290+22*Math.sin(t*8)}));
}else{
 const dm=w('dm')-.1;el(`<div class="L big" style="font-size:150px">COMMENT KARO</div>`,CTA,DK,300,{slam:1,snd:'card'});
 el(`<div class="L cta" style="font-size:150px;padding:30px 80px">💬 MCQ</div>`,w('mcq',2)-.04,99,500,{slam:1,pulse:1,snd:'cta',sh:1});
 item(`<div class="L dm"><div style="font:800 40px P;color:#9fb6e6">New message</div><div class="bub">Ye lo, 50 MCQ ka full video 👇</div><div class="bub" style="background:#12336f;display:flex;gap:26px;align-items:center"><svg width="90" height="90"><circle cx="45" cy="45" r="45" fill="${RD}"/><path d="M34 25 L68 45 L34 65 Z" fill="#fff"/></svg><span>Class 10 Maths<br>50 MCQ solved</span></div></div>`,(e,t)=>S(e,{o:t<w('link')-.05?0:1,x:90,y:840+(1-eo(lin(t,w('link')-.05,w('link')+.3)))*300}));ev(w('link'),'msg');ev(dm,'tick')}
el(`<div class="L big" style="font-size:120px">KITNE SOLVE KAROGE?</div>`,DK,99,Q==='yt'?210:Q==='ig'?230:0,{slam:1,snd:'hit',f:.05});
item(`<div class="L big y" style="width:1080px;text-align:center;font-size:${Q==='yt'?110:110}px"></div>`,(e,t)=>{const u=t-DK;e.textContent=u>0?`${t>w('ho')?'??':String(Math.floor(u*31)%51).padStart(2,'0')} / 50`:'';S(e,{o:t<DK?0:1,y:Q==='yt'?345:365})});
// ---- run
await Promise.all([...document.images].map(i=>i.complete?0:new Promise(r=>{i.onload=i.onerror=r})));
for(const{e}of items){const d=e.style.display;e.style.display=d==='none'?'':d;e._w=e.offsetWidth||1080}
window.renderAt=t=>{const v=vt(t);three(v);for(const i of items)i.u(i.e,i.real?t:v);let s=1,x=0,y=0;for(const a of PU){const q=lin(t,a,a+.4);if(q>0&&q<1)s+=.04*Math.sin(q*Math.PI)}for(const a of SH){const q=lin(t,a,a+.3);if(q>0&&q<1){x+=Math.sin(t*93)*12*(1-q);y+=Math.cos(t*71)*10*(1-q)}}
 const fz=t>=T.frz&&t<T.rew,z=fz?mix(1,1.1,eo(lin(t,T.frz,T.frz+.35)))+.03*lin(t,T.frz,T.rew):1;
 document.getElementById('cam').style.transform=`translate(${x}px,${y}px) scale(${s*z})`;document.getElementById('cam').style.filter=t>=T.rew&&t<T.sw?'saturate(.45) contrast(1.15)':'none';document.getElementById('wipe').style.opacity=lin(t,END-.1,END)};
window.EV=EV;window.MISS=MISS;window.TL=T;renderAt(0);window.READY=true})();

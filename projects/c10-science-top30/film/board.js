// real classroom green board: chalk layer drawn on a canvas, lit in 3D, with 3D objects in front
import * as THREE from 'three';
import {RoomEnvironment} from 'three/examples/jsm/environments/RoomEnvironment.js';
import {RoundedBoxGeometry} from 'three/examples/jsm/geometries/RoundedBoxGeometry.js';
export {THREE,RoundedBoxGeometry};
export const BW=3200,BH=1800,U=200,W=1920,H=1080; // board px, px per unit
export const cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v)),lin=(t,a,b)=>cl((t-a)/(b-a)),mix=(a,b,u)=>a+(b-a)*u,eo=u=>1-Math.pow(1-u,3),eio=u=>u<.5?4*u*u*u:1-Math.pow(-2*u+2,3)/2,back=u=>1+2.2*Math.pow(u-1,3)+1.2*Math.pow(u-1,2);
export const w3=(px,py,z=0)=>new THREE.Vector3(px/U-BW/U/2,BH/U/2-py/U,z);
const mul=a=>()=>{a|=0;a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
export const cv=(w,h)=>{const c=document.createElement('canvas');c.width=w;c.height=h;return[c,c.getContext('2d')]};
export const COL={w:'#ffffff',y:'#ffe27a',r:'#ff7f72',b:'#9fd8ff',g:'#a8f0a0',o:'#ffab4a'};
const F='K',font=z=>`700 ${z}px ${F}, "DejaVu Sans","Arial Unicode MS",sans-serif`;
const [mc,mx]=cv(8,8);// chalk text with _x / ^x / _{..} / ^{..}
const rich=s=>{const o=[];let i=0;for(const m of s.matchAll(/([_^])(\{[^}]+\}|.)/g)){if(m.index>i)o.push([s.slice(i,m.index),0]);o.push([m[2].replace(/[{}]/g,''),m[1]==='_'?-1:1]);i=m.index+m[0].length}if(i<s.length)o.push([s.slice(i),0]);return o};
export const tw=(s,z)=>rich(s).reduce((a,[k,q])=>{mx.font=font(q?z*.62:z);return a+mx.measureText(k).width+(q?z*.03:0)},0);
export const ft=(g,s,x,y,z)=>{for(const[k,q]of rich(s)){const f=q?z*.62:z;g.font=font(f);g.fillText(k,x,y+(q<0?z*.2:q>0?-z*.4:0));x+=g.measureText(k).width+(q?z*.03:0)}};
// ---------- chalk
export let EL=[],EV=[];export const use=(a,b)=>{EL=a;EV=b};export const ev=(t,k)=>EV.push([+t.toFixed(3),k]);
const R=mul(7);
export const txt=(s,x,y,z,col,t0,t1,snd=1)=>{const w=tw(s,z);EL.push({k:'t',s,x,y,z,col,t0,t1,w});if(snd)ev(t0,'chalk'+Math.min(3,Math.ceil((t1-t0)/.35)));return w};
export const ln=(pts,lw,col,t0,t1,o={})=>{const P=[];let L=0;pts.forEach((p,i)=>{if(i)L+=Math.hypot(p[0]-pts[i-1][0],p[1]-pts[i-1][1]);P.push([p[0],p[1],L])});EL.push({k:'l',P,L,lw,col,t0,t1,...o});if(o.snd!==0)ev(t0,'stroke')};
// tokens: string or [num,den]; y = middle line of the row
export const eq=(x,y,z,col,t0,t1,tk)=>{const f=z*.86,W_=tk.map(k=>Array.isArray(k)?Math.max(tw(k[0],f),tw(k[1],f))+z*.38:tw(k,z)+z*.2),wt=tk.map((k,i)=>Array.isArray(k)?W_[i]*2.1:W_[i]),S=wt.reduce((a,b)=>a+b,0);let X=x,c=0;ev(t0,'chalk'+Math.min(3,Math.ceil((t1-t0)/.5)));
 tk.forEach((k,i)=>{const a=mix(t0,t1,c/S),b=mix(t0,t1,(c+=wt[i])/S);if(Array.isArray(k)){const w=W_[i]-z*.2,d=b-a;txt(k[0],X+(w-tw(k[0],f))/2,y-z*.18,f,col,a,a+d*.4,0);ln([[X,y+z*.02],[X+w,y-z*.01]],z*.07,col,a+d*.4,a+d*.58,{snd:0});txt(k[1],X+(w-tw(k[1],f))/2,y+z*.92,f,col,a+d*.58,b,0)}else if(k==='-'||k==='='||k==='+'){const m=X+z*.06,s=z*.46,yy=y+z*.02,lw=z*.075,d=(b-a);if(k==='=')[-.13,.13].forEach((q,j)=>ln([[m,yy+q*z],[m+s,yy+q*z-2]],lw,col,a+d*j*.5,a+d*(j+1)*.5,{snd:0}));else{ln([[m,yy],[m+s,yy-2]],lw,col,a,k==='+'?a+d*.5:b,{snd:0});if(k==='+')ln([[m+s/2,yy-s/2],[m+s/2,yy+s/2]],lw,col,a+d*.5,b,{snd:0})}W_[i]=z*.74}else txt(k,X,y+z*.33,z,col,a,b,0);X+=W_[i]});return X};
export const box=(x,y,w,h,col,t0,t1,lw=11)=>ln([[x+6,y],[x+w,y+5],[x+w-5,y+h],[x-3,y+h-5],[x+4,y-8]],lw,col,t0,t1);
export const arrow=(a,b,lw,col,t0,t1)=>{const q=Math.atan2(b[1]-a[1],b[0]-a[0]),s=34;ln([a,b],lw,col,t0,mix(t0,t1,.7));ln([[b[0]-s*Math.cos(q-.5),b[1]-s*Math.sin(q-.5)],b,[b[0]-s*Math.cos(q+.5),b[1]-s*Math.sin(q+.5)]],lw,col,mix(t0,t1,.7),t1,{snd:0})};
export async function stage(){
 const re=new THREE.WebGLRenderer({canvas:document.getElementById('gl'),antialias:true,preserveDrawingBuffer:true});re.setPixelRatio(window.SS||1);re.setSize(W,H);re.toneMapping=THREE.ACESFilmicToneMapping;re.toneMappingExposure=1.02;re.shadowMap.enabled=true;re.shadowMap.type=THREE.PCFSoftShadowMap;
 const sc=new THREE.Scene();sc.background=new THREE.Color('#cdbfa6');const pm=new THREE.PMREMGenerator(re);sc.environment=pm.fromScene(new RoomEnvironment(),.04).texture;sc.environmentIntensity=.42;
 const cam=new THREE.PerspectiveCamera(34,W/H,.1,100);
 const std=(c,r=.8,m=0,o={})=>new THREE.MeshStandardMaterial({color:c,roughness:r,metalness:m,...o});
 const mesh=(g,geo,m,x=0,y=0,z=0,sh=1)=>{const o=new THREE.Mesh(geo,m);o.position.set(x,y,z);o.castShadow=!!sh;o.receiveShadow=true;g.add(o);return o};
 // noise
 const [nc,nx]=cv(1024,1024);{const id=nx.createImageData(1024,1024),r=mul(3);for(let i=0;i<id.data.length;i+=4){const v=r();id.data[i]=id.data[i+1]=id.data[i+2]=0;id.data[i+3]=v>.62?(v-.62)*560:0}nx.putImageData(id,0,0)}
 // board base: green slate with old dust, duster sweeps
 const [bc,bg]=cv(BW,BH);{const r=mul(11),g=bg.createLinearGradient(0,0,BW,BH);g.addColorStop(0,'#15362a');g.addColorStop(.5,'#122f25');g.addColorStop(1,'#0f2a21');bg.fillStyle=g;bg.fillRect(0,0,BW,BH);bg.filter='blur(26px)';for(let i=0;i<70;i++){bg.strokeStyle=`rgba(225,238,228,${.006+r()*.014})`;bg.lineWidth=60+r()*130;bg.beginPath();const x=r()*BW,y=r()*BH,a=(r()-.5)*.9;bg.moveTo(x,y);bg.quadraticCurveTo(x+300,y+a*200-60,x+500+r()*600,y+a*500);bg.stroke()}bg.filter='blur(3px)';for(let i=0;i<26;i++){bg.strokeStyle=`rgba(235,245,238,${.008+r()*.012})`;bg.lineWidth=5+r()*8;bg.beginPath();const x=r()*BW,y=r()*BH;bg.moveTo(x,y);bg.bezierCurveTo(x+60,y-70,x+130,y+70,x+190+r()*90,y-20);bg.stroke()}bg.filter='none';bg.globalAlpha=.1;bg.fillStyle=bg.createPattern(nc,'repeat');bg.fillRect(0,0,BW,BH);bg.globalAlpha=1}
 const [lc,lx]=cv(BW,BH),[oc,ox]=cv(BW,BH),tex=new THREE.CanvasTexture(oc);tex.colorSpace=THREE.SRGBColorSpace;tex.anisotropy=8;
 const root=new THREE.Group();sc.add(root);const bd=mesh(root,new THREE.PlaneGeometry(BW/U,BH/U),std('#ffffff',.93,0,{map:tex}),0,0,0,0);
 // wood frame
 const wood=(w,h,v)=>{const[c,g]=cv(w,h),r=mul(v?5:9);g.fillStyle='#8a5a30';g.fillRect(0,0,w,h);for(let i=0;i<150;i++){g.strokeStyle=`rgba(${r()>.5?'52,28,10':'196,140,84'},${.05+r()*.14})`;g.lineWidth=1+r()*3;g.beginPath();const p=r()*(v?w:h);v?(g.moveTo(p,0),g.bezierCurveTo(p+8,h*.3,p-8,h*.6,p+4,h)):(g.moveTo(0,p),g.bezierCurveTo(w*.3,p+8,w*.6,p-8,w,p+4));g.stroke()}const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;return std('#ffffff',.48,.02,{map:t})};
 const wh=wood(2048,64,0),wv=wood(64,1024,1),fr=.42;
 for(const s of[1,-1]){mesh(root,new RoundedBoxGeometry(16+fr*2,fr,.34,3,.05),wh,0,s*(4.5+fr/2),.08);mesh(root,new RoundedBoxGeometry(fr,9,.34,3,.05),wv,s*(8+fr/2),0,.08)}
 const tray=mesh(root,new RoundedBoxGeometry(13,.13,.75,3,.04),wh,0,-5.02,.42);mesh(root,new RoundedBoxGeometry(13,.2,.08,3,.03),wh,0,-4.94,.78);
 const chalkG=new THREE.CylinderGeometry(.068,.075,.62,20);[['#fbfaf3',-3.2,.3],['#ffe27a',-2.3,-.2],['#ff8d80',-1.5,.12],['#a9dcff',3.1,.4]].forEach(([c,x,r])=>{const o=mesh(root,chalkG,std(c,.95),x,-4.88,.46);o.rotation.set(0,r,Math.PI/2)});
 const du=new THREE.Group();du.name='duster';du.position.set(4.6,-4.76,.46);du.rotation.y=.12;root.add(du);mesh(du,new RoundedBoxGeometry(1.25,.2,.46,3,.05),wh,0,.14,0);mesh(du,new RoundedBoxGeometry(1.2,.2,.44,3,.05),std('#3b3f4a',1),0,-.03,0);
 // wall
 const[wc,wx]=cv(1024,1024);{const r=mul(21);wx.fillStyle='#d9ccb2';wx.fillRect(0,0,1024,1024);wx.filter='blur(14px)';for(let i=0;i<160;i++){wx.fillStyle=`rgba(${r()>.5?'255,250,236':'150,130,100'},.05)`;wx.beginPath();wx.arc(r()*1024,r()*1024,20+r()*90,0,7);wx.fill()}wx.filter='none';wx.globalAlpha=.05;wx.fillStyle=wx.createPattern(nc,'repeat');wx.fillRect(0,0,1024,1024)}const wt=new THREE.CanvasTexture(wc);wt.colorSpace=THREE.SRGBColorSpace;wt.wrapS=wt.wrapT=THREE.RepeatWrapping;wt.repeat.set(5,3);
 mesh(sc,new THREE.PlaneGeometry(60,34),std('#ffffff',.95,0,{map:wt}),0,0,-.12,0);
 // light: soft room + window sun with bars
 sc.add(new THREE.HemisphereLight('#fff6e6','#7a6a55',.75));
 const[gc,gg]=cv(512,512);gg.fillStyle='#2a2622';gg.fillRect(0,0,512,512);gg.filter='blur(9px)';gg.fillStyle='#fff';for(let i=0;i<4;i++)for(let j=0;j<3;j++)gg.fillRect(26+i*120,30+j*158,98,136);const gt=new THREE.CanvasTexture(gc);
 const sun=new THREE.SpotLight('#ffe9c4',900,70,.5,.7,1.7);sun.position.set(-13,9,17);sun.target.position.set(.5,-.4,0);sun.map=gt;sun.castShadow=true;sun.shadow.mapSize.set(2048,2048);sun.shadow.bias=-.0006;sun.shadow.normalBias=.03;sun.shadow.radius=5;sc.add(sun,sun.target);
 const top=new THREE.DirectionalLight('#ffffff',1.15);top.position.set(3,8,14);sc.add(top);
 // moving chalk
 const ck=new THREE.Group();root.add(ck);const cm=std('#fbfaf3',.95),cs=mesh(ck,new THREE.CylinderGeometry(.075,.062,.85,20),cm,0,.42,0);ck.rotation.set(.95,0,-.5);
 const dust=[];const dm=new THREE.PointsMaterial({color:'#fffdf2',size:.035,transparent:true,opacity:.75,depthWrite:false});const dg=new THREE.BufferGeometry();dg.setAttribute('position',new THREE.Float32BufferAttribute(new Float32Array(60*3),3));const dp=new THREE.Points(dg,dm);dp.frustumCulled=false;root.add(dp);
 const at=(e,u,t)=>{if(e.k==='t'){const y=e.y-e.z*(.3+.32*Math.sin(t*31));return[e.x+e.w*u,y]}const d=e.L*u;for(let i=1;i<e.P.length;i++)if(e.P[i][2]>=d-1e-6){const a=e.P[i-1],b=e.P[i],q=(d-a[2])/(b[2]-a[2]||1);return[mix(a[0],b[0],q),mix(a[1],b[1],q)]}return e.P[e.P.length-1]};
 let KEY='';const drawEl=(e,t)=>{const u=lin(t,e.t0,e.t1);lx.save();if(e.k==='t'){lx.font=font(e.z);lx.fillStyle=e.col;if(u<1){lx.beginPath();lx.rect(e.x-20,e.y-e.z*1.4,e.w*u+20,e.z*2.2);lx.clip()}ft(lx,e.s,e.x,e.y,e.z)}else{lx.strokeStyle=e.col;lx.lineWidth=e.lw;lx.lineCap='round';lx.lineJoin='round';if(e.dash)lx.setLineDash(e.dash);lx.beginPath();const d=e.L*u;lx.moveTo(e.P[0][0],e.P[0][1]);for(let i=1;i<e.P.length;i++){if(e.P[i][2]<=d)lx.lineTo(e.P[i][0],e.P[i][1]);else{const q=at(e,u,t);lx.lineTo(q[0],q[1]);break}}lx.stroke()}lx.restore();return u};
 const chalk=(t,list,prev,wx)=>{let tip=null,n=0;const ow=list.wx!==undefined&&t<list.off+.5&&t>=list.off?list.wx:-1;const vis=e=>e.off===undefined||t<e.off;for(const e of list){if(!vis(e)){n+=100;continue}if(t>=e.t0&&t<e.t1)tip={e,p:at(e,lin(t,e.t0,e.t1),t)};if(t>=e.t1)n++}const wiping=(prev&&wx<BW)||ow>=0,key=list.id+'|'+n;if(!tip&&!wiping&&key===KEY)return tip;KEY=tip||wiping?'':key;
  lx.setTransform(1,0,0,1,0,0);lx.globalCompositeOperation='source-over';lx.clearRect(0,0,BW,BH);if(prev&&wx<BW){lx.save();lx.beginPath();lx.rect(wx,0,BW-wx,BH);lx.clip();for(const e of prev)if(e.off===undefined)drawEl(e,1e9);lx.restore()}if(ow>=0){lx.save();lx.beginPath();lx.rect(ow,0,BW-ow,BH);lx.clip();for(const e of list)if(e.off!==undefined)drawEl(e,1e9);lx.restore()}for(const e of list)if(t>=e.t0&&vis(e))drawEl(e,t);
  lx.globalCompositeOperation='destination-out';lx.globalAlpha=.8;lx.fillStyle=pat;lx.fillRect(0,0,BW,BH);lx.globalAlpha=1;
  ox.globalAlpha=1;ox.drawImage(bc,0,0);if(!window.FAST){ox.globalAlpha=.28;ox.filter='blur(7px)';ox.drawImage(lc,0,0);ox.filter='none'}ox.globalAlpha=.97;ox.drawImage(lc,0,0);ox.globalAlpha=1;tex.needsUpdate=true;return tip};const pat=lx.createPattern(nc,'repeat');
 const GP=new WeakMap();
 const moveChalk=(t,tip,list)=>{let gaps=GP.get(list);if(!gaps){gaps=list.map(e=>[e.t0,e.t1,e]).sort((a,b)=>a[0]-b[0]);GP.set(list,gaps)}let P,col='#fbfaf3',lift=0;if(tip){P=tip.p;col=tip.e.col}else{let a=null,b=null;for(const g of gaps){if(g[1]<=t)if(!a||g[1]>a[1])a=g;if(g[0]>t&&!b)b=g}const pa=a&&at(a[2],1,t),pb=b&&at(b[2],0,b[0]),rest=[2600,1950];const ga=a?t-a[1]:9,gb=b?b[0]-t:9;if(a&&b&&b[0]-a[1]<1.1){const u=eio((t-a[1])/(b[0]-a[1]));P=[mix(pa[0],pb[0],u),mix(pa[1],pb[1],u)];lift=.5*Math.sin(Math.PI*u);col=u<.5?a[2].col:b[2].col}else if(gb<.45){const u=eio(1-gb/.45);P=[mix(rest[0],pb[0],u),mix(rest[1],pb[1],u)];lift=1.6*(1-u);col=b[2].col}else if(ga<.5){const u=eio(ga/.5);P=[mix(pa[0],rest[0],u),mix(pa[1],rest[1],u)];lift=1.6*u;col=a[2].col}else{ck.visible=false;dp.visible=false;return}}
  ck.visible=true;const v=w3(P[0],P[1],.03+lift);ck.position.copy(v);cm.color.set(col);dp.visible=!!tip;if(tip){const a=dg.attributes.position,r=mul(5);for(let i=0;i<60;i++){const f=(t*1.7+r())%1;a.setXYZ(i,v.x+(r()-.5)*.22+(r()-.5)*f*.25,v.y-f*f*1.1,.05+r()*.2+f*.1)}a.needsUpdate=true;dm.color.set(col)}};
 return{duster:du,THREE,re,sc,cam,root,std,mesh,chalk,moveChalk,sun,wood:wh}}

// nothing may leave the board, or the screen while it is being written (Suraj, 29 Dec 2026)
export const bounds=e=>e.k==='t'?[e.x,e.y-e.z*.8,e.x+e.w,e.y+e.z*.3]:[Math.min(...e.P.map(p=>p[0])),Math.min(...e.P.map(p=>p[1])),Math.max(...e.P.map(p=>p[0])),Math.max(...e.P.map(p=>p[1]))];
export const check=(cam,pose,list,M=60)=>{const bad=[];for(const e of list){if(e.free)continue;const b=bounds(e),n=(e.k==='t'?e.s:'line')+' @'+e.t0.toFixed(1);if(b[0]<M||b[1]<M||b[2]>BW-M||b[3]>BH-M)bad.push('BOARD '+n+' '+b.map(Math.round));for(const t of[mix(e.t0,e.t1,.6),e.t1]){pose(t);for(const[X,Y]of[[b[0],b[1]],[b[2],b[3]]]){const q=w3(X,Y).project(cam);if(Math.abs(q.x)>.98||Math.abs(q.y)>.98){bad.push('SCREEN '+n+' '+q.x.toFixed(2)+','+q.y.toFixed(2));break}}}}
 const T=list.filter(e=>e.k==='t').map(e=>[e,bounds(e)]);for(let i=0;i<T.length;i++)for(let j=i+1;j<T.length;j++){const p=T[i][0].off,r=T[j][0].off;if((p!==undefined&&T[j][0].t0>=p)||(r!==undefined&&T[i][0].t0>=r))continue;const a=T[i][1],b=T[j][1],ox=Math.min(a[2],b[2])-Math.max(a[0],b[0]),oy=Math.min(a[3],b[3])-Math.max(a[1],b[1]);if(ox>14&&oy>Math.min(T[i][0].z,T[j][0].z)*.42)bad.push('OVERLAP '+T[i][0].s+' / '+T[j][0].s)}return[...new Set(bad)]};

import {THREE,RoundedBoxGeometry,stage,EL,EV,ev,txt,ln,eq,box,arrow,COL,w3,cv,tw,cl,lin,mix,eo,eio,back,BW,BH,U,W,H,check} from './board.js';
import TL from '../timeline_q14.json';import KF from './kalam-latin-700-normal.woff2';import P5 from './poppins-latin-500-normal.woff2';import P7 from './poppins-latin-700-normal.woff2';import AN from './anton-latin-400-normal.woff2';
(async()=>{for(const[n,u,w]of[['K',KF,'700'],['P',P5,'500'],['P',P7,'700'],['A',AN,'400']]){const f=new FontFace(n,`url(${u})`,{weight:w});await f.load();document.fonts.add(f)}
const L=TL.L,s=i=>L[i].s,e=i=>L[i].e,wd=(i,k)=>L[i].w[k][1],END=TL.end+2.75,GL=TL.end+.25;
const S=await stage(),{sc,cam,root,std,mesh}=S;
// ---------- printed question, pinned on the board
const paper=(()=>{const[c,g]=cv(1300,640);g.fillStyle='#fbf8ef';g.fillRect(0,0,1300,640);g.fillStyle='#c3201a';g.beginPath();g.roundRect(46,40,560,150,18);g.fill();g.fillStyle='#fff';g.font='400 118px A';g.fillText('CBSE 2026',84,162);
g.fillStyle='#10131a';g.font='700 66px P';g.fillText('Q14',650,140);g.textAlign='right';g.fillText('3 marks',1252,140);g.textAlign='left';
[[['An object of height '],['4 cm',1],[' is placed']],[['10 cm',1],[' in front of a convex lens of']],[['focal length '],['20 cm',1],['. Find the size']],[['of the image.']]].forEach((row,k)=>{let X0=54;const y=290+k*92;for(const[q,h]of row){g.font=`${h?700:500} 66px P`;const w=g.measureText(q).width;if(h){g.fillStyle='#ffd84a';g.beginPath();g.roundRect(X0-8,y-58,w+16,76,12);g.fill()}g.fillStyle='#0b0e14';g.fillText(q,X0,y);X0+=w}});
const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=8;const geo=new THREE.PlaneGeometry(6.2,3.05,30,16),p=geo.attributes.position;for(let i=0;i<p.count;i++){const X=p.getX(i)/3.1,Y=p.getY(i)/1.52;p.setZ(i,.02+.13*Math.pow(Math.max(0,-Y),2)*(.55+.45*X*X)+.03*Math.abs(X))}geo.computeVertexNormals();const G=new THREE.Group();root.add(G);mesh(G,geo,std('#f1ede2',.95,0,{map:t,envMapIntensity:.4,side:THREE.DoubleSide}));const pin=new THREE.Group();pin.position.set(0,1.36,.06);G.add(pin);const rm=std('#d8231c',.28,.05);mesh(pin,new THREE.SphereGeometry(.13,24,16),rm,0,0,.16);mesh(pin,new THREE.CylinderGeometry(.075,.1,.14,20).rotateX(Math.PI/2),rm,0,0,.06);G.position.copy(w3(790,410,.03));G.rotation.z=.012;return G})();
ev(.12,'paper');
// ---------- ray diagram on the board: 5 cm = 156 px across, 4 cm = 170 px up
const OX=2600,OY=640,K=31.2,X=c=>OX+c*K,VY=42.5,Y=h=>OY-h*VY;
ln([[1560,OY],[3130,OY-3]],7,COL.w,s(1)-.1,s(1)+.55);
ln([[OX,150],[OX+46,400],[OX,OY-2+0],[OX+46,900-20],[OX,1130-60]].map(p=>p).slice(0,0).concat([[OX,OY-330],[OX,OY+290]]),5,COL.b,s(1)+.6,s(1)+.9,{dash:[26,20],snd:0});
const dot=(x,l,t,c)=>{ln([[x-3,OY-16],[x+3,OY+16]],13,c,t,t+.12,{snd:0});txt(l,x-tw(l,78)/2,OY+104,78,c,t+.12,t+.35)};
dot(X(-20),'F',wd(1,3),COL.y);dot(X(15.6),'F',wd(1,3)+.4,COL.y);
txt('f = 20 cm',2745,OY+262,84,COL.y,wd(1,4)+.1,e(1)+.25);
arrow([X(-5)+20,OY+150],[X(0)-12,OY+150],7,COL.b,wd(2,1)-.05,wd(2,1)+.3);ln([[X(-10),OY+128],[X(-10),OY+172]],7,COL.b,wd(2,1)-.2,wd(2,1)-.08,{snd:0});ln([[X(-10),OY+150],[X(-5)+20,OY+150]],7,COL.b,wd(2,1)-.08,wd(2,1)-.03,{snd:0});
txt('10 cm',X(-5)-108,OY+240,84,COL.b,wd(2,2),e(2)+.1);
txt('4 cm',2058,OY-34,66,COL.w,wd(0,1),e(0));
// ---------- solution
const Z=128;
{const x1=eq(190,890,Z,COL.o,wd(5,0)-.05,e(5)-.3,[['1','v'],'=',['1','f'],'+',['1','u']]);txt('(Lens formula)',x1+46,924,92,COL.w,e(5)-.24,e(5)+.3,0);ev(e(5)-.24,'label')}
{const a=wd(6,0)-.05,x1=eq(190,1180,Z,COL.w,a,e(6)-.1,[['1','v'],'=',['1','20'],'-',['1','10']]);eq(x1+6,1180,Z,COL.w,s(7),e(7)-.1,['=','-',['1','20']])}
eq(190,1440,Z*1.08,COL.y,s(8)+.45,e(8)-.05,['v','=','-','20 cm']);
{const x1=eq(1640,1040,Z,COL.o,wd(9,1),e(9)-.05,['m','=',['v','u']])+4;const x2=eq(x1,1040,Z,COL.w,s(10),wd(10,5)+.1,['=',['-20','-10']]);eq(x2+4,1040,Z,COL.y,wd(10,6)-.05,e(10)-.05,['=','+','2']);txt('(Magnification)',2600,1066,68,COL.w,e(9)-.02,e(9)+.45,0);ev(e(9),'label2')}
txt('Image = 2 × 4 = 8 cm',1640,1318,134,COL.g,s(11)-.05,e(11)-.2);box(1600,1190,1450,178,COL.g,e(11)-.15,e(11)+.35,10);ev(e(11),'ding');
// red chalk warning
const ga=s(12);box(1600,1424,1450,316,COL.r,ga-.05,ga+.7,13);
txt('Galti!',1650,1545,118,COL.r,ga+.55,ga+1.05);
txt('Lens:  m = v / u',2060,1545,96,COL.w,s(14),e(14)-.1);txt('Mirror:  m = − v / u',2060,1690,96,COL.w,s(15),e(15)-.25);
// ---------- 3D: candle, glass lens, rays
const V=(c,h,z)=>w3(X(c),Y(h),z),Zz=.36;
const candle=(op)=>{const g=new THREE.Group(),o=op<1?{transparent:true,opacity:op,depthWrite:false}:{},wax=std(op<1?'#ffd98a':'#f4ead0',.55,0,{emissive:'#ff9d3a',emissiveIntensity:op<1?.35:.1,...o});const sh=op<1?0:1;mesh(g,new THREE.CylinderGeometry(.135,.145,.58,28),wax,0,.29,0,sh);mesh(g,new THREE.CylinderGeometry(.2,.2,.03,28),std('#8c6b3a',.35,.7,o),0,.012,0,sh);for(const[a,l]of[[.3,.2],[2.2,.13],[4.1,.26]])mesh(g,new THREE.CapsuleGeometry(.028,l,4,8),wax,Math.cos(a)*.13,.55-l/2,Math.sin(a)*.13,0);mesh(g,new THREE.CylinderGeometry(.009,.009,.07,6),std('#222',1,0,o),0,.61,0,0);
 const[c,q]=cv(128,256),gr=q.createRadialGradient(64,170,4,64,150,100);gr.addColorStop(0,'#ffffff');gr.addColorStop(.25,'#fff2a8');gr.addColorStop(.6,'#ff9a2a');gr.addColorStop(1,'rgba(255,90,0,0)');q.fillStyle=gr;q.beginPath();q.moveTo(64,14);q.bezierCurveTo(112,110,118,226,64,236);q.bezierCurveTo(10,226,16,110,64,14);q.fill();const ft=new THREE.CanvasTexture(c);ft.colorSpace=THREE.SRGBColorSpace;const fl=new THREE.Sprite(new THREE.SpriteMaterial({map:ft,transparent:true,opacity:op<1?.6:1,depthWrite:false,toneMapped:false}));fl.scale.set(.15,.27,1);fl.center.set(.5,.08);fl.position.y=.6;g.add(fl);
 const[c2,q2]=cv(128,128),g2=q2.createRadialGradient(64,64,0,64,64,64);g2.addColorStop(0,'rgba(255,196,110,.55)');g2.addColorStop(1,'rgba(255,150,40,0)');q2.fillStyle=g2;q2.fillRect(0,0,128,128);const gl=new THREE.Sprite(new THREE.SpriteMaterial({map:new THREE.CanvasTexture(c2),transparent:true,depthWrite:false,opacity:.75*op}));gl.scale.setScalar(1.5);gl.position.y=.7;g.add(gl);root.add(g);return{g,fl,gl}};
const ob=candle(1),im=candle(.62);const pl=new THREE.PointLight('#ffae55',0,5,1.6);root.add(pl);
const lg=new THREE.Group();lg.position.copy(V(0,0,Zz));root.add(lg);const lp=[],hh=1.62,R0=(hh*hh+.2*.2)/(2*.2);for(let i=0;i<=30;i++){const y=-hh+2*hh*i/30;lp.push([Math.sqrt(Math.max(0,R0*R0-y*y))-(R0-.2)+.02,y])}
const shp=new THREE.Shape();lp.forEach((p,i)=>i?shp.lineTo(...p):shp.moveTo(...p));[...lp].reverse().forEach(p=>shp.lineTo(-p[0],p[1]));
const gm=new THREE.MeshPhysicalMaterial({color:'#a9dcff',roughness:.04,metalness:0,transparent:true,opacity:.42,clearcoat:1,clearcoatRoughness:.03,envMapIntensity:2.6,side:THREE.DoubleSide,depthWrite:false,emissive:'#3f9bd8',emissiveIntensity:.12});
mesh(lg,new THREE.ExtrudeGeometry(shp,{depth:.42,bevelEnabled:true,bevelSize:.02,bevelThickness:.05,bevelSegments:4,steps:1}),gm,0,0,-.21);
const em=new THREE.MeshBasicMaterial({color:'#e8f8ff',transparent:true,opacity:.85});for(const q of[1,-1]){const cvv=new THREE.CatmullRomCurve3(lp.map(p=>new THREE.Vector3(q*p[0],p[1],.26)));mesh(lg,new THREE.TubeGeometry(cvv,60,.014,8),em,0,0,0,0)}
// rays
const RY=[],ray=(a,b,t0,t1,c='#ffd44a',o={})=>{const d=b.clone().sub(a),n=d.length();const mk=(r,op)=>{const m=new THREE.Mesh(new THREE.CylinderGeometry(r,r,1,10).translate(0,.5,0),new THREE.MeshBasicMaterial({color:c,transparent:true,opacity:op,blending:op<.5?THREE.AdditiveBlending:THREE.NormalBlending,depthWrite:false,toneMapped:false}));m.position.copy(a);m.quaternion.setFromUnitVectors(new THREE.Vector3(0,1,0),d.clone().normalize());root.add(m);return m};if(o.dash){const N=Math.round(n/.17);for(let i=0;i<N;i++){const p=a.clone().lerp(b,i/N),q=a.clone().lerp(b,(i+.55)/N);RY.push({m:(()=>{const m=new THREE.Mesh(new THREE.CylinderGeometry(.016,.016,p.distanceTo(q),8),new THREE.MeshBasicMaterial({color:c,transparent:true,opacity:.95,toneMapped:false}));m.position.copy(p.clone().lerp(q,.5));m.quaternion.setFromUnitVectors(new THREE.Vector3(0,1,0),d.clone().normalize());root.add(m);return m})(),on:mix(t0,t1,i/N)})}}else RY.push({ms:[mk(.02,1),mk(.06,.22)],n,t0,t1})};
const r0=s(6)+.05,tp=V(-10,4,Zz),l1=V(0,4,Zz),l2=V(0,0,Zz);ray(tp,l1,r0,r0+.55);ray(l1,V(16,.8,Zz),r0+.55,r0+1.25);ray(tp,l2,r0+.35,r0+.95,'#ff9d5c');ray(l2,V(8,-3.2,Zz),r0+.95,r0+1.6,'#ff9d5c');ev(r0,'ray');
const b0=s(7)+.1;ray(l1,V(-20,8,Zz),b0,b0+1.1,'#cfe9ff',{dash:1});ray(tp,V(-20,8,Zz),b0+.5,b0+1.2,'#cfe9ff',{dash:1});ev(b0,'draw');
const iT=wd(8,1)-.05;ev(iT,'reveal');
ln([[X(-20)-95,OY-2],[X(-20)-95,Y(8)]],7,COL.g,wd(11,1)-.1,wd(11,1)+.3);txt('8 cm',X(-20)-322,Y(4)+20,92,COL.g,wd(11,1)+.05,e(11)-.1,0);
const cT=wd(0,0),lT=wd(1,0)-.05;ev(cT+.22,'place');ev(cT+.32,'match');ev(lT,'spin');ev(lT+.42,'glass');
ev(.42,'pin');ev(wd(1,3),'dot');ev(wd(1,3)+.4,'dot2');ev(e(1)+.2,'num');ev(wd(2,1)+.02,'arrow');ev(e(2)+.08,'num2');ev(r0+.35,'ray2');ev(r0+.55,'hit');ev(e(8)-.06,'res');ev(wd(10,6)+.1,'plus');ev(e(11)+.32,'boxd');ev(ga+.02,'wrong');ev(ga+.95,'stamp');ev(e(14)-.1,'ok');ev(e(15)-.22,'ok2');
// ---------- camera: [t, look px, look py, width in board px]
const C=[[0,1500,850,3500],[.3,1150,640,2500],[s(1)-.35,1150,640,2500],[s(1)+.5,2330,640,1950],[e(3)-.1,2330,640,1950],[s(4)+.5,1500,860,3350],[s(5)+.1,1500,860,3350],[s(5)+1.1,1230,820,2780],[s(6)+.0,1230,820,2780],[s(6)+1.0,1620,870,3300],[s(8)-.1,1620,870,3300],[s(8)+.5,1620,900,3300],[s(9)-.15,1620,900,3300],[s(9)+.6,2240,860,2300],[e(10),2240,860,2300],[s(11)+.2,2120,800,2350],[e(11)+.4,2120,800,2350],[s(12)+.5,2300,1400,1850],[e(15),2300,1400,1850],[e(15)+.7,1600,920,3550],[END,1600,900,3650]];
const camAt=t=>{let i=0;while(i<C.length-2&&C[i+1][0]<=t)i++;const a=C[i],b=C[i+1],u=eio(lin(t,a[0],b[0]));return[1,2,3].map(k=>mix(a[k],b[k],u))};
// final answer glow, 2 s at the end
const glow=(()=>{const gw=1650,gh=378,[c,g]=cv(gw,gh);const dr=()=>{g.font='700 134px K';g.fillText('Image = 2 × 4 = 8 cm',140,228);g.beginPath();g.roundRect(100,100,1450,178,8);g.stroke()};g.fillStyle=g.strokeStyle='#8dff7a';g.lineWidth=12;g.shadowColor='#7dff66';for(const b of[70,34,14]){g.shadowBlur=b;dr()}g.shadowBlur=0;g.fillStyle=g.strokeStyle='#f3ffe9';g.lineWidth=7;dr();const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;const m=new THREE.Mesh(new THREE.PlaneGeometry(gw/U,gh/U),new THREE.MeshBasicMaterial({map:t,transparent:true,opacity:0,depthWrite:false,toneMapped:false}));m.position.copy(w3(1500+gw/2,1090+gh/2,.012));root.add(m);return m})();ev(GL,'glow');
window.F={pose(t){ const[cx,cy,cw]=camAt(t),d=cw/U/2/(Math.tan(17*Math.PI/180)*W/H),p=w3(cx,cy);const dx=.5*Math.sin(t*.32),dy=.16*Math.sin(t*.45+1);cam.position.set(p.x+dx*(d/12)+.35,p.y+dy+.2,d);cam.lookAt(p.x,p.y,0);cam.updateMatrixWorld()},CAMCHECK:m=>check(cam,t=>window.F.pose(t),m),END,EV,EL:EL.map(e=>[e.k==='t'?e.s.replace(/ /g,'').length:0,+e.t0.toFixed(3),+e.t1.toFixed(3),(e.x??e.P[0][0])/BW]),render(t){const tip=S.chalk(t);S.moveChalk(t,tip);
 F.pose(t);
 {const u=back(cl(lin(t,.12,.5)));paper.visible=t>.05;paper.scale.setScalar(mix(1.5,1,u));paper.position.z=.03+3*(1-eo(lin(t,.05,.42)));paper.rotation.z=.012+.10*(1-eo(lin(t,.05,.6)))}
 const fk=1+.07*Math.sin(t*17)+.05*Math.sin(t*29.3);
 {const u=lin(t,cT,cT+.4);ob.g.visible=t>=cT;const h=.85/.86;ob.g.position.copy(V(-10,0,Zz));ob.g.position.z+=1.5*(1-eo(u));ob.g.scale.set(1.35*back(u),h*back(u),1.35*back(u));const on=back(lin(t,cT+.3,cT+.55));ob.fl.scale.set(.15*on*(2-fk),.27*on*fk,1);ob.gl.material.opacity=.5*on*fk;pl.position.copy(V(-10,4.2,Zz+.3));pl.intensity=1.6*on*fk*(t>=cT?1:0)}
 {const u=lin(t,iT,iT+.7),q=eo(u);im.g.visible=t>=iT;im.g.position.copy(V(-20,0,Zz));im.g.scale.set(2.3*q,(1.7/.86)*back(u),2.3*q);im.fl.scale.set(.13*(2-fk),.27*fk,1);im.g.traverse(o=>{if(o.isMesh)o.material.opacity=.62*q});im.gl.material.opacity=.28*q*fk}
 {const u=lin(t,lT,lT+.6);lg.visible=t>=lT;lg.scale.setScalar(Math.max(.001,back(u)));lg.rotation.y=mix(1.9,.0,eo(u))+.07*Math.sin(t*.8)}
 for(const r of RY){if(r.m)r.m.visible=t>=r.on;else{const u=lin(t,r.t0,r.t1);r.ms.forEach((m,i)=>{m.visible=u>0;m.scale.set(i?fk:1,Math.max(.001,r.n*u),i?fk:1)})}}
 {const q=lin(t,GL,GL+.3)*(1-lin(t,GL+1.7,GL+2.05));glow.visible=q>0;glow.material.opacity=q*(.86+.14*Math.sin((t-GL)*7))}
 S.re.render(sc,cam)}};window.READY=1})().catch(e=>{console.error(e.stack||e);window.ERR=String(e.stack||e)});

// Sawaal 6: lighthouse and two ships
import * as THREE from 'three';import {makeSky,makeWater,lighthouse,ship,SUN} from './sea.js';
export default async K=>{const{sc,M,G,V,ev,w,we,shot,show,UP,book,galti,view,BL,card,cardShot,chip,over,pop,proj,lin,mix,eo,cl,oval,bk,stroke,draw,mw,sun,pm,PW,PH,INK,RED,GRN}=K,Q=6,S=K.W.q[6].s,E_=K.W.q[6].e,T=(k,n=0)=>w(Q,k,n);
 const t3=T('depression')-.22,tB=T('height')+.3,tG=T('galti')-.12,tF=we(Q,'hai')+.12,XP=-10/Math.sqrt(3),XQ=10;
 const sky=makeSky(),env=pm.fromEquirectangular(sky).texture,sea=G(sc,0,0,0);show.add(sea);const water=makeWater();sea.add(water);const LH=lighthouse(K,sea),s1=ship(K,sea,XP,0,Math.PI,'#1f4f7a'),s2=ship(K,sea,XQ,0,0,'#a5281f');
 const line=(a,b,c,r=.05)=>{const d=b.clone().sub(a),L=d.length(),o=new THREE.Mesh(new THREE.CylinderGeometry(r,r,1,12).translate(0,.5,0),new THREE.MeshBasicMaterial({color:c,depthTest:false,transparent:true}));o.position.copy(a);o.quaternion.setFromUnitVectors(V(0,1,0),d.normalize());o.renderOrder=20;o.L=L;sea.add(o);o.set=u=>{o.visible=u>0;o.scale.set(1,Math.max(.001,L*u),1)};return o};
 const A=V(0,10,0),cY=new THREE.Color(2.2,1.6,.25),cB=new THREE.Color(.35,1.5,2.4),cW=new THREE.Color(2,2,2),cR=new THREE.Color(1.5,.03,.03),cG=new THREE.Color(.05,1.1,.22);const dash=[];for(let i=0;i<14;i++)for(const s of[-1,1])dash.push(line(V(s*(.35+i*.78),10,0),V(s*(.35+i*.78+.46),10,0),cW,.04));const lP=line(A,V(XP,.05,0),cB),lQ=line(A,V(XQ,.05,0),cY);
 const arc=(a0,a1,r,c)=>{const n=40,o=new THREE.Mesh(new THREE.BufferGeometry(),new THREE.MeshBasicMaterial({color:c,depthTest:false,transparent:true}));o.renderOrder=21;sea.add(o);const ge=new THREE.TubeGeometry(new THREE.CatmullRomCurve3(Array.from({length:n},(_,i)=>{const a=a0+(a1-a0)*i/(n-1);return V(r*Math.cos(a),10+r*Math.sin(a),0)})),64,.055,10);o.geometry=ge;const N=ge.index.count;o.set=u=>{o.visible=u>0;ge.setDrawRange(0,Math.floor(N*u/3)*3)};return o},R=Math.PI/180;
 const aP=arc(180*R,240*R,1.9,cB),aQ=arc(0,-45*R,2.5,cY),wr=arc(-90*R,-45*R,2.7,cR),ok=arc(0,-45*R,2.7,cG);const tH=T('depression')-.05,t6=T('sixty')-.05,t4=T('forty')-.05,tw=T('tower')-.1,tu=T('upar')-.05,th=T('horizontal')-.05;
 const upd=t=>{water.material.uniforms.time.value=t*.55;for(const[s,p]of[[s1,0],[s2,2]]){s.position.y=.03*Math.sin(t*1.3+p);s.rotation.z=.018*Math.sin(t*1.1+p);s.rotation.x=.03*Math.sin(t*.9+p)}LH.beam.rotation.y=t*.5+.6;const g=t>=tG;dash.forEach((d,i)=>d.set(eo(lin(t,(g?th:tH)+(i>>1)*.03,(g?th:tH)+(i>>1)*.03+.15))));lP.set(g?0:eo(lin(t,t6-.35,t6)));lQ.set(g?1:eo(lin(t,t4-.4,t4)));aP.set(g?0:lin(t,t6,t6+.3));aQ.set(g?0:lin(t,t4,t4+.3));wr.set(g&&t<tu?lin(t,tw,tw+.35):0);ok.set(g?lin(t,th,th+.4):0)};
 ev(t6-.35,'dim1');ev(t4-.4,'dim2');ev(tw,'dim3');ev(th,'dim1');
 const so={show:[sea],desk:0,top:0,near:.3,far:3000,ap:.02,light:[0,0,'sea'],upd,sea:()=>{sc.background=sky;sc.backgroundIntensity=.88;sc.environment=env;sc.environmentIntensity=.75;sun.intensity=3.6;sun.position.copy(SUN).multiplyScalar(40);sun.target.position.set(1,4,0)}};
 const cd=card(Q,{t:S+.02,fall:0,src:'CBSE 2025',set:'30/2/1',marks:'5 marks',z:78,lh:134,y:400,rows:['Two ships are sailing in the sea on either side','of a lighthouse. The angles of depression of the','two ships from the top of the lighthouse are 60°','and 45°. If the distance between the ships is','100(\\f{1+\\r{3}}{\\r{3}}) m, find the height of the lighthouse.'],hl:[[0,'Two ships are sailing in the sea on ','either side',T('dono')-.05]]});
 // figure drawn live on the left page, then the board answer on the right
 const Ax=905,Ay=215,By=840,h=By-Ay,Px=Ax-h/Math.sqrt(3),Qx=Ax+h,t0=tB+.12,F=(a,b,c,d,t,du,o={})=>({i:0,P:[[a,b],[c,d]],t,d:du,lw:9,...o});
 const lab=(s,x,y,t,o={})=>[0,y,s,t,t+.12,{z:76,x:x-190,quiet:1,...o}];
 const f45=T('forty',1),f60=T('sixty',1),dj=T('dono',1),an=T('answer');
 const o={marks:[F(Px-110,By,Qx+60,By,t0,.22),F(Ax,By,Ax,Ay,t0+.26,.2,{lw:13}),F(Ax-560,Ay,Ax+660,Ay,t0+.5,.2,{lw:6,c:'#5b6170'}),F(Ax,Ay,Px,By,t0+.75,.18),F(Ax,Ay,Qx,By,t0+.97,.2)],
  rows:[lab('A',Ax-28,Ay-36,t0+.45),lab('B',Ax-26,By+92,t0+.24),lab('P',Px-30,By+92,t0+.92),lab('Q',Qx-24,By+92,t0+1.16),lab('60°',Ax-235,Ay+78,t0+.94,{z:58,col:'#1668a8'}),lab('45°',Ax+120,Ay+70,t0+1.18,{z:58,col:'#a86a00'}),lab('60°',Px+62,By-24,f60-.3,{z:58,col:'#1668a8'}),lab('45°',Qx-205,By-24,f45-.3,{z:58,col:'#a86a00'}),lab('h',Ax+18,Ay+h*.62,T('h')-.05,{z:92,col:RED,p:'r',quiet:1}),
   [0,1100,'Lighthouse AB = h metre',t0+1.2,f45-.24,{z:100,x:300}],
   [1,165,'△ABQ: tan 45°=\\f{h}{BQ}',f45-.2,T('five',1)+.45,{z:94}],[1,165,'⇒ BQ=h',T('h',1)-.25,T('door')+.1,{z:94,x:935}],
   [1,400,'△ABP: tan 60°=\\f{h}{PB}',f60-.1,T('h',2)-.1,{z:94}],[1,400,'⇒ PB=\\f{h}{\\r{3}}',T('h',2)-.05,T('three')+.2,{z:94,x:935}],
   [1,610,'PB+BQ=PQ',dj-.05,dj+.65,{z:94}],[1,820,'\\f{h}{\\r{3}}+h=\\f{100(1+\\r{3})}{\\r{3}}',dj+.75,dj+1.75,{z:94}],[1,1075,'\\f{h(1+\\r{3})}{\\r{3}}=\\f{100(1+\\r{3})}{\\r{3}}',dj+1.8,an-.35,{z:86}],
   [1,1075,'⇒ h=100 m',an-.1,T('metre')+.1,{z:104,x:800}]]};
 // angle arcs on the figure
 const ar=(x,y,r,a,b,t,c)=>o.marks.push({i:0,P:Array.from({length:16},(_,i)=>{const q=(a+(b-a)*i/15)*R;return[x+r*Math.cos(q),y+r*Math.sin(q)]}),t,d:.1,lw:8,c,quiet:1});ar(Ax,Ay,105,180,120,t0+.93,'#1668a8');ar(Ax,Ay,115,0,45,t0+1.17,'#a86a00');ar(Px,By,62,0,-60,f60-.42,'#1668a8');ar(Qx,By,95,180,225,f45-.42,'#a86a00');
 o.marks.push({i:1,P:oval(120+800+104*3.35,1040,272,94),t:T('metre')+.18,d:.28,p:'g'});galti(o,1,1235,tF-.4,[['Galti: angle horizontal line se banta hai',tF-.6,tF-.55,84]]);o.boxes[o.boxes.length-1].t=tF-.5;
 book(Q,o);
 cardShot(S,cd,{ease:.4});
 shot(t3,[[2.6,6.6,25.5],[1.7,5.25,0]],[[1.9,5.9,23.6],[1.9,5.2,0]],{...so,fov:36,ease:.5});
 const bs=(t,a,b,e=.7)=>shot(t,a,b,{show:[bk],light:BL,draw:o.draw,pens:o.mv,ap:.01,ease:e});
 bs(tB,view(-2.3,0,7.25),view(-2.35,.02,7.0));bs(f45-.3,view(.95,0,8.2),view(1.0,.02,8.0),.6);
 shot(tG,[[3.2,8.2,15.6],[2.7,7.1,0]],[[3.0,7.9,14.6],[2.7,7.2,0]],{...so,fov:36,ease:.5});
 bs(tF,view(.1,0,8.9),view(0,0,8.8),1);
 over((g,t)=>{if(t<S||t>E_)return;chip(g,'Sawaal 6 / 30',36,74,44,pop(t,S+.1),'rgba(20,16,10,.82)','#ffd43a','l');const D_='rgba(12,22,34,.86)';
  if(t>=t3&&t<tB){let p=proj(V(-3.1,8.75,0));chip(g,'60°',p[0],p[1],60,pop(t,t6+.1),D_,'#7fd0ff');p=proj(V(3.75,9.0,0));chip(g,'45°',p[0],p[1],60,pop(t,t4+.1),D_,'#ffd43a');p=proj(V(0,4.6,1));chip(g,'h = ?',p[0],p[1],64,pop(t,t4+.55))}
  if(t>=tG&&t<tF){const p=proj(V(1.75,6.2,0));chip(g,'Yahan nahi ✗',p[0]+30,p[1]+70,58,pop(t,tw+.25,tu),'#c8141a','#fff');const q=proj(V(3.9,9.0,0));chip(g,'Yahan 45°',q[0]+95,q[1]+6,58,pop(t,th+.3),'#128a3a','#fff');const s=proj(V(5.4,10.0,0));chip(g,'Horizontal line',s[0],s[1]-46,48,pop(t,th+.1),D_,'#fff')}});
 ev(t6+.1,'chip1');ev(t4+.1,'chip2');ev(t4+.55,'chip3');ev(tw+.25,'warn');ev(th+.3,'chip0')};

// Ray-traced water and steel: rays bend into the water, bounce off every ball, and leave through the glass. Same shader for cone, beaker (water) and dry beaker.
import * as THREE from 'three';
export const COMMON=`
uniform vec4 WP;uniform vec2 WR;uniform sampler2D wood,bg;uniform float t,film,ior,H,Rc,kc,bub;uniform vec3 O,LO;uniform int kind,nb;uniform vec4 B[100];uniform vec4 rp[6];uniform float stand;
float h2(vec2 a){vec3 q=fract(vec3(a.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}
float ns(vec2 a){vec2 i=floor(a),u=fract(a);u=u*u*(3.-2.*u);return mix(mix(h2(i),h2(i+vec2(1,0)),u.x),mix(h2(i+vec2(0,1)),h2(i+vec2(1,1)),u.x),u.y);}
float box(vec3 d,vec3 c,float hw,float hh){vec3 n=normalize(c),r=normalize(cross(vec3(0,1,0),n)),u=cross(n,r);float k=dot(d,n);if(k<=.05)return 0.;vec2 q=vec2(dot(d,r),dot(d,u))/k;vec2 a=smoothstep(vec2(hw,hh)+.03,vec2(hw,hh)-.03,abs(q));return a.x*a.y;}
vec3 env(vec3 d){vec2 u=vec2(atan(d.z,d.x)*.1591549+.5,asin(clamp(d.y,-1.,1.))*.3183099+.5);vec3 c=textureLod(bg,u,0.).rgb*1.35;
 // room lights: a tall window on the left with bars, a warm lamp on the right, a soft ceiling
 float w=box(d,vec3(-.86,.42,.5),.34,.62);vec3 n=normalize(vec3(-.86,.42,.5)),r=normalize(cross(vec3(0,1,0),n)),up=cross(n,r);vec2 q=vec2(dot(d,r),dot(d,up))/max(.05,dot(d,n));w*=1.-.85*max(smoothstep(.035,.02,abs(q.x)),smoothstep(.03,.018,abs(abs(q.y)-.2)));
 c+=vec3(.80,.92,1.1)*4.2*w;c+=vec3(1.25,.85,.5)*5.*box(d,vec3(.75,.62,.55),.2,.2);c+=vec3(1.,.92,.8)*.55*smoothstep(.55,1.,d.y);c+=vec3(.55,.7,.9)*1.1*box(d,vec3(.8,.15,-.75),.2,.55);return c;}
vec3 scene(vec3 p,vec3 d){vec3 c;float tm=1e9;
 if(d.y<-.0005){float a=-p.y/d.y;vec3 q=p+d*a;vec2 g=(q.xz-LO.xz);if(abs(q.z-WP.y)<WP.w*.5&&abs(q.x-WP.x)<WP.z*.5){vec2 uv=vec2((q.x-WP.x)/WP.z+.5,.5-(q.z-WP.y)/WP.w)*WR;float l=1.25*exp(-dot(g,g)/70.)+.10;c=textureLod(wood,uv,1.).rgb*vec3(.62,.50,.42)*l;float f=pow(1.+d.y,4.)*.35;c+=env(reflect(d,vec3(0,1,0)))*(.03+f*.25)*.6;tm=a;}else c=env(d);}else c=env(d);
 if(stand>.5){ // brass rod, ring and wooden foot, seen through the water
  vec2 e=p.xz-O.xz-vec2(0.,-2.6);float A=dot(d.xz,d.xz),b=dot(e,d.xz),C=dot(e,e)-.0056,D=b*b-A*C;if(D>0.){float a=(-b-sqrt(D))/A;float y=p.y+d.y*a;if(a>0.&&a<tm&&y<6.2){vec3 n=normalize(vec3(e.x+d.x*a,0.,e.y+d.z*a));c=env(reflect(d,n))*vec3(.62,.40,.14)+vec3(.10,.055,.012);tm=a;}}
  e=p.xz-O.xz;b=dot(e,d.xz);C=dot(e,e)-2.89;D=b*b-A*C;if(D>0.){float a=(-b+sqrt(D))/A;float y=p.y+d.y*a-4.76;if(a>0.&&a<tm&&abs(y)<.055){vec3 n=normalize(vec3(-(e.x+d.x*a),y*18.,-(e.y+d.z*a)));c=env(reflect(d,n))*vec3(.62,.40,.14)+vec3(.12,.07,.015);tm=a;}}
  if(d.y<0.){float a=(.16-p.y)/d.y;vec3 q=p+d*a-vec3(O.x,0.,O.z);if(a>0.&&abs(q.x)<1.7&&abs(q.z+2.5)<.75)c=vec3(.05,.028,.015)+env(reflect(d,vec3(0,1,0)))*.03;}}
 return min(c,vec3(9.));}
float sch(float c,float f0){return f0+(1.-f0)*pow(clamp(1.-c,0.,1.),5.);}
`;
const VS='varying vec3 wp;void main(){vec4 m=modelMatrix*vec4(position,1.);wp=m.xyz;gl_Position=projectionMatrix*viewMatrix*m;}';
const FS=COMMON+`varying vec3 wp;uniform float top;
float hgt(vec2 q){float s=0.;for(int i=0;i<6;i++){float a=rp[i].z;if(a<0.)continue;float r=length(q-rp[i].xy),f=3.2*a;s+=rp[i].w*exp(-3.6*a-r*.6)*sin(10.*(r-f))*smoothstep(f+.25,f-.1,r);}
 if(film>0.)s+=film*.010*(ns(q*6.+vec2(t*2.6,-t*1.7))+.5*ns(q*13.-t*3.1));if(bub>0.){float r=length(q);s+=bub*(.030*exp(-r*2.4)*sin(r*17.-t*26.)+.05*exp(-r*r*26.)*ns(q*24.+t*9.)+.012*ns(q*5.+t*2.));}
 return s+.006*sin(q.x*2.3+t*1.5)*cos(q.y*2.-t*1.2);}
vec3 topN(vec2 q){float e=.012;return normalize(vec3(hgt(q-vec2(e,0))-hgt(q+vec2(e,0)),2.*e,hgt(q-vec2(0,e))-hgt(q+vec2(0,e))));}
vec3 wallN(vec3 q){vec2 r=normalize(q.xz+1e-6);vec3 n=kind==0?normalize(vec3(r.x,-kc,r.y)):vec3(r.x,0.,r.y);if(film>0.&&kind==0){float a=atan(q.z,q.x);vec2 u=vec2(a*5.+.35*sin(q.y*2.2+a*3.),q.y*.75+t*2.6);float e=.05,s=ns(u)+.5*ns(u*vec2(2.1,1.6)),sx=ns(u+vec2(e,0))+.5*ns((u+vec2(e,0))*vec2(2.1,1.6)),sy=ns(u+vec2(0,e))+.5*ns((u+vec2(0,e))*vec2(2.1,1.6));vec3 tg=vec3(-r.y,0,r.x);n=normalize(n-film*.16*(tg*(sx-s)/e*.6+vec3(0,1,0)*(sy-s)/e*.35));}return n;}
vec3 inside(vec3 p,vec3 d){vec3 col=vec3(0),th=vec3(1);
 for(int k=0;k<8;k++){float tm=1e9;int id=-1;for(int i=0;i<nb;i++){vec3 q=p-B[i].xyz;float r=abs(B[i].w),b=dot(q,d),c=dot(q,q)-r*r,D=b*b-c;if(D>0.){float a=-b-sqrt(D);if(a>.0008&&a<tm){tm=a;id=i;}}}
  int w=0;float a;if(kind==0){float A=dot(d.xz,d.xz)-kc*kc*d.y*d.y,b=dot(p.xz,d.xz)-kc*kc*p.y*d.y,c=dot(p.xz,p.xz)-kc*kc*p.y*p.y,D=b*b-A*c;if(D>0.){float s=sqrt(D),q=(-b-s)/A,u=(-b+s)/A;if(q>u){float z=q;q=u;u=z;}if(q>.0008&&p.y+d.y*q>=0.&&q<tm){tm=q;w=1;}else if(u>.0008&&p.y+d.y*u>=0.&&u<tm){tm=u;w=1;}}}
  else{float A=dot(d.xz,d.xz),b=dot(p.xz,d.xz),c=dot(p.xz,p.xz)-Rc*Rc,D=b*b-A*c;if(A>1e-6&&D>0.){a=(-b+sqrt(D))/A;if(a>.0008&&a<tm){tm=a;w=1;}}if(d.y<0.){a=-p.y/d.y;if(a>.0008&&a<tm){tm=a;w=3;}}}
  if(d.y>0.){a=(H-p.y)/d.y;if(a>.0008&&a<tm){tm=a;w=2;}}
  if(tm>1e8){col+=th*scene(p+O,d);break;}
  vec3 q=p+d*tm;if(ior>1.01){col+=th*(1.-exp(-tm*.16))*vec3(.045,.135,.20);th*=exp(-tm*vec3(.42,.10,.045));}
  if(w==0){vec3 n=normalize(q-B[id].xyz);if(B[id].w<0.){col+=th*.10;d=reflect(d,n);p=q+n*.001;th*=.85;continue;}
   float up=.5+.5*n.y;col+=th*vec3(.05,.055,.06)*up;th*=vec3(.80,.82,.85)*mix(.55,1.,up)+.2*pow(1.+dot(d,n),5.);d=reflect(d,n);p=q+n*.001;}
  else{vec3 n=w==1?wallN(q):w==2?topN(q.xz):vec3(0,-1,0);if(dot(d,n)<=0.)n=w==1?normalize(vec3(q.x,kind==0?-kc*length(q.xz):0.,q.z)):vec3(0,1,0);
   vec3 r=refract(d,-n,ior);if(dot(r,r)<.5){d=reflect(d,n);p=q-n*.0015;th*=.98;}
   else{float F=sch(abs(dot(r,n)),.02);col+=th*(1.-F)*scene(q+O+r*.002,r);th*=F;d=reflect(d,n);p=q-n*.0015;}}
  if(max(th.g,th.b)<.035)break;}
 return col;}
void main(){vec3 d=normalize(wp-cameraPosition),p=wp-O;
 if(ior<1.01){float tm=1e9;int id=-1;for(int i=0;i<nb;i++){vec3 q=p-B[i].xyz;float b=dot(q,d),c=dot(q,q)-B[i].w*B[i].w,D=b*b-c;if(D>0.){float a=-b-sqrt(D);if(a>0.&&a<tm){tm=a;id=i;}}}if(id<0)discard;vec3 th=vec3(1),col=vec3(0);
  for(int k=0;k<5;k++){vec3 q=p+d*tm,n=normalize(q-B[id].xyz);float up=.5+.5*n.y;col+=th*vec3(.045,.05,.055)*up;th*=vec3(.80,.82,.85)*mix(.45,1.,up)+.2*pow(1.+dot(d,n),5.);d=reflect(d,n);p=q+n*.001;tm=1e9;id=-1;for(int i=0;i<nb;i++){vec3 g=p-B[i].xyz;float b=dot(g,d),c=dot(g,g)-B[i].w*B[i].w,D=b*b-c;if(D>0.){float a=-b-sqrt(D);if(a>.0008&&a<tm){tm=a;id=i;}}}if(id<0)break;}
  if(id<0)col+=th*scene(p+O,d);gl_FragColor=vec4(min(col,vec3(9)),1);return;}
 vec3 n=top>.5?topN(p.xz):wallN(p);if(dot(n,d)>0.)n=-n;float c=-dot(n,d),F=sch(c,.035);vec3 r=refract(d,n,1./ior);vec3 col=inside(p-n*.003,r)*(1.-F)+scene(wp,reflect(d,n))*F;
 if(top>.5&&bub>0.){float q=length(p.xz);float fo=smoothstep(.62,.85,ns(p.xz*30.+t*5.)+.35*exp(-q*3.))*exp(-q*3.2)*bub;col+=vec3(.75,.85,.92)*fo*.55;}
 gl_FragColor=vec4(min(col,vec3(9.)),1.);}`;
// stream and drops: one bend in, one bend out
const VJ=`varying vec3 wp,wn;varying float rr;uniform float t,on,len;uniform vec3 O;
float jr(float y){float s=(len-y);return on*(.046+.058*exp(-s*4.)+.006*sin(y*17.+t*62.)*smoothstep(0.,.9,s)+.004*sin(y*31.+t*71.));}
#ifdef DROP
void main(){vec4 m=modelMatrix*instanceMatrix*vec4(position,1.);wp=m.xyz;wn=normalize(mat3(instanceMatrix)*normal);rr=length(instanceMatrix[0].xyz)*.024;gl_Position=projectionMatrix*viewMatrix*m;}
#else
void main(){float y=(position.y+.5)*len,r=jr(y),e=.01,s=(jr(y+e)-r)/e;vec2 c=normalize(position.xz+1e-6),of=.012*vec2(sin(y*3.+t*9.),cos(y*2.6+t*8.))*(1.-y/len);wp=O+vec3(c.x*r+of.x,y,c.y*r+of.y);wn=normalize(vec3(c.x,-s,c.y));rr=r;gl_Position=projectionMatrix*viewMatrix*vec4(wp,1.);}
#endif`;
const FJ=COMMON+`varying vec3 wp,wn;varying float rr;void main(){vec3 d=normalize(wp-cameraPosition),n=normalize(wn);float c=max(0.,-dot(n,d)),F=sch(c,.03);vec3 r=refract(d,n,.752);
#ifdef DROP
vec3 q=wp+r*2.*rr*max(0.,-dot(n,r)),m=normalize(q-(wp-n*rr));
#else
vec2 a=r.xz;float A=max(dot(a,a),1e-4);float s=2.*rr*max(0.,-dot(n.xz,a))/A;vec3 q=wp+r*min(s,.6);vec3 m=normalize(vec3(n.x*rr+r.x*s,0.,n.z*rr+r.z*s)+1e-6);
#endif
vec3 o=refract(r,-m,1.33);if(dot(o,o)<.5)o=reflect(r,m);gl_FragColor=vec4(min(scene(q,o)*(1.-F)*vec3(.80,.95,1.)+env(reflect(d,n))*(F+.16)+env(o)*.22+vec3(.05,.15,.21)*(.45+.9*pow(1.-c,2.)),vec3(9.)),1.);}`;
export function makeTrace(wood,bg,U0={}){const u={WP:{value:new THREE.Vector4(18,0,100,55)},WR:{value:new THREE.Vector2(3.4,3.4)},wood:{value:wood},bg:{value:bg},t:{value:0},film:{value:0},ior:{value:1.333},H:{value:1},Rc:{value:1.2},kc:{value:.625},bub:{value:0},O:{value:new THREE.Vector3()},LO:{value:new THREE.Vector3()},kind:{value:0},nb:{value:0},B:{value:Array.from({length:100},()=>new THREE.Vector4(0,-99,0,.01))},rp:{value:Array.from({length:6},()=>new THREE.Vector4(0,0,-1,0))},stand:{value:0},on:{value:0},len:{value:1}};for(const k in U0)u[k].value=U0[k];
 const mk=(top)=>new THREE.ShaderMaterial({vertexShader:VS,fragmentShader:FS,uniforms:{...u,top:{value:top}},side:THREE.FrontSide}),jt=drop=>new THREE.ShaderMaterial({vertexShader:VJ,fragmentShader:FJ,uniforms:u,defines:drop?{DROP:1}:{}});return{u,side:mk(0),top:mk(1),jet:jt(0),drop:jt(1)}}

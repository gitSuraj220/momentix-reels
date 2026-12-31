// Small maths typesetter for canvas: \f{a}{b} fraction, ^{x} power, \r{x} root, \c{colour}{x}; draws π θ √ ∴ ⇒ △ ∠ − itself (the handwriting font has none).
const SP={'π':.62,'θ':.52,'∴':.62,'⇒':.86,'△':.72,'∠':.66,'−':.74,'+':.76,'×':.72,'÷':.78,'✗':.62,'α':.6,'β':.56,'Σ':.64,'₹':.6,'∥':.46,'≈':.74,'⊥':.6};
const memo={};
export const parse=s0=>{if(memo[s0])return memo[s0];const s=s0.replace(/ *= */g,' = ').replace(/^ = /,'= ').replace(/ ⇒ */g,' ⇒ ');let i=0;const grp=()=>{i++;const r=seq('}');i++;return r},raw=()=>{const e=s.indexOf('}',i),r=s.slice(i+1,e);i=e+1;return r};
 const seq=end=>{const o=[];let t='';const fl=()=>{if(t){o.push({k:'t',s:t});t=''}};while(i<s.length&&s[i]!==end){const c=s[i];if(c==='\\'){fl();const m=s[i+1];i+=2;if(m==='f')o.push({k:'f',a:grp(),b:grp()});else if(m==='r')o.push({k:'r',a:grp()});else if(m==='c')o.push({k:'c',c:raw(),a:grp()})}else if(c==='^'){fl();i++;o.push({k:'^',a:grp()})}else if(c==='_'){fl();i++;o.push({k:'_',a:grp()})}else if(SP[c]){fl();o.push({k:'s',s:c});i++}else{t+=c;i++}}fl();return o};return memo[s0]=seq()};
const FN=(g,f,z)=>g.font=f==='K'?`700 ${z}px K`:f==='P7'?`700 ${z}px P`:`500 ${z}px P`;
export const mw=(g,n,z,f='K')=>{if(typeof n==='string')n=parse(n);return n.reduce((a,q)=>a+one(g,q,z,f),0)};
const one=(g,q,z,f)=>{if(q.k==='t'){FN(g,f,z);return g.measureText(q.s).width}if(q.k==='s')return SP[q.s]*z;if(q.k==='f')return Math.max(mw(g,q.a,z*.84,f),mw(g,q.b,z*.84,f))+z*.24;if(q.k==='_')return mw(g,q.a,z*.58,f)+z*.03;if(q.k==='^')return mw(g,q.a,z*.62,f)+z*.03;if(q.k==='r')return mw(g,q.a,z,f)+z*.5;return mw(g,q.a,z,f)};
const ext=(g,n,z)=>{let u=.72*z,d=.2*z;for(const q of n){if(q.k==='f'){const[a,b]=[ext(g,q.a,z*.84),ext(g,q.b,z*.84)];u=Math.max(u,.3*z+.1*z+a[0]+a[1]);d=Math.max(d,-.3*z+.12*z+b[0]+b[1])}else if(q.k==='^'){u=Math.max(u,.42*z+ext(g,q.a,z*.62)[0])}else if(q.k==='_'){d=Math.max(d,.34*z)}else if(q.k==='r'){const e=ext(g,q.a,z);u=Math.max(u,e[0]+.14*z);d=Math.max(d,e[1])}else if(q.k==='c'){const e=ext(g,q.a,z);u=Math.max(u,e[0]);d=Math.max(d,e[1])}}return[u,d]};
export const ink=(g,n,z)=>{if(typeof n==='string')n=parse(n);return n.reduce((a,q)=>a+(q.k==='f'?ink(g,q.a,z*.84)+ink(g,q.b,z*.84)+.5*Math.max(mw(g,q.a,z*.84),mw(g,q.b,z*.84)):q.k==='^'||q.k==='_'?ink(g,q.a,z*.62):q.a?ink(g,q.a,z)+z*.4:one(g,q,z,'K')),0)};
export const extent=(g,s,z)=>ext(g,parse(s),z);
const sym=(g,c,x,y,z,b)=>{g.save();g.lineWidth=z*b;g.lineCap=g.lineJoin='round';g.beginPath();const L=(...p)=>{g.moveTo(x+p[0]*z,y-p[1]*z);for(let i=2;i<p.length;i+=2)g.lineTo(x+p[i]*z,y-p[i+1]*z)};
 if(c==='π'){L(.06,.40,.14,.47,.56,.48);L(.22,.46,.20,.18,.12,.02);L(.42,.47,.41,.12,.52,.02)}
 else if(c==='θ'){g.ellipse(x+.26*z,y-.33*z,.17*z,.33*z,.08,0,7);L(.10,.34,.42,.34)}
 else if(c==='−')L(.18,.27,.56,.27);else if(c==='×'){L(.20,.10,.52,.44);L(.20,.44,.52,.10)}
 else if(c==='+'){L(.19,.27,.57,.27);L(.38,.08,.38,.46)}else if(c==='÷'){L(.19,.27,.59,.27);g.stroke();for(const h of[.46,.08]){g.beginPath();g.arc(x+.39*z,y-h*z,z*.05,0,7);g.fill()}g.beginPath()}
 else if(c==='∴'){for(const[a,h]of[[.14,.08],[.44,.08],[.29,.42]]){g.beginPath();g.arc(x+a*z,y-h*z,z*.055,0,7);g.fill()}g.beginPath()}
 else if(c==='⇒'){L(.08,.36,.62,.36);L(.08,.18,.62,.18);L(.54,.52,.76,.27,.54,.02)}
 else if(c==='△')L(.06,.02,.34,.58,.62,.02,.06,.02);else if(c==='∠')L(.5,.56,.08,.02,.58,.02);else if(c==='α'){g.ellipse(x+.23*z,y-.22*z,.15*z,.21*z,.15,0,7);g.moveTo(x+.47*z,y-.45*z);g.quadraticCurveTo(x+.33*z,y-.12*z,x+.5*z,y-.02*z)}
 else if(c==='β'){g.moveTo(x+.06*z,y+.17*z);g.quadraticCurveTo(x+.12*z,y-.2*z,x+.15*z,y-.44*z);g.bezierCurveTo(x+.2*z,y-.76*z,x+.52*z,y-.62*z,x+.38*z,y-.42*z);g.quadraticCurveTo(x+.32*z,y-.34*z,x+.22*z,y-.34*z);g.bezierCurveTo(x+.58*z,y-.38*z,x+.52*z,y+.06*z,x+.13*z,y-.04*z)}
 else if(c==='Σ')L(.54,.62,.08,.62,.33,.31,.06,.02,.56,.02);else if(c==='₹'){L(.08,.64,.54,.64);L(.08,.48,.54,.48);g.moveTo(x+.1*z,y-.64*z);g.bezierCurveTo(x+.5*z,y-.64*z,x+.5*z,y-.32*z,x+.12*z,y-.32*z);g.lineTo(x+.44*z,y)}
 else if(c==='∥'){L(.1,0,.2,.56);L(.26,0,.36,.56)}else if(c==='≈'){for(const h of[.17,.37]){g.moveTo(x+.12*z,y-h*z);g.bezierCurveTo(x+.26*z,y-(h+.16)*z,x+.44*z,y-(h-.14)*z,x+.6*z,y-(h+.03)*z)}}
 else if(c==='⊥'){L(.05,.02,.55,.02);L(.3,.02,.3,.56)}
 else if(c==='✗'){L(.08,.02,.5,.56);L(.08,.54,.5,.04)}
 g.stroke();g.restore()};
export const draw=(g,n,x,y,z,f='K')=>{if(typeof n==='string')n=parse(n);const b=f==='K'?.082:f==='P7'?.11:.07;for(const q of n){const w=one(g,q,z,f);if(q.k==='t'){FN(g,f,z);g.fillText(q.s,x,y)}else if(q.k==='s')sym(g,q.s,x,y,z,b);else if(q.k==='^')draw(g,q.a,x+z*.02,y-z*.38,z*.62,f);else if(q.k==='_')draw(g,q.a,x+z*.01,y+z*.2,z*.58,f);
 else if(q.k==='f'){const s=z*.84,A=ext(g,q.a,s),B=ext(g,q.b,s),yb=y-.29*z;draw(g,q.a,x+(w-mw(g,q.a,s,f))/2,yb-.1*z-A[1],s,f);draw(g,q.b,x+(w-mw(g,q.b,s,f))/2,yb+.12*z+B[0],s,f);g.save();g.lineWidth=z*.06;g.lineCap='round';g.beginPath();g.moveTo(x+z*.05,yb);g.lineTo(x+w-z*.05,yb);g.stroke();g.restore()}
 else if(q.k==='r'){const e=ext(g,q.a,z),iw=mw(g,q.a,z,f);g.save();g.lineWidth=z*b*.9;g.lineCap=g.lineJoin='round';g.beginPath();g.moveTo(x+.03*z,y-.28*z);g.lineTo(x+.12*z,y-.33*z);g.lineTo(x+.24*z,y+e[1]*.3);g.lineTo(x+.40*z,y-e[0]-.09*z);g.lineTo(x+.46*z+iw,y-e[0]-.09*z);g.stroke();g.restore();draw(g,q.a,x+.44*z,y,z,f)}
 else if(q.k==='c'){const o=[g.fillStyle,g.strokeStyle];g.fillStyle=g.strokeStyle=q.c;draw(g,q.a,x,y,z,f);[g.fillStyle,g.strokeStyle]=o}x+=w}return x};

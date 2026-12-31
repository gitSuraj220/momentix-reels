"""python3 mkcore.py -> film/qcore.js : desk, light, camera and film look of intro.js as a reusable stage for the 30 questions"""
S=open('film/intro.js').read().split('\n'); L=lambda s:next(i for i,l in enumerate(S) if l.startswith(s))
h=S[:L('//HAND')]; h=[l for l in h if not l.startswith("import WOOD") and not l.startswith('const ws=')]
i=next(i for i,l in enumerate(h) if l.startswith('import KF')); h.insert(i+1,"import WOOD from './wood.jpg';import {parse,mw,draw,extent,ink} from './math.js';")
h=[l.replace('export async function init(){','export async function stage(W,scenes){const END=W.end;const w=(q,k,n=0)=>{let i=0;for(const[a,s]of W.q[q].w)if(a===k&&i++===n)return s;throw q+k+n},we=(q,k,n=0)=>{let i=0;for(const[a,s,e]of W.q[q].w)if(a===k&&i++===n)return e;throw q+k+n};') for l in h]
h=[l.replace("std('#c9b6a2',.42,.02,{map:wt","std('#c9b6a2',.42,.02,{map:wt") for l in h]
k=next(i for i,l in enumerate(h) if l.startswith(' const wt=await tex(WOOD)')); h[k]=h[k].replace("M(sc,new THREE.PlaneGeometry(82,110)","const DESK=M(sc,new THREE.PlaneGeometry(82,110)")
st=[l for l in S if l.startswith('const stroke=') or l.startswith('const oval=')]
r0=next(i for i,l in enumerate(S) if l.startswith(' // ---------- render')); r1=next(i for i,l in enumerate(S) if l.startswith(' const blit='))
c=next(i for i,l in enumerate(S) if l.startswith('  blM.uniforms.a.value=acc.texture'))
kit=open('film/kit.part.js').read(); run=open('film/run.part.js').read()
blit=S[r1].replace('let cubeDone=0;','')
out='\n'.join(h+st)+'\n'+kit+'\n'.join(S[r0:r1]+[blit])+'\n'+run.replace('//FILMLOOK',S[c])
open('film/qcore.js','w').write(out)

import {stage} from './stage_chemistry.gen.js';import {W0,run} from './scenes_chemistry.js';
(async()=>{const AS=window.AS;await Promise.all([['P','800','p800'],['P','700','p700'],['A','400','anton'],['Y','400','sym']].map(async([n,w,k])=>{const f=new FontFace(n,Uint8Array.from(atob(AS.fonts[k]),c=>c.charCodeAt(0)),{weight:w});await f.load();document.fonts.add(f)}));
AS.im={};for(const k in AS.img||{})AS.im[k]=await new Promise((r,j)=>{const i=new Image();i.onload=()=>r(i);i.onerror=()=>j('img '+k);i.src='data:image/jpeg;base64,'+AS.img[k]});
const K=await stage(W0);run(K);K.done()})().catch(e=>{console.error(e.stack||e);window.ERR=String(e.stack||e)});

# film/build.sh sub
s=$1; sed "s/timeline_SUB/timeline_$s/; 1i import GLY from './glyphs.json';" film/stage.tpl.js > film/stage_$s.gen.js
cat > film/main_$s.gen.js <<X
import {stage} from './stage_$s.gen.js';import {W0,run} from './scenes_$s.js';
(async()=>{const AS=window.AS;await Promise.all([['P','800','p800'],['P','700','p700'],['A','400','anton'],['Y','400','sym']].map(async([n,w,k])=>{const f=new FontFace(n,Uint8Array.from(atob(AS.fonts[k]),c=>c.charCodeAt(0)),{weight:w});await f.load();document.fonts.add(f)}));
AS.im={};for(const k in AS.img||{})AS.im[k]=await new Promise((r,j)=>{const i=new Image();i.onload=()=>r(i);i.onerror=()=>j('img '+k);i.src='data:image/jpeg;base64,'+AS.img[k]});
const K=await stage(W0);run(K);K.done()})().catch(e=>{console.error(e.stack||e);window.ERR=String(e.stack||e)});
X
NODE_PATH=../tool-tests/node_modules ../tool-tests/node_modules/.bin/esbuild film/main_$s.gen.js --bundle --minify --outfile=build/film_$s.js --log-level=error; ls -la build/film_$s.js | awk '{print $5}'

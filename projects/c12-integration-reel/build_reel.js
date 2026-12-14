const katex=require('./pdf/node_modules/katex'),fs=require('fs');
let s=fs.readFileSync('reel_src.html','utf8');
s=s.replace(/«([\s\S]+?)»/g,(m,t)=>katex.renderToString(t.replace(/\\\\/g,'\\'),{throwOnError:true}).replace(/\\/g,'\\\\').replace(/`/g,'\\`').replace(/\$\{/g,'\\${'));
fs.writeFileSync('reel.html',s);

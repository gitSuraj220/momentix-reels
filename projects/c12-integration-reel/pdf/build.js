const katex=require('katex'),fs=require('fs');
let s=fs.readFileSync(process.argv[2],'utf8');
s=s.replace(/\$\$([\s\S]+?)\$\$/g,(m,t)=>katex.renderToString(t,{displayMode:true,throwOnError:true}));
s=s.replace(/\$([^$]+?)\$/g,(m,t)=>katex.renderToString(t,{throwOnError:true}));
fs.writeFileSync(process.argv[3],s);

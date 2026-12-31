"""python3 fetchjs.py <flow status json> name1 name2 ... -> the JS to run in a Chrome tab on the first url; downloads name.mp3"""
import json,sys
M=[m for f in sys.argv[1].split(',') for m in json.load(open(f))['media']]; U=[m['url'] for m in M]; B='https://elevenlabsusercontent.com/database/workspace/c943f2208464405a8b920d6ca5032820/content_generation/'
print(U[0]); print('const B=%r;const us=%s;const out=[];for(const [n,u] of us){const r=await fetch(B+u),b=await r.blob();out.push([r.status,b.size]);const a=document.createElement("a");a.href=URL.createObjectURL(b);a.download=n+".mp3";document.body.appendChild(a);a.click();await new Promise(r=>setTimeout(r,900))}JSON.stringify(out)'%(B,json.dumps([[n,u[len(B):]] for n,u in zip(sys.argv[2:],U)])))
for n,m in zip(sys.argv[2:],M): print(n,m['duration_secs'])

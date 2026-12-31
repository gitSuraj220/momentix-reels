"""SS=.4 NS=2 python3 shot.py name t1 t2 ... -> build/sh_<name>.jpg + build/evq.json; prints camera check"""
import sys,time,json,os,subprocess,threading,http.server,socketserver,numpy as np
from playwright.sync_api import sync_playwright
name=sys.argv[1]; T=[float(x) for x in sys.argv[2:]]; SS=float(os.environ.get('SS','.4'))
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
srv=socketserver.ThreadingTCPServer(('127.0.0.1',0),H); threading.Thread(target=srv.serve_forever,daemon=True).start()
open('build/q.html','w').write('<!doctype html><meta charset=utf-8><style>html,body{margin:0;background:#000;overflow:hidden}canvas{position:absolute;left:0;top:0;width:960px!important;height:540px!important}</style><canvas id=gl></canvas><canvas id=ov width=1920 height=1080></canvas><script src=desk_'+os.environ.get('F','sample')+'.js></script>')
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']); g=b.new_page(viewport={'width':960,'height':540})
    g.on('pageerror',lambda e:print('ERR',str(e)[:700])); g.on('console',lambda m:print(m.text[:900]) if m.type=='error' else None); g.add_init_script(f'window.SS={SS};window.NS={os.environ.get("NS","2")};window.VER="{os.environ.get("VER","yt")}"'); t0=time.time()
    g.goto(f'http://127.0.0.1:{srv.server_address[1]}/build/q.html'); g.wait_for_function('window.READY||window.ERR',timeout=300000); er=g.evaluate('window.ERR||""'); print('ready',round(time.time()-t0,1),er[:900])
    if er: sys.exit(1)
    print('LAG',*(g.evaluate('window.LAG||[]')),sep='\n  ')
    json.dump({'ev':g.evaluate('F.EV'),'end':g.evaluate('F.END'),'sh':g.evaluate('F.SH'),'sea':g.evaluate('F.SEA')},open('build/evq_'+os.environ.get('F','sample')+'.json','w'))
    P=np.array(g.evaluate('Array.from({length:Math.floor(F.END*30)},(_,f)=>F.PATH(f/30))')); bad=0
    for s in range(int(P[-1,0])+1):
        d=np.diff(P[P[:,0]==s][:,1:],axis=0); bad+=sum(int(((x[1:]*x[:-1])<-1e-14).sum()) for x in d.T)
    print('camera direction changes',bad,'shots',int(P[-1,0])+1,'end',g.evaluate('F.END')); fs=[]
    if os.environ.get('ENDS'):
        a,b_=map(int,os.environ['ENDS'].split(':')); sh=g.evaluate('F.SH')+[g.evaluate('F.END')]; T=[x-.25 for x in sh[1:]][a:b_]
    for i,t in enumerate(T):
        t1=time.time(); g.evaluate(f"F.render({t});(()=>{{const g=document.getElementById('ov').getContext('2d');g.clearRect(0,0,1920,1080);F.over(g,{t})}})()"); f=f'/tmp/c_{i}.jpg'; g.screenshot(path=f,type='jpeg',quality=90,timeout=200000); fs.append(f)
    if fs: print('sec',round(time.time()-t1,2)); 
    for n in range(0,len(fs),12): subprocess.run(['montage']+fs[n:n+12]+['-tile',os.environ.get('TILE','3x'),'-geometry',os.environ.get('GEO','640x')+'+3+3','-quality','88',f'build/sh_{name}_{n//12}.jpg'])

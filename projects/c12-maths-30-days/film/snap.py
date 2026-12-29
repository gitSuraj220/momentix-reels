"""python3 film/snap.py sub ver sheetname t...|mid -> build/sh_<name>.jpg, build/ev_<sub>_<ver>.json"""
import sys,time,json,threading,http.server,socketserver,subprocess,os
from playwright.sync_api import sync_playwright
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
srv=socketserver.ThreadingTCPServer(('127.0.0.1',0),H); threading.Thread(target=srv.serve_forever,daemon=True).start(); sub,V,name=sys.argv[1:4]
open('build/film.html','w').write(f'<!doctype html><meta charset="utf-8"><style>html,body{{margin:0;background:#000;overflow:hidden}}canvas{{position:absolute;left:0;top:0}}#gl{{visibility:hidden}}</style><canvas id="gl"></canvas><canvas id="out" width="1080" height="1920"></canvas><script src="assets_{sub}.js"></script><script src="film_{sub}.js"></script>')
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']); g=b.new_page(viewport={'width':1080,'height':1920})
    g.on('pageerror',lambda e:print('ERR',str(e)[:600])); g.on('console',lambda m:print(m.type,m.text[:900]) if m.type=='error' or (m.type=='warning' and 'GPU stall' not in m.text and 'cloneUniforms' not in m.text) else None)
    g.add_init_script(f'window.SS={os.environ.get("SS",".4")};window.SM=1024;window.PLATE={os.environ.get("PLATE","0")};window.VER="{V}"'); t0=time.time(); g.goto(f'http://127.0.0.1:{srv.server_address[1]}/build/film.html')
    g.wait_for_function('window.READY||window.ERR',timeout=400000); print('ready',round(time.time()-t0,1),g.evaluate('window.ERR||""')[:1500])
    if g.evaluate('window.READY'):
        SH=g.evaluate('F.SHOTS'); print('MISS',g.evaluate('F.MISS'),'shots',len(SH)); json.dump(g.evaluate('({ev:F.EV,end:F.END,shots:F.SHOTS})'),open(f'build/ev_{sub}_{V}.json','w'))
        T=sys.argv[4:]
        if T and T[0]=='mid': e=SH[1:]+[g.evaluate('F.END')]; T=[a+(b_-a)*.72 for a,b_ in zip(SH,e)][int(T[1]) if len(T)>1 else 0:int(T[2]) if len(T)>2 else None]
        fs=[]
        for t in T:
            t=float(t); t1=time.time(); g.evaluate(f'F.render({t})'); f=f'/tmp/f_{sub}_{t:05.2f}.jpg'; g.screenshot(path=f,type='jpeg',quality=88); fs.append(f)
        if fs: print('last',round(time.time()-t1,1)); subprocess.run(['montage','-label','%t']+fs+['-tile','6x','-geometry','330x587+3+3','-quality','88',f'build/sh_{name}.jpg'])

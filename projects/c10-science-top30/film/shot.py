"""python3 film/shot.py main name qid:frac|global_t ... -> build/sh_<name>.jpg ; prints CHECK for listed questions ('all' = every)"""
import sys,time,json,os,subprocess,threading,http.server,socketserver
from playwright.sync_api import sync_playwright
main,name=sys.argv[1:3]; A=sys.argv[3:]
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
srv=socketserver.ThreadingTCPServer(('127.0.0.1',0),H); threading.Thread(target=srv.serve_forever,daemon=True).start()
open(f'build/{main}.html','w').write(f'<!doctype html><meta charset=utf-8><style>html,body{{margin:0;background:#000;overflow:hidden}}canvas{{display:block;width:1920px;height:1080px}}</style><canvas id=gl></canvas><script src={main}.js></script>')
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']); g=b.new_page(viewport={'width':1920,'height':1080})
    g.on('pageerror',lambda e:print('ERR',str(e)[:900])); g.on('console',lambda m:print(m.text[:900]) if m.type=='error' else None); g.add_init_script(f'window.SS={os.environ.get("SS",".5")}'); t0=time.time()
    g.goto(f'http://127.0.0.1:{srv.server_address[1]}/build/{main}.html'); g.wait_for_function('window.READY||window.ERR',timeout=400000); er=g.evaluate('window.ERR||""'); print('ready',round(time.time()-t0,1),er[:1500])
    if er: sys.exit(1)
    ids={k:(t,e) for k,t,e in g.evaluate('F.ids')}; json.dump({'ev':g.evaluate('F.EV'),'el':g.evaluate('F.EL'),'end':g.evaluate('F.END')},open(f'build/ev_{main}.json','w'))
    bad=g.evaluate('F.CHECK()'); print('CHECK',len(bad)); [print('  ',x) for x in bad]
    fs=[]
    for a in A:
        if ':' in a: q,f=a.split(':'); T=ids[q][0]+(ids[q][1]*float(f) if float(f)<=1 else float(f))
        else: T=float(a)
        t1=time.time(); g.evaluate(f'F.render({T})'); f=f'/tmp/t_{a.replace(":","_")}.jpg'; g.screenshot(path=f,type='jpeg',quality=88); fs.append(f)
    if fs: print('sec',round(time.time()-t1,2)); subprocess.run(['montage']+fs+['-tile','4x','-geometry','640x+3+3','-quality','85',f'build/sh_{name}.jpg'])

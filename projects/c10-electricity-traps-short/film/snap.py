"""python3 film/snap.py yt|ig [t ...|shots] -> build/f_*.jpg + build/ev_<ver>.json"""
import sys,time,json,threading,http.server,socketserver
from playwright.sync_api import sync_playwright
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
s=socketserver.ThreadingTCPServer(('127.0.0.1',0),H); threading.Thread(target=s.serve_forever,daemon=True).start(); V=sys.argv[1]
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']); g=b.new_page(viewport={'width':1080,'height':1920})
    g.on('pageerror',lambda e:print('ERR',str(e)[:600])); g.on('console',lambda m:print(m.type,m.text[:1200]) if m.type=='error' or (m.type=='warning' and 'GPU stall' not in m.text and 'cloneUniforms' not in m.text) else None)
    g.add_init_script(f'window.SS=.5;window.SM=2048;window.VER="{V}"'); t0=time.time(); g.goto(f'http://127.0.0.1:{s.server_address[1]}/film/film.html')
    g.wait_for_function('window.READY||window.ERR',timeout=400000); print('ready',round(time.time()-t0,1),g.evaluate('window.ERR||""')[:1500])
    if g.evaluate('window.READY'):
        SH=g.evaluate('F.SHOTS'); print('MISS',g.evaluate('F.MISS'),'shots',SH); json.dump(g.evaluate('({ev:F.EV,end:F.END})'),open(f'build/ev_{V}.json','w'))
        T=sys.argv[2:]
        if T==['shots']: e=SH[1:]+[g.evaluate('F.END')]; T=[a+(b_-a)*.75 for a,b_ in zip(SH,e)]
        for t in T:
            t=float(t); t0=time.time(); g.evaluate(f'F.render({t})'); g.screenshot(path=f'build/f_{t:05.2f}.jpg',type='jpeg',quality=86)
        print('last',round(time.time()-t0,1))

"""python3 film/snap.py [t|line+offset ...] -> build/f_*.jpg"""
import sys,time,json,threading,http.server,socketserver
from playwright.sync_api import sync_playwright
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
s=socketserver.ThreadingTCPServer(('127.0.0.1',0),H); threading.Thread(target=s.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']); g=b.new_page(viewport={'width':1920,'height':1080})
    g.on('pageerror',lambda e:print('ERR',str(e)[:600])); g.on('console',lambda m:print(m.type,m.text[:1200]) if m.type=='error' or (m.type=='warning' and 'GPU stall' not in m.text and 'cloneUniforms' not in m.text) else None)
    g.add_init_script('window.SS=1;window.SM=4096'); t0=time.time(); g.goto(f'http://127.0.0.1:{s.server_address[1]}/film/film.html')
    g.wait_for_function('window.READY||window.ERR',timeout=400000); print('ready',round(time.time()-t0,1),g.evaluate('window.ERR||""')[:1500])
    if g.evaluate('window.READY'):
        print('MISS',g.evaluate('F.MISS'),'BAD',g.evaluate('F.BAD')); json.dump(g.evaluate('({ev:F.EV,end:F.END})'),open('build/ev.json','w'))
        for t in sys.argv[1:]:
            t0=time.time(); g.evaluate(f'F.render({t})'); g.screenshot(path=f'build/f_{float(t):06.2f}.jpg',type='jpeg',quality=88); print(t,round(time.time()-t0,1),flush=True)

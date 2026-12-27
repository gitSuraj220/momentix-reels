import sys,time,threading,http.server,socketserver
from playwright.sync_api import sync_playwright
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
s=socketserver.ThreadingTCPServer(('127.0.0.1',0),H); threading.Thread(target=s.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']); g=b.new_page(viewport={'width':1920,'height':1080})
    g.on('pageerror',lambda e:print('ERR',e)); g.on('console',lambda m:print(m.text[:900]) if m.type in('error','warning') and 'GPU stall' not in m.text else None)
    t0=time.time(); g.goto(f'http://127.0.0.1:{s.server_address[1]}/sample/s.html'); g.wait_for_function('window.READY',timeout=170000); print('ready',round(time.time()-t0,1))
    A=[a for a in sys.argv[1:] if a!='plate']; PLATE='plate' in sys.argv
    if PLATE: g.evaluate('window.PLATE=1')
    for t in A:
        t0=time.time(); g.evaluate(f'renderAt({t})'); g.screenshot(path=f'build/{'p' if PLATE else 'f'}_{float(t):05.1f}.jpg',type='jpeg',quality=90); print(t,round(time.time()-t0,2))

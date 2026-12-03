import threading, http.server, socketserver, sys
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
srv=socketserver.TCPServer(('127.0.0.1',0),Q); threading.Thread(target=srv.serve_forever,daemon=True).start()
JS='''t=>{renderAt(t);const v=[...document.querySelectorAll('#stage>.e')].map((d,i)=>({i,d,r:d.firstElementChild?d.firstElementChild.getBoundingClientRect():d.getBoundingClientRect(),txt:!!d.querySelector('.lbl,.bub')||d.matches('.lbl'),o:+getComputedStyle(d).opacity,disp:d.style.display}))
.filter(x=>x.disp!=='none'&&x.o>.6);const out=[];
for(const a of v){if(!a.txt)continue;for(const b of v){if(a===b)continue;const w=Math.min(a.r.right,b.r.right)-Math.max(a.r.left,b.r.left),h=Math.min(a.r.bottom,b.r.bottom)-Math.max(a.r.top,b.r.top);
if(w>8&&h>8)out.push([a.i,b.i,Math.round(w),Math.round(h),a.d.textContent.trim().slice(0,30),b.d.textContent.trim().slice(0,30)])}}
const off=v.filter(x=>x.r.right>1915||x.r.bottom>1075||x.r.left<5||x.r.top<5).map(x=>['OFF',x.i,x.d.textContent.trim().slice(0,30)]);return out.concat(off)}'''
seen=set()
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1920,'height':1080})
    pg.goto(f'http://127.0.0.1:{srv.server_address[1]}/reel.html');pg.wait_for_function('window.READY')
    end=float(sys.argv[1]) if len(sys.argv)>1 else 52.6
    t=0.0
    while t<end:
        for r in pg.evaluate(JS,t):
            k=str(r[:2]) if r[0]!='OFF' else str(r)
            if k not in seen: seen.add(k);print(round(t,2),r)
        t+=.25
    b.close()
srv.shutdown()

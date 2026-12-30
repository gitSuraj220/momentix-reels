import http.server,socketserver,threading,numpy as np
from playwright.sync_api import sync_playwright
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
srv=socketserver.ThreadingTCPServer(('127.0.0.1',0),H); threading.Thread(target=srv.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']); g=b.new_page(); g.goto(f'http://127.0.0.1:{srv.server_address[1]}/build/desk.html'); g.wait_for_function('window.READY',timeout=300000)
    P=np.array(g.evaluate('Array.from({length:843},(_,f)=>F.PATH(f/30))'))
for s in range(11):
    q=P[P[:,0]==s][:,1:]; d=np.diff(q,axis=0); sp=np.linalg.norm(d[:,:3],axis=1)*30; rev=sum(int(((x[1:]*x[:-1])<-1e-14).sum()) for x in d.T); print(s,len(q),'speed max',sp.max().round(2),'direction changes',rev,'jerk',np.abs(np.diff(sp)).max().round(3))

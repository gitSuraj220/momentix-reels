import sys,threading,http.server,socketserver,json
from playwright.sync_api import sync_playwright
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
srv=socketserver.TCPServer(('127.0.0.1',0),H);threading.Thread(target=srv.serve_forever,daemon=True).start()
J={'t1':[2,6.7,8.6,12.9,16.5,20.5,22.9],'t2':[4,8.5,10.5,13.2],'t3':[.6,6,10.5],'t4':[5],'t5':[9,18],'t6':[2,12,18]}
n=0
with sync_playwright() as p:
    b=p.chromium.launch()
    for q,ts in J.items():
        g=b.new_page(viewport={'width':1920,'height':1080});g.on('pageerror',lambda e:print('ERR',q,e))
        g.goto(f'http://127.0.0.1:{srv.server_address[1]}/cards.html?q={q}')
        try:g.wait_for_function('window.READY',timeout=20000)
        except Exception:print('NOTREADY',q);continue
        m=g.evaluate('MISS'); m and print('MISS',q,m)
        for t in ts:
            g.evaluate(f'renderAt({t})');g.wait_for_timeout(250);g.screenshot(path=f'build/s_q{100+n}.jpg',type='jpeg',quality=80);n+=1
    b.close()
print(n)

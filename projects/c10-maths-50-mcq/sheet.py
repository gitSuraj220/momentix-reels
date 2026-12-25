import sys,threading,http.server,socketserver
from playwright.sync_api import sync_playwright
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
srv=socketserver.TCPServer(('127.0.0.1',0),H);threading.Thread(target=srv.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch()
    for q in sys.argv[1:]:
        g=b.new_page(viewport={'width':1920,'height':1080});g.on('pageerror',lambda e:print('ERR',q,e))
        g.goto(f'http://127.0.0.1:{srv.server_address[1]}/mcq.html?q={q}')
        try:g.wait_for_function('window.READY',timeout=15000)
        except Exception:print('NOTREADY',q);g.close();continue
        m=g.evaluate('MISS')
        if m:print('MISS',q,m)
        E=__import__('json').load(open(f'scenes/{q}.json'))['end'];g.evaluate(f'renderAt({E-.5})');g.wait_for_timeout(120);g.screenshot(path=f'build/s_{q}.jpg',type='jpeg',quality=80);g.close()
    b.close()

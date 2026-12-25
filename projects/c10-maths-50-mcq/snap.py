import sys,threading,http.server,socketserver
from playwright.sync_api import sync_playwright
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
srv=socketserver.TCPServer(('127.0.0.1',0),H);threading.Thread(target=srv.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':1920,'height':1080});g.on('pageerror',lambda e:print('ERR',e))
    for q in sys.argv[1:]:
        g.goto(f'http://127.0.0.1:{srv.server_address[1]}/mcq.html?q={q}');g.wait_for_function('window.READY',timeout=30000)
        g.evaluate("(async()=>{const w=await(await fetch('scenes/'+new URLSearchParams(location.search).get('q')+'.json')).json();window.E=w.end})()");g.wait_for_timeout(200)
        print(q,g.evaluate('MISS'),g.evaluate('E'));g.evaluate('renderAt(E-.6)');g.screenshot(path=f'build/look_{q}.jpg',type='jpeg',quality=90)
    b.close()

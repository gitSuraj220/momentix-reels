import sys, os
from playwright.sync_api import sync_playwright
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import threading, http.server, socketserver
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
srv=socketserver.TCPServer(('127.0.0.1',0),Q); threading.Thread(target=srv.serve_forever,daemon=True).start()
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1080,'height':1920}); pg.on('pageerror',lambda e:print('ERR',e))
    pg.goto(f'http://127.0.0.1:{srv.server_address[1]}/reel.html'); pg.wait_for_function('window.READY',timeout=60000)
    ts=sys.argv[2:]; ims=[]
    for t in ts:
        pg.evaluate(f'renderAt({t})'); pg.screenshot(path='build/f.png'); ims.append(Image.open('build/f.png').convert('RGB').resize((360,640)))
    c=Image.new('RGB',(360*min(6,len(ims)),640*((len(ims)+5)//6)))
    for i,im in enumerate(ims): c.paste(im,((i%6)*360,(i//6)*640))
    c.save(sys.argv[1]); b.close()
srv.shutdown()

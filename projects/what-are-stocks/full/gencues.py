import threading, http.server, socketserver, json
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
srv=socketserver.TCPServer(('127.0.0.1',0),Q); threading.Thread(target=srv.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1920,'height':1080})
    pg.goto(f'http://127.0.0.1:{srv.server_address[1]}/reel.html');pg.wait_for_function('window.READY')
    cues=pg.evaluate("E.filter(e=>e.x!=='walk'&&e.an!=='none').map(e=>[e.a,e.an])"); titles=pg.evaluate("TITLES.map(x=>x.a)"); A=pg.evaluate("A3")
    cafe=pg.evaluate("at('cafe',140)"); sale=pg.evaluate("at('sale',145)")
srv.shutdown()
X=[[A['neha']+.1,'pro_zip/down',.2],[A['khul']+.1,'shutter/snap',.35],[A['khul']+.3,'mallet/flourish',.25],[A['ipo'],'pro_shimmer/m2',.25],
   [A['tijori']+.2,'toggle/latch',.35],[A['adtees']-.3,'downlifter/synth_fall',.3],[A['ande']+.3,'knock/plastic',.35],[cafe,'glitch/chirp',.15],[sale,'pro_sub_drop/soft',.3]]
X+=[[A['milake']+i*.22+.7,'tap/glass',.22] for i in range(4)]
X+=[[A['ipo']+.1+i*.32,'fit/bell/small_bell',.3] for i in range(3)]
json.dump({'cues':cues,'titles':titles,'extra':X},open('cues.json','w'))
print(len(cues),len(titles),len(X))

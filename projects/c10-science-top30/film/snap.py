"""python3 film/snap.py q14 t... -> /tmp/b_<sub>_<t>.jpg + sheet | python3 film/snap.py q14 RENDER a b out.mp4 (frames)"""
import sys,time,json,os,subprocess,threading,http.server,socketserver
from playwright.sync_api import sync_playwright
sub=sys.argv[1]; A=sys.argv[2:]; os.makedirs('build',exist_ok=True)
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
srv=socketserver.ThreadingTCPServer(('127.0.0.1',0),H); threading.Thread(target=srv.serve_forever,daemon=True).start()
open(f'build/{sub}.html','w').write(f'<!doctype html><meta charset=utf-8><style>html,body{{margin:0;background:#000;overflow:hidden}}canvas{{display:block;width:1920px;height:1080px}}</style><canvas id=gl></canvas><script src={sub}.js></script>')
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']); g=b.new_page(viewport={'width':1920,'height':1080})
    g.on('pageerror',lambda e:print('ERR',str(e)[:700])); g.on('console',lambda m:print(m.text[:700]) if m.type=='error' else None); g.add_init_script(f'window.SS={os.environ.get("SS","1")}')
    g.goto(f'http://127.0.0.1:{srv.server_address[1]}/build/{sub}.html'); g.wait_for_function('window.READY||window.ERR',timeout=240000); print(g.evaluate('window.ERR||""')); END=g.evaluate('F.END'); json.dump({'ev':g.evaluate('F.EV'),'el':g.evaluate('F.EL'),'end':END},open(f'build/ev_{sub}.json','w')); print('end',END)
    if os.environ.get('TESTM'): print('test',g.evaluate('F.CAMCHECK(200)'))
    bad=g.evaluate('F.CAMCHECK()'); print('CHECK',bad or 'all text inside board and screen')
    if bad and A and A[0]=='RENDER' and os.environ.get('FORCE')!='1': sys.exit('STOP: text outside')
    if A and A[0]=='RENDER':
        a,b_=int(A[1]),min(int(A[2]),int(END*30)); ff=subprocess.Popen(['ffmpeg','-y','-v','error','-f','image2pipe','-r','30','-c:v','mjpeg','-i','-','-c:v','libx264','-crf','17','-preset','fast','-pix_fmt','yuv420p',A[3]],stdin=subprocess.PIPE); t0=time.time()
        import base64
        for i in range(a,b_):
            ff.stdin.write(base64.b64decode(g.evaluate(f'(F.render({i/30}),document.getElementById("gl").toDataURL("image/jpeg",.95))').split(',')[1]))
            if i%30==0: print(i,round(time.time()-t0),flush=True)
        ff.stdin.close(); ff.wait(); print('DONE')
    else:
        fs=[]
        for t in A:
            t1=time.time(); g.evaluate(f'F.render({t})'); f=f'/tmp/b_{sub}_{float(t):05.2f}.jpg'; g.screenshot(path=f,type='jpeg',quality=90); fs.append(f)
        print('sec/frame',round(time.time()-t1,2)); subprocess.run(['montage']+fs+['-tile','3x','-geometry','760x+4+4','-quality','86',f'build/sh_{sub}.jpg'])

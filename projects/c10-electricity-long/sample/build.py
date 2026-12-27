"""python3 sample/build.py [--audio-only] -> final/Electricity_3D_Sample.mp4 (look sample: SFX only, no voice, no music)"""
import sys,os,json,subprocess,threading,http.server,socketserver,numpy as np
from multiprocessing import Process
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/..'); sys.path.insert(0,'../../engine'); from earshot_bank import bank
from playwright.sync_api import sync_playwright
SR,END=48000,21.5; N=int(END*30)
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
def page(p):
    s=socketserver.ThreadingTCPServer(('127.0.0.1',0),H); threading.Thread(target=s.serve_forever,daemon=True).start()
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']); g=b.new_page(viewport={'width':1920,'height':1080}); g.on('pageerror',lambda e:print('ERR',e)); g.goto(f'http://127.0.0.1:{s.server_address[1]}/sample/s.html'); g.wait_for_function('window.READY',timeout=170000); return b,g
def work(a,z,out):
    ff=subprocess.Popen(['ffmpeg','-y','-v','error','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-preset','veryfast','-crf','13','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
    with sync_playwright() as p:
        b,g=page(p)
        for f in range(a,z):
            g.evaluate(f'renderAt({f/30})'); ff.stdin.write(g.screenshot(type='jpeg',quality=95))
            if f%60==0: print(f,flush=True)
        b.close()
    ff.stdin.close(); ff.wait()
RM={'switch':(['fit/snap/switch_flip'],-4),'pop':(['ui_pop/boop','pro_pop_in/round','drip/tiny'],-11),'cool':(['mallet/glock'],-13),'hit':(['knock/snap'],-7),'why':(['cut_hit/punch'],-4),'neon':(['glitch/mid'],-15),'relay':(['toggle/latch','knock/plastic','toggle/on','knock/wood'],-9),'glow':(['pro_shimmer/m3'],-14),'pop2':(['mallet/marimba'],-9)}
def audio(ev):
    L=int(END*SR); m=np.zeros((L+5*SR,2)); n={}; rng=np.random.default_rng(3); t=np.arange(L)/SR
    for a,k in sorted(ev):
        ids,g=RM[k]; i=n.get(k,0); n[k]=i+1; s=np.asarray(bank(ids[i%len(ids)]),float); s=s/np.abs(s).max()*10**(g/20); p=[-.2,.2,0][i%3]; o=int(a*SR); m[o:o+len(s),0]+=s*np.cos((p+1)*np.pi/4); m[o:o+len(s),1]+=s*np.sin((p+1)*np.pi/4)
    # heater body: soft 100 Hz hum + faint metal ticks while it heats; fades as we leave it and stops on the freeze
    env=np.interp(t,[0,.75,3,5,7.2,9,12.08,12.12,13.6,14.6,21.5],[0,0,1,.95,.25,.5,.5,0,0,.12,.05]); hum=sum(a*np.sin(2*np.pi*f*t+f) for f,a in[(100,1),(200,.45),(300,.22),(400,.1)])*(1+.12*np.sin(2*np.pi*.9*t))
    m[:L]+=(hum*env*.022)[:,None]
    for a in np.sort(rng.uniform(1.1,4.8,9)):
        o=int(a*SR); k=np.arange(1400)/SR; m[o:o+1400]+=(np.sin(2*np.pi*rng.uniform(2600,4300)*k)*np.exp(-k*260)*rng.uniform(.02,.05))[:,None]
    m=m[:L]; m[-6000:]*=np.linspace(1,0,6000)[:,None]
    subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','loudnorm=I=-20:TP=-2:LRA=11','-ar',str(SR),'build/s.wav'],input=m.astype(np.float32).tobytes())
if __name__=='__main__':
    with sync_playwright() as p: b,g=page(p); ev=g.evaluate('EV'); b.close()
    if '--audio-only' not in sys.argv:
        P=[Process(target=work,args=j) for j in((0,N//2,'build/s0.mp4'),(N//2,N,'build/s1.mp4'))]; [x.start() for x in P]; [x.join() for x in P]
    audio(ev); open('build/l.txt','w').write("file 's0.mp4'\nfile 's1.mp4'\n")
    subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i','build/l.txt','-i','build/s.wav','-map','0:v','-map','1:a','-c:v','libx264','-preset','medium','-b:v','12M','-maxrate','16M','-bufsize','24M','-pix_fmt','yuv420p','-r','30','-c:a','aac','-b:a','256k','-movflags','+faststart','final/Electricity_3D_Sample.mp4']); print('done',flush=True)

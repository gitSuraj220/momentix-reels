"""python3 build.py [--audio-only] -> final/C10_Science_44_IG.mp4 + _YT.mp4 (voice + SFX, no music)"""
import sys,os,json,subprocess,threading,http.server,socketserver,numpy as np
from multiprocessing import Process
os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,'../../engine'); from earshot_bank import bank
from playwright.sync_api import sync_playwright
FPS,SR=30,48000; ARGS=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
def page(p,q):
    s=socketserver.ThreadingTCPServer(('127.0.0.1',0),H); threading.Thread(target=s.serve_forever,daemon=True).start()
    b=p.chromium.launch(args=ARGS); g=b.new_page(viewport={'width':1080,'height':1920}); g.on('pageerror',lambda e:print('ERR',e)); g.goto(f'http://127.0.0.1:{s.server_address[1]}/short.html?q={q}'); g.wait_for_function('window.READY',timeout=120000); return b,g
def work(q,f0,f1,out):
    ff=subprocess.Popen(['ffmpeg','-y','-v','error','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-preset','veryfast','-crf','14','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
    with sync_playwright() as p:
        b,g=page(p,q)
        for f in range(f0,f1): g.evaluate(f'renderAt({f/FPS})'); ff.stdin.write(g.screenshot(type='jpeg',quality=95))
        b.close()
    ff.stdin.close(); ff.wait()
R={'fan':(['swipe/paper'],-12),'stamp':(['knock/desk'],-6),'big':(['cut_hit/punch'],-5),'hit':(['shutter/snap','knock/snap'],-10),'tile':(['ui_pop/step','drip/tiny','pro_tap/glass'],-15),'paper':(['swipe/paper','swipe/cloth'],-15),
'mark':(['mallet/marimba'],-8),'markgold':(['mallet/up4'],-6),'pen':(['swish/stick','swish/cane'],-16),'pen2':(['swish/stick'],-13),'tick':(['pro_tap/finger','toggle/on'],-12),'draw':(['swipe/glide','swipe/velvet'],-15),'draw2':(['swish/stick','fit/whoosh.short/bamboo_swish'],-15),'draw3':(['swish/cane'],-15),
'split':(['pro_pop/double'],-10),'zip':(['pro_zip/up','pro_zip/arc'],-14),'trap':(['knock/plastic'],-9),'grid':(['drip/tiny'],-17),'glow':(['pluck/kalimba_soft','mallet/celesta'],-12),'bead':(['pluck/kalimba_soft'],-13),'pop':(['pro_pop_in/round','ui_pop/boop','pro_pop/thup'],-12),'train':(['whoosh_fast/sleeve'],-14),
'reject':(['glitch/mid'],-7),'bar':(['ui_pop/blip'],-17),'snap90':(['toggle/latch'],-7),'gold':(['pro_shimmer/m2'],-12),'total':(['cut_hit/punch'],-4),'row':(['pro_tap/soft','tap/glass'],-15),'pack':(['whoosh_fast/crisp'],-12),'page':(['swipe/paper'],-15),'cta':(['pro_pop_in/deep'],-7)}
SC=['C5','D5','E5','F5','G5','A5','B5','C6','D6','E6']
def audio(q,ev,end):
    L=int(end*SR); vo=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'scenes/{q}.wav','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float)[:L]; vo=np.pad(vo,(0,L-len(vo)))
    fr=vo[:L//2400*2400].reshape(-1,2400); fr=np.sqrt((fr**2).mean(1)); V=20*np.log10(np.sqrt(np.mean(fr[fr>fr.max()*.1]**2))); m=np.zeros((L+3*SR,2)); n={}
    for t,k in sorted(ev):
        ids,g=R[k]; i=n.get(k,0); n[k]=i+1; sid=ids[i%len(ids)]; kw={}
        if k=='mark': kw={'pitch':SC[i]}
        elif k=='bead': kw={'pitch':['C5','E5','G5'][i%3]}
        elif sid in('drip/tiny','swipe/paper'): kw={'seed':i}
        s=np.asarray(bank(sid,**kw),float); pk=max(np.sqrt(np.mean(s[j:j+2400]**2)) for j in range(0,max(1,len(s)-2400),1200)); s=s*10**((V+g-20*np.log10(pk+1e-9))/20)
        p=[-.25,.25,0][i%3]; a=max(0,int(t*SR)); s=s[:len(m)-a]; m[a:a+len(s),0]+=s*np.cos((p+1)*np.pi/4)*1.414; m[a:a+len(s),1]+=s*np.sin((p+1)*np.pi/4)*1.414
        if k in('mark','big','total','stamp'):
            s=np.asarray(bank('cut_hit/kick'),float); s=s*10**((V-10-20*np.log10(np.sqrt(np.mean(s[:2400]**2))+1e-9))/20); s=s[:len(m)-a]; m[a:a+len(s)]+=s[:,None]
    o=m[:L]+vo[:,None]; o/=max(1,np.abs(o).max()/.95)
    subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','acompressor=threshold=-18dB:ratio=2.5:attack=5:release=90:makeup=3dB,alimiter=limit=0.85','build/pre.wav'],input=o.astype(np.float32).tobytes())
    r=subprocess.run(['ffmpeg','-hide_banner','-i','build/pre.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=9:print_format=json','-f','null','-'],capture_output=True,text=True).stderr; j=json.loads(r[r.rindex('{'):r.rindex('}')+1])
    subprocess.run(['ffmpeg','-y','-v','error','-i','build/pre.wav','-af',f"loudnorm=I=-14:TP=-1.5:LRA=9:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true",'-ar',str(SR),f'build/{q}.wav']); print(q,n)
if __name__=='__main__':
    E={}
    with sync_playwright() as p:
        for q in('ig','yt'): b,g=page(p,q); E[q]=g.evaluate('EV'); assert not g.evaluate('MISS') and g.evaluate('SUM')==44; b.close()
    end={q:json.load(open(f'scenes/{q}.json'))['end'] for q in E}; W=json.load(open('scenes/ig.json'))['words']; cut=int(([w for w in W if w['p']=='i'][0]['s']-.15)*30)
    if '--hook' in sys.argv: work('ig',0,cut//2,'build/m0.mp4')
    elif '--audio-only' not in sys.argv:
        for J in ([('ig',0,cut//2,'build/m0.mp4'),('ig',cut//2,cut,'build/m1.mp4')],[(q,cut,int(end[q]*30),f'build/t_{q}.mp4') for q in E]):
            P=[Process(target=work,args=j) for j in J]; [x.start() for x in P]; [x.join() for x in P]
    for q in E:
        audio(q,E[q],end[q]); open('build/l.txt','w').write(f"file 'm0.mp4'\nfile 'm1.mp4'\nfile 't_{q}.mp4'\n")
        subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i','build/l.txt','-i',f'build/{q}.wav','-map','0:v','-map','1:a','-c:v','libx264','-preset','medium','-b:v','10M','-minrate','8M','-maxrate','12M','-bufsize','20M','-pix_fmt','yuv420p','-r','30','-c:a','aac','-b:a','256k','-shortest','-movflags','+faststart',f'final/C10_Science_44_{q.upper()}.mp4'])
    print('done')

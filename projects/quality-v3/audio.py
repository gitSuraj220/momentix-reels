"""python3 audio.py -> build/mix.m4a, build/voice_{A,B,C}.wav. Close, dry-warm voice with a small real room, quiet room tone, one sound per action, a breath of silence before the red cross."""
import json,subprocess,sys,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve
sys.path.insert(0,'../../engine'); from earshot_bank import bank
SR=48000; r=np.random.default_rng(3); T=json.load(open('build/ev_desk.json')); END=T['end']; L=int(END*SR)
def voice(f,sp=1.07):
    af=f'atempo={sp},highpass=f=75,equalizer=f=220:t=q:w=1:g=-1.5,equalizer=f=3200:t=q:w=1.1:g=2.2,equalizer=f=7200:t=q:w=2.5:g=-2.5,highshelf=f=11000:g=2,acompressor=threshold=-22dB:ratio=2.6:attack=9:release=120:makeup=3'
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-af',af,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float)
    n=int(.32*SR); k=np.arange(n)/SR; ir=r.normal(size=(n,2))*np.exp(-k*19)[:,None]; ir[:int(.009*SR)]=0; ir=sosfilt(butter(2,[260,5200],'band',fs=SR,output='sos'),ir,axis=0); ir/=np.sqrt((ir**2).sum(0))
    wet=np.stack([fftconvolve(x,ir[:,c]) for c in(0,1)],1); y=wet*.085; y[:len(x)]+=x[:,None]; return y/np.abs(y).max()*.8
v=voice('vo/v3_A_yours2.mp3'); vo=np.zeros((L,2)); vo[:min(L,len(v))]=v[:L]
rm=np.sqrt((vo[:L//2400*2400,0].reshape(-1,2400)**2).mean(1)); V=np.sqrt((rm[rm>rm.max()*.1]**2).mean()); db=lambda d:V*10**(d/20); m=np.zeros((L+3*SR,2))
def put(s,t,g,p=0):
    a=int(t*SR); s=np.asarray(s,float); s=s[:len(m)-a]; m[a:a+len(s),0]+=s*g*np.cos((p+1)*np.pi/4)*1.2; m[a:a+len(s),1]+=s*g*np.sin((p+1)*np.pi/4)*1.2
def b(i,n=2.):
    s=np.asarray(bank(i),float)[:int(n*SR)]; return s/(np.sqrt(np.sort(s**2)[-int(.05*SR):].mean())+1e-9)
def thump(f=52,d=.5): k=np.arange(int(d*SR))/SR; return np.sin(2*np.pi*(f*k+26*(1-np.exp(-k*30))/30))*np.exp(-k*11)*1.4
R={'mark':(['swipe/flick'],-15,.2),'write':(['tap/soft'],-20,.1),'slash':(['swish/flick','cut'],-5,-.15),'slash2':(['swish/stick','cut'],-5,.2),'zero':(['knock/desk'],-12,.25),'tick':(['ui_pop/soft','mallet/celesta'],-12,.15),'tick2':(['pop/1','mallet/glock'],-12,.1),'circ':(['swipe/glide'],-14,0),'sign':(['knock/snap'],-9,-.1),'sign2':(['shutter/snap'],-10,.2),'thud0':(['swipe/paper','low'],-7,-.2),'thud1':(['swipe/cloth','low'],-7,.2),'thud2':(['swish/cane','low'],-7,0),'deal':(['swish/flick'],-15,0),'note':(['swipe/paper','low'],-5,0),'rc':(['pop/2'],-15,0),'penup':(['fit/hit/bamboo_tok'],-13,.2)}
# real pen-on-paper strokes (vo/v3_pen*.mp3): every written line or mark gets its own piece, starting on a stroke, softened, exactly as long as the pen moves
def pcm(f): return sosfilt(butter(2,[140,9000],'band',fs=SR,output='sos'),np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float))
PEN=[pcm(f'vo/v3_pen{i}.mp3') for i in(1,2)]; H=480; used=[]; PL=[]
def piece(d):
    best=None
    for j,x in enumerate(PEN):
        e=np.sqrt((x[:len(x)//H*H].reshape(-1,H)**2).mean(1)); n=int(np.ceil(d*100)); hi=np.percentile(e,70)
        for q in range(30,len(e)-n-60):
            if e[q]>hi and e[q-1]<.6*e[q] and not any(j==J and q<Q+N and Q<q+n for J,Q,N in used):
                w=e[q:q+n]; c=(np.minimum(w,hi*3)>hi*.5).mean()+.3*np.median(w)/hi-.02*w.max()/hi
                if best is None or c>best[0]: best=(c,j,q,n)
    _,j,q,n=best; used.append((j,q,n)); y=PEN[j][q*H-200:q*H+int(d*SR)+900].copy(); e=np.sqrt(np.convolve(y**2,np.ones(960)/960,'same')); y/=np.maximum(e,np.percentile(e,75))**.6; y[:150]*=np.linspace(0,1,150); y[-900:]*=np.linspace(1,0,900); return y/(np.sqrt(np.sort(y**2)[-int(.6*len(y)):].mean())+1e-9)
def pens(t,k):
    _,c,d=k.split('|'); y=piece(float(d)); y=sosfilt(butter(1,3800 if c=='red' else 6500,'low',fs=SR,output='sos'),y); put(y,t-200/SR,db(-11 if c=='red' else -8),.1); PL.append((t,float(d)))
for i,(t,k) in enumerate(T['ev']):
    if k[:2]=='w|': pens(t,k); continue
    for s in R[k][0]:
        g=R[k][1]; x=thump(48,.6) if s=='cut' else thump(70,.3)*.7 if s=='low' else b(s); put(x,t,db(g-(3 if s in('cut','low') else 0)),R[k][2]+(.35*((i%3)-1) if k in('deal','rc') else 0))
# candle hiss, very soft
W=json.load(open('film/words.json'))['w']; ob=[w for w in W if w[0]=='Object'][0][1]; tu=[w for w in W if w[0]=='Tumne'][0][1]
n=int((tu-ob)*SR); k=np.arange(n)/n; fl=sosfilt(butter(2,[160,900],'band',fs=SR,output='sos'),r.normal(size=n)); fl*=(.6+.4*np.interp(np.arange(n),np.arange(0,n,2400),r.random(len(range(0,n,2400)))))*np.minimum(1,np.minimum(k,1-k)*8); put(fl/np.abs(fl).max(),ob-.1,db(-24))
# room tone, ducked to near silence right before the cross
q=r.normal(size=(L,2)); q=sosfilt(butter(1,[55,420],'band',fs=SR,output='sos'),q,axis=0); q/=np.sqrt((q**2).mean()); cr=[t for t,k in T['ev'] if k=='slash'][0]; t=np.arange(L)/SR; du=1-.9*np.clip(1-np.abs(t-(cr-.22))/.25,0,1)
np.save('build/fx.npy',m[:L]);o=vo+m[:L]+q*db(-43)*du[:,None]; o[-int(.35*SR):]*=np.linspace(1,0,int(.35*SR))[:,None]
sf.write('build/raw.wav',o/np.abs(o).max()*.9,SR)
def master(i,out,c=['-c:a','aac','-b:a','256k']):
    a='loudnorm=I=-14:TP=-1.5:LRA=9'; j=subprocess.run(['ffmpeg','-hide_banner','-i',i,'-af',a+':print_format=json','-f','null','-'],capture_output=True,text=True).stderr; d=json.loads(j[j.rindex('{'):]); subprocess.run(['ffmpeg','-y','-v','error','-i',i,'-af',a+f":measured_I={d['input_i']}:measured_TP={d['input_tp']}:measured_LRA={d['input_lra']}:measured_thresh={d['input_thresh']}:offset={d['target_offset']}",'-ar','48000']+c+[out],check=True); print(out,d['input_i'],d['input_tp'],d['input_lra'])
master('build/raw.wav','build/mix.m4a')
for t,d in PL:
    a,b_=int(t*SR),int((t+d)*SR); f=lambda z:20*np.log10(np.sqrt((z[a:b_]**2).mean())/V+1e-9); print(f'pen {t:6.2f} {d:.2f}s fx {f(m[:L]):6.1f} dB, voice {f(vo):6.1f} dB (0 = normal voice)')

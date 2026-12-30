"""python3 audio.py -> build/mix.m4a. Voice + real water, balls and pen; one own sound per action; no music."""
import json,subprocess,sys,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve
sys.path.insert(0,'../../engine'); from earshot_bank import bank
SR=48000; r=np.random.default_rng(3); T=json.load(open('build/ev.json')); END=T['end']; N=int(END*SR); BJ=json.load(open('film/balls.json'))
ff=lambda f,af:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-af',af,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float)
bp=lambda x,a,b,o=2:sosfilt(butter(o,[a,b],'band',fs=SR,output='sos'),x)
x=ff('build/vo.wav','highpass=f=75,equalizer=f=220:t=q:w=1:g=-1.5,equalizer=f=3200:t=q:w=1.1:g=2.2,equalizer=f=7200:t=q:w=2.5:g=-2.5,highshelf=f=11000:g=2,acompressor=threshold=-22dB:ratio=2.6:attack=9:release=120:makeup=3')
n=int(.32*SR); k=np.arange(n)/SR; ir=r.normal(size=(n,2))*np.exp(-k*19)[:,None]; ir[:int(.009*SR)]=0; ir=sosfilt(butter(2,[260,5200],'band',fs=SR,output='sos'),ir,axis=0); ir/=np.sqrt((ir**2).sum(0))
vo=np.stack([fftconvolve(x,ir[:,c]) for c in(0,1)],1)*.08; vo[:len(x)]+=x[:,None]; vo=vo/np.abs(vo).max()*.8; vo=np.pad(vo,((0,max(0,N-len(vo))),(0,0)))[:N]
rm=np.sqrt((vo[:N//2400*2400,0].reshape(-1,2400)**2).mean(1)); V=np.sqrt((rm[rm>rm.max()*.1]**2).mean()); db=lambda d:V*10**(d/20); m=np.zeros((N+4*SR,2))
def put(s,t,g,p=0):
    a=max(0,int(t*SR)); s=np.asarray(s,float); s=s[:len(m)-a]; m[a:a+len(s),0]+=s*g*np.cos((p+1)*np.pi/4)*1.2; m[a:a+len(s),1]+=s*g*np.sin((p+1)*np.pi/4)*1.2
nz=lambda s:s/(np.sqrt(np.sort(s**2)[-int(.05*SR):].mean())+1e-9)
b=lambda i,d=2.,**k:nz(np.asarray(bank(i,**k),float)[:int(d*SR)])
def thump(f=52,d=.5): k=np.arange(int(d*SR))/SR; return np.sin(2*np.pi*(f*k+26*(1-np.exp(-k*30))/30))*np.exp(-k*11)*1.4
# --- balls: single plinks cut from the recording, each on its real hit time; water: loop of the recording under the pour
def hits(f,cnt,mn=.09,d=.22):
    x=bp(ff(f,'anull'),180,11000); H=240; e=np.sqrt((x[:len(x)//H*H].reshape(-1,H)**2).mean(1)); o=[i for i in range(3,len(e)-60) if e[i]>1.8*e[i-2]+1e-6 and e[i]==e[max(0,i-3):i+4].max() and e[i]>np.percentile(e,75)]
    o=sorted(o,key=lambda i:-e[i]); K=[]
    for i in o:
        if all(abs(i-j)*H/SR>mn for j in K): K.append(i)
        if len(K)>=cnt: break
    S=[]
    for i in K:
        s=x[max(0,(i-1)*H):(i-1)*H+int(d*SR)].copy(); s[:60]*=np.linspace(0,1,60); s*=np.minimum(1,np.linspace(4,0,len(s))); S.append(s/(np.sqrt((s[:int(.06*SR)]**2).mean())+1e-9))
    return S
PL=hits('vo/sfx_balls.mp3',26); wa=bp(ff('vo/sfx_water.mp3','anull'),160,12000); wa=wa[int(1*SR):-int(.7*SR)]; wa/=np.sqrt((wa**2).mean()); print('plinks',len(PL),'water s',round(len(wa)/SR,1))
def pour(t,d,sp):
    Hs=np.array(BJ['hit']); h=(Hs-Hs[0])/sp; last=-1
    for j,q in enumerate(h):
        if q-last<.026: continue
        last=q; s=PL[int(r.integers(len(PL)))]; c=r.uniform(.86,1.18); s=np.interp(np.arange(0,len(s)-1,c),np.arange(len(s)),s); put(s,t+q,db(-15+r.uniform(-3,2)),r.uniform(-.35,.35))
    n=int((d+.75)*SR); a=int(r.integers(0,max(1,len(wa)-n))); s=wa[a:a+n]; s=s*np.interp(np.arange(len(s)),[0,.3*SR,d*SR,len(s)],[0,1,1,0]); put(s,t+.12,db(-15.5),.05)
# --- pen: real strokes, as long as the pen moves
PEN=[bp(ff(f'../quality-v3/vo/v3_pen{i}.mp3','anull'),140,9000) for i in(1,2)]; HH=480; used=[]
def piece(d):
    best=None
    for j,x in enumerate(PEN):
        e=np.sqrt((x[:len(x)//HH*HH].reshape(-1,HH)**2).mean(1)); n=int(np.ceil(d*100)); hi=np.percentile(e,70)
        for q in range(30,len(e)-n-60):
            if e[q]>hi and e[q-1]<.6*e[q] and not any(j==J and q<Q+M and Q<q+n for J,Q,M in used):
                w=e[q:q+n]; c=(np.minimum(w,hi*3)>hi*.5).mean()+.3*np.median(w)/hi-.02*w.max()/hi
                if best is None or c>best[0]: best=(c,j,q,n)
    if best is None: used.clear(); return piece(d)
    _,j,q,n=best; used.append((j,q,n)); y=PEN[j][q*HH-200:q*HH+int(d*SR)+900].copy(); e=np.sqrt(np.convolve(y**2,np.ones(960)/960,'same')); y/=np.maximum(e,np.percentile(e,75))**.6; y[:150]*=np.linspace(0,1,150); y[-900:]*=np.linspace(1,0,900); return y/(np.sqrt(np.sort(y**2)[-int(.6*len(y)):].mean())+1e-9)
R={'marks':(['mallet/celesta','low'],-10,0),'quarter':(['ui_pop/soft'],-9,-.1),'ask':(['drip/plink'],-9,0),'dim1':(['swipe/glide'],-13,-.1),'dim2':(['swipe/flick'],-13,.2),'dim3':(['swish/stick'],-13,.1),'glass':(['tap/glass'],-12,0),'strike':(['swish/flick'],-9,0),'strike2':(['swish/stick'],-9,.2),'hundred':(['mallet/glock','low'],-6,0),'warn':(['knock/desk'],-7,0),'slash':(['swish/flick','cut'],-6,-.15),'slash2':(['swish/stick','cut'],-6,.2),'paper0':(['swipe/paper'],-9,-.3),'paper1':(['swipe/cloth'],-9,.3),'paper2':(['swipe/paper','low'],-8,0),'free':(['ui_pop/soft'],-12,.1),'send':(['pop/2'],-8,.2)}
for i in range(5): R[f'key{i}']=([['typing_key/light','typing_key/laptop','typing_key/crisp'][i%3]],-13,.1*i-.2)
for t,k in T['ev']:
    if k.startswith('w|'): _,c,d=k.split('|'); y=piece(float(d)); put(sosfilt(butter(1,3800 if c=='red' else 6500,'low',fs=SR,output='sos'),y),t-200/SR,db(-11 if c=='red' else -8),.1); continue
    if k.startswith('pour|'): _,d,sp=k.split('|'); pour(t,float(d),float(sp)); continue
    if k.startswith('melt|'):
        d=float(k.split('|')[1])
        for j in range(26): s=PL[int(r.integers(len(PL)))]; put(s,t+d*j/26,db(-19+r.uniform(-2,2)),.35)
        continue
    ids,g,p=R[k]
    for s in ids:
        try: y=thump(48,.6) if s=='cut' else thump(66,.35)*.7 if s=='low' else b(s)
        except Exception as e: print('missing',s,str(e)[-80:]); continue
        put(y,t,db(g-(3 if s in('cut','low') else 0)),p)
q=sosfilt(butter(1,[55,420],'band',fs=SR,output='sos'),r.normal(size=(N,2)),axis=0); q/=np.sqrt((q**2).mean()); m=m[:N]
o=vo+m+q*db(-44); o[-int(.3*SR):]*=np.linspace(1,0,int(.3*SR))[:,None]; sf.write('build/raw.wav',o/np.abs(o).max()*.9,SR)
a='loudnorm=I=-14:TP=-1.5:LRA=9'; j=subprocess.run(['ffmpeg','-hide_banner','-i','build/raw.wav','-af',a+':print_format=json','-f','null','-'],capture_output=True,text=True).stderr; d=json.loads(j[j.rindex('{'):])
subprocess.run(['ffmpeg','-y','-v','error','-i','build/raw.wav','-af',a+f":measured_I={d['input_i']}:measured_TP={d['input_tp']}:measured_LRA={d['input_lra']}:measured_thresh={d['input_thresh']}:offset={d['target_offset']}",'-ar','48000','-c:a','aac','-b:a','256k','build/mix.m4a'],check=True)
lv=lambda z,a,b:20*np.log10(np.sqrt((z[int(a*SR):int(b*SR)]**2).mean())/V+1e-9)
for t,k in T['ev']:
    if k[:4] in('pour','melt') or k in('hundred','marks','slash','send','warn'): e=float(k.split('|')[1]) if '|' in k else .3; print(f'{t:6.2f} {k:16s} fx {lv(m,t,t+e):6.1f}  voice {lv(vo,t,t+e):6.1f}')
print(subprocess.run("ffmpeg -hide_banner -nostats -i build/mix.m4a -af ebur128=peak=true -f null - 2>&1 | tail -14 | grep -E 'I:|Peak:'",shell=True,capture_output=True,text=True).stdout)

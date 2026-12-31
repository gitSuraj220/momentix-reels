"""python3 audio.py -> build/mixq.m4a (intro). Voice + paper, pen glides, stamps; no music."""
import json,subprocess,sys,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve
sys.path.insert(0,'../../engine'); from earshot_bank import bank
SR=48000; r=np.random.default_rng(3); NM=sys.argv[1] if len(sys.argv)>1 else 'sample'; T=json.load(open(f'build/evq_{NM}.json')); END=T['end']; N=int(END*SR); BJ=json.load(open('film/balls.json'))
ff=lambda f,af:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-af',af,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float)
bp=lambda x,a,b,o=2:sosfilt(butter(o,[a,b],'band',fs=SR,output='sos'),x)
x=ff(f'build/{NM}.wav','highpass=f=75,equalizer=f=220:t=q:w=1:g=-1.5,equalizer=f=3200:t=q:w=1.1:g=2.2,equalizer=f=7200:t=q:w=2.5:g=-2.5,highshelf=f=11000:g=2,acompressor=threshold=-22dB:ratio=2.6:attack=9:release=120:makeup=3')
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
CL=[b(i,.25) for i in('tap/glass','click/tink','pro_tap/glass','pro_click/glass')]
# --- pen (Suraj, 30 Dec: no scratchy sound): one smooth, airy glide per word, no grain; as long as the pen moves
def glide(d,c):
    n=max(1,round(d/.34)); y=np.zeros(int((d+.12)*SR)); L=d/n
    for i in range(n):
        m=int((L+.10)*SR); k=np.linspace(0,1,m); q=r.normal(size=m); f=c*[1.,1.16,.9,1.08][i%4]; q=sosfilt(butter(2,[f*.55,f*1.6],'band',fs=SR,output='sos'),q); q/=np.sqrt((q**2).mean()); a=int(i*L*SR); e=np.sin(np.pi*k**.8)**2*[1,.8,.92,.75][i%4]; y[a:a+m]+=(q*e)[:len(y)-a]
    return y
R={'strike':(['swish/flick'],-9,0),'strike2':(['swish/stick'],-9,.2),'hundred':(['mallet/glock','low'],-7,0),'warn':(['knock/desk'],-8,0),'dim1':(['swipe/glide'],-13,-.1),'dim2':(['swipe/flick'],-13,.2),'dim3':(['swish/stick'],-13,.1),'chip0':(['ui_pop/soft'],-10,.2),'chip1':(['pop/2'],-11,-.25),'chip2':(['drip/plink'],-11,.2),'chip3':(['mallet/celesta'],-11,0),'shine':(['mallet/celesta'],-15,-.1),'mark':(['swipe/flick'],-14,0),'note':(['swipe/paper','low'],-5,0),'note2':(['swipe/cloth','low'],-6,.1),'lift':(['swish/cane'],-13,.3),'slash':(['swish/flick','cut'],-5,-.15),'slash2':(['swish/stick','cut'],-5,.2),'open':(['swipe/paper'],-7,-.2),'tick':(['ui_pop/soft','mallet/celesta'],-11,.1),'tick2':(['pop/1','mallet/glock'],-11,.2),'thud0':(['swipe/paper','low'],-7,-.3),'thud1':(['swipe/cloth','low'],-7,.25),'thud2':(['swish/cane','low'],-8,0),'thud3':(['swipe/paper','low'],-7,.15)}
for i,(a,b_) in enumerate([('swish/flick',-13),('swipe/flick',-13),('swish/stick',-14),('swish/flick',-14)]): R[f'deal{i}']=([a],b_,[-.4,-.1,.2,.45][i])
for i,a in enumerate(['pop/2','ui_pop/soft','pop/1','knock/snap']): R[f'rc{i}']=([a],-14,[-.35,.1,.35,-.1][i])
for i,a in enumerate(['knock/desk','knock/snap','shutter/snap']): R[f'stamp{i}']=([a],-10,[-.25,.1,.3][i])
for t,k in T['ev']:
    if k.startswith('w|'): _,c,d=k.split('|'); put(glide(float(d),760 if c=='red' else 980),t-.03,db(-19),.1); continue
    if k.startswith('pour|'): _,d,sp=k.split('|'); pour(t,float(d),float(sp)); continue
    if k.startswith('balls|'):
        d=float(k.split('|')[1]); w=json.load(open('film/words.json'))['w']; c0=[z[1] for z in w if z[0]=='dhyan'][0]-.95
        for h in BJ['hit'][::2]:
            q=c0+h/1.5
            if t<q<t+d: s=PL[int(r.integers(len(PL)))]; put(s,q,db(-14+r.uniform(-3,2)),r.uniform(-.35,.35))
        n=int((d+.2)*SR); s=wa[SR:SR+n]*np.minimum(1,np.minimum(np.linspace(0,6,n),np.linspace(5,0,n))); put(s,t,db(-19),0); continue
    if k.startswith('melt|'):
        d=float(k.split('|')[1])
        for j in range(26): s=PL[int(r.integers(len(PL)))]; put(s,t+d*j/26,db(-19+r.uniform(-2,2)),.35)
        continue
    if k=='clink':
        s=CL[int(r.integers(len(CL)))]; c=r.uniform(.82,1.25); s=np.interp(np.arange(0,len(s)-1,c),np.arange(len(s)),s); put(s,t,db(-19+r.uniform(-3,2)),.35+r.uniform(-.2,.2)); continue
    ids,g,p=R[k]
    for s in ids:
        try: y=thump(48,.6) if s=='cut' else thump(66,.35)*.7 if s=='low' else b(s)
        except Exception as e: print('missing',s,str(e)[-80:]); continue
        put(y,t,db(g-(3 if s in('cut','low') else 0)),p)
q=sosfilt(butter(1,[55,420],'band',fs=SR,output='sos'),r.normal(size=(N,2)),axis=0); q/=np.sqrt((q**2).mean()); m=m[:N]
se=[s for s in json.load(open(f'build/evq_{NM}.json')).get('sea',[])]
for a_,b_ in se:
    n=int((b_-a_)*SR); z=r.normal(size=(n,2)); z=sosfilt(butter(2,[180,1500],'band',fs=SR,output='sos'),z,axis=0); k=np.arange(n)/SR; z*=(.55+.45*np.sin(2*np.pi*k/3.1-1)[:,None]); z/=np.sqrt((z**2).mean()); z*=np.minimum(1,np.minimum(k,k[::-1])*4)[:,None]; m[int(a_*SR):int(a_*SR)+n]+=z*db(-25)
o=vo+m+q*db(-44); o[-int(.3*SR):]*=np.linspace(1,0,int(.3*SR))[:,None]; sf.write('build/rawq.wav',o/np.abs(o).max()*.9,SR)
a='loudnorm=I=-14:TP=-1.5:LRA=9'; j=subprocess.run(['ffmpeg','-hide_banner','-i','build/rawq.wav','-af',a+':print_format=json','-f','null','-'],capture_output=True,text=True).stderr; d=json.loads(j[j.rindex('{'):])
subprocess.run(['ffmpeg','-y','-v','error','-i','build/rawq.wav','-af',a+f":measured_I={d['input_i']}:measured_TP={d['input_tp']}:measured_LRA={d['input_lra']}:measured_thresh={d['input_thresh']}:offset={d['target_offset']},aresample=192000,alimiter=limit=0.79:attack=2:release=60:level=false,aresample=48000",'-ar','48000','-c:a','aac','-b:a','256k',f'build/mix_{NM}.m4a'],check=True)
lv=lambda z,a,b:20*np.log10(np.sqrt((z[int(a*SR):int(b*SR)]**2).mean())/V+1e-9)
for t,k in T['ev']:
    if t<END-.4: print(f'{t:6.2f} {k:14s} fx {lv(m,t,t+.3):6.1f} voice {lv(vo,t,t+.3):6.1f}')
print(subprocess.run("ffmpeg -hide_banner -nostats -i build/mix_"+NM+".m4a -af ebur128=peak=true -f null - 2>&1 | tail -14 | grep -E 'I:|Peak:'",shell=True,capture_output=True,text=True).stdout)

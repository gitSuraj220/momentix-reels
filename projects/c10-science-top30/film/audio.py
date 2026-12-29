"""python3 film/audio.py q14 -> build/mix_<sub>.m4a : voice + real-time chalk strokes (made from the drawing times) + action sounds"""
import json,sys,os,subprocess,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,sosfiltfilt
sys.path.insert(0,'../../engine'); from earshot_bank import bank
sub=sys.argv[1]; SR=48000; D=json.load(open(f'build/ev_{sub}.json')); L=int(D['end']*SR); r=np.random.default_rng(4)
vo=sf.read(f'build/vo_{sub}.wav')[0]; vo=np.pad(vo,(0,max(0,L-len(vo))))[:L]; fr=vo[:L//2400*2400].reshape(-1,2400); rm=np.sqrt((fr**2).mean(1)); V=np.sqrt((rm[rm>rm.max()*.1]**2).mean())
m=np.zeros((L+3*SR,2))
def put(s,t,g,p=0):
    a=int(t*SR); 
    if a<0 or a>=L: return
    s=s[:len(m)-a]; m[a:a+len(s),0]+=s*g*np.cos((p+1)*np.pi/4)*1.2; m[a:a+len(s),1]+=s*g*np.sin((p+1)*np.pi/4)*1.2
def scrape(d):
    n=int(d*SR); c=r.uniform(2100,3300); x=sosfilt(butter(2,[c*.62,min(9000,c*2.1)],'band',fs=SR,output='sos'),r.normal(size=n+2000))[2000:]
    k=np.arange(n)/SR; am=np.interp(k,np.linspace(0,d,max(4,int(d*70))),r.uniform(.35,1,max(4,int(d*70)))); e=np.minimum(1,k/.006)*np.minimum(1,(d-k)/.02); x=x*am*e; return x/np.sqrt((x**2).mean()+1e-9)
def tap():
    n=int(.05*SR); k=np.arange(n)/SR; f=r.uniform(850,1300); x=np.sin(2*np.pi*f*k)*np.exp(-k*170)+.7*np.sin(2*np.pi*f*2.37*k)*np.exp(-k*260)+.5*r.normal(size=n)*np.exp(-k*600); return x/np.abs(x).max()
db=lambda d:V*10**(d/20)
ns=0
# no scratching sound (Suraj, 29 Dec 2026: irritating). One quiet, soft tap when a new line of writing starts.
soft=['tap/soft','pro_tap/finger','knock/desk']; last=-9
for t,k in sorted(D['ev']):
    if not(k.startswith('chalk') or k=='stroke') or t-last<.9: continue
    last=t; q=np.asarray(bank(soft[ns%3]),float)[:int(.25*SR)]; q=sosfilt(butter(2,2600,'low',fs=SR,output='sos'),q); put(q/(np.sqrt((q[:2400]**2).mean())+1e-9),t,db(-20),0); ns+=1
R={'paper':(['swipe/paper','knock/desk'],-9),'pop':(['tap/soft'],-9),'match':(['swish/flick'],-15),'glass':(['tap/glass','mallet/glock'],-15),'ray':(['pro_zip/up'],-15),'draw':(['swipe/velvet'],-15),'reveal':(['notify/mid_tine'],-13),'ding':(['mallet/celesta'],-12),'glow':(['pluck/kalimba_soft'],-13)}
for t,k in D['ev']:
    if k not in R: continue
    for j,i in enumerate(R[k][0]):
        s=np.asarray(bank(i),float)[:int(1.6*SR)]; q=max(np.sqrt((s[z:z+2400]**2).mean()) for z in range(0,max(1,len(s)-2400),1200)); put(s/q,t+j*.12,db(R[k][1]),.2)
o=m[:L]+vo[:,None]; o[-int(.3*SR):]*=np.linspace(1,0,int(.3*SR))[:,None]; o/=max(1,np.abs(o).max()/.95)
F=['ffmpeg','-y','-v','error']; wav=f'/tmp/mx_{sub}.wav'; subprocess.run(F+['-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','acompressor=threshold=-18dB:ratio=2:attack=6:release=110:makeup=2dB,alimiter=limit=0.88',wav],input=o.astype(np.float32).tobytes())
j=subprocess.run(['ffmpeg','-hide_banner','-i',wav,'-af','loudnorm=I=-14:TP=-1.5:LRA=9:print_format=json','-f','null','-'],capture_output=True,text=True).stderr; j=json.loads(j[j.rindex('{'):j.rindex('}')+1])
subprocess.run(F+['-i',wav,'-af',f"loudnorm=I=-14:TP=-1.5:LRA=9:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true",'-ar',str(SR),'-c:a','aac','-b:a','256k',f'build/mix_{sub}.m4a']); os.remove(wav)
print('strokes',ns,'end',D['end']); print(subprocess.run(['ffmpeg','-hide_banner','-i',f'build/mix_{sub}.m4a','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr[-420:])

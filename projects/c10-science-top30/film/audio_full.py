"""python3 film/audio_full.py -> build/mix_top30.m4a : voice + one sound per action, rotated takes, no scratching, small paper slide + soft tap when a new question comes (Suraj, 30 Dec 2026)"""
import json,sys,os,subprocess,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt
sys.path.insert(0,'../../engine'); from earshot_bank import bank
SR=48000; T=json.load(open('TL.json')); D=json.load(open('build/ev_top30.json')); L=int(T['total']*SR); r=np.random.default_rng(4)
vo=np.zeros(L+SR,np.float32)
for q in T['order']:
    if q=='end': continue
    x=sf.read(f'build/v_{q}.wav',dtype='float32')[0]; a=int(T['Q'][q]['t0']*SR); vo[a:a+len(x)]+=x
vo=vo[:L]; fr=vo[:L//2400*2400].reshape(-1,2400); rm=np.sqrt((fr**2).mean(1)); V=np.sqrt((rm[rm>rm.max()*.1]**2).mean()); db=lambda d:V*10**(d/20)
m=np.zeros((L+4*SR,2),np.float32)
def put(s,t,g,p=0):
    a=int(t*SR)
    if 0<=a<L: s=s[:len(m)-a]; m[a:a+len(s),0]+=s*g*np.cos((p+1)*np.pi/4)*1.2; m[a:a+len(s),1]+=s*g*np.sin((p+1)*np.pi/4)*1.2
def noise(d,lo,hi,dec,at=.05):
    def f():
        n=int(d*SR); k=np.arange(n)/SR; return sosfilt(butter(2,[lo,hi],'band',fs=SR,output='sos'),r.normal(size=n))*np.minimum(1,k/at)*np.exp(-k*dec)
    f.id=(d,lo); return f
fl=noise(.55,180,1500,7); heat=noise(1.1,120,700,3.2,.25); fz=noise(1.0,2500,7500,3.5,.08); fz2=noise(.9,3200,8800,4,.08)
R={'paper':([['swipe/paper']],-8),'paper2':([['swipe/cloth']],-9),'pin':([['toggle/latch'],['toggle/rocker']],-9),'place':([['knock/wood'],['fit/land.light/finger_wood'],['knock/desk']],-8),'metal':([['fit/hit/bamboo_tok','tap/glass'],['tap/knuckle','pro_tap/glass']],-9),'metal2':([['fit/click/floss_lid','knock/plastic'],['toggle/on','knock/double']],-9),
'match':([[fl]],-10),'heat':([[heat]],-13),'fizz':([[fz]],-15),'fizz2':([[fz2]],-15),'bub':([['drip/bubble','drip/tiny'],['drip/bloop','drip/drop']],-11),'spark':([['glitch/chirp'],['pro_pop/tink']],-13),'buzz':([['glitch/data']],-15),'snap':([['shutter/snap'],['fit/snap/switch_flip']],-9),
'glass':([['tap/glass','mallet/glock'],['pro_tap/glass','mallet/celesta']],-11),'glass2':([['pro_tap/glass','mallet/glock']],-11),'dot':([['ui_pop/step'],['ui_pop/soft'],['pop/1']],-11),'dot2':([['ui_pop/blip'],['pop/3'],['ui_pop/boop']],-11),'pop':([['pro_pop_in/round'],['fit/pop/lip_pop'],['pop/2']],-9),'pop2':([['pro_pop_in/airy'],['fit/pop/mouth_plop'],['pop/4']],-9),
'num':([['pop/0'],['pro_pop/boop'],['ui_pop/wide']],-11),'num2':([['pro_pop/thup'],['ui_pop/fall'],['pro_pop/bloop']],-11),'stroke':([],0),'zip':([['pro_zip/up'],['swipe/flick'],['pro_zip/arc']],-13),'ray':([['swish/bright'],['swish/zing']],-12),'draw':([['mallet/flourish']],-13),'reveal':([['pro_shimmer/m3'],['pro_shimmer/m1'],['logo_sting/spark']],-11),'flip':([['swish/flick'],['swish/stick']],-10),'flip2':([['swish/cane'],['swipe/glide']],-11),
'label':([['pro_pop_in/round','pluck/kalimba_soft'],['pro_pop/double','mallet/pluck'],['pro_pop_in/knock','pluck/kalimba']],-10),'res':([['notify/mid_wood'],['mallet/marimba']],-10),'ding':([['mallet/up4'],['notify/mid_tine','mallet/celesta'],['mallet/flourish'],['fit/bell/small_bell']],-8),'ding2':([['mallet/up4','pro_shimmer/m1']],-8),
'wrong':([['glitch/mid'],['drip/bloop']],-12),'wrong2':([['drip/bloop']],-10),'stamp':([['knock/double'],['knock/snap'],['shutter/quick']],-9),'stamp2':([['knock/plastic']],-9),'ok':([['ui_pop/soft'],['pro_tap/finger'],['fit/tick/domino']],-11),'ok2':([['ui_pop/fall'],['tap/finger'],['toggle/micro']],-11),'wipe':([['swipe/cloth']],-12),'pause':([['toggle/on','ui_pop/soft']],-8),'glow':([['pro_shimmer/m1','pluck/kalimba'],['pro_shimmer/m3','pluck/kalimba_ring'],['logo_sting/soft_bloom']],-12)}
soft=['tap/soft','pro_tap/finger','knock/desk']; sc={}
def snd(i,n=2.2):
    if callable(i): s=i()
    elif i in sc: s=sc[i]
    else: s=sc[i]=np.asarray(bank(i),float)
    s=s[:int(n*SR)].copy(); q=max(np.sqrt((s[z:z+2400]**2).mean()) for z in range(0,max(1,len(s)-2400),1200)); h=min(4800,len(s)//3); s[-h:]*=np.linspace(1,0,h); return s/(q+1e-9)
last=-9; ns=0; cnt={}; miss=set(); lt={}
for t,k in sorted(D['ev']):
    if k.startswith('chalk') or k=='stroke':
        if t-last<1.1: continue
        last=t; q=sosfilt(butter(2,2600,'low',fs=SR,output='sos'),snd(soft[ns%3],.25)); put(q,t,db(-18)); ns+=1; continue
    if k not in R: miss.add(k); continue
    if t-lt.get(k,-9)<.05: continue
    lt[k]=t; tk,lv=R[k]; n=cnt.get(k,0); cnt[k]=n+1
    for z,i in enumerate(tk[n%len(tk)]): put(snd(i),t+z*.05,db(lv-z*3+[0,-1.2,.6][n%3]),[.3,-.2,.15,-.3][n%4])
NX=[['swipe/paper','ui_pop/soft'],['swipe/glide','pro_tap/finger'],['swipe/cloth','ui_pop/step'],['swish/cane','fit/land.light/finger_wood'],['swipe/paper','pop/1']]
for i in range(1,31):
    t=T['Q'][f'q{i}']['t0']; x,y=NX[(i-1)%5]; put(snd(x,.6),t+.03,db(-11),-.15); put(snd(y,.5),t+.42,db(-12),.1)
print('sounds',sum(cnt.values()),'taps',ns,'missing kinds',miss,'kinds',len(cnt))
o=m[:L]+vo[:,None]; o/=max(1,np.abs(o).max()/.95); wav='/tmp/mx.wav'; F=['ffmpeg','-y','-v','error']
subprocess.run(F+['-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','acompressor=threshold=-18dB:ratio=2:attack=6:release=110:makeup=2dB,alimiter=limit=0.88',wav],input=o.astype(np.float32).tobytes())
j=subprocess.run(['ffmpeg','-hide_banner','-i',wav,'-af','loudnorm=I=-14:TP=-1.5:LRA=9:print_format=json','-f','null','-'],capture_output=True,text=True).stderr; j=json.loads(j[j.rindex('{'):j.rindex('}')+1])
subprocess.run(F+['-i',wav,'-af',f"loudnorm=I=-14:TP=-1.5:LRA=9:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true",'-ar',str(SR),'-c:a','aac','-b:a','256k','build/mix_top30.m4a']); os.remove(wav)
e=subprocess.run(['ffmpeg','-hide_banner','-i','build/mix_top30.m4a','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr; print([l.strip() for l in e[-420:].splitlines() if 'I:' in l or 'Peak:' in l])

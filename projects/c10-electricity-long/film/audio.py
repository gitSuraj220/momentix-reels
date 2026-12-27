"""python3 film/audio.py -> build/mix.wav : voice + SFX (no music). Cues come from build/ev.json (written by film/snap.py)."""
import json,sys,os,subprocess,numpy as np,soundfile as sf
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/..'); sys.path.insert(0,'../../engine'); from earshot_bank import bank
SR=48000; D=json.load(open('build/ev.json')); TL=json.load(open('timeline.json'))['lines']; END=D['end']; L=int(END*SR)
vo=sf.read('build/vo.wav')[0]; vo=np.pad(vo,(0,max(0,L-len(vo))))[:L]
fr=vo[:L//2400*2400].reshape(-1,2400); rm=np.sqrt((fr**2).mean(1)); V=20*np.log10(np.sqrt((rm[rm>rm.max()*.1]**2).mean()))
# kind -> (takes rotated, level vs voice dB)
R={'switch':(['fit/snap/switch_flip'],-1),'pop':(['ui_pop/boop','pro_pop_in/round','drip/tiny','ui_pop/soft','pop/2','pro_pop/thup','ui_pop/step'],-14),'pin':(['fit/hit/bamboo_tok','fit/tick/domino'],-13),'cool':(['mallet/glock'],-13),
'hit':(['knock/snap','shutter/snap','cut_hit/punch'],-8),'why':(['cut_hit/punch','impact/punch'],-5),'slam':(['pro_impact/short','cut_hit/kick'],-6),'paper':(['swipe/paper'],-12),'stamp':(['knock/desk','cut_hit/punch','fit/land.light/finger_wood'],-6),
'neon':(['glitch/mid'],-14),'relay':(['toggle/latch','toggle/rocker','knock/plastic','toggle/on'],-10),'glow':(['pro_shimmer/m3','shimmer/m2','pro_shimmer/m1'],-16),'off':(['toggle/off'],-9),'count':(['pro_tap/glass','hover_tick/ping'],-12),
'write':(['swish/soft','pro_typing_run/soft','swipe/velvet','pro_typing_run/tick','swipe/glide'],-19),'ding':(['mallet/celesta','pluck/kalimba_soft','notify/mid_tine','mallet/marimba','drip/plink'],-13),'win':(['mallet/up4','mallet/flourish','pluck/kalimba_ring'],-11),
'swish':(['swish/flick','whoosh_fast/tight','swish/cane'],-13),'clunk':(['fit/key.space/thock_space','impact/metal','knock/double'],-8),'tick':(['click/thock','pro_tap/finger','tap/soft','fit/click/floss_lid','toggle/micro'],-15),'knock':(['knock/wood','tap/table','knock/plastic','tap/knuckle'],-9),
'snip':(['click/snap','fit/click/floss_lid'],-6),'stretch':(['pro_zip/up','pro_zip/arc'],-13),'tic':(['notify/mid_wood'],-7),'tock':(['toggle/latch'],-8),'burst':(['glitch/burst','impact/blast'],-6),'clink':(['pro_click/glass','tap/glass','click/tink','pro_tap/glass'],-9),
'spark':(['pro_typing_key/crackle','glitch/dropout','glitch/chirp'],-20),'fill':(['riser/snatch'],-15),'alarm':(['pro_notify/ding_1822'],-13),'down':(['pro_zip/down_warm'],-13),'print':(['pro_typing_run/standard'],-12),'shutter':(['shutter/dslr'],-7)}
m=np.zeros((L+6*SR,2)); n={}; last={}; used=0
rm50=lambda s:max(np.sqrt((s[j:j+2400]**2).mean()) for j in range(0,max(1,len(s)-2400),1200))
for t,k,g in sorted(D['ev']):
    if t-last.get(k,-9)<.07: continue
    last[k]=t; ids,lv=R[k]; i=n.get(k,0); n[k]=i+1; sid=ids[i%len(ids)]; s=np.asarray(bank(sid),float)[:int(3.2*SR)]; s=s*10**((V+lv-20*np.log10(rm50(s)+1e-9))/20); s/=max(1,np.abs(s).max()/.8)
    if k=='glow': s=s[:int(2.2*SR)]; s[-SR//2:]*=np.linspace(1,0,SR//2)
    p=[-.25,.2,0,.3,-.1][i%5]; a=int(t*SR)
    if a>=L: continue
    e=min(len(m),a+len(s)); s=s[:e-a]; m[a:e,0]+=s*np.cos((p+1)*np.pi/4); m[a:e,1]+=s*np.sin((p+1)*np.pi/4); used+=1
T=np.arange(L)/SR; w=lambda id,x,k=1:[q for q in TL[id]['w'] if q[0]==x][k-1][1]; G=10**(V/20)
# things that sound on screen: heater hum, a bird, running water, the disc of the meter
on=w('hook1','heater')+.25; un=TL['hook3']['s']-.2; env=np.interp(T,[0,on,on+2.2,5,6.8,8,un-1.6,un-1.55,un,un+1,TL['map1']['s'],TL['map1']['s']+2,TL['heat1']['s'],TL['heat1']['s']+1.5,TL['heat3']['e'],TL['heat3']['e']+1],[0,0,1,1,.35,.6,.6,0,0,.5,.4,0,0,.9,.6,0]); hum=sum(a*np.sin(2*np.pi*f*T+f) for f,a in[(100,1),(200,.45),(300,.2)])*(1+.1*np.sin(2*np.pi*.9*T)); m[:L]+=(hum*env*G*.075)[:,None]
for b in(TL['volt5']['s']+.9,w('volt5','kyunki')-.45,TL['volt6']['s']-.35):
    for j in range(3):
        k=np.arange(int(.085*SR))/SR; f=3300+900*np.sin(2*np.pi*14*k+j)-3500*k; c=np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*k/.085)**2; a=int((b+j*.13)*SR); m[a:a+len(k)]+=(c*G*.16)[:,None]*[.6,.9]
rng=np.random.default_rng(5); a0,a1=w('volt1','oonchi'),TL['volt1']['e']+.2; N=int((a1-a0)*SR); x=np.fft.irfft(np.fft.rfft(rng.standard_normal(N))*np.exp(-((np.fft.rfftfreq(N,1/SR)-900)/700)**2),N); x/=np.abs(x).max(); x*=(.6+.4*np.interp(np.arange(N),np.arange(0,N,2400),rng.uniform(0,1,len(np.arange(0,N,2400)))))*np.minimum(1,np.minimum(np.arange(N)/(SR*.4),np.arange(N)[::-1]/(SR*.3))); m[int(a0*SR):int(a0*SR)+N]+=(x*G*.3)[:,None]
o=m[:L]+vo[:,None]; o[-int(.4*SR):]*=np.linspace(1,0,int(.4*SR))[:,None]; o/=max(1,np.abs(o).max()/.95)
subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','acompressor=threshold=-18dB:ratio=2.2:attack=6:release=110:makeup=2dB,alimiter=limit=0.88','build/pre.wav'],input=o.astype(np.float32).tobytes())
r=subprocess.run(['ffmpeg','-hide_banner','-i','build/pre.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=9:print_format=json','-f','null','-'],capture_output=True,text=True).stderr; j=json.loads(r[r.rindex('{'):r.rindex('}')+1])
subprocess.run(['ffmpeg','-y','-v','error','-i','build/pre.wav','-af',f"loudnorm=I=-14:TP=-1.5:LRA=9:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true",'-ar',str(SR),'build/mix.wav'])
subprocess.run(['ffmpeg','-y','-v','error','-i','build/mix.wav','-c:a','aac','-b:a','256k','build/mix.m4a'])
print('cues',used,'voice',round(V,1),'dB'); print(subprocess.run("ffmpeg -hide_banner -i build/mix.wav -af ebur128=peak=true -f null - 2>&1 | tail -12 | grep -E 'I:|LRA:|Peak:'; ls -la build/mix.*",shell=True,capture_output=True,text=True).stdout)

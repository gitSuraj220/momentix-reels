"""python3 film/audio.py yt|ig -> build/mix_<ver>.wav/.m4a : voice + SFX, no music, no sound on a new trap"""
import json,sys,os,subprocess,numpy as np,soundfile as sf
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/..'); sys.path.insert(0,'../../engine'); from earshot_bank import bank
V_=sys.argv[1]; SR=48000; D=json.load(open(f'build/ev_{V_}.json')); END=D['end']; L=int(END*SR)
vo=sf.read(f'build/vo_{V_}.wav')[0]; vo=np.pad(vo,(0,max(0,L-len(vo))))[:L]
fr=vo[:L//2400*2400].reshape(-1,2400); rm=np.sqrt((fr**2).mean(1)); V=20*np.log10(np.sqrt((rm[rm>rm.max()*.1]**2).mean()))
R={'fall':(['pro_zip/down_warm'],-14),'land':(['knock/desk'],-4),'slam':(['pro_impact/short','cut_hit/kick','impact/punch'],-3),'debris':(['fit/tick/domino'],-13),
'pop':(['ui_pop/boop','pro_pop_in/round','drip/tiny','ui_pop/soft','pop/2','pro_pop/thup','ui_pop/step'],-12),'hit':(['knock/snap','shutter/snap','cut_hit/punch'],-7),'why':(['mallet/marimba','fit/hit/bamboo_tok','pluck/kalimba_soft'],-9),
'paper':(['swipe/paper'],-9),'write':(['pro_typing_run/soft','pro_typing_run/tick'],-15),'ding':(['mallet/celesta','pluck/kalimba_soft','notify/mid_tine','drip/plink','mallet/glock'],-12),'win':(['mallet/up4','mallet/flourish'],-9),
'stretch':(['pro_zip/up'],-9),'tick':(['click/thock','pro_tap/finger','tap/soft','fit/click/floss_lid','toggle/micro'],-13),'slash':(['swish/flick','swish/cane'],-8),'galat':(['cut_hit/punch','pro_impact/short'],-4),
'flip':(['whoosh_fast/tight','swish/cane'],-10),'clunk':(['fit/key.space/thock_space','impact/metal'],-7),'down':(['pro_zip/down_warm'],-12),'dim':(['toggle/off'],-9),'key':(['pro_typing_key/crackle','click/thock','toggle/micro','tap/soft'],-15),
'tic':(['notify/mid_wood'],-13),'tock':(['toggle/latch'],-14),'stamp':(['fit/land.light/finger_wood'],-6),'send':(['swish/soft'],-9),'notify':(['pro_notify/ding_1822'],-12)}
m=np.zeros((L+6*SR,2)); n={}; last={}; used=0; miss=set()
rm50=lambda s:max(np.sqrt((s[j:j+2400]**2).mean()) for j in range(0,max(1,len(s)-2400),1200))
for t,k,g in sorted(D['ev']):
    if t-last.get(k,-9)<.045: continue
    last[k]=t; ids,lv=R[k]; i=n.get(k,0); n[k]=i+1; s=np.asarray(bank(ids[i%len(ids)]),float)[:int(1.6*SR)]; s=s*10**((V+lv-20*np.log10(rm50(s)+1e-9))/20); s/=max(1,np.abs(s).max()/.8); s[-4800:]*=np.linspace(1,0,min(4800,len(s)))[-len(s[-4800:]):]
    p=[-.2,.18,0,.25,-.1][i%5]; a=int(t*SR); e=min(len(m),a+len(s)); s=s[:e-a]
    if a<L: m[a:e,0]+=s*np.cos((p+1)*np.pi/4); m[a:e,1]+=s*np.sin((p+1)*np.pi/4); used+=1
# weight under the falling 7 (short sub drop on landing)
k=np.arange(int(.45*SR))/SR; f=78*np.exp(-k*5)+38; sub=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-k*8)*10**(V/20)*1.5; a=int(.78*SR); m[a:a+len(k)]+=sub[:,None]
o=m[:L]+vo[:,None]; o[-int(.25*SR):]*=np.linspace(1,0,int(.25*SR))[:,None]; o/=max(1,np.abs(o).max()/.95)
F=['ffmpeg','-y','-v','error']; subprocess.run(F+['-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','acompressor=threshold=-18dB:ratio=2.2:attack=6:release=110:makeup=2dB,alimiter=limit=0.88','build/pre.wav'],input=o.astype(np.float32).tobytes())
r=subprocess.run(['ffmpeg','-hide_banner','-i','build/pre.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=9:print_format=json','-f','null','-'],capture_output=True,text=True).stderr; j=json.loads(r[r.rindex('{'):r.rindex('}')+1])
subprocess.run(F+['-i','build/pre.wav','-af',f"loudnorm=I=-14:TP=-1.5:LRA=9:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true",'-ar',str(SR),f'build/mix_{V_}.wav'])
subprocess.run(F+['-i',f'build/mix_{V_}.wav','-c:a','aac','-b:a','256k',f'build/mix_{V_}.m4a']); print(V_,'cues',used,n); print(subprocess.run(f"ffmpeg -hide_banner -i build/mix_{V_}.wav -af ebur128=peak=true -f null - 2>&1 | tail -12 | grep -E 'I:|Peak:'",shell=True,capture_output=True,text=True).stdout)

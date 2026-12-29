"""python3 film/audio.py sub ver -> build/mix_<sub>_<ver>.m4a : voice + SFX, no music, no sound on a topic change"""
import json,sys,os,subprocess,numpy as np,soundfile as sf
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/..'); sys.path.insert(0,'../../engine'); from earshot_bank import bank
S_,V_=sys.argv[1:3]; SR=48000; D=json.load(open(f'build/ev_{S_}_{V_}.json')); END=D['end']; L=int(END*SR); off=3
vo=sf.read(f'build/vo_{S_}_{V_}.wav')[0]; vo=np.pad(vo,(0,max(0,L-len(vo))))[:L]
fr=vo[:L//2400*2400].reshape(-1,2400); rm=np.sqrt((fr**2).mean(1)); V=20*np.log10(np.sqrt((rm[rm>rm.max()*.1]**2).mean()))
R={'block':(['knock/desk','fit/land.light/finger_wood','knock/snap','fit/hit/bamboo_tok','click/thock','tap/soft'],-13),'slam':(['pro_impact/short','cut_hit/kick','impact/punch','cut_hit/punch'],-4),'hit':(['knock/snap','shutter/snap','cut_hit/punch','impact/punch'],-7),
'stamp':(['fit/land.light/finger_wood','knock/desk','cut_hit/kick','shutter/snap'],-7),'land':(['knock/desk','impact/punch'],-6),'paper':(['swipe/paper'],-9),
'pop':(['ui_pop/boop','pro_pop_in/round','drip/tiny','ui_pop/soft','pop/2','pro_pop/thup','ui_pop/step'],-12),'write':(['pro_typing_run/soft','pro_typing_run/tick'],-15),'tick':(['click/thock','pro_tap/finger','tap/soft','fit/click/floss_lid','toggle/micro'],-13),
'ding':(['mallet/celesta','pluck/kalimba_soft','notify/mid_tine','drip/plink','mallet/glock','mallet/up4'],-12),'why':(['mallet/marimba','fit/hit/bamboo_tok','pluck/kalimba_soft'],-9),'slash':(['swish/flick'],-8),'galat':(['cut_hit/punch','pro_impact/short'],-5),
'key':(['pro_typing_key/crackle','click/thock','toggle/micro','tap/soft'],-15),'send':(['swish/soft'],-9),'pull':(['pro_zip/up'],-10),'up':(['pro_zip/up'],-12),'click':(['toggle/latch','fit/click/floss_lid','toggle/off'],-10),'split':(['swish/cane'],-9),'chain':(['fit/tick/domino','knock/snap','tap/glass','fit/hit/bamboo_tok'],-13),'metal':(['impact/metal'],-9),'brk':(['pro_impact/short','impact/punch'],-5),'fly':(['swish/cane','swish/stick','swish/flick','whoosh_fast/whip'],-12),'lit':(['pro_hover_tick/glass','hover_tick/mid','pro_click/glass','pro_hover_tick/ping'],-15),'flip':(['swipe/paper'],-9),'pencil':(['pro_typing_run/soft','swipe/paper','swish/soft','pro_typing_run/tick'],-19),'card':(['tap/soft','knock/desk','click/thock','ui_pop/soft','fit/hit/bamboo_tok'],-14),'beat':(['cut_hit/kick'],-15),'snip':(['shutter/snap'],-9)}
m=np.zeros((L+6*SR,2)); n={k:off for k in R}; last={}; used=0; cnt={}
rm50=lambda s:max(np.sqrt((s[j:j+2400]**2).mean()) for j in range(0,max(1,len(s)-2400),1200))
for t,k,g in sorted(D['ev']):
    if t-last.get(k,-9)<.04: continue
    last[k]=t; ids,lv=R[k]; i=n[k]; n[k]=i+1; cnt[k]=cnt.get(k,0)+1; s=np.asarray(bank(ids[i%len(ids)]),float)[:int(1.4*SR)]; s=s*10**((V+lv+[0,-1.5,.8,-.8][i%4]-20*np.log10(rm50(s)+1e-9))/20); s/=max(1,np.abs(s).max()/.8); q=min(4800,len(s)); s[-q:]*=np.linspace(1,0,q)
    p=[-.25,.2,0,.3,-.12][i%5]; a=int(t*SR); e=min(len(m),a+len(s)); s=s[:e-a]
    if a<L: m[a:e,0]+=s*np.cos((p+1)*np.pi/4); m[a:e,1]+=s*np.sin((p+1)*np.pi/4); used+=1
k=np.arange(int(.45*SR))/SR; f=78*np.exp(-k*5)+38; sub=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-k*8)*10**(V/20)
for t,kk,g in D['ev']:
    if kk=='slam': a=int(t*SR); e=min(len(m),a+len(k)); m[a:e]+=sub[:e-a,None]
o=m[:L]+vo[:,None]; o[-int(.25*SR):]*=np.linspace(1,0,int(.25*SR))[:,None]; o/=max(1,np.abs(o).max()/.95)
F=['ffmpeg','-y','-v','error']; pre=f'/tmp/pre_{S_}_{V_}.wav'; wav=f'build/mix_{S_}_{V_}.wav'
subprocess.run(F+['-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','acompressor=threshold=-18dB:ratio=2.2:attack=6:release=110:makeup=2dB,alimiter=limit=0.88',pre],input=o.astype(np.float32).tobytes())
r=subprocess.run(['ffmpeg','-hide_banner','-i',pre,'-af','loudnorm=I=-14:TP=-1.5:LRA=9:print_format=json','-f','null','-'],capture_output=True,text=True).stderr; j=json.loads(r[r.rindex('{'):r.rindex('}')+1])
subprocess.run(F+['-i',pre,'-af',f"loudnorm=I=-14:TP=-1.5:LRA=9:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true",'-ar',str(SR),wav])
subprocess.run(F+['-i',wav,'-c:a','aac','-b:a','256k',f'build/mix_{S_}_{V_}.m4a']); x=sf.read(wav)[0]; import pyloudnorm as pl
print(S_,V_,'end',END,'cues',used,'LUFS',round(pl.Meter(SR).integrated_loudness(x),1),'peak',round(20*np.log10(np.abs(x).max()),1)); os.remove(pre); os.remove(wav)

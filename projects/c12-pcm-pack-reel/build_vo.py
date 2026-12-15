"""PCM pack reel: a1 (Anika) + s1, s2 (Suraj) -> squeeze long pauses -> speed up -> vo/vo_full.wav + vo/segs.json"""
import subprocess, numpy as np, json, sys
SR = 48000; SPEED = float(sys.argv[1]) if len(sys.argv) > 1 else 1.22; MAXGAP = 0.13; TURN = 0.16
L = lambda f: np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
def squeeze(x):
    hop=480; e=np.array([np.sqrt((x[i:i+hop]**2).mean()) for i in range(0,len(x),hop)]); q=e<10**(-42/20); out=[]; i=0; n=len(e)
    while i<n:
        j=i
        while j<n and q[j]==q[i]: j+=1
        seg=x[i*hop:j*hop]
        if q[i] and (j-i)*hop/SR>MAXGAP: k=int(MAXGAP*SR/2); seg=np.concatenate([seg[:k],seg[-k:]])
        out.append(seg); i=j
    y=np.concatenate(out); nz=np.where(np.abs(y)>10**(-40/20))[0]; return y[max(0,nz[0]-480):nz[-1]+1200]
def speedx(y,sp): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af',f'atempo={sp}','-f','f32le','-'],input=y.tobytes(),capture_output=True).stdout,np.float32)
def speed(y): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af',f'atempo={SPEED}','-f','f32le','-'],input=y.tobytes(),capture_output=True).stdout,np.float32)
parts=[]; segs=[]; t=0.25
SP={'a1':1.1,'s1':SPEED,'s2':SPEED}
for name in ['a1','s1','s2']:
    SPEED_=SP[name]
    y=speedx(squeeze(L(f'vo/{name}.mp3')),SPEED_); y=y/np.abs(y).max()*0.89
    segs.append({'id':name,'s':round(t,3),'e':round(t+len(y)/SR,3)}); parts+= [y, np.zeros(int(TURN*SR),np.float32)]; t+=len(y)/SR+TURN
z=np.concatenate([np.zeros(int(.25*SR),np.float32)]+parts+[np.zeros(int(.9*SR),np.float32)])
subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','vo/vo_full.wav'],input=z.tobytes())
json.dump(segs,open('vo/segs.json','w')); print('duration',round(len(z)/SR,2)); print(segs)

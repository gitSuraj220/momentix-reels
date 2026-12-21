"""Life Processes: segments -> squeeze long pauses -> speed -> vo/vo_full.wav + vo/segs.json"""
import subprocess, numpy as np, json, sys
from segs import SEGS
SR = 48000; SPM = float(sys.argv[1]) if len(sys.argv) > 1 else 1.08; MAXGAP = 0.22; TURN = 0.35
BIG = {'s03','s13','s14','s19','s20','s21','s27','s28','s32','s33','s34','s07','s25','s31'}  # extra breath after these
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
parts=[]; segs=[]; t=0.5
for sid, spk, _ in SEGS:
    y=speedx(squeeze(L(f'vo/{sid}.mp3')), SPM); y=y/np.abs(y).max()*0.89
    segs.append({'id':sid,'s':round(t,3),'e':round(t+len(y)/SR,3)})
    gap = 3.3 if sid.endswith('q') else TURN + (0.45 if sid in BIG else 0)
    parts+= [y, np.zeros(int(gap*SR),np.float32)]; t+=len(y)/SR+gap
z=np.concatenate([np.zeros(int(.5*SR),np.float32)]+parts+[np.zeros(int(2.5*SR),np.float32)])
subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','vo/vo_full.wav'],input=z.tobytes())
json.dump(segs,open('vo/segs.json','w')); print('duration',round(len(z)/SR,2))

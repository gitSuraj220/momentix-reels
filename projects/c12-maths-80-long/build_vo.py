"""Maths 80/80 long: segments -> squeeze long pauses -> speed -> vo/vo_full.wav + vo/segs.json"""
import subprocess, numpy as np, json, sys
from segs import SEGS
SR = 48000; SPM = float(sys.argv[1]) if len(sys.argv) > 1 else 1.15; SPF = 1.05; MAXGAP = 0.2; TURN = 0.3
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
parts=[]; segs=[]; t=0.6
for sid, spk, _ in SEGS:
    y=speedx(squeeze(L(f'vo/{sid}.mp3')), SPM if spk=='M' else SPF); y=y/np.abs(y).max()*0.89
    segs.append({'id':sid,'spk':spk,'s':round(t,3),'e':round(t+len(y)/SR,3)}); gap=TURN+(0.45 if sid in ('m03','m05','m06','m07','m08','m09','m10','m11','m12','m13','m14','m15','m16','m17','m18','m19','m20') else 0)
    parts+= [y, np.zeros(int(gap*SR),np.float32)]; t+=len(y)/SR+gap
z=np.concatenate([np.zeros(int(.6*SR),np.float32)]+parts+[np.zeros(int(2.0*SR),np.float32)])
subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','vo/vo_full.wav'],input=z.tobytes())
json.dump(segs,open('vo/segs.json','w')); print('duration',round(len(z)/SR,2))

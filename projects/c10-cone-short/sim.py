"""100 steel balls (r .5 cm) into a full cone (h 8, r 5 cm). Units: cm. Writes film/balls.bin (int16, .01 mm? -> 1/2000 cm) frames x 100 x 3, 30 fps, plus splash frames."""
import numpy as np, json
from numba import njit
N=100; R=.5; H=8.; RT=5.; FPS=30; SUB=160; dt=1/FPS/SUB
sa=RT/np.hypot(RT,H); ca=H/np.hypot(RT,H)   # cone half angle: wall normal (toward axis) = (-ca*er, +sa)
rate=100/4.3; rng=np.random.default_rng(7)
t0=np.arange(N)/rate+rng.uniform(0,.03,N); X0=np.stack([rng.uniform(-1.3,1.3,N),np.full(N,H+4.2),rng.uniform(-1.3,1.3,N)],1)
@njit(cache=False)
def run(P,V,t0,nf,SUB,dt,R,H,sa,ca):
    N=len(P); O=np.zeros((nf,N,3)); hit=-np.ones(N); g=981*.55
    for f in range(nf):
        for s in range(SUB):
            t=(f+s/SUB)/30
            F=np.zeros((N,3))
            for i in range(N):
                if t<t0[i]: continue
                wet=P[i,1]<H; F[i,1]-=g*(.87 if wet else 1.)
                k=9. if wet else .1
                F[i]-=k*V[i]
                rr=np.hypot(P[i,0],P[i,2]); d=(P[i,1]*sa-rr*ca)-R   # distance to wall minus radius
                if d<0 and P[i,1]<H+.3:
                    n=np.array([-(P[i,0]/(rr+1e-9))*ca,sa,-(P[i,2]/(rr+1e-9))*ca]); vn=(V[i]*n).sum(); F[i]+=n*(-d*2.2e5-vn*420.); vt=V[i]-vn*n; F[i]-=vt*25.
                for j in range(i+1,N):
                    if t<t0[j]: continue
                    q=P[i]-P[j]; L=(q*q).sum()
                    if L<4*R*R and L>1e-9:
                        L=np.sqrt(L); n=q/L; pen=2*R-L; vr=V[i]-V[j]; vn=(vr*n).sum(); ff=n*(pen*2.2e5-vn*420.)-(vr-vn*n)*22.; F[i]+=ff; F[j]-=ff
            for i in range(N):
                if t<t0[i]: continue
                V[i]+=F[i]*dt; P[i]+=V[i]*dt
                if hit[i]<0 and P[i,1]<H: hit[i]=t
        O[f]=P
    return O,hit
nf=30*7; O,h=run(X0.copy(),np.zeros((N,3))-np.array([0,110.,0]),t0,nf,SUB,dt,R,H,sa,ca)
top=O[-1][:,1].max(); rr=np.hypot(O[-1][:,0],O[-1][:,2]); wall=(O[-1][:,1]*sa-rr*ca-R).min(); D=np.linalg.norm(O[-1][:,None]-O[-1][None],axis=2)+np.eye(N)*9
print('pile top',top.round(2),'min y',O[-1][:,1].min().round(2),'wall gap',wall.round(3),'closest',D.min().round(3),'moving',np.abs(O[-1]-O[-10]).max().round(3),'last hit',h.max().round(2),'nan',np.isnan(O).any(), 'outside',(rr>5).sum())
np.round(O*2000).clip(-32767,32767).astype('<i2').tofile('film/balls.bin'); json.dump({'hit':np.sort(h).round(3).tolist(),'t0':t0.round(3).tolist(),'nf':nf},open('film/balls.json','w'))

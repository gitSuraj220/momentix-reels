"""python3 film/student.py -> build/student.mp4 : hook frames 524..680. The laptop plays our own board video, the camera pulls back to the student, he pauses it and solves."""
import cv2,numpy as np,subprocess
SRC='/mnt/user-data/uploads/Downloads/C10_Science_Top30/_work/c10_student.mp4'; VID='build/Sample_Q14_Green_Board.mp4'
F0,F1=524,681; TP=19.93; W,H=1920,1080
def rd(p):
    c=cv2.VideoCapture(p); o=[]
    while 1:
        k,f=c.read()
        if not k: break
        o.append(f)
        if len(o)>330: break
    return o,c.get(cv2.CAP_PROP_FPS)
S,sf=rd(SRC); B,bf=rd(VID); print(len(S),sf,len(B),bf)
def quad(f):
    b,g,r=[f[...,i].astype(int) for i in range(3)]; m=((g>150)&(r<90)&(b<90)).astype(np.uint8); m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((5,5)))
    c=max(cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0],key=cv2.contourArea)[:,0,:].astype(np.float32); x0,y0=c.min(0); x1,y1=c.max(0)
    # one straight line per side, then intersect
    hull=cv2.approxPolyDP(cv2.convexHull(c),8,True)[:,0,:].astype(np.float32); s=hull.sum(1); d=hull[:,0]-hull[:,1]
    q=np.array([hull[s.argmin()],hull[d.argmax()],hull[s.argmax()],hull[d.argmin()]]); L=[]
    for i in range(4):
        a,b_=q[i],q[(i+1)%4]; n=np.array([-(b_-a)[1],(b_-a)[0]]); n/=np.linalg.norm(n); u=((c-a)@(b_-a))/((b_-a)@(b_-a)); P=c[(abs((c-a)@n)<5)&(u>.08)&(u<.92)]; vx,vy,px,py=cv2.fitLine(P,cv2.DIST_HUBER,0,.01,.01)[:,0]; L.append(np.cross([px,py,1],[px+vx,py+vy,1]))
    o=[]
    for i in range(4): p=np.cross(L[i-1],L[i]); o.append(p[:2]/p[2])
    return np.array(o,np.float32)
Q=np.array([quad(S[i]) for i in range(0,len(S),12)]); print('quad drift px',np.abs(Q-Q[0]).max().round(2)); q=np.median(Q,0); cen=q.mean(0); q=cen+(q-cen)*1.012; print(q.round(1))
CW,CH=1920,1200; box=np.array([[0,0],[CW,0],[CW,CH],[0,CH]],np.float32); Qf=q*1.5; Q0=np.array([[0,-60],[W,-60],[W,H+60],[0,H+60]],np.float32)
lin=lambda t,a,b:min(1,max(0,(t-a)/(b-a))); eio=lambda u:u*u*u*(u*(6*u-15)+10)
def sframe(t): # looks at the laptop until the pause, then writes
    a=.85
    if t<TP: k=(t-F0/30)/a; u=a*(k%2 if k%2<1 else 2-k%2); 
    else: u=u0+(t-TP)*1.5
    x=min(len(S)-1.001,u*sf); i=int(x); return S[int(round(x))]
k=(TP-F0/30)/.85; u0=.85*(k%2 if k%2<1 else 2-k%2)
p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','30','-i','-','-c:v','libx264','-crf','19','-preset','slow','-maxrate','5200k','-bufsize','5000k','-g','15','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709','-movflags','+faststart','build/student.mp4'],stdin=subprocess.PIPE)
for f in range(F0,F1):
    t=f/30; bg=sframe(t).astype(np.float32); mx=np.maximum(bg[...,0],bg[...,2]); bg[...,1]=np.minimum(bg[...,1],mx*1.06+4); bg=np.clip(bg,0,255).astype(np.uint8)
    c=np.zeros((CH,CW,3),np.uint8); vt=6.6+min(t,TP)-F0/30; c[60:60+1080]=B[min(len(B)-1,int(round(vt*bf)))]
    z=lin(t,17.75,18.4); 
    if z>0: # simple player bar + pause
        ov=c.copy(); cv2.rectangle(ov,(0,1010),(CW,1140),(0,0,0),-1); c=cv2.addWeighted(ov,.45*z,c,1-.45*z,0); cv2.line(c,(60,1085),(1860,1085),(150,150,150),12); X=int(60+1800*(.18+.02*(min(t,TP)-17.5))); cv2.line(c,(60,1085),(X,1085),(40,40,235),12); cv2.circle(c,(X,1085),20,(40,40,235),-1,cv2.LINE_AA)
    pa=lin(t,TP,TP+.22)
    if pa>0:
        s=1+.25*np.sin(pa*np.pi); c=cv2.addWeighted(np.zeros_like(c),.32*pa,c,1-.32*pa,0); R=int(210*s*min(1,.4+.6*pa)); cv2.circle(c,(960,770),R,(35,35,225),-1,cv2.LINE_AA)
        for x in(-1,1): cv2.rectangle(c,(int(960+x*R*.3-R*.13),int(770-R*.45)),(int(960+x*R*.3+R*.13),int(770+R*.45)),(255,255,255),-1,cv2.LINE_AA)
    u=eio(lin(t,17.62,18.95)); g=1+.045*lin(t,18.9,22.7); C=np.array([[W*.52,H*.55]],np.float32); E=C+(Qf-C)*g
    P=(Q0*(1-u)+E*u).astype(np.float32); M=cv2.getPerspectiveTransform(q.astype(np.float32),P)
    o=cv2.warpPerspective(bg,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); o=cv2.addWeighted(o,1.28,cv2.GaussianBlur(o,(0,0),2.2),-.28,0)
    N=cv2.getPerspectiveTransform(box,P); sh=max(1,CW/np.linalg.norm(P[1]-P[0])); cc=cv2.GaussianBlur(c,(0,0),sh*.38) if sh>1.3 else c
    sc=cv2.warpPerspective(cc,N,(W,H),flags=cv2.INTER_LINEAR); m=cv2.warpPerspective(np.full((CH,CW),255,np.uint8),N,(W,H),flags=cv2.INTER_LINEAR); m=cv2.GaussianBlur(m,(0,0),.8)[...,None]/255.
    p.stdin.write((o*(1-m)+sc*m).clip(0,255).astype(np.uint8).tobytes())
p.stdin.close(); p.wait()

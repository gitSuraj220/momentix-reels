import subprocess,json,base64,io,numpy as np
from PIL import Image,ImageDraw
P='../c12-maths-crash/pyq/'
def pg(f,n,d): return Image.open(io.BytesIO(subprocess.run(['pdftoppm','-r',str(d),'-f',str(n),'-l',str(n),'-png',P+f],capture_output=True).stdout)).convert('RGB')
def mark(im,y0,y1,x0,x1):
    a=np.asarray(im).astype(float); a[y0:y1,x0:x1]*=np.array([1,.90,.30]); return Image.fromarray(a.clip(0,255).astype('uint8'))
a=pg('M2024_65-1-1.pdf',17,340).crop((480,1040,1700,1276)); a=mark(a,122,217,20,1190)
b=pg('M2026_65-1-1.pdf',19,340).crop((505,640,1595,826)); 
b=mark(b,100,176,30,1062)
a.save('build/im/q24.png'); b.save('build/im/q26.png')
page=pg('M2026_65-1-1.pdf',5,150)
page.save('build/im/page.png')
h=Image.open('/mnt/user-data/uploads/Downloads/c12_hall.jpg').convert('RGB'); s=h.width/418*742/742
w0=h.width/418
Q=[((x-547)*w0,y*w0) for x,y in [(637,458),(761,447),(809,545),(645,572)]]
src=pg('M2026_65-1-1.pdf',3,150); W,H=src.size
A=[];B=[]
for (X,Y),(u,v) in zip(Q,[(0,0),(W,0),(W,H),(0,H)]): A+=[[X,Y,1,0,0,0,-u*X,-u*Y],[0,0,0,X,Y,1,-v*X,-v*Y]]; B+=[u,v]
k=np.linalg.solve(np.array(A),np.array(B)); wp=src.transform(h.size,Image.PERSPECTIVE,tuple(k),Image.BICUBIC,fillcolor=(255,255,255))
m=np.asarray(wp).astype(float)/255; H2=np.asarray(h).astype(float); Image.fromarray((H2*(.12+.88*m)).clip(0,255).astype('uint8')).save('build/im/hall.jpg',quality=88)

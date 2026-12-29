"""python3 film/pack.py sub -> build/assets_<sub>.js/.json (fonts + images)"""
import sys,json,base64,io,os
from PIL import Image
s=sys.argv[1]; L={'m30':{'book':('book.jpg',1080,86),'cover':('cover.jpg',936,88),'pq':('pq.jpg',900,82),'pyq':('pyq.jpg',900,82),'sqp':('sqp.jpg',900,82),'sol':('sol.jpg',900,80),'p26':('p26.jpg',700,80)}}.get(s,{}); I={}
if os.path.exists(f'build/im/sheet_{s}.png'): L={**L,'sheet':(f'sheet_{s}.png',620,82)}
import glob
for p in sorted(glob.glob('build/im/still_*.jpg')): L[os.path.basename(p)[:-4]]=(os.path.basename(p),560,84)
for k,(f,w,q) in L.items():
    im=Image.open('build/im/'+f).convert('RGB'); im=im.resize((w,round(im.height*w/im.width)),Image.LANCZOS); b=io.BytesIO(); im.save(b,'JPEG',quality=q); I[k]=base64.b64encode(b.getvalue()).decode()
A={'fonts':json.load(open('build/fonts.json')),'img':I}; json.dump(A,open(f'build/assets_{s}.json','w')); open(f'build/assets_{s}.js','w').write('window.AS='+json.dumps(A)); print(s,os.path.getsize(f'build/assets_{s}.json'))

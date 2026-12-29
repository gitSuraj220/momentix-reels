"""python3 film/pack.py sub -> build/assets_<sub>.js/.json (fonts + images)"""
import sys,json,base64,io,os
from PIL import Image
s=sys.argv[1]; L={'maths':{'hall':('hall.jpg',1296,84),'page':('page.png',1100,78),'q24':('q24.png',1220,88),'q26':('q26.png',1090,88)}}.get(s,{}); I={}
if os.path.exists(f'build/im/sheet_{s}.png'): L={**L,'sheet':(f'sheet_{s}.png',620,82)}
for k,(f,w,q) in L.items():
    im=Image.open('build/im/'+f).convert('RGB'); im=im.resize((w,round(im.height*w/im.width)),Image.LANCZOS); b=io.BytesIO(); im.save(b,'JPEG',quality=q); I[k]=base64.b64encode(b.getvalue()).decode()
A={'fonts':json.load(open('build/fonts.json')),'img':I}; json.dump(A,open(f'build/assets_{s}.json','w')); open(f'build/assets_{s}.js','w').write('window.AS='+json.dumps(A)); print(s,os.path.getsize(f'build/assets_{s}.json'))

"""heater cut out of the film's 3D world (transparent PNG): python3 film/cut.py -> build/cut_*.png"""
import threading,http.server,socketserver,base64
from playwright.sync_api import sync_playwright
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
s=socketserver.ThreadingTCPServer(('127.0.0.1',0),H); threading.Thread(target=s.serve_forever,daemon=True).start()
JS='''([px,py,pz,tx,ty,tz,fov])=>{F.render(11.4);const C=CORE,T=C.THREE,sc=C.sc,R=C.R,b=new T.Box3(),v=new T.Vector3();const hid=[];
sc.children.forEach(o=>{if(o.isLight||o.isLightTarget)return;let keep=false;if(o.isInstancedMesh){keep=o===C.balls}else if(o.isMesh){b.setFromObject(o);b.getSize(v);keep=b.min.x>-7.7&&b.max.x<7.7&&b.max.y<5&&b.min.z>-3.2&&b.max.z<2.2&&b.min.y>-.05&&v.y>.03}if(!keep&&o.visible){hid.push(o);o.visible=false}});
sc.fog=null;C.pvc.uniforms.c.value.set('#0066ff');{const m=new T.Matrix4(),q=new T.Vector3(),z=new T.Matrix4().makeScale(0,0,0);for(let i=0;i<C.NB;i++){C.balls.getMatrixAt(i,m);q.setFromMatrixPosition(m);if(q.z<-2||Math.abs(q.x)>7.3)C.balls.setMatrixAt(i,z)}C.balls.instanceMatrix.needsUpdate=true;C.balls.material.color.setRGB(1,.62,.02);C.balls.material.toneMapped=false}sc.environmentIntensity=1.5;C.moon.intensity=2.6;C.moon.color.set('#ffffff');C.hemi.intensity=1.5;C.hemi.color.set('#ffffff');C.HL.forEach(l=>l.intensity=5);
const cam=C.cam;cam.fov=fov;cam.position.set(px,py,pz);cam.lookAt(tx,ty,tz);cam.updateProjectionMatrix();cam.updateMatrixWorld();R.setSize(2560,1440,false);R.toneMapping=T.ACESFilmicToneMapping;R.toneMappingExposure=1.15;sc.traverse(o=>{if(o.material)(Array.isArray(o.material)?o.material:[o.material]).forEach(m=>m.needsUpdate=true)});
const shot=c=>{sc.background=new T.Color(c);R.setRenderTarget(null);R.render(sc,cam);const k=document.createElement('canvas');k.width=2560;k.height=1440;const x=k.getContext('2d');x.drawImage(R.domElement,0,0);return k};const A=shot('#000000'),B=shot('#ffffff'),a=A.getContext('2d').getImageData(0,0,2560,1440),w=B.getContext('2d').getImageData(0,0,2560,1440);
for(let i=0;i<a.data.length;i+=4){const al=255-Math.max(0,Math.min(255,((w.data[i]-a.data[i])+(w.data[i+1]-a.data[i+1])+(w.data[i+2]-a.data[i+2]))/3));a.data[i+3]=al;if(al>0)for(let k=0;k<3;k++)a.data[i+k]=Math.min(255,a.data[i+k]*255/al)}A.getContext('2d').putImageData(a,0,0);return A.toDataURL('image/png')}'''
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
    for n,c in {'side':[4.9,3.2,10.2,2.55,2.05,0,35]}.items():
        g=b.new_page(viewport={'width':1920,'height':1080}); g.on('pageerror',lambda e:print('ERR',str(e)[:300])); g.add_init_script('window.SS=1;window.SM=4096;window.PLATE=1'); g.goto(f'http://127.0.0.1:{s.server_address[1]}/film/film.html'); g.wait_for_function('window.READY||window.ERR',timeout=400000)
        open(f'build/cut_{n}.png','wb').write(base64.b64decode(g.evaluate(JS,c).split(',')[1])); g.close(); print(n)

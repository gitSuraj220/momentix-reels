"""thumbnail from the film's own 3D frame -> final/Thumbnail.jpg (1280x720)"""
import threading,http.server,socketserver
from playwright.sync_api import sync_playwright
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
s=socketserver.ThreadingTCPServer(('127.0.0.1',0),H); threading.Thread(target=s.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']); g=b.new_page(viewport={'width':1920,'height':1080}); g.add_init_script('window.SS=1.5;window.SM=4096;window.PLATE=1')
    g.goto(f'http://127.0.0.1:{s.server_address[1]}/film/film.html'); g.wait_for_function('window.READY',timeout=400000)
    g.evaluate('''()=>{F.render(11.4);const o=document.getElementById('out'),x=o.getContext('2d'),c=document.createElement('canvas');c.width=1920;c.height=1080;const k=c.getContext('2d');k.drawImage(o,0,0);x.filter='saturate(1.18) contrast(1.06)';x.drawImage(c,0,-130,1920,1080,0,0,1920,1080);x.filter='none';x.drawImage(c,0,0,1920,950,0,130,1920,950);x.fillStyle='#17233f';
      x.filter='saturate(1.2) contrast(1.08) brightness(1.06)';x.drawImage(c,0,0,1920,1080,-60,70,2010,1130);x.filter='none';let gr=x.createLinearGradient(0,0,0,520);gr.addColorStop(0,'rgba(4,8,22,.97)');gr.addColorStop(.55,'rgba(4,8,22,.72)');gr.addColorStop(1,'rgba(4,8,22,0)');x.fillStyle=gr;x.fillRect(0,0,1920,520);
      const T=(s,X,Y,z,col,al='left')=>{x.font=`400 ${z}px A`;x.textAlign=al;x.lineJoin='round';x.shadowColor='rgba(0,0,0,.8)';x.shadowBlur=40;x.shadowOffsetY=10;x.lineWidth=z*.09;x.strokeStyle='#050a18';x.strokeText(s,X,Y);x.shadowColor='transparent';x.fillStyle=col;x.fillText(s,X,Y)};
      T('ELECTRICITY',56,318,312,'#ffd23f');
      const B=(s,X,Y,z,bg,fg,r)=>{x.save();x.translate(X,Y);x.rotate(r);x.font=`400 ${z}px A`;x.textAlign='center';const w=x.measureText(s).width+z*.6;x.shadowColor='rgba(0,0,0,.6)';x.shadowBlur=30;x.fillStyle=bg;x.beginPath();x.roundRect(-w/2,-z*.66,w,z*1.3,z*.16);x.fill();x.shadowColor='transparent';x.fillStyle=fg;x.fillText(s,0,z*.38);x.restore()};
      B('CLASS 10',1650,122,108,'#fff','#141821',.03);B('ONE SHOT',1650,288,108,'#e23b3b','#fff',-.03);B('GARAM',600,985,110,'#ff5a1f','#fff',-.03);B('THANDA?',1560,985,110,'#2f8dff','#fff',.03)}''')
    g.screenshot(path='build/th.png')
import subprocess; subprocess.run(['ffmpeg','-v','error','-y','-i','build/th.png','-vf','scale=1280:720:flags=lanczos','-q:v','2','final/Thumbnail.jpg'])

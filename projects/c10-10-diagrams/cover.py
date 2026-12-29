"""cover 1080x1920 from the 3D frame at 4.35 s; text stays inside the centre 3:4 crop"""
import base64,json
from playwright.sync_api import sync_playwright
F=json.load(open('build/fonts.json')); im=base64.b64encode(open('/tmp/f_dia_04.35.jpg','rb').read()).decode()
h=f'''<style>@font-face{{font-family:A;src:url(data:font/woff2;base64,{F["anton"]})}}*{{margin:0}}body{{width:1080px;height:1920px;background:url(data:image/jpeg;base64,{im}) center/cover;font-family:A;position:relative;overflow:hidden}}
div{{position:absolute;left:50%;white-space:nowrap;border-radius:22px;box-shadow:0 12px 34px #0009;line-height:1;text-align:center}}</style>
<div style="top:262px;transform:translateX(-50%) rotate(-2deg);background:#1a1c24;color:#fff;font-size:128px;padding:22px 40px 30px">CLASS 10 SCIENCE</div>
<div style="top:1352px;transform:translateX(-50%) rotate(-2deg);background:#ffd23f;color:#1a1c24;font-size:196px;padding:20px 44px 34px">DIAGRAMS</div>
<div style="top:1590px;transform:translateX(-50%);background:#d8323a;color:#fff;font-size:72px;padding:14px 32px 20px">MOST IMPORTANT · BOARDS 2027</div>'''
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(viewport={'width':1080,'height':1920}); g.set_content(h); g.wait_for_timeout(500); g.screenshot(path='final/C10_10_Diagrams_Cover.png'); g.screenshot(path='final/cover.jpg',type='jpeg',quality=92)

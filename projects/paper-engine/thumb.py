"""python3 thumb.py  (run from projects/) -> final/Thumbnail.jpg for the four long videos (1280x720)"""
import base64, os
from playwright.sync_api import sync_playwright
b = lambda p: 'data:image/' + ('png' if p.endswith('png') else 'jpeg') + ';base64,' + base64.b64encode(open(p, 'rb').read()).decode()
F = 'c10-maths-2026-paper/fonts'; f = lambda n: 'data:font/woff2;base64,' + base64.b64encode(open(f'{F}/{n}', 'rb').read()).decode()
TRI = '<path d="M150 20 L20 250 H280 Z M92 122 H208" /><path d="M85 135 H215" stroke="#3ff0ff"/>'
LENS = '<path d="M150 10 Q215 135 150 260 Q85 135 150 10 Z" stroke="#3ff0ff"/><path d="M0 135 H300 M10 70 H150 L290 210"/>'
BENZ = '<path d="M150 20 L250 78 V194 L150 252 L50 194 V78 Z"/><circle cx="150" cy="136" r="58" stroke="#3ff0ff"/>'
FLASK = '<path d="M120 20 H180 M130 20 V110 L50 240 Q45 262 70 262 H230 Q255 262 250 240 L170 110 V20" /><path d="M88 190 H212" stroke="#3ff0ff"/>'
T = [('c10-maths-54-long', 'assets/paper_p01.jpg', 'CLASS 10 MATHS', '54<span>/80</span>', 'SIRF 10 TOPICS', '#ff4d6d', '#123a7a', TRI),
     ('c10-science-44-long', 'assets/paper_01.jpg', 'CLASS 10 SCIENCE', '44<span>/80</span>', 'SIRF 6 CHAPTERS', '#ff4d6d', '#0f5a4a', FLASK),
     ('c12-physics-2026-paper', 'assets/paper_01.jpg', 'CLASS 12 PHYSICS', '70<span>/70</span>', '2026 PAPER SOLVED', '#ff4d6d', '#3a2480', LENS),
     ('c12-chem-2026-paper', 'assets/paper_01.jpg', 'CLASS 12 CHEMISTRY', '70<span>/70</span>', '2026 PAPER SOLVED', '#ff4d6d', '#7a3512', BENZ)]
with sync_playwright() as p:
    br = p.chromium.launch(); g = br.new_page(viewport={'width': 1280, 'height': 720})
    for d, img, t1, big, t2, c, bg, art in T:
        g.set_content(f'''<style>@font-face{{font-family:A;src:url({f('anton.woff2')})}}@font-face{{font-family:P;font-weight:800;src:url({f('p800.woff2')})}}
body{{margin:0;width:1280px;height:720px;overflow:hidden;position:relative;background:radial-gradient(ellipse 80% 90% at 35% 45%,{bg},#071230 75%);font-family:A;color:#fff}}div,img,svg{{position:absolute}}</style>
<img src="{b(d + '/' + img)}" style="width:500px;left:800px;top:46px;transform:rotate(8deg);border-radius:10px;border:6px solid #fff;box-shadow:0 20px 70px #000">
<svg viewBox="-10 0 320 280" style="left:930px;top:330px;width:270px;height:240px;background:rgba(7,18,48,.94);border:6px solid #ffd23f;border-radius:30px;padding:12px" fill="none" stroke="#ffd23f" stroke-width="13" stroke-linejoin="round" stroke-linecap="round">{art}</svg>
<div style="left:52px;top:44px;font-size:{116 if len(t1) < 16 else 108 if len(t1) < 18 else 100}px;line-height:1.1;white-space:nowrap;text-shadow:0 6px 24px #000">{t1}</div>
<div style="left:44px;top:150px;font-size:350px;line-height:1.12;color:#ffd23f;white-space:nowrap;text-shadow:0 0 70px rgba(255,210,63,.5),0 14px 40px #000">{big.replace('<span>', '<span style="font-size:200px;color:#fff">')}</div>
<div style="left:50px;top:556px;font-size:{104 if len(t2) < 15 else 96}px;line-height:1;background:{c};padding:20px 32px 6px;border-radius:20px;white-space:nowrap;transform:rotate(-2deg);box-shadow:0 14px 40px rgba(0,0,0,.6)">{t2}</div>''')
        g.wait_for_timeout(400); os.makedirs(d + '/final', exist_ok=True); g.screenshot(path=f'{d}/final/Thumbnail.jpg', type='jpeg', quality=93)
    br.close()

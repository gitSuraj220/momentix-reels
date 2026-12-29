import os
from playwright.sync_api import sync_playwright
D={'maths':('CLASS 12 MATHS',60,80,'SIRF 10 TOPICS','#d91f2b'),'physics':('CLASS 12 PHYSICS',57,70,'SIRF 8 TOPICS','#d91f2b'),'chemistry':('CLASS 12 CHEMISTRY',52,70,'SIRF 7 CHAPTERS','#d91f2b'),'biology':('CLASS 12 BIOLOGY',59,70,'SIRF 7 TOPICS','#14182a')}
os.makedirs('final/covers',exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(viewport={'width':1080,'height':1920})
    for s,(a,x,y,t,c) in D.items():
        h=f'''<meta charset=utf-8><style>*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1920px;overflow:hidden;font-family:Anton;color:#fff;text-align:center;position:relative;background:#111}}
.bg{{position:absolute;left:0;top:190px;width:1080px;height:1920px;background:url(file:///tmp/cv_{s}.jpg) 0 0/1080px 1920px}}.tp{{position:absolute;left:0;top:0;width:1080px;height:200px;background:url(file:///tmp/cv_{s}.jpg) 0 0/1080px 1920px;transform:scaleY(-1);filter:blur(10px)}}
.sh{{position:absolute;inset:0;background:linear-gradient(#000c 0,#0009 38%,#0000 50%,#0000 78%,#0007)}}
.k{{position:absolute;top:262px;left:0;width:100%;font-size:112px;line-height:1.1;text-shadow:0 8px 24px #000}}
.n{{position:absolute;top:366px;left:0;width:100%;font-size:350px;line-height:1.16;white-space:nowrap;color:#ffd83a;text-shadow:0 10px 0 #6b4a00,0 20px 44px #000c}}.n small{{display:inline-block;text-align:left;vertical-align:baseline;font-size:128px;line-height:1.12;margin-left:22px;color:#fff;text-shadow:0 10px 30px #000}}
.t{{position:absolute;top:1395px;left:50%;transform:translateX(-50%) rotate(-3deg);background:{c};padding:12px 46px 20px;border-radius:26px;font-size:142px;line-height:1.15;white-space:nowrap;box-shadow:0 16px 40px #0009}}</style>
<div class=bg></div><div class=tp></div><div class=sh></div><div class=k>{a}</div><div class=n>{x}<small>/{y}<br>MARKS</small></div><div class=t>{t}</div>'''
        open('/tmp/cvr.html','w').write(h); g.goto('file:///tmp/cvr.html'); g.wait_for_timeout(300)
        g.screenshot(path=f'final/covers/C12_{s.capitalize()}_Cover.jpg',type='jpeg',quality=93)

import base64
from playwright.sync_api import sync_playwright
b=lambda p:base64.b64encode(open(p,'rb').read()).decode()
F='/home/claude/momentix-reels/engine/fonts/'
css=f"""@font-face{{font-family:A;src:url(data:font/woff2;base64,{b(F+'anton-latin-400-normal.woff2')})}}
@font-face{{font-family:P;src:url(data:font/woff2;base64,{b(F+'poppins-latin-800-normal.woff2')})}}
*{{margin:0;box-sizing:border-box}}body{{width:1280px;height:720px;position:relative;overflow:hidden;background-size:cover}}
#t{{position:absolute;left:42px;top:0;height:720px;display:flex;flex-direction:column;justify-content:center;align-items:flex-start;gap:20px}}
.tag{{font:800 44px/1 P;padding:13px 24px 12px;border-radius:14px}}.big{{font-family:A;line-height:.98;white-space:nowrap}}.box{{font-family:A;line-height:1;padding:14px 24px 16px;border-radius:12px;white-space:nowrap}}"""
V={
'1_study_maths':('a1.jpg','<div class=tag style="background:#fff;color:#0d1b33">WEAK IN MATHS?</div><div class=big style="font-size:300px;color:#ffd21f;line-height:.95;display:flex;align-items:center;gap:30px">7<span style="font-size:138px;color:#fff;line-height:1">SIMPLE<br>TRICKS</span></div><div class=box style="font-size:78px;background:#e3202b;color:#fff">BOARDS 2027</div>'),
'2_c12_paper':('a2.jpg','<div class=tag style="background:#ffd21f;color:#111">CLASS 12 MATHS</div><div class=big style="font-size:212px;color:#fff">2026</div><div class=big style="font-size:120px;color:#fff">CBSE PAPER</div><div class=box style="font-size:92px;background:#e3202b;color:#fff">ALL 38 SOLVED</div>'),
'3_c12_repeated':('a3.jpg','<div class=tag style="background:#ffd21f;color:#111">CLASS 12 MATHS</div><div class=big style="font-size:290px;color:#ffd21f;line-height:.9;display:flex;align-items:center;gap:24px">7<span style="font-size:106px;color:#fff;line-height:1.06">REPEATED<br>QUESTIONS</span></div><div class=box style="font-size:86px;background:#e3202b;color:#fff">FROM 5 PAPERS</div>'),
'4_study_plan':('a4.jpg','<div class=tag style="background:#14213d;color:#fff">CLASS 10 MATHS</div><div class=big style="font-size:190px;color:#14213d">STUDY<br>PLAN</div><div class=box style="font-size:82px;background:#e3202b;color:#fff">+ FREE PLANNER</div>')}
with sync_playwright() as p:
    br=p.chromium.launch();pg=br.new_page(viewport={'width':1280,'height':720})
    for k,(im,h) in V.items():
        pg.set_content(f"<style>{css}body{{background-image:url(data:image/jpeg;base64,{b(im)})}}</style><div id=t>{h}</div>");pg.evaluate("document.fonts.ready");pg.wait_for_timeout(300)
        print(k,pg.evaluate("[...document.querySelectorAll('#t>*')].map(e=>{const r=e.getBoundingClientRect();return [r.right|0,r.top|0,r.bottom|0]})"))
        pg.screenshot(path=k+'.jpg',type='jpeg',quality=93)

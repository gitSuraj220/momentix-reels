"""cover (from the 3D frame) + 1-page 30-day plan PDF"""
import base64,json
from playwright.sync_api import sync_playwright
F=json.load(open('build/fonts.json')); im=base64.b64encode(open('/tmp/f_m30_02.35.jpg','rb').read()).decode()
ff=f'@font-face{{font-family:A;src:url(data:font/woff2;base64,{F["anton"]})}}@font-face{{font-family:P;font-weight:700;src:url(data:font/woff2;base64,{F["p700"]})}}*{{margin:0;box-sizing:border-box}}'
c=f'''<style>{ff}body{{width:1080px;height:1920px;background:url(data:image/jpeg;base64,{im}) center/cover;font-family:A;position:relative;overflow:hidden}}div{{position:absolute;left:50%;white-space:nowrap;border-radius:22px;box-shadow:0 12px 34px #000c;line-height:1}}</style>
<div style="top:262px;transform:translateX(-50%) rotate(-2deg);background:#fff;color:#0f1118;font-size:138px;padding:20px 40px 30px">CLASS 12 MATHS</div>
<div style="top:1330px;transform:translateX(-50%) rotate(-2deg);background:#e5281f;color:#fff;font-size:190px;padding:18px 46px 34px">DAYS PLAN</div>
<div style="top:1570px;transform:translateX(-50%);background:#ffc21f;color:#0f1118;font-size:78px;padding:14px 34px 22px">10 DAYS = 37 MARKS</div>'''
R=[('1–4','Matrices, Determinants','10',0),('5','Linear Programming','5',0),('6–7','Probability','8',0),('8–10','Vectors, 3D Geometry','14',0),('11–12','Continuity and Differentiability','35',1),('13–14','Applications of Derivatives','',1),('15–18','Integrals','',1),('19','Applications of Integrals (Area)','',1),('20–21','Differential Equations','',1),('22','Relations and Functions','8',2),('23','Inverse Trigonometric Functions','',2),('24','Catch-up day: finish what you missed','',3),('25','Full paper 1 (3 hours, timer on)','',4),('26','Revise the mistakes from paper 1','',4),('27','Full paper 2','',4),('28','Revise the mistakes from paper 2','',4),('29','Full paper 3','',4),('30','Formula sheet and mistake notebook','',4)]
C=['#d99a00','#e0452f','#7a4fe0','#12a150','#1590c0']; span={'35':5,'8b':2}
rows=''
for i,(d,t,m,p) in enumerate(R):
    rs=5 if m=='35' else 2 if (m=='8' and p==2) else 1
    mk=f'<td class=m rowspan={rs}>{m}</td>' if m else ('' if p in(1,2) else '<td class=m></td>')
    rows+=f'<tr><td class=d style="background:{C[p]}">Day {d}</td><td class=t>{t}</td>{mk}<td class=b><i></i></td></tr>'
h=f'''<style>{ff}@page{{size:A4;margin:0}}body{{width:210mm;height:297mm;font-family:P;color:#14161e;padding:12mm 13mm}}h1{{font-family:A;font-weight:400;font-size:38pt;line-height:1.1}}h1 b{{color:#e0452f;font-weight:400}}.s{{font-size:11pt;color:#4a5060;margin:1.5mm 0 5mm}}table{{width:100%;border-collapse:separate;border-spacing:0 1.3mm}}td{{height:9.6mm;font-size:12pt;padding:0 4mm;background:#f3f4f8}}.d{{color:#fff;width:30mm;border-radius:2mm 0 0 2mm;font-size:11.5pt}}.m{{width:24mm;text-align:center;font-family:A;font-weight:400;font-size:17pt;background:#e8eaf1}}.b{{width:14mm}}i{{display:block;width:5.5mm;height:5.5mm;border:.6mm solid #6b7285;border-radius:1.2mm;margin:auto}}ul{{margin:5mm 0 0 5mm;font-size:11.5pt;line-height:1.65}}.f{{margin-top:4mm;font-size:10pt;color:#5a6070}}</style>
<h1>CLASS 12 MATHS <b>IN 30 DAYS</b></h1><div class=s>3 hours every day. Tick the box when the day is done.</div><table><tr><td class=d style="background:#14161e">Day</td><td class=t style="background:#14161e;color:#fff">What to finish</td><td class=m style="background:#14161e;color:#fff;font-size:12pt">Marks</td><td class=b style="background:#14161e;color:#fff;font-size:10pt;padding:0;text-align:center">Done</td></tr>{rows}</table>
<ul><li>Learn: 1 hour. NCERT and PYQ questions: 1.5 hours. Recall without the book: 30 minutes.</li><li>Missed a day? Do not shift the plan. Finish it on Day 24.</li><li>Write every mistake in one notebook. Revise only that on Day 30.</li></ul>
<div class=f>Marks are the CBSE unit-wise weightage for Mathematics (041), 80 marks in total. This is a study plan, not a marks guarantee. momentixstudy.com/class12/maths</div>'''
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(viewport={'width':1080,'height':1920}); g.set_content(c); g.wait_for_timeout(500); g.screenshot(path='final/C12_Maths_30_Days_Cover.png'); g.screenshot(path='build/cover.jpg',type='jpeg',quality=85)
    g.set_content(h); g.wait_for_timeout(400); g.pdf(path='final/Class12_Maths_30_Day_Plan.pdf',format='A4',print_background=True)

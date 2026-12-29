"""one-page A4 free sheets (PDF) + PNG thumb. python3 film/sheets.py"""
import asyncio,os,subprocess
from playwright.sync_api import sync_playwright
K='/home/claude/momentix-reels/projects/'
S={
'maths':('Class 12 Maths','10 Topics Formula Sheet','60 of 80 marks in CBSE 2026 (Set 65/1/1)','#1f56d8','https://momentixstudy.com/class12/maths',[
('1','Integrals','11',[r'\int u\,dv = uv-\int v\,du',r'\int_{-a}^{a} f=0\ \text{(odd)},\quad \int_a^b f(x)dx=\int_a^b f(a+b-x)dx',r'\frac{1}{(x-a)(x-b)}=\frac{1}{a-b}\left(\frac{1}{x-a}-\frac{1}{x-b}\right)'],'By parts: ILATE order. x² ko t sirf partial fraction ke liye maano.'),
('2','Probability','8',[r'P(A|B)=\frac{P(A\cap B)}{P(B)}',r'P(E)=\sum P(B_i)\,P(E|B_i)',r'P(B_i|E)=\frac{P(B_i)P(E|B_i)}{\sum P(B_j)P(E|B_j)}'],'Pehle tree diagram banao.'),
('3','3D Geometry','7',[r'\vec r=\vec a+\lambda\vec b',r'\text{Distance}=\frac{|(\vec a_2-\vec a_1)\cdot(\vec b_1\times\vec b_2)|}{|\vec b_1\times\vec b_2|}'],'Lines milti hain? λ, μ nikaal kar teesri equation check karo.'),
('4','Application of Derivatives','7',[r"f'(x)=0,\ f''(x)<0:\text{ maxima}",r"f''(x)>0:\text{ minima}",r'\frac{dV}{dt}=\frac{dV}{dh}\cdot\frac{dh}{dt}'],'Closed interval: end points bhi check karo.'),
('5','Matrix se Equations','5',[r'AX=B\Rightarrow X=A^{-1}B',r'A^{-1}=\frac{1}{|A|}\,\text{adj}\,A'],'Dekho coefficient matrix A hai ya A′.'),
('6','Differential Equations','5',[r'\frac{dy}{dx}+Py=Q,\quad \text{I.F.}=e^{\int P\,dx}',r'y\cdot\text{I.F.}=\int Q\cdot\text{I.F.}\,dx+C'],'Homogeneous: y = vx rakho.'),
('7','Relations & Functions','5',[r'\text{Reflexive: }(a,a)\in R',r'\text{Symmetric: }(a,b)\Rightarrow(b,a)',r'\text{Transitive: }(a,b),(b,c)\Rightarrow(a,c)'],'Teeno prove = equivalence relation.'),
('8','Area by Integration','5',[r'A=\int_a^b |y|\,dx',r'\int\!\sqrt{a^2-x^2}\,dx=\frac{x}{2}\sqrt{a^2-x^2}+\frac{a^2}{2}\sin^{-1}\frac{x}{a}+C'],'Pehle graph, phir limits.'),
('9','LPP','4',[r'Z=ax+by\ \text{at every corner point}'],'Region unbounded ho toh extra check likho.'),
('10','Inverse Trigonometry','3',[r'\sin^{-1}x:\left[-\tfrac{\pi}{2},\tfrac{\pi}{2}\right],\ \cos^{-1}x:[0,\pi]',r'\tan^{-1}x:\left(-\tfrac{\pi}{2},\tfrac{\pi}{2}\right)'],'Answer range ke bahar = galat.')]),
'physics':('Class 12 Physics','8 Topics Formula Sheet','57 of 70 marks in CBSE 2026 (Set 55/1/1)','#0f3d8a','https://momentixstudy.com/class12/physics',[
('1','Ray Optics','12',[r'\frac1f=(n-1)\left(\frac{1}{R_1}-\frac{1}{R_2}\right)',r'\frac1v-\frac1u=\frac1f\ \text{(lens)},\quad \frac1v+\frac1u=\frac1f\ \text{(mirror)}',r'\sin i_c=\frac{1}{n},\qquad m=-\frac{f_o}{f_e}\ \text{(telescope)}'],'Sign convention pehle likho.'),
('2','Electric Field','11',[r'\oint\vec E\cdot d\vec A=\frac{q}{\varepsilon_0},\quad E_{sheet}=\frac{\sigma}{2\varepsilon_0}',r'E_{axial}=\frac{2kp}{r^3},\quad E_{equatorial}=\frac{kp}{r^3}\ (r\gg a)',r'\vec\tau=\vec p\times\vec E'],'Dipole ki derivation diagram ke saath.'),
('3','Semiconductors','7',[r'n_e n_h=n_i^2',r'\text{Half wave: }f_{out}=f_{in},\ \text{Full wave: }f_{out}=2f_{in}'],'P-N junction: diffusion, phir drift.'),
('4','Photoelectric Effect','7',[r'K_{max}=h\nu-\phi=eV_0',r'\lambda=\frac{h}{p}=\frac{h}{\sqrt{2mK}}'],'Intensity badhi: electrons badhe, energy nahi.'),
('5','Galvanometer','6',[r'\tau=NIAB\sin\theta',r'S=\frac{I_gG}{I-I_g}\ \text{(ammeter)}',r'R=\frac{V}{I_g}-G\ \text{(voltmeter)}'],'Ammeter: parallel. Voltmeter: series.'),
('6','EMI & Transformer','5',[r'\varepsilon=-\frac{d\phi}{dt},\quad L=\frac{\mu_0N^2A}{l}',r'\frac{V_s}{V_p}=\frac{N_s}{N_p}=\frac{I_p}{I_s}',r'\varepsilon_{rod}=\tfrac12B\omega l^2'],'rpm ko rad/s mein badlo.'),
('7','Capacitor','5',[r'C=\frac{K\varepsilon_0A}{d},\quad U=\frac{Q^2}{2C}=\tfrac12CV^2'],'Battery hata di: Q same. Battery lagi hai: V same.'),
('8','Wave Optics','4',[r'\beta=\frac{\lambda D}{d}\ \text{(interference)}',r'\text{Central width}=\frac{2\lambda D}{a}\ \text{(diffraction)}'],'Dono formule mix mat karna.')]),
'chemistry':('Class 12 Chemistry','7 Chapters Quick Sheet','52 of 70 marks in CBSE 2026 (Set 56/1/1)','#0b6f76','https://momentixstudy.com/class12/chemistry',[
('1','Electrochemistry','9',[r'E_{cell}=E^\circ_{cell}-\frac{0.059}{n}\log Q',r'\Delta G^\circ=-nFE^\circ_{cell},\quad \log K_c=\frac{nE^\circ_{cell}}{0.059}',r'\Lambda_m=\frac{\kappa\times1000}{M}'],'n = transfer hue electrons. Isse galat mat karna.'),
('2','Aldehydes & Ketones','8',[r'\text{Tollens: aldehyde}\rightarrow\text{silver mirror}',r'\text{Iodoform: }\mathrm{CH_3CO{-}\rightarrow yellow\ CHI_3}',r'\text{Aldol: }\alpha\text{-H hai},\ \text{Cannizzaro: }\alpha\text{-H nahi}'],'HCN reactivity: acetaldehyde > acetone > di-tert-butyl ketone.'),
('3','Biomolecules','7',[r'\text{Glucose}+\mathrm{HI}\rightarrow n\text{-hexane}',r'\text{Glucose}+\mathrm{Br_2}\text{ water}\rightarrow\text{gluconic acid}',r'\text{Glucose}+\mathrm{HNO_3}\rightarrow\text{saccharic acid}'],'Peptide bond: proteins. Glycosidic bond: sugars.'),
('4','Coordination Compounds','7',[r'\mu=\sqrt{n(n+2)}\ \text{BM}',r'\Delta_o<P:\text{ high spin},\ \Delta_o>P:\text{ low spin}',r'\mathrm{[Co(NH_3)_5Cl]Cl_2}:\ \text{pentaamminechloridocobalt(III) chloride}'],'Ligands alphabet order mein, phir metal.'),
('5','d & f Block','7',[r'\mathrm{MnO_4^-+8H^++5e^-\rightarrow Mn^{2+}+4H_2O}',r'\mathrm{2MnO_4^-+10I^-+16H^+\rightarrow}',r'\quad\mathrm{2Mn^{2+}+5I_2+8H_2O}'],'Zyada tar reasons: d<sup>5</sup> aur d<sup>10</sup> stable.'),
('6','Chemical Kinetics','7',[r'k=\frac{2.303}{t}\log\frac{[R]_0}{[R]},\quad t_{1/2}=\frac{0.693}{k}',r'\log\frac{k_2}{k_1}=\frac{E_a}{2.303R}\left(\frac{T_2-T_1}{T_1T_2}\right)'],'First order: half-life concentration par depend nahi.'),
('7','Solutions','7',[r'\Delta T_b=iK_bm,\quad \Delta T_f=iK_fm,\quad \pi=iCRT',r'\text{Dimer (association): }i=1-\frac{\alpha}{2}'],'Dimer ho ya ions banein: i lagana mat bhoolna.')])}
def html(k):
    t,h,sub,c,u,T=S[k]
    cards=''.join(f'<div class="c"><div class="h"><b>{n}</b><span>{nm}</span><i>{m} marks</i></div>'+''.join(f'<div class="f">\\({f.replace(chr(60),"&lt;")}\\)</div>' for f in fs)+f'<p>{tip}</p></div>' for n,nm,m,fs,tip in T)
    return f'''<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="katex/katex.min.css"><script src="katex/katex.min.js"></script><script src="katex/auto-render.min.js"></script><style>@page{{size:A4;margin:0}}*{{box-sizing:border-box}}body{{margin:0;width:210mm;height:297mm;padding:9mm 9mm 7mm;font-family:Poppins,sans-serif;color:#141821;display:flex;flex-direction:column}}
header{{background:{c};color:#fff;border-radius:4mm;padding:4mm 6mm;display:flex;justify-content:space-between;align-items:center;margin-bottom:4mm}}h1{{margin:0;font:400 23pt Anton}}h1 small{{display:block;font:500 10.5pt Poppins}}header div:last-child{{text-align:right;font-weight:600;font-size:10.5pt}}
main{{flex:1;columns:2;column-gap:4mm;column-fill:balance;align-content:start}}.c{{break-inside:avoid;border:.35mm solid {c}55;border-radius:2.6mm;padding:2.8mm 3.2mm 2.6mm;margin-bottom:3.6mm}}.h{{display:flex;align-items:center;gap:2mm;margin-bottom:1mm}}.h b{{background:{c};color:#fff;border-radius:1.4mm;min-width:6.5mm;text-align:center;font-size:10.5pt;padding:.2mm 1mm}}.h span{{font-weight:700;font-size:11.5pt;flex:1}}.h i{{font-style:normal;font-weight:600;font-size:9.5pt;color:{c}}}.f{{font-size:{'11.2' if k=='maths' else '12.4'}pt;margin:{'1.6' if k=='maths' else '2.3'}mm 0}}.f .katex{{font-size:1.04em}}p{{margin:1.6mm 0 0;font-size:10.8pt;background:{c}12;border-radius:1.3mm;padding:.8mm 2mm}}
footer{{font-size:9.5pt;border-top:.3mm solid #cbd3e2;padding-top:2mm;display:flex;justify-content:space-between}}footer b{{color:{c}}}</style></head><body><header><h1>{h}<small>{t} · CBSE</small></h1><div>{sub}</div></header><main>{cards}</main><footer><span>One set of one year, not a prediction. Baaki chapters bhi padho.</span><b>{u.replace('https://','')}</b></footer><script>renderMathInElement(document.body,{{delimiters:[{{left:'\\\\(',right:'\\\\)',display:false}}]}});document.title='ok'</script></body></html>'''
if __name__=='__main__':
    os.makedirs('build/sheets',exist_ok=True)
    kd=subprocess.run("find / -type d -name katex -not -path '/proc/*' 2>/dev/null | while read d; do [ -f $d/katex.min.js ] && [ -f $d/auto-render.min.js ] && echo $d; done | head -1",shell=True,capture_output=True,text=True).stdout.strip(); print('katex',kd)
    if kd and not os.path.exists('build/sheets/katex'): os.symlink(kd,'build/sheets/katex')
    with sync_playwright() as p:
        b=p.chromium.launch(args=['--allow-file-access-from-files'])
        for k in S:
            open(f'build/sheets/{k}.html','w').write(html(k)); g=b.new_page(viewport={'width':794,'height':1123}); g.goto('file://'+os.path.abspath(f'build/sheets/{k}.html')); g.wait_for_timeout(500); print(k,g.title(),g.evaluate("[document.querySelectorAll('.katex-error').length,document.querySelector('main').scrollWidth-document.querySelector('main').clientWidth,Math.max(...[...document.querySelectorAll('.f')].map(e=>e.scrollWidth-e.clientWidth))]"))
            g.pdf(path=f'final/C12_{k.title()}_Free_Sheet.pdf',width='210mm',height='297mm',print_background=True); subprocess.run(['pdftoppm','-r','110','-png','-singlefile',f'final/C12_{k.title()}_Free_Sheet.pdf',f'build/im/sheet_{k}'],stderr=subprocess.DEVNULL)

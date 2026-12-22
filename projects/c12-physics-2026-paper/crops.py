"""Crop each question from the official paper -> assets/paper/qN.png (240 dpi)."""
import re, subprocess, glob, os
from PIL import Image, ImageChops
Q = {}; pg = 0
for l in open('/tmp/p.html', errors='ignore'):
    if '<page' in l: pg += 1
    m = re.search(r'xMin="([\d.]+)" yMin="([\d.]+)".*>(\d{1,2})\.</word>', l)
    if m and float(m[1]) < 115 and pg % 2 and pg > 3: Q[int(m[3])] = (pg, float(m[2]))
k = 240 / 72; os.makedirs('/tmp/ppg', exist_ok=True)
for p in sorted({p for p, _ in Q.values()}):
    if not glob.glob(f'/tmp/ppg/a-{p:02d}.png'): subprocess.run(['pdftoppm', '-r', '240', '-f', str(p), '-l', str(p), '-png', 'paper/55-1-1.pdf', '/tmp/ppg/a'], stderr=subprocess.DEVNULL)
import numpy as np
from PIL import ImageDraw
CUT = {12: 200, 18: 285, 22: 225, 28: 480, 31: 656, 32: 446}
P = {}
for p in {p for p, _ in Q.values()}:
    im = Image.open(f'/tmp/ppg/a-{p:02d}.png').convert('RGB'); ImageDraw.Draw(im).rectangle([int(500 * k), 0, im.width, int(83 * k)], fill='white'); P[p] = im
TOP = {}
for q, (p, y) in Q.items():  # first ink of the question number itself (left strip is clean)
    a = np.asarray(P[p].convert('L'))[int((y - 1) * k):int((y + 40) * k), int(60 * k):int(80 * k)]; TOP[q] = int((y - 1) * k) + int(np.where(a.min(1) < 120)[0][0])
for q, (p, y) in Q.items():
    nxt = [TOP[qq] for qq, (pp, yy) in Q.items() if pp == p and yy > y + 5]; y0 = TOP[q]; y1 = int(CUT[q] * k) if q in CUT else (min(nxt) if nxt else int(690 * k))
    g = np.asarray(P[p].convert('L'))[:, int(60 * k):int(545 * k)].min(1) < 140
    a = y0
    while a > 0 and g[a - 1]: a -= 1
    b = y1 - 1
    while g[b]: b -= 1   # step out of the next line's ink
    im = P[p].crop([int(58 * k), max(0, a - 14), int(545 * k), b]); bb = ImageChops.difference(im, Image.new('RGB', im.size, 'white')).getbbox()
    im.crop((0, 0, im.width, min(im.height, bb[3] + 16))).save(f'assets/paper/q{q}.png')

"""Crop questions from the official Class 10 Science paper 31/1/1 (page scans) -> assets/paper/qN.png"""
import subprocess, os
from PIL import Image, ImageChops
SRC = '/mnt/user-data/uploads/Downloads/_src2026/sci_qp_31-1-1.pdf'; k = 3
BOX = {12: (7, 697, 826), 16: (11, 84, 295), 25: (15, 84, 143), 28: (15, 453, 806), 29: (17, 414, 592), 33: (19, 507, 833), 34: (21, 84, 127), 36: (21, 294, 420), 37: (21, 430, 613), 38: (23, 213, 296), 39: (23, 580, 713)}
os.makedirs('/tmp/spg', exist_ok=True)
for q, (p, a, b) in BOX.items():
    f = f'/tmp/spg/a-{p:02d}.png'
    if not os.path.exists(f): subprocess.run(['pdftoppm', '-r', '270', '-f', str(p), '-l', str(p), '-png', SRC, '/tmp/spg/a'], stderr=subprocess.DEVNULL)
    im = Image.open(f).convert('RGB').crop((112 * k, a * k, 657 * k, b * k)); bb = ImageChops.difference(im, Image.new('RGB', im.size, 'white')).getbbox()
    im.crop((0, max(0, bb[1] - 14), im.width, min(im.height, bb[3] + 18))).save(f'assets/paper/q{q}.png')

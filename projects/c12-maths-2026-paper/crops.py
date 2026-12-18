"""Crop each question from the official paper (English pages) -> assets/paper/qN.png (200 dpi)."""
import subprocess, re, json, numpy as np
from PIL import Image
Q = {int(k): v for k, v in json.load(open('build/qpos.json')).items()}
words = {}
for p in range(3, 24, 2):
    x = subprocess.run(['pdftotext', '-f', str(p), '-l', str(p), '-bbox', 'paper/M2026_65-1-1.pdf', '-'], capture_output=True, text=True).stdout
    words[p] = [(float(a), float(b), float(c), float(d), w) for a, b, c, d, w in re.findall(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">([^<]*)</word>', x)]
S = 200 / 72; FIG = {17, 22, 36, 37, 38}; TOP = {36: 6, 4: -16, 26: -12, 28: -16, 33: -16, 9: -4, 11: -4, 5: -6}; BOT = {8: 26, 3: 16, 27: 16, 25: 10, 10: 4, 4: 0}
for n, (p, y0) in Q.items():
    nxt = [v[1] for k, v in Q.items() if v[0] == p and v[1] > y0]; lim = min(nxt) if nxt else 900
    stops = [w[1] for w in words[p] if y0 + 5 < w[1] < lim and (w[4] in ('SECTION', 'Direction', '65/1/1') or (n == 18 and w[4] == 'Assertion' and 150 < w[0] < 250))]
    lim2 = min([lim] + stops) - BOT.get(n, 0)
    ws = [w for w in words[p] if w[1] >= y0 - 2 and w[3] < lim2 - 1]
    y1 = lim2 - 6 if n in FIG else max(w[3] for w in ws)
    im = Image.open(f'build/pp/p{p}.png'); top = int((y0 - 8 + TOP.get(n, 0)) * S)
    c = im.crop((int(45 * S), top, int(550 * S), int((y1 + 6) * S)))
    a = np.array(c.convert('L')); rows = np.where((a < 200).sum(1) > 3)[0]
    im.crop((int(45 * S), top, int(550 * S), top + rows.max() + 18)).save(f'assets/paper/q{n}.png')

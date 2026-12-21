"""python3 snapgrid.py out.jpg t1 t2 ... -> contact sheet (4 cols, 480x270 tiles) with time labels"""
import sys, subprocess, os
from PIL import Image, ImageDraw
out, ts = sys.argv[1], sys.argv[2:]
subprocess.run(['python3', 'snap.py', 'reel.html', 'build/snap/g'] + ts, check=True, capture_output=False)
N = len(ts); cols = 4; rows = -(-N // cols); S = Image.new('RGB', (cols * 480, rows * 290), (0, 0, 0)); d = ImageDraw.Draw(S)
for i, t in enumerate(ts):
    im = Image.open(f'build/snap/g_{i:02d}.png').convert('RGB').resize((480, 270)); x, y = (i % cols) * 480, (i // cols) * 290
    S.paste(im, (x, y)); d.text((x + 6, y + 272), t, fill=(255, 255, 0))
S.save(out, quality=85)

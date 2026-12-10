"""Track the blank white phone screen in clip c3 and put the Topper PDF on it (scrolling viewer)."""
import cv2, numpy as np, glob, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
p1 = cv2.imread('pages/p-1.png'); p2 = cv2.imread('pages/p-2.png')
W = 620
def sc(im): return cv2.resize(im, (W, int(im.shape[0] * W / im.shape[1])), interpolation=cv2.INTER_AREA)
doc = np.vstack([sc(p1), np.full((14, W, 3), 225, np.uint8), sc(p2)])
SH = int(W * 2.05)
bar = np.full((110, W, 3), (77, 52, 18), np.uint8)  # navy (BGR)
cv2.putText(bar, 'Topper_Answer_Guide.pdf', (24, 70), cv2.FONT_HERSHEY_DUPLEX, 1.05, (255, 255, 255), 2, cv2.LINE_AA)
fs = sorted(glob.glob('clips/c3_raw/*.jpg')); N = len(fs); prev = None
for i, f in enumerate(fs):
    im = cv2.imread(f); hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV)
    m = ((hsv[..., 2] > 215) & (hsv[..., 1] < 40)).astype(np.uint8) * 255
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    cs, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    cs = [c for c in cs if cv2.contourArea(c) > 20000]
    # the screen: tall rectangle-ish blob in the left half
    best = None
    for c in cs:
        (cx, cy), (w, h), a = cv2.minAreaRect(c)
        if min(w, h) < 80: continue
        r = max(w, h) / min(w, h)
        if 1.5 < r < 2.6 and (best is None or cv2.contourArea(c) > cv2.contourArea(best)): best = c
    if best is None: print('miss', i); cv2.imwrite(f.replace('c3_raw', 'c3'), im); continue
    box = cv2.boxPoints(cv2.minAreaRect(best))
    # order: tl, tr, br, bl
    s = box.sum(1); d = np.diff(box, axis=1)[:, 0]
    q = np.float32([box[np.argmin(s)], box[np.argmin(d)], box[np.argmax(s)], box[np.argmax(d)]])
    if prev is not None: q = prev * .5 + q * .5
    prev = q
    off = int(np.clip((i / N - .25) / .6, 0, 1) * (doc.shape[0] - (SH - 110)) * .55)
    scr = np.vstack([bar, doc[off:off + SH - 110]])
    scr = cv2.resize(scr, (W, SH))
    M = cv2.getPerspectiveTransform(np.float32([[0, 0], [W, 0], [W, SH], [0, SH]]), q)
    warp = cv2.warpPerspective(scr, M, (im.shape[1], im.shape[0]), flags=cv2.INTER_AREA)
    mm = np.zeros(m.shape, np.uint8); cv2.drawContours(mm, [best], -1, 255, -1)
    mm = cv2.GaussianBlur(cv2.erode(mm, np.ones((5, 5), np.uint8)), (7, 7), 0).astype(np.float32)[..., None] / 255
    out = (im * (1 - mm) + warp * mm).astype(np.uint8)
    cv2.imwrite(f.replace('c3_raw', 'c3'), out, [cv2.IMWRITE_JPEG_QUALITY, 92])
print('done', N)

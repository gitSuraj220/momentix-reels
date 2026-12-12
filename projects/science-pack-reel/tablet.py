"""Track the blank white tablet screen in clip c2 and put the Science pack PDF on it."""
import cv2, numpy as np, glob, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
W = 600
def sc(im): return cv2.resize(im, (W, int(im.shape[0] * W / im.shape[1])), interpolation=cv2.INTER_AREA)
gap = np.full((12, W, 3), 225, np.uint8)
doc = np.vstack([sc(cv2.imread('pages/cover.jpg')), gap, sc(cv2.imread('pages/p-24.png')), gap, sc(cv2.imread('pages/p-64.png'))])
RATIO = 1.6; SH = int(W * RATIO)
bar = np.full((80, W, 3), (77, 52, 18), np.uint8)
cv2.putText(bar, 'Science_Board_Pack.pdf', (18, 54), cv2.FONT_HERSHEY_DUPLEX, .95, (255, 255, 255), 2, cv2.LINE_AA)
fs = sorted(glob.glob('clips/c2_raw/*.jpg')); N = len(fs); prev = None
for i, f in enumerate(fs):
    im = cv2.imread(f); hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV)
    m = ((hsv[..., 2] > 200) & (hsv[..., 1] < 45)).astype(np.uint8) * 255
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    cs, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    c = max(cs, key=cv2.contourArea)
    box = cv2.boxPoints(cv2.minAreaRect(c)); s = box.sum(1); d = np.diff(box, axis=1)[:, 0]
    q = np.float32([box[np.argmin(s)], box[np.argmin(d)], box[np.argmax(s)], box[np.argmax(d)]])
    if prev is not None: q = prev * .55 + q * .45
    prev = q
    off = int(np.clip((i / N - .4) / .55, 0, 1) * (doc.shape[0] - (SH - 80)) * .45)
    scr = cv2.resize(np.vstack([bar, doc[off:off + SH - 80]]), (W, SH))
    M = cv2.getPerspectiveTransform(np.float32([[0, 0], [W, 0], [W, SH], [0, SH]]), q)
    warp = cv2.warpPerspective(scr, M, (im.shape[1], im.shape[0]), flags=cv2.INTER_AREA)
    qm = np.zeros(m.shape, np.uint8); cv2.fillConvexPoly(qm, q.astype(np.int32), 255)
    mm = cv2.bitwise_and(qm, cv2.dilate(m, np.ones((9, 9), np.uint8)))
    mm = cv2.GaussianBlur(cv2.erode(mm, np.ones((3, 3), np.uint8)), (5, 5), 0).astype(np.float32)[..., None] / 255
    cv2.imwrite(f.replace('c2_raw', 'c2'), (im * (1 - mm) + warp * mm).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 92])
print('done', N)

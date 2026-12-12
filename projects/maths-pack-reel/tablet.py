"""Track the blank white tablet screen in clip c1 and put the Maths pack PDF on it (cover, then scrolling pages)."""
import cv2, numpy as np, glob, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
W = 600
def sc(im): return cv2.resize(im, (W, int(im.shape[0] * W / im.shape[1])), interpolation=cv2.INTER_AREA)
gap = np.full((12, W, 3), 225, np.uint8)
doc = np.vstack([sc(cv2.imread('pages/cover.jpg')), gap, sc(cv2.imread('pages/p19.png')), gap, sc(cv2.imread('pages/p30.png'))])
RATIO = 1.75; SH = int(W * RATIO)
bar = np.full((84, W, 3), (77, 52, 18), np.uint8)
cv2.putText(bar, 'Maths_Board_Pack.pdf', (20, 56), cv2.FONT_HERSHEY_DUPLEX, 1.0, (255, 255, 255), 2, cv2.LINE_AA)
fs = sorted(glob.glob('clips/c1_raw/*.jpg')); N = len(fs); prev = None
for i, f in enumerate(fs):
    im = cv2.imread(f); hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV)
    m = ((hsv[..., 2] > 210) & (hsv[..., 1] < 40)).astype(np.uint8) * 255
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    cs, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    c = max(cs, key=cv2.contourArea)
    box = cv2.boxPoints(cv2.minAreaRect(c))
    # left edge = two points with smallest x; order by y
    L = box[np.argsort(box[:, 0])[:2]]; L = L[np.argsort(L[:, 1])]; tl, bl = L
    v = bl - tl; hgt = np.linalg.norm(v); n = np.array([v[1], -v[0]]) / hgt  # perpendicular
    if n[0] < 0: n = -n
    wid = hgt / RATIO
    q = np.float32([tl, tl + n * wid, bl + n * wid, bl])
    if prev is not None: q = prev * .55 + q * .45
    prev = q
    off = int(np.clip((i / N - .35) / .6, 0, 1) * (doc.shape[0] - (SH - 84)) * .5)
    scr = np.vstack([bar, doc[off:off + SH - 84]]); scr = cv2.resize(scr, (W, SH))
    M = cv2.getPerspectiveTransform(np.float32([[0, 0], [W, 0], [W, SH], [0, SH]]), q)
    warp = cv2.warpPerspective(scr, M, (im.shape[1], im.shape[0]), flags=cv2.INTER_AREA)
    qm = np.zeros(m.shape, np.uint8); cv2.fillConvexPoly(qm, q.astype(np.int32), 255)
    mm = cv2.bitwise_and(qm, cv2.dilate(m, np.ones((9, 9), np.uint8)))  # keep fingers/occluders
    mm = cv2.GaussianBlur(cv2.erode(mm, np.ones((3, 3), np.uint8)), (5, 5), 0).astype(np.float32)[..., None] / 255
    out = (im * (1 - mm) + warp * mm).astype(np.uint8)
    cv2.imwrite(f.replace('c1_raw', 'c1'), out, [cv2.IMWRITE_JPEG_QUALITY, 92])
print('done', N)

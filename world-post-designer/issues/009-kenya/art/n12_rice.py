"""Page 12. The outline of Fort Jesus (traced from the plan of 1635, simplified) laid out in grains of rice at actual size, with a trail that leaves by the gate.
n12_rice.py out.jpg [dpi]"""
import sys, math
import numpy as np
from PIL import Image, ImageDraw
from scipy.ndimage import distance_transform_edt as edt, gaussian_filter as gf
out, dpi = sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 300; W, H = 230.0, 246.0; k = dpi / 25.4; nx, ny = round(W * k), round(H * k); rng = np.random.default_rng(1729)
RAW = [(274, 333), (349, 347), (428, 331), (411, 402), (436, 477), (388, 484), (378, 497), (334, 497), (324, 484), (274, 478), (291, 405)]
s = 1.2; OUT = [((x - 355) * s + W / 2, (y - 414) * s + H / 2 - 17) for x, y in RAW]
def mask(poly, q=4):
    im = Image.new('L', (int(W * q), int(H * q))); ImageDraw.Draw(im).polygon([(x * q, y * q) for x, y in poly], fill=255); return np.asarray(im) > 0
q = 4; M = mask(OUT); d = edt(M) / q                                            # mm in from the outside of the wall
gx, gy = (OUT[7][0] + OUT[6][0]) / 2, OUT[7][1]                                 # the gate, in the middle of the foot
Y, X = np.mgrid[0:M.shape[0], 0:M.shape[1]] / q; gate = (np.abs(X - gx) < 11.5) & (Y > gy - 60)
sx = lambda x: (x - 355) * s + W / 2
sy = lambda y: (y - 414) * s + H / 2 - 17
cx0, cx1, cy0, cy1 = sx(291) + 17, sx(411) - 15, sy(347) + 17, sy(478) - 15                # the courtyard
court_ = (X > cx0) & (X < cx1) & (Y > cy0) & (Y < cy1); wall = M & (d > 1.5) & ~court_ & ~gate
pts = []; ys, xs = np.nonzero(wall)
area = wall.sum() / q / q; n1 = int(area / 3.0); idx = rng.integers(0, len(ys), n1)
for i in idx: pts.append((xs[i] / q + rng.uniform(-.2, .2), ys[i] / q + rng.uniform(-.2, .2)))
order = []; layer = np.sort(rng.uniform(0, 1, n1)); order = [(p, z) for p, z in zip(pts, layer)]
def spill(n, f):                                                                # loose grains
    for _ in range(n):
        p = f()
        if 3 < p[0] < W - 3 and 3 < p[1] < H - 3: order.append((p, .97))
def court():
    while True:
        x, y = rng.uniform(cx0, cx1), rng.uniform(cy0, cy1)
        if rng.random() < math.exp(-min(x - cx0, cx1 - x, y - cy0, cy1 - y) / 3.5): return x, y
spill(60, court)
def trail():
    t = rng.uniform(0, 1) ** .85; y = cy1 - 6 + t * (H - cy1 + 6); return gx + 9 * math.sin(t * 4.2) * t + rng.normal(0, 1.6 + 4.4 * t), y
spill(150, trail)
def edge():
    a = rng.uniform(0, 2 * math.pi); r = rng.normal(0, 1); i = rng.integers(0, len(OUT)); (x0, y0), (x1, y1) = OUT[i], OUT[(i + 1) % len(OUT)]; t = rng.uniform(); return x0 + (x1 - x0) * t + rng.normal(0, 3.2), y0 + (y1 - y0) * t + rng.normal(0, 3.2)
spill(300, edge)
def clear(p):                                                                  # nothing lies under the words or under the caption: such a grain is pushed aside, never taken away
    x, y = p
    if 60 < x < 154 and 46 < y < 152 and court_[int(y * q), int(x * q)]: x = 57.5 if x < 107 else 156.0
    if x < 98 and y > 212: y = 209.0
    return x, y
order = [(clear(p), z) for p, z in order]
img = np.zeros((ny, nx, 3), np.float32); base = np.array([20, 18, 17], np.float32) / 255; img[:] = base ** 2.2
L = np.array([-.52, -.62, .59]); L = L / np.linalg.norm(L); HV = (L + np.array([0, 0, 1])); HV = HV / np.linalg.norm(HV)
def grain(x, y, z):
    a = rng.uniform(0, math.pi); ln = rng.uniform(5.6, 7.2) / 2; wd = rng.uniform(.88, 1.12); bend = rng.uniform(-.05, .05); R = ln + 1.2
    x0, x1, y0, y1 = max(0, int((x - R) * k)), min(nx, int((x + R) * k) + 1), max(0, int((y - R) * k)), min(ny, int((y + R) * k) + 1)
    if x1 - x0 < 3 or y1 - y0 < 3: return
    PX, PY = np.meshgrid((np.arange(x0, x1) + .5) / k - x, (np.arange(y0, y1) + .5) / k - y); ca, sa = math.cos(a), math.sin(a)
    def field(px, py):
        u = px * ca + py * sa; v = -px * sa + py * ca - bend * (u ** 2) + bend * ln * ln * .4; t = u / ln; ww = wd * np.sqrt(np.clip(1 - np.abs(t) ** 2.6, 0, 1)) + 1e-4; return u, v, t, ww
    reg = img[y0:y1, x0:x1]
    u, v, t, ww = field(PX - .42, PY - .5); sh = np.clip((ww + .35 - np.abs(v)) / .7, 0, 1) * (np.abs(t) < 1.04); reg *= (1 - .72 * sh)[..., None]      # its shadow on whatever lies below
    u, v, t, ww = field(PX, PY); cov = np.clip((ww - np.abs(v)) * k * 1.1 + .5, 0, 1) * (np.abs(t) < 1)
    nv = np.clip(v / ww, -1, 1); nu = np.sign(t) * np.abs(t) ** 3 * .75; nz = np.sqrt(np.clip(1 - nv ** 2 * .96 - nu ** 2 * .5, .02, 1)); nX = nu * ca - nv * sa; nY = nu * sa + nv * ca
    dif = np.clip(nX * L[0] + nY * L[1] + nz * L[2], 0, 1); sp = np.clip(nX * HV[0] + nY * HV[1] + nz * HV[2], 0, 1) ** 46
    line = 1 - .10 * np.exp(-((nv - .18) / .10) ** 2) * (np.abs(t) < .8); tip = 1 - .22 * np.exp(-((t - .93) / .10) ** 2)                              # the crease along a grain, and the germ end
    lum = (.10 + .86 * dif) * line * tip * (.52 + .48 * z) * rng.uniform(.88, 1.04); warm = 1 - dif
    c = np.stack([lum * (1 - .02 * warm), lum * (.965 - .10 * warm), lum * (.90 - .22 * warm)], -1) + (.38 * sp * (.5 + .5 * z))[..., None]
    reg[:] = reg * (1 - cov[..., None]) + c * cov[..., None]
for (x, y), z in order: grain(x, y, z)
v = np.clip(img, 0, 1) ** (1 / 2.2); Image.fromarray((v * 255 + rng.uniform(-.5, .5, (ny, nx, 1))).clip(0, 255).astype('uint8')).save(out, quality=91, subsampling=0); print(len(order), 'grains', nx, ny)

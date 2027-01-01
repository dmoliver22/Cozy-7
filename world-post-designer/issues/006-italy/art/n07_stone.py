"""Page 7: the heavy stone in the air over Pozzuoli, and the soldiers who had just thrown it less far, looking up.   312 x 447 mm.   python3 -P art/n07_stone.py images [px per mm]"""
import sys, math, numpy as np
from PIL import Image, ImageDraw
from scipy.ndimage import gaussian_filter, map_coordinates
OUT = sys.argv[1]; K = float(sys.argv[2]) if len(sys.argv) > 2 else 8.0
W, H = 312, 447; PW, PH = int(W * K), int(H * K); SEED = int(sys.argv[3]) if len(sys.argv) > 3 else 1; rnd = np.random.RandomState(SEED)
hexa = lambda h: np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], float); INK, CREAM, RED = map(hexa, ('#141211', '#faf4e6', '#B5121B'))
# ---- the body of the stone: blunt planes, then noise
TH, PHN = 1100, 2200; th = np.linspace(0, math.pi, TH)[:, None]; ph = np.linspace(0, 2 * math.pi, PHN)[None, :]
D = np.stack([np.sin(th) * np.cos(ph), np.broadcast_to(np.cos(th), (TH, PHN)), np.sin(th) * np.sin(ph)], -1)
n = rnd.randn(17, 3); n /= np.linalg.norm(n, axis=1)[:, None]; off = rnd.uniform(.74, 1.04, 17); acc = np.zeros((TH, PHN)); p = 42.0
for a, o in zip(n, off): acc += np.clip(D @ a / o, 0, None) ** p
R = 1 / acc ** (1 / p)
def noise3(P, f, seed):
    g = np.random.RandomState(seed).randn(40, 40, 40); q = (P * f) % 38 + .5; return map_coordinates(g, [q[..., 0], q[..., 1], q[..., 2]], order=1, mode='wrap')
S = D * R[..., None]; fb = sum(a * noise3(S + 5, f, s) for f, a, s in ((1.9, .034, 1), (4.1, .020, 2), (8, .013, 3), (17, .0075, 4))); ridge = -.03 * np.exp(-np.abs(noise3(S + 9, 1.9, 8)) * 9)
R = R * (1 + fb + ridge)
CX, CY, AX, AY = 172.0, 77.0, 88.0, 72.0; tilt = math.radians(-14)
x0, x1, y0, y1 = int(25 * K), int(311 * K), 0, int(190 * K)
X, Y = np.meshgrid(((np.arange(x0, x1) + .5) / K - CX), ((np.arange(y0, y1) + .5) / K - CY)); u = (X * math.cos(tilt) + Y * math.sin(tilt)) / AX; v = (-X * math.sin(tilt) + Y * math.cos(tilt)) / AY
def rad(px, py, pz):
    l = np.sqrt(px * px + py * py + pz * pz) + 1e-9; a = np.arccos(np.clip(py / l, -1, 1)) / math.pi * (TH - 1); b = (np.arctan2(pz, px) % (2 * math.pi)) / (2 * math.pi) * (PHN - 1); return map_coordinates(R, [a, b], order=1) - l
z = np.full(u.shape, 2.0); hit = np.zeros(u.shape, bool); live = np.hypot(u, v) < 1.9; zz = z[live]; uu, vv = u[live], v[live]; h = np.zeros(zz.shape, bool)
for _ in range(120):
    d = rad(uu, vv, zz); h |= d > 0; zz = np.where(h, zz, zz - np.clip(-d * .55, .006, .10)); zz = np.where(zz < -1.5, -1.5, zz)
lo, hi = zz.copy(), zz + .06                                # finer
for _ in range(9): m = (lo + hi) / 2; ins = rad(uu, vv, m) > 0; lo = np.where(ins, m, lo); hi = np.where(ins, hi, m)
z[live] = lo; hit[live] = h; depth = np.where(hit, z * 92.0, np.nan); fill = np.where(hit, depth, -40.0)
mask = gaussian_filter(hit.astype(float), .7)
mic = sum(a * gaussian_filter(rnd.randn(*u.shape), s * K / 8) / (.2821 / (s * K / 8)) for s, a in ((1.0, .028), (2.6, .06), (7, .10))); surf = np.where(hit, fill, 0) + mic
w = gaussian_filter(hit.astype(float), .9 * K / 8) + 1e-6; sm = gaussian_filter(surf * hit, .9 * K / 8) / w; gy, gx = np.gradient(sm, 1 / K); ln = np.sqrt(gx * gx + gy * gy + 1); N = np.stack([-gx / ln, -gy / ln, 1 / ln], -1)
L = np.array([-.55, -.70, .46]); L /= np.linalg.norm(L); dif = np.clip(N @ L, 0, 1); L2 = np.array([.6, .75, .15]); L2 /= np.linalg.norm(L2); rim = np.clip(N @ L2, 0, 1)
occ = np.zeros(u.shape)
for sg, wt in ((1.2, .55), (4, .5), (11, .35)):
    ww = gaussian_filter(hit.astype(float), sg * K) + 1e-6; occ += wt * np.clip((gaussian_filter(np.where(hit, fill, 0), sg * K) / ww - fill) / (1.0 * sg + .6), -.35, 1)
sh = np.zeros(u.shape)
for d in np.linspace(1.5, 42, 24):
    dx, dy = -L[0] * d / L[2] * K, -L[1] * d / L[2] * K; yy, xx = np.mgrid[0:u.shape[0], 0:u.shape[1]]; m = map_coordinates(np.where(hit, fill, -99), [np.clip(yy - dy, 0, None), np.clip(xx - dx, 0, None)], order=0); sh = np.maximum(sh, np.clip((m - fill - d) / 2.0, 0, 1))
sh = gaussian_filter(sh, .5 * K / 4); mott = gaussian_filter(rnd.randn(*u.shape), 2.2 * K); mott /= mott.std(); grain = gaussian_filter(rnd.randn(*u.shape), .8 * K / 8); grain /= grain.std()
val = .05 + .92 * dif ** 1.2 * (1 - .82 * sh) + .05 * rim; val *= (1 - .62 * np.clip(occ, -.3, 1)); val *= 1 + .07 * mott + .055 * grain
pits = gaussian_filter(rnd.randn(*u.shape), .34 * K); pits /= pits.std(); val *= 1 - .38 * np.clip(pits - 1.75, 0, 1); val = np.clip(val, 0, 1) ** .96
glow = np.clip(N @ (np.array([.35, .9, .05]) / .967), 0, 1) ** 1.6 * .30                                                           # red light from below
body = INK + (CREAM - INK) * val[..., None]; body = body * (1 - glow[..., None]) + RED * .62 * glow[..., None]
img = np.ones((PH, PW, 3)) * RED; yy, xx = np.mgrid[0:PH, 0:PW]
img[y0:y1, x0:x1] = img[y0:y1, x0:x1] * (1 - mask[..., None]) + body * mask[..., None]
# ---- the iron beam that she threw among them
sys.path.insert(0, __file__.rsplit('/', 1)[0]); from n07_beam import beam; img = beam(img, K, a=(21.0, 154.0), b=(80.0, 75.0))
# ---- crumbs of earth that fall off it
im = Image.fromarray(np.clip(img, 0, 255).round().astype('uint8')); SS = 2; lay = Image.new('L', (PW * SS, PH * SS), 0); dr = ImageDraw.Draw(lay); q = K * SS
for _ in range(64):
    t = rnd.rand(); cx, cy = 95 + 150 * t + rnd.randn() * 8, 151 + min(abs(rnd.randn()), 1.5) * 7 - 20 * abs(t - .5); r = .35 + abs(rnd.randn()) * .95; a0 = rnd.rand() * 6
    dr.polygon([((cx + r * (1 + .35 * rnd.randn()) * math.cos(a0 + k * 1.05)) * q, (cy + r * (1 + .35 * rnd.randn()) * math.sin(a0 + k * 1.05)) * q) for k in range(6)], fill=255)
# ---- the soldiers, seen from behind, looking up. Helmets of the fourteenth century: kettle hats and bascinets
def curve(pts, k=14):                                       # smooth closed line through the points
    P = np.array(pts, float); n_ = len(P); out = []
    for i in range(n_):
        a, b, c, d = P[i - 1], P[i], P[(i + 1) % n_], P[(i + 2) % n_]
        for t in np.linspace(0, 1, k, endpoint=False): out.append(.5 * ((2 * b) + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    return out
lines = []
def man(x, top, s, kind, lean=0.0, spear=None):
    g = lambda pts: [((x + (px + lean * (30 - py) * .05) * s) * q, (top + py * s) * q) for px, py in pts]
    if spear: sx, st, tl = spear; dr.polygon([((x + sx - .9) * q, 460 * q), ((x + sx + .9) * q, 460 * q), ((x + sx + tl + .7) * q, (st + 15) * q), ((x + sx + tl - .7) * q, (st + 15) * q)], fill=255); dr.polygon([((x + sx + tl + a) * q, (st + b) * q) for a, b in ((0, 0), (2.5, 9.5), (1.1, 16), (-1.1, 16), (-2.5, 9.5))], fill=255)
    dr.polygon(g(curve([(-8, 24), (-8.4, 31), (-20, 37.5), (-28, 46), (-31, 62), (-32, 110), (32, 110), (31, 62), (28, 46), (20, 37.5), (8.4, 31), (8, 24)], 10)), fill=255)
    dr.polygon(g(curve([(-9, 10), (-9.6, 20), (-7.5, 29), (0, 32), (7.5, 29), (9.6, 20), (9, 10), (0, 4)], 10)), fill=255)
    if kind == 'kettle': crown = curve([(-10.4, 13), (-9.6, 5.5), (-5.2, .6), (0, -.6), (5.2, .6), (9.6, 5.5), (10.4, 13), (0, 15)], 12); brim = curve([(-18.5, 17.8), (-10, 11.6), (0, 10.4), (10, 11.6), (18.5, 17.8), (9, 19.4), (0, 19.9), (-9, 19.4)], 12); dr.polygon(g(crown), fill=255); dr.polygon(g(brim), fill=255); lines.append((g(crown)[10:40], s)); lines.append((g(brim)[3:38], s))
    elif kind == 'basc': c = curve([(-11.2, 19), (-10.4, 8.5), (-5.5, 1), (.8, -5.6), (6, 1), (10.5, 8.5), (11.2, 19), (12.8, 31), (0, 35), (-12.8, 31)], 12); dr.polygon(g(c), fill=255); lines.append((g(c)[2:40], s))
    else: c = curve([(-10.6, 20), (-10.2, 9), (-5.6, 1.4), (0, -.4), (5.6, 1.4), (10.2, 9), (10.6, 20), (6, 27), (0, 28.5), (-6, 27)], 12); dr.polygon(g(c), fill=255); lines.append((g(c)[2:40], s)); lines.append(([((x + a * s) * q, (top + b * s) * q) for a, b in ((-10.6, 15), (-5, 16.6), (0, 17), (5, 16.6), (10.6, 15))], s))
back = [(33, 401, .80, 'kettle', 0, None), (84, 406, .78, 'round', 0, (11, 392, 1.5)), (238, 404, .78, 'round', 0, (-12, 392, -2)), (287, 405, .79, 'round', 0, None)]
for m in back: man(*m)
bl = lay.copy(); lb = lines; lines = []; lay.paste(0, (0, int(386 * q), PW * SS, PH * SS)) if False else None
front = Image.new('L', lay.size, 0); dr = ImageDraw.Draw(front)
for m in [(8, 412, 1.10, 'kettle', 0, (25, 390, 3)), (60, 417, 1.08, 'round', 0, None), (111, 419, 1.06, 'kettle', 0, None), (211, 420, 1.06, 'kettle', 0, None), (262, 416, 1.09, 'round', 0, (23, 390, 2)), (309, 413, 1.08, 'round', 0, None)]: man(*m)
def stroke(ls, w, clip): l = Image.new('L', lay.size, 0); d = ImageDraw.Draw(l); [d.line(p_, fill=255, width=int(w * q * s), joint='curve') for p_, s in ls]; return np.minimum(np.asarray(l, float), np.asarray(clip, float))
down = lambda a: np.asarray(Image.fromarray(np.asarray(a).astype('uint8')).resize((PW, PH), Image.LANCZOS), float)[..., None] / 255
img = np.asarray(im, float); fade = np.clip((yy / K - 395) / 52, 0, 1)[..., None]; bk = INK * .78 + RED * .22
m = down(bl); img = img * (1 - m) + bk * m; m = down(stroke(lb, .9, bl)) * .55; img = img * (1 - m) + (RED * .7 + CREAM * .3) * m
# ---- Maria: one of them by her shape, a head taller, and the only light thing among the dark
# No pointed helmet, for her or anybody: in one light colour it would be read as a hood of our own time
her = Image.new('L', lay.size, 0); dr = ImageDraw.Draw(her); keep, lines = lines, []; man(163, 395, 1.42, 'kettle', 0, (37, 389, 2)); m = down(her); img = img * (1 - m) + CREAM * m; m = down(stroke(lines[1:], .8, her)); img = img * (1 - m) + RED * m; lines = keep
m = down(front); img = img * (1 - m) + INK * m; m = down(stroke(lines, 1.0, front)) * .9; img = img * (1 - m) + (RED * .25 + CREAM * .75) * m
Image.fromarray(np.clip(img, 0, 255).round().astype('uint8')).save(f'{OUT}/n07-stone.jpg', quality=90, subsampling=0); print('n07-stone', PW, PH)

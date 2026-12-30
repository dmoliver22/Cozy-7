"""Page 14. A clear bag of boiled beans and maize at actual size, held by the neck in one hand. Drawn lying down, then stood up; the hand is a smooth 3-D form (signed distances). n14_beans.py out.jpg [dpi]"""
import sys, math
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter as gf
out, dpi = sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 300; W, H = 218.0, 162.0; k = dpi / 25.4; nx, ny = round(W * k), round(H * k); rng = np.random.default_rng(8082017)
xs = np.linspace(0, W, 400); nz = lambda s, a: a * gf(rng.standard_normal(400), s) / gf(rng.standard_normal(4000), s).std()
# the bag, with its bottom to the left and its neck to the right: the picture is turned at the end, so that right is up
from scipy.interpolate import splprep, splev
from scipy.ndimage import distance_transform_edt as edt
yy, xx = np.mgrid[0:ny, 0:nx].astype(np.float32); xx = (xx + .5) / k; yy = (yy + .5) / k
P = np.array([(15, 32), (8, 54), (9, 82), (8, 110), (15, 133), (34, 148), (62, 151), (88, 143), (108, 122), (122, 101), (135, 92), (152, 90), (176, 92), (192, 98), (207, 108), (212, 99), (207, 88), (213, 77), (208, 65), (196, 61), (181, 69), (165, 73), (148, 72), (134, 69), (120, 58), (106, 36), (88, 17), (60, 9), (34, 14)], float)
tck, _ = splprep(np.vstack([P, P[:1]]).T, s=30, per=True); C = np.array(splev(np.linspace(0, 1, 900), tck)).T
from PIL import ImageDraw
mk = Image.new('L', (nx, ny), 0); ImageDraw.Draw(mk).polygon([(q[0] * k, q[1] * k) for q in C], fill=255); mk = np.asarray(mk) > 0
sd = ((edt(mk) - edt(~mk)) / k).astype(np.float32)                                # millimetres inside the bag's edge
at = lambda x, y: sd[min(ny - 1, max(0, int(y * k))), min(nx - 1, max(0, int(x * k)))]
wv = lambda seed, s, amp: (lambda q: amp * q / q.std())(gf(np.random.default_rng(seed).standard_normal(400), s))
items = []
def ok(x, y): return x < 101 + 5 * math.sin(y / 17) - .0011 * (y - 80) ** 2 and at(x, y) > 8.6      # full to a hand's breadth below the fist
n = 0
while n < 700:
    x, y = rng.uniform(6, 120), rng.uniform(8, H - 8)
    if ok(x, y): items.append((x, y, rng.uniform(0, 1))); n += 1
items.sort(key=lambda t: t[2])
img = np.ones((ny, nx, 3), np.float32); L = np.array([.60, -.50, .63]); L /= np.linalg.norm(L); HV = L + np.array([0, 0, 1]); HV /= np.linalg.norm(HV)
def item(x, y, z):
    bean = rng.random() < .54; a = rng.uniform(0, 2 * math.pi); R = 11.5; sc = rng.uniform(.9, 1.08)
    x0, x1, y0, y1 = max(0, int((x - R) * k)), min(nx, int((x + R) * k) + 1), max(0, int((y - R) * k)), min(ny, int((y + R) * k) + 1)
    if x1 - x0 < 4 or y1 - y0 < 4: return
    PX, PY = np.meshgrid((np.arange(x0, x1) + .5) / k - x, (np.arange(y0, y1) + .5) / k - y); ca, sa = math.cos(a), math.sin(a)
    def shape(px, py):
        u = (px * ca + py * sa) / sc; v = (-px * sa + py * ca) / sc
        if bean:
            vb = v + .020 * u * u - .9; r2 = np.abs(u / 8.3) ** 2.25 + np.abs(vb / 4.35) ** 2.1; r2 = r2 + .55 * np.exp(-(u / 2.6) ** 2 - ((v - 4.6) / 1.5) ** 2); return u, v, r2, 7.4 * np.clip(1 - r2, 0, 1) ** .5
        w = np.interp(u, [-5.6, -4.2, -1.5, 1.5, 3.8, 5.0], [2.3, 3.9, 5.1, 5.7, 5.4, 4.2]); e = np.clip((np.abs(u + .3) / 5.35), 0, 2) ** 4.5
        r2 = np.abs(v / w) ** 2.6 + e; h = 3.7 * np.clip(1 - r2, 0, 1) ** .5; h = h - .95 * np.exp(-((u - 3.5) / 1.5) ** 2 - (v / 2.5) ** 2) - .5 * np.exp(-((u + 2.4) / 1.9) ** 2 - (v / 1.3) ** 2); return u, v, r2, np.maximum(h, 0)
    reg = img[y0:y1, x0:x1]
    _, _, r2, _ = shape(PX + 1.9, PY - 1.5); sh = 1 / (1 + np.exp((r2 - .92) * 7)); reg *= (1 - .62 * sh)[..., None]
    _, _, r2, _ = shape(PX + .6, PY - .5); sh = 1 / (1 + np.exp((r2 - 1.0) * 14)); reg *= (1 - .45 * sh)[..., None]
    u, v, r2, h = shape(PX, PY); gy, gx = np.gradient(h, 1 / k); g = np.hypot(gx, gy); cov = np.clip((1 - r2) / np.maximum(np.hypot(*np.gradient(r2)), 1e-4) + .5, 0, 1)
    N = np.stack([-gx, -gy, np.full_like(gx, 1.0)], -1); N /= np.linalg.norm(N, axis=-1, keepdims=True); dif = np.clip(N @ L, 0, 1); s0 = np.clip(N @ HV, 0, 1); rim = (1 - N[..., 2]) ** 3
    if bean:
        base = np.array([.40, .012, .018]) * rng.uniform(.62, 1.2) * np.array([1, rng.uniform(.7, 1.6), 1]); c = base * (.20 + 1.15 * dif)[..., None] + (.75 * s0 ** 90 + .10 * s0 ** 12)[..., None] + (rim * .05)[..., None]
        hil = np.exp(-(u / 1.35) ** 4 - ((v - 2.9) / .55) ** 4); c = c * (1 - hil[..., None]) + np.array([.80, .74, .66]) * (.3 + .7 * dif)[..., None] * hil[..., None]
    else:
        t = np.clip((u + 5) / 9, 0, 1)[..., None]; base = np.array([.86, .66, .34]) * t + np.array([.80, .60, .33]) * (1 - t); base = base * rng.uniform(.86, 1.06); germ = np.exp(-(((u + 1.9) / 2.5) ** 2 + (v / 1.75) ** 2) ** 2)[..., None]; base = base * (1 - germ) + np.array([.95, .86, .66]) * germ; tip = np.clip((-u - 4.3) / 1.2, 0, 1)[..., None]; base = base * (1 - tip * .75) + np.array([.22, .12, .06]) * tip * .75
        c = base * (.26 + .86 * dif)[..., None] + (.14 * s0 ** 40 + .05 * s0 ** 8)[..., None]
    c = c * (.60 + .40 * z); reg[:] = reg * (1 - cov[..., None]) + c * cov[..., None]
for t in items: item(*t)
img = 1 - (1 - img) * np.clip(sd / 1.2, 0, 1)[..., None]                                      # no shadow falls outside the plastic
# the film of the bag: creases that run out of the gathered neck and the two bottom corners and catch the light
col = [np.flatnonzero(mk[:, i]) for i in range(nx)]; tp = np.array([c[0] if len(c) else ny / 2 for c in col], np.float32) / k; bo = np.array([c[-1] if len(c) else ny / 2 for c in col], np.float32) / k
tp, bo = gf(tp, 1.2 * k), gf(bo, 1.2 * k); u = np.clip((yy - tp[None]) / np.maximum(bo - tp, 1)[None], 0, 1)            # 0 at the top edge of the bag, 1 at the bottom: every crease runs through the neck
def creases(sx, su, seed):
    q = gf(np.random.default_rng(seed).standard_normal((420, 160)), (su, sx)); q /= q.std(); v = u * 418.9; h = np.clip(xx / 2.1, 0, 158.9); i, j = v.astype(int), h.astype(int); a_, b_ = v - i, h - j
    return (q[i, j] * (1 - b_) + q[i, j + 1] * b_) * (1 - a_) + (q[i + 1, j] * (1 - b_) + q[i + 1, j + 1] * b_) * a_
near = np.exp(-np.abs(xx - 160) / 30); far = np.exp(-(xx - 8) / 26) * (np.abs(u - .5) * 2) ** 2
f = (1.0 * creases(9, 13, 3) + .5 * creases(5, 6, 4)) * (.10 + 1.5 * near) + 1.1 * creases(7, 14, 9) * far
fl = np.random.default_rng(12).standard_normal((ny // 6, nx // 6)); fl = gf(fl, (7 * k / 6, 15 * k / 6)); f = f + .75 * np.asarray(Image.fromarray((fl / fl.std()).astype(np.float32)).resize((nx, ny), Image.BICUBIC))
f = gf(f, .3 * k); gy, gx = np.gradient(f, 1 / k); sl = -(-.35 * gx + .94 * gy); w = np.clip(sd * k / 1.4 + .5, 0, 1)
hi = 1 - np.exp(-np.clip(sl - .16, 0, 9) ** 2 * 26); lo = 1 - np.exp(-np.clip(-sl - .14, 0, 9) ** 2 * 14)
rim = np.exp(-((sd - .35) / .38) ** 2); rim2 = np.exp(-((sd - 2.3) / .75) ** 2); rim3 = np.exp(-((sd - 3.9) / .55) ** 2)
img = img * (1 - (w * (.085 + .30 * lo + .22 * rim3))[..., None]); A = w * np.clip(.045 + .78 * hi + .45 * rim2, 0, .9)
img = img * (1 - A[..., None]) + np.array([.985, .98, .97]) * A[..., None]; e = (.72 * rim * (sd > -.8))[..., None]; img = img * (1 - e) + np.array([.10, .095, .09]) * e
img = np.rot90(img, 1).copy(); ny, nx = img.shape[:2]                                          # stand it up
# the hand: palm behind the neck of the bag, four fingers round the front, the thumb across them. 24.5 mm to a unit, centre of the fist at 81, 56 mm
S = 24.5; HX, HY = 81.0, 57.0; st = 2; gx_, gy_ = np.meshgrid(((np.arange(0, nx, st) + .5) / k - HX) / S, ((np.arange(0, int(118 * k), st) + .5) / k - HY) / S); x, y = gx_.astype(np.float32), gy_.astype(np.float32)
def smin(p, q, r): h = np.clip(.5 + .5 * (q - p) / r, 0, 1); return q * (1 - h) + p * h - r * h * (1 - h)
def cap(z, p, q, r1, r2):
    p = np.array(p, np.float32); b = np.array(q, np.float32) - p; bb = b @ b; t = np.clip(((x - p[0]) * b[0] + (y - p[1]) * b[1] + (z - p[2]) * b[2]) / bb, 0, 1)
    return np.sqrt((x - p[0] - t * b[0]) ** 2 + (y - p[1] - t * b[1]) ** 2 + (z - p[2] - t * b[2]) ** 2) - (r1 + (r2 - r1) * t)
def ell(z, c, r):
    u, v, w = x - c[0], y - c[1], z - c[2]; k0 = np.sqrt((u / r[0]) ** 2 + (v / r[1]) ** 2 + (w / r[2]) ** 2); k1 = np.sqrt((u / r[0] ** 2) ** 2 + (v / r[1] ** 2) ** 2 + (w / r[2] ** 2) ** 2) + 1e-6; return k0 * (k0 - 1) / k1
FN = [(-1.22, .10, .455, 1.02), (-.36, .02, .47, 1.20), (.50, .06, .45, 1.08), (1.27, .20, .385, .78)]            # height, set back, thickness, reach
def fingers(z):
    d = np.full_like(x, 9.)
    for i, (fy, bk, r, xt) in enumerate(FN):
        sl = .05 * (i - 1.3); a_, b_, c_, e_ = (-1.30 + bk, fy, -.75), (-1.62 + bk, fy, .05), (-1.05 + bk, fy + sl * .4, .86), (xt - .55, fy + sl, 1.02)
        f = smin(cap(z, a_, b_, r, r * 1.02), cap(z, b_, c_, r * 1.06, r * 1.02), .16); f = smin(f, cap(z, c_, e_, r * 1.02, r * .96), .16); f = smin(f, cap(z, e_, (xt, fy + sl * 1.3, .84), r * .96, r * .84), .12)
        d = smin(d, f, .035)
    return d
def thumb(z):
    d = smin(cap(z, (2.05, .10, -.10), (1.85, -.75, .72), .72, .58), cap(z, (1.85, -.75, .72), (.98, -1.16, 1.50), .56, .47), .22)
    return smin(d, cap(z, (.98, -1.16, 1.50), (.18, -1.02, 1.63), .47, .40), .14)
def palm(z):
    d = smin(ell(z, (.55, .05, -.85), (1.95, 1.75, .75)), ell(z, (1.75, .55, -.25), (.95, 1.15, .75)), .35)
    return smin(d, cap(z, (1.9, .25, -.65), (5.4, -1.55, -1.0), 1.12, 1.30), .55)
def hand(z): return smin(smin(palm(z), thumb(z), .22), fingers(z), .05)
z = np.full_like(x, 2.6)
for _ in range(130): z = np.maximum(z - np.clip(hand(z), -.2, .45) * .85, -2.6)
on = np.abs(hand(z)) < .06; zs = gf(np.where(on, z, -2.6), .9); g1, g0 = np.gradient(zs, st / k / S)
wr = np.random.default_rng(5).standard_normal(x.shape); sk = gf(wr, 1.1); sk = sk / sk.std(); sk2 = gf(wr, (2.0, 9)); sk2 = sk2 / sk2.std()
g0 = g0 + .05 * sk; g1 = g1 + .06 * sk2                                                             # the grain of the skin
nn = 1 / np.sqrt(1 + g0 ** 2 + g1 ** 2); N = np.stack([-g0 * nn, -g1 * nn, nn], -1); LL = np.array([-.52, -.60, .61]); LL /= np.linalg.norm(LL); HH = LL + np.array([0, 0, 1]); HH /= np.linalg.norm(HH)
dif = np.clip(N @ LL, 0, 1); sp = np.clip(N @ HH, 0, 1); from scipy.ndimage import map_coordinates
iy, ix = np.mgrid[0:x.shape[0], 0:x.shape[1]].astype(np.float32); sh = np.ones_like(x); un = st / k / S
for q in range(1, 34):
    t = q * .045; hh = map_coordinates(zs, [iy + LL[1] / .794 * t / un, ix + LL[0] / .794 * t / un], order=1, mode='nearest'); sh = np.minimum(sh, np.clip(1 - (hh - zs - t * LL[2] / .794) * 9, 0, 1))
ao = np.clip(1 - 1.5 * np.clip(gf(zs, 6 / (st / k) * .35) - zs, 0, 1), .2, 1) * np.clip(1 - .5 * np.clip(gf(zs, 14 / (st / k) * .4) - zs, 0, 1), .35, 1)
base = np.array([.235, .115, .075]); nail = np.zeros_like(x)
for (fy, bk, r, xt), i in zip(FN, range(4)): nail = np.maximum(nail, np.clip(1.15 - ((x - (xt + .03)) / .25) ** 4 - ((y - fy - .05 * (i - 1.3) * 1.3) / (r * .60)) ** 4, 0, 1))
nail = np.maximum(nail * (thumb(z) > .05), np.clip(1.15 - ((x - .16) / .30) ** 4 - ((y + 1.02 - .10 * (x - .16)) / .30) ** 4, 0, 1) * (thumb(z) < .06)); nail = gf(nail, 1.2)
crease = np.zeros_like(x)
for (fy, bk, r, xt), i in zip(FN, range(4)):
    for cx_, a_ in ((-1.05 + bk, 1.), (-.93 + bk, .6), (xt - .56, .9), (xt - .48, .5)): crease = np.maximum(crease, a_ * np.exp(-((x - cx_ - .05 * np.sin(y * 9)) / .022) ** 2) * (np.abs(y - fy) < r * .75))
crease *= (thumb(z) > .05); crease = np.maximum(crease, .9 * np.exp(-((x - .98 + .35 * (y + 1.2)) / .024) ** 2) * (thumb(z) < .06))
c = base[None, None] * (.16 + 1.30 * dif * (.25 + .75 * sh))[..., None]; c = c * (1 - .45 * gf(crease, .8))[..., None]; c = c * (1 - nail[..., None]) + (np.array([.46, .27, .21]) * (.25 + 1.05 * dif * (.3 + .7 * sh))[..., None]) * nail[..., None]
c = (c + (np.array([.30, .24, .21]) * (.55 * sp ** 26 + .22 * sp ** 7)[..., None]) * (.25 + .75 * sh)[..., None] + (nail * .30 * sp ** 60)[..., None]) * ao[..., None]
up = lambda m: np.asarray(Image.fromarray(m.astype(np.float32)).resize((nx, x.shape[0] * st), Image.BICUBIC)); cov = np.clip(up(gf(on.astype(np.float32), .7)) * 2.2 - .6, 0, 1); hh_ = cov.shape[0]
shd = np.clip(up(gf(np.roll(np.roll(on.astype(np.float32), int(3.2 * k / st), 0), int(2.6 * k / st), 1), 2.2 * k / st)), 0, 1); bagm = np.rot90(mk, 1)[:hh_]
img[:hh_] *= (1 - .42 * shd * gf(bagm.astype(np.float32), 1))[..., None]
C = np.stack([up(c[..., i]) for i in range(3)], -1); img[:hh_] = img[:hh_] * (1 - cov[..., None]) + np.clip(C, 0, 1) * cov[..., None]
v = np.clip(img, 0, 1) ** (1 / 2.2); Image.fromarray((v * 255 + .5).clip(0, 255).astype('uint8')).save(out, quality=91, subsampling=0); print(len(items), nx, ny)

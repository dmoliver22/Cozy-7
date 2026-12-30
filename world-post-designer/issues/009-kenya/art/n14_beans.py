"""Page 14. Red kidney beans and white maize at actual size, poured across the page. n14_beans.py out.jpg [dpi]"""
import sys, math
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter as gf
out, dpi = sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 300; W, H = 312.0, 172.0; k = dpi / 25.4; nx, ny = round(W * k), round(H * k); rng = np.random.default_rng(8082017)
xs = np.linspace(0, W, 400); nz = lambda s, a: a * gf(rng.standard_normal(400), s) / gf(rng.standard_normal(4000), s).std()
# a clear bag lies on its side with its mouth to the right, and the beans have run out of it
from scipy.interpolate import splprep, splev
from scipy.ndimage import distance_transform_edt as edt
yy, xx = np.mgrid[0:ny, 0:nx].astype(np.float32); xx = (xx + .5) / k; yy = (yy + .5) / k
P = np.array([(13, 30), (9, 60), (11, 100), (8, 134), (16, 154), (44, 161), (84, 164), (126, 154), (158, 136), (180, 118), (192, 119), (205, 131), (208, 122), (202, 108), (206, 92), (201, 76), (207, 60), (204, 50), (191, 62), (178, 66), (154, 46), (122, 28), (84, 17), (46, 14), (22, 18)], float)
tck, _ = splprep(np.vstack([P, P[:1]]).T, s=30, per=True); C = np.array(splev(np.linspace(0, 1, 900), tck)).T
from PIL import ImageDraw
mk = Image.new('L', (nx, ny), 0); ImageDraw.Draw(mk).polygon([(q[0] * k, q[1] * k) for q in C], fill=255); mk = np.asarray(mk) > 0
sd = ((edt(mk) - edt(~mk)) / k).astype(np.float32)                                # millimetres inside the bag's edge
at = lambda x, y: sd[min(ny - 1, max(0, int(y * k))), min(nx - 1, max(0, int(x * k)))]
wv = lambda seed, s, amp: (lambda q: amp * q / q.std())(gf(np.random.default_rng(seed).standard_normal(400), s))
outT = np.interp(xs, [180, 205, 228, 250, 280, 306], [74, 64, 44, 40, 58, 92]) + wv(21, 9, 5); outB = np.interp(xs, [180, 205, 228, 250, 280, 306], [112, 124, 141, 147, 136, 104]) + wv(22, 9, 5)
items = []
def ok(x, y):
    if x < 186: return at(x, y) > 6.5 and y > np.interp(x, [9, 50, 110, 186], [44, 30, 40, 68])
    return np.interp(x, xs, outT) < y < np.interp(x, xs, outB) and rng.random() < np.interp(x, [235, 300], [1, .25])
n = 0
while n < 1080:
    x, y = rng.uniform(6, 304), rng.uniform(8, H - 8)
    if ok(x, y): items.append((x, y, rng.uniform(0, 1))); n += 1
items.sort(key=lambda t: t[2])
for _ in range(46):                                                              # a few that rolled away
    x = rng.uniform(222, 302); up = rng.random() < .4; e = np.interp(x, xs, outT if up else outB); y = e + (-1 if up else 1) * abs(rng.normal(2, 11))
    if 7 < y < H - 7: items.append((x, y, 1.0))
img = np.ones((ny, nx, 3), np.float32); L = np.array([-.50, -.60, .63]); L /= np.linalg.norm(L); HV = L + np.array([0, 0, 1]); HV /= np.linalg.norm(HV)
def item(x, y, z):
    bean = rng.random() < .54; a = rng.uniform(0, 2 * math.pi); R = 11.5; sc = rng.uniform(.9, 1.08)
    x0, x1, y0, y1 = max(0, int((x - R) * k)), min(nx, int((x + R) * k) + 1), max(0, int((y - R) * k)), min(ny, int((y + R) * k) + 1)
    if x1 - x0 < 4 or y1 - y0 < 4: return
    PX, PY = np.meshgrid((np.arange(x0, x1) + .5) / k - x, (np.arange(y0, y1) + .5) / k - y); ca, sa = math.cos(a), math.sin(a)
    def shape(px, py):
        u = (px * ca + py * sa) / sc; v = (-px * sa + py * ca) / sc
        if bean:
            vb = v + .020 * u * u - .9; r2 = np.abs(u / 8.3) ** 2.25 + np.abs(vb / 4.35) ** 2.1; r2 = r2 + .55 * np.exp(-(u / 2.6) ** 2 - ((v - 4.6) / 1.5) ** 2); return u, v, r2, 7.4 * np.clip(1 - r2, 0, 1) ** .5
        w = np.interp(u, [-6.2, -4.5, -1, 3, 4.8, 5.5], [1.1, 2.5, 4.0, 4.9, 4.6, 3.6]); e = np.clip((np.abs(u + .35) / 5.85), 0, 2) ** 7
        r2 = np.abs(v / w) ** 2.6 + e; h = 4.9 * np.clip(1 - r2, 0, 1) ** .42; h = h - .95 * np.exp(-((u - 3.5) / 1.5) ** 2 - (v / 2.5) ** 2) - .5 * np.exp(-((u + 2.4) / 1.9) ** 2 - (v / 1.3) ** 2); return u, v, r2, np.maximum(h, 0)
    reg = img[y0:y1, x0:x1]
    _, _, r2, _ = shape(PX - 1.5, PY - 1.9); sh = 1 / (1 + np.exp((r2 - .92) * 7)); reg *= (1 - .62 * sh)[..., None]
    _, _, r2, _ = shape(PX - .5, PY - .6); sh = 1 / (1 + np.exp((r2 - 1.0) * 14)); reg *= (1 - .45 * sh)[..., None]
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
# the film of the bag: creases that run out of the gathered neck and the two bottom corners and catch the light
col = [np.flatnonzero(mk[:, i]) for i in range(nx)]; tp = np.array([c[0] if len(c) else ny / 2 for c in col], np.float32) / k; bo = np.array([c[-1] if len(c) else ny / 2 for c in col], np.float32) / k
tp, bo = gf(tp, 1.2 * k), gf(bo, 1.2 * k); u = np.clip((yy - tp[None]) / np.maximum(bo - tp, 1)[None], 0, 1)            # 0 at the top edge of the bag, 1 at the bottom: every crease runs through the neck
def creases(sx, su, seed):
    q = gf(np.random.default_rng(seed).standard_normal((420, 160)), (su, sx)); q /= q.std(); v = u * 418.9; h = np.clip(xx / 2.1, 0, 158.9); i, j = v.astype(int), h.astype(int); a_, b_ = v - i, h - j
    return (q[i, j] * (1 - b_) + q[i, j + 1] * b_) * (1 - a_) + (q[i + 1, j] * (1 - b_) + q[i + 1, j + 1] * b_) * a_
near = np.exp(-np.abs(xx - 187) / 34); far = np.exp(-(xx - 8) / 26) * (np.abs(u - .5) * 2) ** 2
f = (1.0 * creases(9, 13, 3) + .5 * creases(5, 6, 4)) * (.10 + 1.5 * near) + 1.1 * creases(7, 14, 9) * far
fl = np.random.default_rng(12).standard_normal((ny // 6, nx // 6)); fl = gf(fl, (7 * k / 6, 15 * k / 6)); f = f + .75 * np.asarray(Image.fromarray((fl / fl.std()).astype(np.float32)).resize((nx, ny), Image.BICUBIC))
f = gf(f, .3 * k); gy, gx = np.gradient(f, 1 / k); sl = -(.35 * gx + .94 * gy); w = np.clip(sd * k / 1.4 + .5, 0, 1)
hi = 1 - np.exp(-np.clip(sl - .16, 0, 9) ** 2 * 26); lo = 1 - np.exp(-np.clip(-sl - .14, 0, 9) ** 2 * 14)
rim = np.exp(-((sd - .35) / .38) ** 2); rim2 = np.exp(-((sd - 2.3) / .75) ** 2); rim3 = np.exp(-((sd - 3.9) / .55) ** 2)
img = img * (1 - (w * (.085 + .30 * lo + .22 * rim3))[..., None]); A = w * np.clip(.045 + .78 * hi + .45 * rim2, 0, .9)
img = img * (1 - A[..., None]) + np.array([.985, .98, .97]) * A[..., None]; e = (.72 * rim * (sd > -.8))[..., None]; img = img * (1 - e) + np.array([.10, .095, .09]) * e
v = np.clip(img, 0, 1) ** (1 / 2.2); Image.fromarray((v * 255 + .5).clip(0, 255).astype('uint8')).save(out, quality=91, subsampling=0); print(len(items), nx, ny)

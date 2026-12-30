"""Page 14. Red kidney beans and white maize at actual size, poured across the page. n14_beans.py out.jpg [dpi]"""
import sys, math
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter as gf
out, dpi = sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 300; W, H = 312.0, 172.0; k = dpi / 25.4; nx, ny = round(W * k), round(H * k); rng = np.random.default_rng(8082017)
xs = np.linspace(0, W, 400); nz = lambda s, a: a * gf(rng.standard_normal(400), s) / gf(rng.standard_normal(4000), s).std()
topE, botE = 36 + nz(16, 9) + nz(6, 3), 138 + nz(18, 11) + nz(6, 3)
items = []
def ok(x, y): return np.interp(x, xs, topE) < y < np.interp(x, xs, botE)
n = 0
while n < 1150:
    x, y = rng.uniform(-4, W + 4), rng.uniform(8, H - 8)
    if ok(x, y): items.append((x, y, rng.uniform(0, 1))); n += 1
items.sort(key=lambda t: t[2])
for _ in range(110):                                                             # a few that rolled away
    x = rng.uniform(6, W - 6); up = rng.random() < .35; e = np.interp(x, xs, topE if up else botE); y = e + (-1 if up else 1) * abs(rng.normal(0, 10))
    if 8 < y < H - 8: items.append((x, y, 1.0))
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
        t = np.clip((u + 5) / 9, 0, 1)[..., None]; base = np.array([.93, .86, .72]) * t + np.array([.86, .76, .58]) * (1 - t); base = base * rng.uniform(.92, 1.04); germ = np.exp(-((u + 2.0) / 2.3) ** 2 - (v / 1.5) ** 2)[..., None]; base = base * (1 - germ * .12) + germ * .10
        c = base * (.26 + .86 * dif)[..., None] + (.42 * s0 ** 60 + .06 * s0 ** 9)[..., None]
    c = c * (.60 + .40 * z); reg[:] = reg * (1 - cov[..., None]) + c * cov[..., None]
for t in items: item(*t)
v = np.clip(img, 0, 1) ** (1 / 2.2); Image.fromarray((v * 255 + .5).clip(0, 255).astype('uint8')).save(out, quality=91, subsampling=0); print(len(items), nx, ny)

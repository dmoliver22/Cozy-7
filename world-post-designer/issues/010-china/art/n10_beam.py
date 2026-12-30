"""Page 10. A red ambulance seen from above on a dark road, driving up the page; its headlamps throw one cone of light, wide enough to read by, and the ruins show only at its edges.
312 x 447 mm. The lamps are at (156 +- 12.4, 368); the light reaches the full width at y = 136. n10_beam.py out.jpg [dpi]"""
import sys, numpy as np
from PIL import Image, ImageDraw
from scipy.ndimage import gaussian_filter as gf
dpi = int(sys.argv[2]) if len(sys.argv) > 2 else 200; k = dpi / 25.4; W, H = 312., 447.; nx, ny = int(W * k), int(H * k); rng = np.random.default_rng(1976)
RED = np.array([181, 18, 27]) / 255; CREAM = np.array([250, 244, 230]) / 255; INK = np.array([20, 18, 17]) / 255
Y, X = np.mgrid[0:ny, 0:nx].astype(np.float32); X = (X + .5) / k; Y = (Y + .5) / k; CX, LY = 156., 368.; A = 1.32; SL = (156 - 9.4 * A) / (LY - 136)          # A: the ambulance is 35 mm wide
# the ruins: slabs, bricks and beams lying at all angles, as a height map
hq = 2 if dpi < 150 else 1; h = np.zeros((ny, nx), np.float32); order = []
for n, (a, b, t) in ((260, (16, 40, 3.2)), (900, (7, 18, 2.4)), (5200, (3.6, 6.2, 1.5)), (420, (2.2, 34, 2.0))):
    for i in range(n):
        x, y = rng.uniform(-10, W + 10), rng.uniform(60, H + 10); w = rng.uniform(a * .7, a * 1.2) if a != 2.2 else 2.2; l = rng.uniform(b * .6, b * 1.1) if b < 34 else rng.uniform(14, 40); order.append((x, y, w, l, rng.uniform(0, np.pi), t * rng.uniform(.6, 1.3), rng.uniform(-.09, .09), rng.uniform(-.09, .09)))
for x, y, w, l, a, t, tx, ty in order:
    side = abs(x - CX) - 31 - .08 * (LY - y)                    # keep the road clear
    if side < 0: continue
    c, s = np.cos(a), np.sin(a); P = [(x + c * p - s * q, y + s * p + c * q) for p, q in ((-w / 2, -l / 2), (w / 2, -l / 2), (w / 2, l / 2), (-w / 2, l / 2))]; xs, ys = zip(*P); x0, x1, y0, y1 = max(0, int(min(xs) * k) - 1), min(nx, int(max(xs) * k) + 2), max(0, int(min(ys) * k) - 1), min(ny, int(max(ys) * k) + 2)
    if x1 <= x0 or y1 <= y0: continue
    im = Image.new('L', (x1 - x0, y1 - y0)); ImageDraw.Draw(im).polygon([(u * k - x0, v * k - y0) for u, v in P], fill=1); m = np.asarray(im) > 0; S = np.s_[y0:y1, x0:x1]; hh = h[S]
    if m.any(): base = np.percentile(hh[m], 60); top = base + t + (X[S] - x) * tx + (Y[S] - y) * ty; h[S] = np.where(m, np.maximum(top, hh * .0 + base * .5), hh)
h = np.minimum(h, 16); grit = gf(rng.standard_normal((ny, nx)).astype(np.float32), .22 * k); h += .10 * grit / grit.std(); h = gf(h, .10 * k)
lx, ly = CX - X, LY - Y; ld = np.hypot(lx, ly) + 1e-3; gy, gx = np.gradient(h, 1 / k); nn = 1 / np.sqrt(1 + gx ** 2 + gy ** 2); el = .42; lam = np.clip((-gx * lx / ld - gy * ly / ld) * np.cos(el) + np.sin(el), 0, None) * nn
sh = np.ones_like(h)                                            # shadows thrown away from the lamps
for d in np.arange(.8, 13, .8):
    ix = np.clip(((X + lx / ld * d) * k).astype(np.int32), 0, nx - 1); iy = np.clip(((Y + ly / ld * d) * k).astype(np.int32), 0, ny - 1); sh = np.minimum(sh, np.clip(1 - (h[iy, ix] - h - d * .50) * 1.1, 0, 1))
half = 9.4 * A + SL * (LY - Y); e = np.abs(X - CX) - half * 1.0; ahead = np.clip((LY + 1 - Y) / 3, 0, 1)
core = np.clip(.5 - e / 1.6, 0, 1) * ahead                      # the light itself: flat, so that words can be read in it
spill = np.exp(-np.clip(e, 0, None) / 17) * np.clip((LY + 14 - Y) / 60, 0, 1) * (e > -1.6)
rock = np.clip(lam * sh, 0, 1.5) * (.55 + .45 * np.exp(-np.clip(e, 0, None) / 30)); v = spill * (.09 + 1.05 * rock) + .27 * rock ** .85 * np.clip(1.25 - e / 260, .45, 1.2)
img = INK * .92 + (CREAM - INK)[None, None] * np.clip(v, 0, .92)[..., None]
img = img * (1 - core[..., None]) + CREAM * core[..., None]
# the ambulance, 27 mm wide, from above, front at the top
aw, ay0 = 13.2, LY - 1.0; x, y = (X - CX) / A, (Y - ay0) / A
def rbox(cx, cy, hw, hl, r): q0, q1 = np.abs(x - cx) - hw + r, np.abs(y - cy) - hl + r; return np.hypot(np.maximum(q0, 0), np.maximum(q1, 0)) + np.minimum(np.maximum(q0, q1), 0) - r
def body(d, r, top): t = np.clip(-d / r, 0, 1); return top - r + r * np.sqrt(1 - (1 - t) ** 2)
sd = np.zeros((ny, nx), bool); z = np.full((ny, nx), -1., np.float32); col = np.zeros((ny, nx, 3), np.float32); gloss = np.zeros((ny, nx), np.float32); alpha = np.zeros((ny, nx), np.float32)
def add(d, r, top, c, g=.35, dome=0.):
    global z, col, gloss, alpha
    zz = body(d, r, top) + dome * (1 - (x / aw) ** 2); m = (d < .15) & (zz > z); z = np.where(m, zz, z); col[m] = c; gloss = np.where(m, g, gloss); alpha = np.maximum(alpha, np.clip(.5 - d * k * A, 0, 1))
RD = RED * .96; DK = np.array([.05, .045, .045])
for s in (-1, 1): add(rbox(s * 9.9, 17.2, 2.2, 3.4, 1.), 1, 1.2, DK, .1); add(rbox(s * 11.9, 47, 1.8, 4, .9), 1, 1.2, DK, .1)
add(rbox(0, .4, 12.2, .95, .8), .8, 3.2, np.array([.74, .72, .68]), .6)                                 # bumper
for s in (-1, 1): add(rbox(s * 9.4, 8.2, 3.4, 7.0, 3.1), 2.6, 5.4, RD, .5)                            # wings
tap = 1 - .18 * np.clip((15 - y) / 13, 0, 1); hood = rbox(0, 9.6, 6.9, 7.8, 2.6) + (1 - tap) * 6.9; add(hood, 2.6, 8.2, RD * 1.04, .6, .5)
add(rbox(0, 23.0, 11.2, 6.6, 2.2), 1.6, 12.4, RD, .5, .5); add(rbox(0, 18.0, 9.6, 1.35, .8), .5, 12.95, np.array([.03, .035, .045]), 1.2)      # cab and windscreen
add(rbox(0, 43.6, aw, 14.6, 1.8), 1.5, 14.6, RD, .5, .8)
rib = np.zeros_like(z)
for q in (34, 38.8, 43.6, 48.4, 53.2): rib += np.where((np.abs(x) < 11.6) & (np.abs(y - q) < .55), .35 * np.sqrt(np.clip(1 - ((y - q) / .55) ** 2, 0, 1)), 0)
z += rib; crease = np.where(np.abs(x) < .28, .4, 0) * ((y > 3) & (y < 16)); z += crease
for s in (-1, 1): add(np.hypot((x - s * 9.4), (y - 2.4)) - 2.15, 1.2, 6.8, np.array([1, .99, .94]), 0)                                                   # lamps
add(np.hypot(x - 6.2, y - 24) - 1.7, 1.5, 15.6, np.array([.72, .70, .66]), .9); add(rbox(6.2, 21.3, 2.5, 1.0, .9), .8, 15.0, np.array([.72, .70, .66]), .9)     # the hand siren on the roof
gy, gx = np.gradient(gf(z, .10 * k), 1 / k / A); nn = 1 / np.sqrt(1 + gx ** 2 + gy ** 2); L = np.array([-.50, -.52, .69]); l = np.clip((-gx * L[0] - gy * L[1] + L[2]) * nn, 0, 1); hv = L + [0, 0, 1]; hv = hv / np.linalg.norm(hv); sp = np.clip((-gx * hv[0] - gy * hv[1] + hv[2]) * nn, 0, 1) ** 46
grime = gf(rng.standard_normal((ny, nx)).astype(np.float32), 1.3 * k); grime /= grime.std(); shade = (.20 + 1.12 * l) * (1 + .045 * grime) * (1 - .22 * np.clip((y - 6) / 56, 0, 1)); c = col * shade[..., None] + (gloss * sp * .55)[..., None] * CREAM
gs = np.clip(gf((alpha > .5).astype(np.float32), 2.4 * k), 0, 1); img *= (1 - .6 * gs * (1 - core))[..., None]; img = img * (1 - alpha[..., None]) + np.clip(c, 0, 1) * alpha[..., None]
for s in (-1, 1):                                                 # the glare of each lamp
    r = np.hypot(x - s * 9.4, y - 1.6); g = np.exp(-(r / 2.0) ** 2) * .95 + .30 * np.exp(-r / 4.2); g = np.clip(g, 0, 1)[..., None]; img = img * (1 - g) + np.array([1, .992, .96]) * g
Image.fromarray((np.clip(img, 0, 1) * 255 + .5).astype('uint8')).save(sys.argv[1], quality=90, dpi=(dpi, dpi)); print(nx, ny)

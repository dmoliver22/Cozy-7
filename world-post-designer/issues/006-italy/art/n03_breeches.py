"""Page 3: seven pairs of breeches for frogs on a washing line, the size they must have been. Nobody kept a pair; these are ours (drawn after one sentence, "breeches of waxed taffeta", 1784). No frog is drawn.
python3 -P art/n03_breeches.py images"""
import sys, numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
OUT = sys.argv[1]; W, H, S = 312, 58, 16
nx, ny = W * S, H * S; Y, X = np.mgrid[0:ny, 0:nx].astype('float32') / S; rng = np.random.default_rng(8)
INK, CREAM, RED, WHITE = (np.array(c, 'float32') for c in ([20, 18, 17], [250, 244, 230], [181, 18, 27], [255, 255, 255]))
L = np.array([-.42, -.55, .72]); L /= np.linalg.norm(L)
img = np.ones((ny, nx, 3), 'float32') * 255
B = lambda a, r: gaussian_filter(a.astype('float32'), r * S, truncate=3)
line = lambda x: 9.5 + 5.2 * (1 - ((x - 156) / 156) ** 2)
def put(x0, x1, y0, y1): return slice(max(0, int(y0 * S)), min(ny, int(y1 * S))), slice(max(0, int(x0 * S)), min(nx, int(x1 * S)))
# the cord
t = np.abs(Y - line(X)); tw = .5 + .5 * np.sin((X + Y * .8) * 7.5); m = np.clip((.62 - t) * S, 0, 1)[..., None]
c = INK + (CREAM - INK) * np.clip(.22 + .6 * tw * np.sqrt(np.clip(1 - (t / .62) ** 2, 0, 1)), 0, 1)[..., None]; img = img * (1 - m) + c * m
def pair(cx, s, base, seed, sway):
    global img
    r = np.random.default_rng(seed); sl = put(cx - 24 * s, cx + 24 * s, 0, H); x = (X[sl] - cx) / s; y0 = line(cx); y = (Y[sl] - y0) / s
    yp = np.maximum(y, 0); x = x - sway * (yp / 34) ** 1.5 * 3; n = gaussian_filter(r.normal(size=x.shape).astype('float32'), 1.5 * S); n /= n.std()
    # a round seat, two short wide legs pulled in by a drawstring at the knee
    side = np.abs(x); waist = 9.6 + 1.0 * np.sin(y * .35); G = np.arange(-20, 70, .05); sm = lambda p, q_, e: np.interp(y, G, gaussian_filter(np.interp(G, p, q_), e / .05)).astype('float32')
    hip = sm([0, 2, 9, 17, 24, 29.6, 32.2, 35], [9.4, 9.8, 13.4, 16.4, 17.9, 17.0, 13.6, 15.6], .9)
    inner = sm([0, 14, 17, 20, 24, 29.6, 32.2, 35], [-3, -2, .6, 2.4, 3.2, 3.9, 7.0, 5.2], .9)
    hem = 35 + .5 * np.sin(x * 1.9 + seed); d = np.minimum(np.minimum(hip + .25 * n - side, side - inner + .12 * n), np.minimum(y + .2, hem - y))
    d[y < 14] = np.minimum(np.minimum(hip + .25 * n - side, 99), y + .2)[y < 14]
    al = np.clip(d * s * S * .8, 0, 1)
    # cloth: each leg a full round, folds run up from the knee string and down from the pegs
    lc = (hip + np.maximum(inner, 0)) / 2; lw = (hip - np.maximum(inner, 0)) / 2; q = np.clip((side - lc) / np.maximum(lw, .5), -1, 1)
    w = np.clip((y - 5) / 13, 0, 1); w = w * w * (3 - 2 * w); h = 4.2 * np.sqrt(np.clip(1 - (side / np.maximum(hip, .5)) ** 2, 0, 1)) * (1 - w) + 5.4 * np.sqrt(np.clip(1 - q ** 2, 0, 1)) * w
    k = np.clip((y - 20) / 11, 0, 1) ** 1.3 * np.clip(34.5 - y, 0, 1); h = h + .62 * k * np.sin(x * 2.5 + .6 * n) + .30 * k * np.sin(x * 4.3 + seed)
    g = np.exp(-yp / 7.5) * (y > 0); h = h + .55 * g * np.sin(x * 1.75 + .4 * n + seed) + .34 * n * .5
    for px in (-7.6, 7.6): rr = np.hypot(x - px, y); a = np.arctan2(y, x - px); h = h - .7 * np.exp(-((np.sin(3 * a + seed)) * rr / 2.2) ** 2) * np.exp(-rr / 7)
    h = h - 1.3 * np.exp(-((y - 32.2) / .7) ** 2) - .8 * np.exp(-((y - 1.6) / .45) ** 2) - .35 * np.exp(-((side) / .35) ** 2) * np.clip((15 - y) / 3, 0, 1)
    h = gaussian_filter(h.astype('float32'), .16 * S); gy, gx = np.gradient(h, 1 / (S * s)); N = np.dstack([-gx, -gy, np.ones_like(h)]); N /= np.linalg.norm(N, axis=2)[..., None]
    lam = np.clip(N @ L, 0, 1); hv = L + np.array([0, 0, 1]); hv /= np.linalg.norm(hv); sp = np.clip(N @ hv, 0, 1); weave = gaussian_filter(r.normal(size=x.shape).astype('float32'), .07 * S); weave /= weave.std()
    v = .16 + 1.0 * lam + .012 * weave; dark = INK * .6 + base * .06
    col = np.where(v[..., None] < .9, dark + (base - dark) * np.clip(v / .9, 0, 1)[..., None] ** 1.35, base + (WHITE - base) * np.clip((v - .9) / .5, 0, 1)[..., None]) ; col = col + (255 - col) * (.75 * sp ** 38)[..., None]           # waxed: it shines
    col = col * (1 - .5 * np.exp(-np.maximum(d, 0) * s / .22))[..., None]                                       # a darker edge
    for yy in (1.6, 32.2): st = (np.abs(y - yy) < .42) & (np.sin(x * 5) > -.2); col[st] = col[st] * .25 + INK * .75
    img[sl] = img[sl] * (1 - al[..., None]) + col * al[..., None]
    for px in (-7.6, 7.6):                                                                         # wooden pegs
        u, v_ = (X[sl] - cx) / s - px, (Y[sl] - line(cx + px * s)) / s; body = (np.abs(u) < 1.15 - .25 * (v_ > 2.5)) & (v_ > -4.2) & (v_ < 4.6) & ~((np.abs(u) < .28) & (v_ > -.4)); sh = np.clip(.38 + .5 * (1 - ((u + .4) / 1.5) ** 2) + .06 * np.sin(v_ * 1.1 + u * 9), 0, 1); pc = INK + (CREAM - INK) * sh[..., None]; pc[(np.abs(u) > .95) | (np.abs(v_ - .2) < .14)] = INK
        b = gaussian_filter(body.astype('float32'), .06 * S)[..., None]; img[sl] = img[sl] * (1 - b) + pc * b
GREY = lambda k: INK + (CREAM - INK) * k
for cx, s, base, seed, sway in ((24, .98, GREY(.93), 1, .3), (68, .90, GREY(.55), 2, -.2), (111, 1.0, GREY(.93), 3, .5), (156, 1.06, RED * 1.0, 4, .1), (201, .94, GREY(.93), 5, -.4), (245, 1.0, GREY(.30), 6, .3), (288, .93, GREY(.93), 7, -.3)): pair(cx, s, base, seed, sway)
Image.fromarray(np.clip(img, 0, 255).round().astype('uint8')).resize((W * 8, H * 8), Image.LANCZOS).save(f'{OUT}/n03-breeches.jpg', quality=91, dpi=(203.2, 203.2))

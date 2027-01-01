"""Page 11: a bed sheet, hung from a rod, with red bows, the way Clelia Marchi's hangs in Pieve Santo Stefano. Drawn by us; no writing of hers is copied.   312 x 447 mm.   python3 -P art/n11_sheet.py images"""
import sys, math, numpy as np
from PIL import Image, ImageDraw
from scipy.ndimage import gaussian_filter
OUT = sys.argv[1]; K = 7.2; W, H = 312, 447; PW, PH = int(W * K), int(H * K); r = np.random.RandomState(139)
hexa = lambda h: np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], float); INK, CREAM, RED, WHITE = map(hexa, ('#141211', '#faf4e6', '#B5121B', '#ffffff'))
yy, xx = np.mgrid[0:PH, 0:PW]; X, Y = (xx + .5) / K, (yy + .5) / K
TOP, FOOT = 8.4, 436.0; t = np.clip((Y - TOP) / (FOOT - TOP), 0, 1)
fold = lambda c, w, a, d: a * np.exp(-(((X - c - d * t) / (w * (1 + .5 * t))) ** 2))
hgt = np.zeros_like(X)
for c, w, a, d in ((16, 5, 2.6, 2), (34, 8, 1.5, 3), (66, 11, 1.1, -4), (101, 9, .9, 2), (138, 13, 1.0, -3), (176, 10, .85, 4), (212, 12, 1.1, -2), (249, 9, 1.2, 3), (277, 7, 1.9, -3), (297, 5, 2.7, -2)): hgt += fold(c, w, a * (.45 + .85 * t), d)
hgt += .35 * np.sin(X / 7.5 + 1.4 * t) * np.exp(-((Y - TOP) / 16) ** 2) + .55 * gaussian_filter(r.randn(PH // 24 + 1, PW // 24 + 1), 2.2).repeat(24, 0).repeat(24, 1)[:PH, :PW]
hgt = gaussian_filter(hgt, 1.6 * K); cre = sum(.20 * np.exp(-np.abs(Y - y0 - .6 * np.sin(X / 60)) / 1.1) for y0 in (152, 293)); gy, gx = np.gradient(hgt + gaussian_filter(cre, .25 * K), 1 / K)
ln = np.sqrt(gx ** 2 + gy ** 2 + 1); lam = (-gx * -.62 + -gy * -.35 + .70) / ln; shade = np.clip(1 - (.70 - lam) * .62, .40, 1.06)
weave = gaussian_filter(r.randn(PH, PW), (.5, 2.4)) + gaussian_filter(r.randn(PH, PW), (2.4, .5)); weave /= weave.std(); slub = gaussian_filter(r.randn(PH, PW), (.7, 16)); slub /= slub.std(); shade = shade * (1 + .010 * weave + .006 * slub)
l = 12 + 5.0 * t ** 1.3 + .7 * np.sin(Y / 31) + .35 * np.sin(Y / 11 + 1); rt = 300 - 5.5 * t ** 1.3 + .7 * np.sin(Y / 27 + 2) + .35 * np.sin(Y / 13); foot = FOOT - 1.4 * np.sin(X / 34 + .6) - .9 * np.sin(X / 13) - .55 * hgt
d = np.minimum(np.minimum(X - l, rt - X), np.minimum(Y - TOP, foot - Y)); cloth = np.clip(d * K / 1.4 + .5, 0, 1); hem = np.exp(-((d - 3.2) / .20) ** 2) * .16 * (Y > TOP + 6); st = (np.exp(-((Y - TOP - 9.2) / .22) ** 2)) * .20; shade = shade * (1 - hem - st); shade *= 1 - .16 * np.exp(-d / 2.2)
shade = shade * np.where(Y < 17, 1 - .30 * np.clip((Y - 11.2) / 3.2, 0, 1) * np.clip((17.0 - Y) / 2.4, 0, 1) - .10 * np.clip((10.0 - Y) / 1.6, 0, 1), 1)   # the roll over the rod
wall = np.ones((PH, PW, 3)) * INK; cs = np.zeros((PH, PW)); o = int(5 * K); cs[o:, o:] = cloth[:-o, :-o]; img = wall
paper = CREAM * .55 + WHITE * .45; col = INK + (paper - INK) * np.clip(shade, 0, 1)[..., None]; img = img * (1 - cloth[..., None]) + col * cloth[..., None]
# the rod
ry, rr = 11.6, 2.5; rod = (np.abs(Y - ry) < rr) & (X > 3) & (X < 309); v = np.sqrt(np.clip(1 - ((Y - ry) / rr) ** 2, 0, 1)); tone = np.clip(.16 + .62 * np.clip(v * .75 - (Y - ry) / rr * .55, 0, 1) + .03 * gaussian_filter(r.randn(PH, PW), (.8, 30)) * 60, 0, 1); show = rod & (cloth < .5);                                                     # the sheet is folded over the rod and hides it img[show] = (INK + (CREAM - INK) * tone[..., None])[show]
# ---- bows: loops, knot and tails, shaded like satin
SS = 2
def smooth(pts, k=16, closed=True):
    P = np.array(pts, float); n = len(P); out = []
    for i in range(n if closed else n - 1):
        a, b, c, e = P[(i - 1) % n] if closed or i else P[0], P[i], P[(i + 1) % n], P[(i + 2) % n] if closed or i + 2 < n else P[-1]
        for s in np.linspace(0, 1, k, endpoint=False): out.append(.5 * (2 * b + (c - a) * s + (2 * a - 5 * b + 4 * c - e) * s * s + (3 * b - a - 3 * c + e) * s ** 3))
    return np.array(out)
def bow(cx, cy, sc, ang):
    global img
    m = int(34 * sc * K); x0, y0 = int(cx * K) - m, int(cy * K) - m; S = 2 * m; ca, sa = math.cos(ang), math.sin(ang)
    def layer(pts): im = Image.new('L', (S * SS, S * SS), 0); ImageDraw.Draw(im).polygon([((((p[0] * ca - p[1] * sa) * sc + cx) * K - x0) * SS, (((p[0] * sa + p[1] * ca) * sc + cy) * K - y0) * SS) for p in pts], fill=255); return np.asarray(im.resize((S, S), Image.LANCZOS), float) / 255
    gyy, gxx = np.mgrid[0:S, 0:S]; u0, v0 = ((gxx + x0) / K - cx) / sc, ((gyy + y0) / K - cy) / sc; U, V = u0 * ca + v0 * sa, -u0 * sa + v0 * ca
    def put(mask, tone): 
        global img
        a0, b0, a1, b1 = max(y0, 0), max(x0, 0), min(y0 + S, PH), min(x0 + S, PW); mk = mask[a0 - y0:a1 - y0, b0 - x0:b1 - x0][..., None]; tn = np.clip(tone, 0, 1.5)[a0 - y0:a1 - y0, b0 - x0:b1 - x0][..., None]; c = np.where(tn <= 1, INK + (RED - INK) * tn, RED + (WHITE - RED) * (tn - 1)); img[a0:a1, b0:b1] = img[a0:a1, b0:b1] * (1 - mk) + c * mk
    parts = []
    for s in (-1, 1):
        parts.append(('tail', layer(smooth([(s * 1, 1.5), (s * 4.5, 7), (s * 7, 15), (s * 11.5, 23.5), (s * 15.5, 21.2), (s * 17.2, 24.6)][:5] + [(s * 18.6, 24.5), (s * 15.5, 15.5), (s * 10.5, 7), (s * 3.6, .2)], 12)), s))
    for s in (-1, 1): parts.append(('loop', layer(smooth([(s * .6, -1.6), (s * 7, -7.4), (s * 15, -10.6), (s * 21.4, -8.6), (s * 22.6, -2.2), (s * 20.4, 4.2), (s * 14, 6.0), (s * 6.5, 3.6), (s * .6, 1.6)], 14)), s))
    allm = np.max([q[1] for q in parts], 0); sh = np.roll(gaussian_filter(allm, 1.3 * K * sc), (int(1.6 * K * sc), int(1.1 * K * sc)), (0, 1)); a0, b0, a1, b1 = max(y0, 0), max(x0, 0), min(y0 + S, PH), min(x0 + S, PW); q = (sh[a0 - y0:a1 - y0, b0 - x0:b1 - x0] * .42)[..., None]; img[a0:a1, b0:b1] = img[a0:a1, b0:b1] * (1 - q) + INK * q
    for kind, mk, s in parts:
        a = np.abs(U); tw = .05 * np.sin(V * 9 + U * 2)
        if kind == 'loop': ray = np.arctan2(V - .0, a + 1e-3); tone = .86 - .62 * np.exp(-a / 4.2) + .22 * np.sin(ray * 9 + .6 * s) * np.exp(-a / 13) + .17 * np.exp(-((a - 15.5 - V * .15) / 2.6) ** 2) - .20 * np.clip((a - 19) / 4, 0, 1) - .10 * np.clip(V / 6, 0, 1); inner = layer(smooth([(s * 7.5, -3.3), (s * 14, -6.2), (s * 19, -5.4), (s * 19.6, -2), (s * 14.5, -.6)], 12)); tone = tone * (1 - .50 * gaussian_filter(inner, .5 * K * sc))
        else: e = (a - 6.5 - V * .42); tone = .80 - .40 * np.exp(-V / 5) + .22 * np.exp(-((e - .8) / 1.3) ** 2) - .20 * np.exp(-((e + 2.2) / 1.0) ** 2) - .12 * np.clip((V - 18) / 8, 0, 1)
        put(mk, tone + tw * .3)
    k = layer(smooth([(-3.5, -3.0), (0, -3.9), (3.5, -3.0), (3.9, .2), (3.2, 3.5), (0, 4.1), (-3.2, 3.5), (-3.9, .2)], 12)); edge = gaussian_filter(k, .55 * K * sc); put(k, .52 + .60 * np.clip(edge * 2 - 1, 0, 1) * np.clip(1 - np.abs(U + .9) / 3.4, 0, 1) + .08 * np.sin(U * 4) - .10 * V / 4)
bow(61, 31.5, .92, -.17); bow(158, 33.5, 1.06, .07); bow(250, 31, .97, .21);
Image.fromarray(np.clip(img, 0, 255).round().astype('uint8')).save(f'{OUT}/n11-sheet.jpg', quality=90, subsampling=0); print('n11-sheet', PW, PH)

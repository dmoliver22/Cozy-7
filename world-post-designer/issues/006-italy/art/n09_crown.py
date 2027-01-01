"""Pages 8 and 9: the king is asleep. A crown lying on a red pillow, worked out as a solid thing with one light. Ours.
python3 -P art/n09_crown.py images"""
import sys, numpy as np
from PIL import Image, ImageFilter
from scipy.ndimage import gaussian_filter
OUT = sys.argv[1]; W, H, S = 176, 128, 18                                 # mm, pixels to a mm before shrinking
nx, ny = W * S, H * S; rng = np.random.default_rng(4)
Y, X = np.mgrid[0:ny, 0:nx] / S; cx, cy = W / 2, H / 2 + 2; u, v = (X - cx) / 69, (Y - cy) / 45
blur = lambda a, r: gaussian_filter(a.astype('float32'), r * S, truncate=3)
L = np.array([-.46, -.58, .67]); L /= np.linalg.norm(L)
INK, CREAM, RED = np.array([20, 18, 17.]), np.array([250, 244, 230.]), np.array([181, 18, 27.])
# --- pillow: four corners drawn out, sides pulled in
ang = np.arctan2(v, u); pull = .085 * (1 - np.abs(u) ** 2) ; pv = .10 * (1 - np.abs(v) ** 2)
a, b = np.abs(u) + pv * np.clip(np.abs(u), 0, 1), np.abs(v) + pull * np.clip(np.abs(v), 0, 1)
d = np.clip((1 - np.clip(a, 0, 1) ** 9) * (1 - np.clip(b, 0, 1) ** 9), 0, 1); inside = (a < 1) & (b < 1)
h = 21 * (np.clip(1 - a ** 2.3, 0, 1) * np.clip(1 - b ** 2.3, 0, 1)) ** .42 * inside
for sx in (-1, 1):                                                       # creases run in from the corners
    for sy in (-1, 1):
        ru, rv = (sx * .97 - u) * 69, (sy * .97 - v) * 45; r = np.hypot(ru, rv); t = np.arctan2(rv * sy, ru * sx)
        for k in range(7): t0 = .18 + .2 * k + rng.normal(0, .035); h -= 1.5 * np.exp(-((t - t0) * r / (1.1 + r * .05)) ** 2) * np.exp(-r / (16 + 9 * rng.random())) * inside
n = blur(rng.normal(size=(ny, nx)), 7); n /= n.std(); h += .32 * n * inside
press = np.exp(-(((X - cx - 2) / 36) ** 2 + ((Y - cy - 6) / 25) ** 2) ** 1.6); h -= 7.5 * press * inside
for k in range(9):                                                       # and out from where the crown presses
    t0 = k * 2 * np.pi / 9 + rng.normal(0, .12); r = np.hypot((X - cx - 2) / 1.35, Y - cy - 6); t = np.angle(np.exp(1j * (np.arctan2(Y - cy - 6, (X - cx - 2) / 1.35) - t0)))
    h -= 1.3 * np.exp(-(t * r / 1.7) ** 2) * np.exp(-((r - 27) / 9) ** 2) * inside
h = blur(h, .35); gy, gx = np.gradient(h, 1 / S); N = np.dstack([-gx, -gy, np.ones_like(h)]); N /= np.linalg.norm(N, axis=2)[..., None]
lam = np.clip(N @ L, 0, 1); sheen = np.clip(1 - N[..., 2], 0, 1) ** 1.5
weave = blur(rng.normal(size=(ny, nx)), .09); weave /= weave.std()
val = .14 + 1.06 * lam + .10 * sheen + .018 * weave
def cloth(v, base):
    v = v[..., None]; return np.where(v < .8, INK + (base - INK) * np.clip(v / .8, 0, 1) ** 1.25, base + (CREAM - base) * np.clip((v - .8) / .75, 0, 1) ** 1.6)
img = cloth(val, RED); A = np.asarray(Image.fromarray((inside * 255).astype('uint8')).filter(ImageFilter.GaussianBlur(1))).astype(float) / 255
rgba = np.dstack([img, A * 255])
def over(col, al, where=None):
    global rgba
    al = al[..., None]; aa = rgba[..., 3:] / 255; out = al + aa * (1 - al); rgb = (col * al + rgba[..., :3] * aa * (1 - al)) / np.maximum(out, 1e-6); rgba = np.dstack([rgb, out * 255])
# piping round the edge, a cord
edge = np.maximum(a, b); dist = (1 - edge) * np.where(a > b, 69, 45); cord = np.clip(1 - ((dist - .9) / 1.25) ** 2, 0, 1); tw = .5 + .5 * np.sin((X * .9 + Y * 1.3) * 2.6)
over(INK + (CREAM - INK) * np.clip(.15 + .75 * np.sqrt(cord) * (.45 + .55 * tw) * (0.6 + .6 * lam), 0, 1)[..., None], (cord > .02).astype(float))
# --- tassels at the corners
def tassel(px, py, ang0):
    dx, dy = X - px, Y - py; al, ac = dx * np.cos(ang0) + dy * np.sin(ang0), -dx * np.sin(ang0) + dy * np.cos(ang0)
    knot = np.hypot(al - 2, ac) < 2.5; w = 1.9 + .17 * np.clip(al - 4, 0, 20); end = 17 + 1.1 * np.sin(ac * 5); skirt = (al > 3.6) & (al < end) & (np.abs(ac) < w)
    th = .5 + .5 * np.sin(ac / w * 15 + np.sin(al * .5)); c = .14 + .62 * th * np.sqrt(np.clip(1 - (ac / w) ** 2, 0, 1)) * (1 - .25 * (al > 15)); c = np.where(np.abs(al - 5.6) < .8, c * .45, c)
    k = np.sqrt(np.clip(1 - ((al - 2) ** 2 + ac ** 2) / 6.25, 0, 1)); c = np.where(knot, .18 + .7 * np.clip((-(al - 2) * .3 - ac * .35) / 2.5 + k * .8, 0, 1), c)
    over(INK + (CREAM - INK) * np.clip(c, 0, 1)[..., None], (knot | skirt).astype(float))
for sx, sy, t in ((-1, -1, 3.75), (1, -1, -.55), (-1, 1, 2.5), (1, 1, .62)): tassel(cx + sx * 67.5, cy + sy * 43.8, t)
# --- the crown, points on a real surface, nearest wins
R0, hb, ht, n8 = 25, 10.5, 27, 8
def rot(p):
    f, g = np.radians(66), np.radians(-24); c, s = np.cos(f), np.sin(f); x, y, z = p; y, z = y * c - z * s, y * s + z * c; c, s = np.cos(g), np.sin(g); return np.array([x * c - y * s, x * s + y * c, z])
th = np.linspace(0, 2 * np.pi, 5200, endpoint=False); tt = np.linspace(0, 1, 1100); TH, T = np.meshgrid(th, tt)
ph = np.abs(((TH * n8 / (2 * np.pi)) % 1) - .5) * 2                        # 1 at a point, 0 in a valley
top = hb + 2.5 + (ht - hb - 2.5) * ph ** 2.1; Z = T * top; rad = R0 * (1 + .0105 * Z + .00016 * Z ** 2)
relief = .9 * np.exp(-((Z - .9) / .8) ** 2) + .9 * np.exp(-((Z - hb + .6) / .8) ** 2) + .55 * np.exp(-((top - Z) / .55) ** 2)
rad_o = rad + relief; P = np.array([rad_o * np.cos(TH), rad_o * np.sin(TH), Z])
def normals(P, flip=1):
    du = np.gradient(P, axis=2); dv = np.gradient(P, axis=1); m = np.cross(du, dv, axis=0) * flip; return m / np.maximum(np.linalg.norm(m, axis=0), 1e-9)
parts = []; No = normals(P); parts.append((P, No, 0)); Pi = np.array([(rad - .9) * np.cos(TH), (rad - .9) * np.sin(TH), Z]); parts.append((Pi, normals(Pi, -1), 3))
def ball(c, r, kind, sq=(1, 1, 1), m=170):
    f, g = np.meshgrid(np.linspace(0, 2 * np.pi, 2 * m), np.linspace(0, np.pi, m)); n_ = np.array([np.sin(g) * np.cos(f), np.sin(g) * np.sin(f), np.cos(g)]); parts.append((np.array(c)[:, None, None] + r * n_, n_, kind))
for k in range(n8):
    t = 2 * np.pi * k / n8; r = R0 * (1 + .0105 * ht + .00016 * ht ** 2); ball((r * np.cos(t), r * np.sin(t), ht + 1.2), 2.5, 0)
    t += np.pi / n8; r = R0 * (1 + .0105 * hb / 2) + .2; ball((r * np.cos(t), r * np.sin(t), hb / 2), 2.35, 2); t += np.pi / n8; ball((r * np.cos(t), r * np.sin(t), hb / 2), 1.5, 1)
ox, oy = cx + 5, cy + 17; zbuf = np.full(nx * ny, -1e9); cimg = np.zeros((nx * ny, 3)); hit = np.zeros(nx * ny, bool)
for P, Nn, kind in parts:
    if kind in (1, 2): keep_ = np.hypot(P[0], P[1]) > R0 * (1 + .0105 * hb / 2) + .25; Nn = np.where(keep_, Nn, [[[0]], [[0]], [[0]]]); P = np.where(keep_, P, [[[0]], [[0]], [[-1e6]]])
    q = rot(P.reshape(3, -1)); m = rot(Nn.reshape(3, -1)); ix = np.round((q[0] + ox) * S).astype(int); iy = np.round((q[1] + oy) * S).astype(int)
    l = np.clip(m[0] * L[0] + m[1] * L[1] + m[2] * L[2], 0, 1); hv = L + np.array([0, 0, 1]); hv /= np.linalg.norm(hv); sp = np.clip(m[0] * hv[0] + m[1] * hv[1] + m[2] * hv[2], 0, 1)
    if kind in (0, 3): env = (.5 + .5 * np.sin(8.5 * m[0] - 3.2 * m[1] + 3 * m[2] + .2)) ** 1.5; w = .06 + .50 * l ** 1.2 + .62 * env * (.25 + .9 * l) + .9 * sp ** 26; w = w * (.58 if kind == 3 else 1.04); col = INK + (CREAM - INK) * np.clip(w, 0, 1)[:, None]; col = col + (255 - col) * np.clip(w - 1, 0, .8)[:, None]
    elif kind == 2: col = INK + (RED * 1.12 - INK) * np.clip(.25 + .95 * l, 0, 1)[:, None]; g = np.clip(sp ** 40, 0, 1)[:, None]; col = col + (255 - col) * g
    else: col = INK + (CREAM - INK) * np.clip(.35 + .7 * l + sp ** 30, 0, 1)[:, None]
    ok = (m[2] > -.02) & (np.abs(m).sum(0) > .1) & (ix >= 0) & (ix < nx) & (iy >= 0) & (iy < ny); idx = (iy * nx + ix)[ok]; z = q[2][ok]; c = col[ok]; o = np.argsort(z, kind='stable'); idx, z, c = idx[o], z[o], c[o]
    best = np.full(nx * ny, -1e9); best[idx] = z; tmp = np.zeros((nx * ny, 3)); tmp[idx] = c; w = best > zbuf; zbuf[w] = best[w]; cimg[w] = tmp[w]; hit |= w & (best > -1e8)
mask = hit.reshape(ny, nx)
# close pinholes
mi = Image.fromarray((mask * 255).astype('uint8')); full = np.asarray(mi.filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.MinFilter(5))) > 127; ci = cimg.reshape(ny, nx, 3); wgt = blur(mask.astype(float), .12)
fillc = np.dstack([blur(ci[..., i] * mask, .12) for i in range(3)]) / np.maximum(wgt, 1e-4)[..., None]; ci = np.where(mask[..., None], ci, fillc)
sh = np.roll(np.roll(blur(full.astype(float), 3.2), int(4.5 * S), 0), int(3.5 * S), 1); tight = np.roll(np.roll(blur(full.astype(float), .9), int(1.3 * S), 0), int(1 * S), 1)
k = np.clip(.62 * sh + .45 * tight, 0, .88) * (rgba[..., 3] / 255); rgba[..., :3] = rgba[..., :3] * (1 - k[..., None]) + INK * k[..., None]
over(ci, np.asarray(Image.fromarray((full * 255).astype('uint8')).filter(ImageFilter.GaussianBlur(1))).astype(float) / 255)
al = rgba[..., 3:] / 255; out = rgba[..., :3] * al + CREAM * (1 - al)
Image.fromarray(np.clip(out, 0, 255).round().astype('uint8')).resize((W * 9, H * 9), Image.LANCZOS).save(f'{OUT}/n09-crown.jpg', quality=90, dpi=(203, 203))

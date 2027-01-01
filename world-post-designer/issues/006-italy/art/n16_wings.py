"""Page 16: Cosme Bueno's sum of 1761, drawn to scale. A man of six arrobas "will need 20 varas of wings" (Odriozola III, Lima 1872): 20 varas are 16.7 metres, here 306 mm; so the man is 31 mm tall. The wings are ours.
python3 -P art/n16_wings.py images"""
import sys, math, numpy as np
from PIL import Image, ImageDraw
from scipy.ndimage import gaussian_filter
OUT = sys.argv[1]; W, H, S = 312, 122, 8; hw = W // 2; nx, ny = hw * S, H * S
INK, CREAM, RED, WHITE = (np.array(c, 'float32') for c in ([20, 18, 17], [250, 244, 230], [181, 18, 27], [255, 255, 255]))
img = np.ones((ny, nx, 3), 'float32') * INK; R = np.random.default_rng(11)
Y, X = np.mgrid[0:ny, 0:nx].astype('float32') / S
def feather(bx, by, ang, ln, w0, base, bend=0., tipdark=.0, finger=0., hi=1.):
    """a feather from its root (bx, by), pointing at ang (degrees, 0 = outward, 90 = down)"""
    global img
    pad = ln + w0 * 2; sl = slice(max(0, int((by - pad) * S)), min(ny, int((by + pad) * S))), slice(max(0, int((bx - pad) * S)), min(nx, int((bx + pad) * S)))
    a = math.radians(ang); ca, sa = math.cos(a), math.sin(a); x, y = X[sl] - bx, Y[sl] - by; u = (x * ca + y * sa) / ln; v = -x * sa + y * ca; v = v - bend * ln * np.clip(u, 0, 1.2) ** 2
    uu = np.clip(u, 0, 1); w = w0 * np.interp(uu, [0, .08, .3, .62, .82, 1], [.25, .7, 1, 1, .92, .0]); w = np.where(uu > .82, w0 * .92 * np.sqrt(np.clip(1 - ((uu - .82) / .18) ** 2, 0, 1)), w); w = w * (1 - finger * np.clip((uu - .42) / .16, 0, 1) * np.clip((1.0 - uu) * 6, 0, 1))
    for _ in range(2): cu = R.uniform(.35, .9); w = w - w0 * R.uniform(.1, .5) * np.exp(-((u - cu - np.abs(v) / ln * .9) / .006) ** 2) * (v * R.choice([-1, 1]) > 0)     # a split here and there
    d = np.minimum(w - np.abs(v), np.minimum(u, 1 - u) * ln + .4); al = np.clip(d * S * .9, 0, 1) * (u > 0)
    sh = gaussian_filter(np.roll(np.roll(al, int(.9 * S), 0), int(-.5 * S), 1), .8 * S); img[sl] *= (1 - .55 * sh)[..., None]
    q = v / np.maximum(w, .1); barb = np.sin((u * ln - np.abs(v) * 1.15) * 5.2 + 1.5 * np.sin(u * 9)) ; t = .80 - .17 * q + .13 * (1 - q ** 2) + .045 * barb - .30 * np.exp(-d / .35) - .16 * (1 - np.clip(u / .35, 0, 1)); t = t * hi
    t = t * (1 - tipdark * np.clip((u - .55) / .35, 0, 1)); col = INK + (base - INK) * np.clip(t, 0, 1)[..., None] + (WHITE - base) * np.clip((t - 1) * 1.5, 0, 1)[..., None]
    r = np.exp(-(v / (.34 * (1.15 - .75 * uu))) ** 2) * (u < .97); col = col + (np.minimum(base * 1.25 + 30, 255) - col) * (.75 * r)[..., None]; col = col * (1 - .35 * np.exp(-((v - .55) / .25) ** 2) * (u < .95))[..., None]
    img[sl] = img[sl] * (1 - al[..., None]) + col * al[..., None]
Sg = np.array([0, .12, .28, .45, .60, .75, .90, 1.0]); EX = [7, 22, 44, 68, 85, 99, 108, 113.5]; EY = [62, 48, 32, 22.5, 21, 25, 32, 39]                                   # the front edge of the wing
edge = lambda s: (float(np.interp(s, Sg, EX)), float(np.interp(s, Sg, EY)))
gx = lambda s, tab: float(np.interp(s, *tab))
ANG = ([0, .12, .28, .45, .60, .70, .80, .90, 1.0], [112, 104, 98, 92, 82, 68, 50, 31, 12]); LEN = ([0, .28, .45, .60, .75, .90, 1.0], [34, 47, 52, 60, 62, 50, 36])
n = 27
for i in range(n):
    s = .02 + .98 * i / (n - 1); x, y = edge(s); a = gx(s, ANG) + R.normal() * .8; L = gx(s, LEN); far = np.clip((s - .62) / .2, 0, 1); feather(x, y + 2, a, L, 4.3 - .5 * far, CREAM, -.05 - .05 * far, .42 * far + .05, .34 * far)
def row(n, k, w0, base, dx, dy, hi=1.):
    for i in range(n): s = .012 + .975 * i / (n - 1); x, y = edge(s); feather(x + dx, y + dy, gx(s, ANG) + R.normal() * 1.6, gx(s, LEN) * k, w0, base, -.03, 0, 0, hi)
row(34, .58, 3.4, CREAM, 0, 1.5, .86); row(40, .41, 2.9, RED, 0, 1.2, 1.12); row(46, .285, 2.5, CREAM, 0, 1, 1.0); row(54, .18, 2.1, CREAM, 0, .6, .84); row(64, .10, 1.7, CREAM, 0, .2, 1.0)
img = np.maximum(np.concatenate([img[:, ::-1], img], 1), INK); nx = W * S
# the man, 31 mm, from behind, in the light of the wings; a small craftsman in his shirt and breeches
def mask(draw): im = Image.new('L', (nx * 2, ny * 2), 0); d = ImageDraw.Draw(im); draw(d); return np.asarray(im.resize((nx, ny), Image.LANCZOS), 'float32') / 255
c, ft = 156., 118.; P = lambda *q: [((c + x) * S * 2, (ft - y) * S * 2) for x, y in q]; mir = lambda q: list(q) + [(-x, y) for x, y in q[::-1]]; E = lambda x, y, r, r2=None: [(c + x - r) * S * 2, (ft - y - (r2 or r)) * S * 2, (c + x + r) * S * 2, (ft - y + (r2 or r)) * S * 2]
shirt = mask(lambda d: (d.polygon(P(*mir([(1.0, 26.2), (3.4, 25.3), (4.1, 23.6), (3.5, 19.5), (3.1, 15.6)])), 255), [d.line(P((s * 3.3, 24.6), (s * 7.4, 27.0), (s * 11.6, 30.2)), 255, int(1.95 * S * 2), 'curve') for s in (-1, 1)], [d.ellipse(E(s * 3.3, 24.5, 1.05), 255) for s in (-1, 1)]))
skin = mask(lambda d: (d.ellipse(E(0, 28.9, 1.55, 1.95), 255), d.rectangle([P((-1.0, 27.8))[0], P((1.0, 25.4))[0]], 255), [d.ellipse(E(s * 12.1, 30.6, .85), 255) for s in (-1, 1)]))
hair = mask(lambda d: (d.ellipse(E(0, 29.1, 1.72, 2.05), 255), d.polygon(P((-.75, 27.8), (.75, 27.8), (.42, 23.4), (-.42, 23.4)), 255), d.ellipse(E(0, 26.6, .62, .36), 255)))
legs = mask(lambda d: [d.polygon(P(*[(s * x, y) for x, y in ((0, 16), (3.2, 16), (3.5, 12), (2.9, 7.6), (1.1, 7.6), (.35, 13))]), 255) for s in (-1, 1)])
socks = mask(lambda d: [d.polygon(P(*[(s * x, y) for x, y in ((1.2, 7.8), (2.8, 7.8), (2.95, 5.6), (2.3, 1.2), (1.35, 1.2), (1.1, 5.4))]), 255) for s in (-1, 1)]); shoes = mask(lambda d: [d.polygon(P(*[(s * x, y) for x, y in ((1.1, 1.6), (2.5, 1.6), (3.3, .1), (1.0, .1))]), 255) for s in (-1, 1)])
yy, xx = np.mgrid[0:ny, 0:nx].astype('float32') / S
def put(m, base, r=3.2):
    global img
    h = np.clip(gaussian_filter(m, .55 * S), 0, 1); gy_, gx_ = np.gradient(h); t = .74 - 9 * gy_ * .55 * S / 8 * -1 + 0 * gx_; t = np.clip(.78 + 7.5 * gy_ , .25, 1.1); img = img * (1 - m[..., None]) + np.clip(base * t[..., None], 0, 255) * m[..., None]
glow = gaussian_filter(np.clip(shirt + legs + socks, 0, 1), 2.2 * S); img = img * (1 - .55 * np.clip(glow * 1.4, 0, 1) * (yy > 86))[..., None]
strap = mask(lambda d: (d.line(P((-3.2, 25), (3, 16)), 255, int(.55 * S * 2)), d.line(P((3.2, 25), (-3, 16)), 255, int(.55 * S * 2))))
put(legs, RED * 1.0); put(socks, CREAM * .95); put(shoes, INK * 3.4); put(shirt, CREAM); img = img * (1 - .8 * (strap * shirt)[..., None]); put(skin, CREAM * .80); put(hair, INK * 3.0)
gr = np.exp(-((yy - ft - .6) / .35) ** 2) * np.exp(-((xx - c) / 26) ** 2); img = img + (CREAM - img) * (.35 * gr)[..., None]
Image.fromarray(np.clip(img, 0, 255).round().astype('uint8')).save(f'{OUT}/n16-wings.jpg', quality=92, dpi=(203.2, 203.2))

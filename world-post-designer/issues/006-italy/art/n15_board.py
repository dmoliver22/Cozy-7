"""Page 15: the board of eight picture riddles (our own). Things as a photograph-like picture (jpg), letters as outlines of the paper's own headline face (svg).
python3 -P art/n15_board.py images ../../fonts/WPPoster-800-latin.woff2"""
import sys, math, numpy as np
from PIL import Image, ImageDraw
from scipy.ndimage import gaussian_filter, distance_transform_edt
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
OUT, FONT = sys.argv[1:3]; TW, TH, S = 78, 82, 10; W, H = TW * 4, TH * 2; nx, ny = W * S, H * S
INKH, CREAMH, REDH = '#141211', '#faf4e6', '#B5121B'
INK, CREAM, RED, WHITE = (np.array(c, 'float32') for c in ([20, 18, 17], [250, 244, 230], [181, 18, 27], [255, 255, 255]))
L = np.array([-.5, -.6, .62]); L /= np.linalg.norm(L); HV = L + np.array([0, 0, 1]); HV /= np.linalg.norm(HV)
Y, X = np.mgrid[0:ny, 0:nx].astype('float32') / S
img = np.zeros((ny, nx, 3), 'float32'); dark = lambda c, r: (c + r) % 2 == 0
for r in range(2):
    for c in range(4): img[r * TH * S:(r + 1) * TH * S, c * TW * S:(c + 1) * TW * S] = INK if dark(c, r) else CREAM
rng = np.random.default_rng(5); grain = gaussian_filter(rng.normal(size=(ny, nx)).astype('float32'), .8); grain /= grain.std()
B = lambda a, r: gaussian_filter(np.asarray(a, 'float32'), r * S, truncate=3)
def noise(r, seed): q = gaussian_filter(np.random.default_rng(seed).normal(size=(ny // 2, nx // 2)).astype('float32'), r * S / 2, truncate=3); q = np.kron(q, np.ones((2, 2), 'float32')); return q / q.std()
def mask(draw):
    im = Image.new('L', (nx * 2, ny * 2), 0); d = ImageDraw.Draw(im); draw(d); return np.asarray(im.resize((nx, ny), Image.LANCZOS), 'float32') / 255
P = lambda *q: [(x * S * 2, y * S * 2) for x, y in q]; box = lambda x, y, w, h: [x * S * 2, y * S * 2, (x + w) * S * 2, (y + h) * S * 2]
def inflate(m, r, k=1.): d = distance_transform_edt(m > .5) / S; d = np.minimum(d, r); return k * np.sqrt(np.clip(r * r - (r - d) ** 2, 0, None))
def shade(h): gy, gx = np.gradient(h, 1 / S); N = np.dstack([-gx, -gy, np.ones_like(h)]); N /= np.linalg.norm(N, axis=2)[..., None]; return np.clip(N @ L, 0, 1), np.clip(N @ HV, 0, 1)
def put(m, h, base, gloss=.5, p=30, sh=(1.6, 2.2, 1.6, .5), amb=.22):
    global img
    dx, dy, r, k = sh; s = np.roll(np.roll(m, int(dy * S), 0), int(dx * S), 1); img = img * (1 - k * B(s, r))[..., None]
    lam, sp = shade(h); col = base * (amb + 1.18 * lam + .008 * grain)[..., None]; col = np.minimum(col, 255); col = col + (255 - col) * (gloss * sp ** p)[..., None]; img = img * (1 - m[..., None]) + col * m[..., None]
def turned(cx, cy, a): ca, sa = math.cos(a), math.sin(a); return lambda x, y: (cx + x * ca - y * sa, cy + x * sa + y * ca)
# ---- 4: a bar of chocolate, half out of its red paper
t = turned(TW * 3 + 26, 41.5, -.13); ca, sa = math.cos(.13), math.sin(.13); U = (X - (TW * 3 + 26)) * ca - (Y - 41.5) * sa; V = (X - (TW * 3 + 26)) * sa + (Y - 41.5) * ca
m = mask(lambda d: d.polygon(P(*[t(*q) for q in ((-18, -32), (18, -32), (18, 8), (-18, 8))]), 255)); m[(U > 8.5) & (V < -21.5) & (np.hypot(U - 19, V + 33) < 11.5 + .9 * np.sin(V * 2.1) + .5 * np.sin(U * 4))] = 0
cell = lambda a, s: np.abs(((a / s) + 50) % 1 - .5) * s; bu, bv = 6 - cell(U, 12), 5 - cell(V + 32, 10); e = np.minimum(bu, bv); h = 1.5 * np.clip(e / 1.7, 0, 1) + inflate(m, 1.2, .8) + .25 * np.clip((e - 2.6) / .5, 0, 1) - .0
put(m, B(h, .10), INK * 3.1 + CREAM * .05, .55, 16)
foil = mask(lambda d: d.polygon(P(*[t(x, -4 + 1.6 * math.sin(x * 1.3) + 1.1 * math.sin(x * 2.9 + 1)) for x in np.linspace(-20, 20, 60)], *[t(*q) for q in ((20, 4), (-20, 4))]), 255))
put(foil, inflate(foil, 1, .4) + .5 * np.abs(noise(1.1, 8)) + .3 * noise(.5, 9), CREAM * .84, .8, 14)
wr = mask(lambda d: d.polygon(P(*[t(x, .5 + .9 * math.sin(x * 1.1 + 2)) for x in np.linspace(-19.6, 19.6, 60)], *[t(*q) for q in ((19.4, 34), (-19.4, 34))]), 255))
put(wr, inflate(wr, 2, .9) + .35 * noise(3.2, 10) + .5 * np.exp(-((V - 2.6) / .5) ** 2), RED * .98, .35, 18)
# ---- 5: a suitcase
ox, oy = 0, TH; cx, cy = ox + 39, oy + 27
hd = mask(lambda d: (d.rounded_rectangle(box(cx - 9, cy - 21.5, 18, 12), 4 * S * 2, 255), d.rounded_rectangle(box(cx - 6.2, cy - 18.7, 12.4, 12), 2.4 * S * 2, 0))); put(hd, inflate(hd, 1.4), INK * 3.4, .6, 20)
m = mask(lambda d: d.rounded_rectangle(box(cx - 28, cy - 14.5, 56, 35), 4 * S * 2, 255)); seam = np.exp(-((Y - (cy + 1.2)) / .28) ** 2); put(m, inflate(m, 3.2, .9) + .035 * noise(.35, 12) + .3 * noise(4, 13) - .9 * seam, RED * .96, .30, 14, (2, 3, 2.2, .5))
st = mask(lambda d: [d.rounded_rectangle(box(cx - 28 + a, cy - 14.9, 5.2, 35.8), .6 * S * 2, 255) for a in (9, 41.8)]); put(st, inflate(m, 3.2, .9) + inflate(st, .9, .8), INK * 3.2, .5, 18, (.4, .5, .3, .5))
co = mask(lambda d: [d.pieslice(box(cx + sx * 28 - 9, cy + yy - 9, 18, 18), 0, 360, 255) for sx in (-1, 1) for yy in (-14.5, 20.5)]) * m; put(co, inflate(m, 3.2, .9) + inflate(co, .7, .7), INK * 3.2, .5, 18, (.3, .4, .3, .4))
bk = mask(lambda d: [(d.rounded_rectangle(box(cx - 28 + a - .9, cy - 1.8, 7, 6), 1 * S * 2, 255), d.rounded_rectangle(box(cx - 28 + a + .9, cy, 3.4, 2.4), .4 * S * 2, 0)) for a in (9, 41.8)]); put(bk, inflate(m, 3.2, .9) + inflate(bk, .7, 1), CREAM * .9, .9, 24, (.3, .4, .25, .6))
# ---- 6: a price tag on a string
ox = TW; t = turned(ox + 41, oy + 25, -.13); m = mask(lambda d: (d.polygon(P(*[t(*q) for q in ((-24, -13.5), (30, -13.5), (30, 13.5), (-24, 13.5), (-33, 6), (-33, -6))]), 255), d.ellipse(box(t(-26.5, 0)[0] - 2.1, t(-26.5, 0)[1] - 2.1, 4.2, 4.2), 0))); put(m, inflate(m, .8, .7) + .25 * noise(6, 14), CREAM * .95, .1, 10)
q = t(-26.5, 0); str_ = [(q[0] + 1 + 5 * s - 4 * math.sin(s * 5), q[1] - 1 - 27 * s + 4 * math.sin(s * 3.1)) for s in np.linspace(0, 1, 60)]; sm = mask(lambda d: (d.line(P(*str_), 255, int(1.0 * S * 2), 'curve'), d.line(P(*[(x + 2.2 + 3 * i / 60, y) for i, (x, y) in enumerate(str_)]), 255, int(1.0 * S * 2), 'curve'))); sm[:, :int(ox * S)] = 0; sm[:int(oy * S)] = 0; put(sm, inflate(sm, .5), CREAM * .75, .1, 10, (.4, .5, .3, .3))
# ---- 7: a car and a fort
ox = TW * 2; cx, cy = ox + 22, oy + 24
m = mask(lambda d: (d.polygon(P((cx - 11, cy - 3), (cx - 7.5, cy - 10.6), (cx - 5, cy - 11.9), (cx + 4.2, cy - 11.9), (cx + 7, cy - 10.6), (cx + 12, cy - 3)), 255), d.rounded_rectangle(box(cx - 18.5, cy - 4.5, 37, 10.5), 4.4 * S * 2, 255))); m = np.clip((B(m, .35) - .45) * 10 + .0, 0, 1)
put(m, inflate(m, 4, .8), RED * 1.0, .75, 22, (1, 2.6, 1.6, .4))
win = mask(lambda d: (d.polygon(P((cx - 8.6, cy - 3.8), (cx - 6, cy - 9.3), (cx - 4.6, cy - 10.2), (cx - .7, cy - 10.2), (cx - .7, cy - 3.8)), 255), d.polygon(P((cx + .7, cy - 3.8), (cx + .7, cy - 10.2), (cx + 4, cy - 10.2), (cx + 5.8, cy - 9.3), (cx + 9.2, cy - 3.8)), 255))); glass = np.clip(.16 + .5 * (np.sin((X + Y) * .55) > .55), 0, 1)[..., None]; img = img * (1 - win[..., None]) + (INK + (CREAM - INK) * glass) * win[..., None]
ln = mask(lambda d: (d.line(P((cx, cy - 3.2), (cx - .4, cy + 4.6)), 255, 5), d.rounded_rectangle(box(cx + 1.6, cy - 1.6, 3, .8), 4, 255), d.line(P((cx - 18, cy + 1.6), (cx + 18, cy + 1.6)), 255, 5))); img = img * (1 - .6 * ln[..., None])
li = mask(lambda d: (d.ellipse(box(cx + 14.6, cy - 3, 3.4, 3.8), 255), d.rounded_rectangle(box(cx - 18.6, cy - 2.6, 1.8, 3), 8, 255))); put(li, inflate(li, 1.2), CREAM * .95, .8, 16, (.2, .2, .2, .3))
for wx in (-10.4, 10.8):
    for r_, base, g in ((4.9, INK * 2.2, .3), (2.9, CREAM * .8, .8), (1.0, INK * 2, .5)): w_ = mask(lambda d: d.ellipse(box(cx + wx - r_, cy + 5.2 - r_, 2 * r_, 2 * r_), 255)); put(w_, inflate(w_, 1.3), base, g, 18, (.2, .3, .2, .3))
def batt(x0, x1, y, n, hh): w_ = (x1 - x0) / (2 * n - 1); return [q for i in range(n) for q in ((x0 + 2 * i * w_, y), (x0 + 2 * i * w_, y - hh), (x0 + (2 * i + 1) * w_, y - hh), (x0 + (2 * i + 1) * w_, y))]
fx, fy = ox + 23, oy + 75
wall = mask(lambda d: d.polygon(P((fx - 13, fy), *batt(fx - 13, fx + 13, fy - 19, 5, 2.6), (fx + 13, fy)), 255)); brick = lambda r_: np.minimum(np.abs(((Y - fy) / 2.6) % 1 - 0) , 1) ; row = np.floor((fy - Y) / 2.6); jy = np.abs(((fy - Y) / 2.6) % 1 - .5) * 2.6; jx = np.abs(((X - fx) / 4.6 + .5 * (row % 2)) % 1 - .5) * 4.6; joint = np.maximum(np.clip((jy - 1.12) / .18, 0, 1), np.clip((jx - 2.12) / .18, 0, 1)); tint = .78 + .10 * np.sin(row * 7.3 + np.floor((X - fx) / 4.6 + .5 * (row % 2)) * 3.7)
put(wall, inflate(wall, .5, .5) - .4 * joint + .10 * noise(.4, 15), CREAM * tint[..., None] * .80, .05, 8, (1, 2, 1.4, .4))
for s in (-1, 1):
    tx = fx + s * 14; tw = mask(lambda d: (d.rectangle(box(tx - 6, fy - 27, 12, 27), 255), d.polygon(P((tx - 7.4, fy - 27), *batt(tx - 7.4, tx + 7.4, fy - 31, 4, 3), (tx + 7.4, fy - 27)), 255))); rad = np.where(Y > fy - 27, 6., 7.4); put(tw, 1.0 * np.sqrt(np.clip(rad ** 2 - (X - tx) ** 2, 0, None)) - .45 * joint + .10 * noise(.4, 16), CREAM * tint[..., None] * .86, .05, 8, (1.2, 2, 1.4, .45)); sl = mask(lambda d: d.rounded_rectangle(box(tx - .8, fy - 20, 1.6, 6.5), 10, 255)); img = img * (1 - sl[..., None]) + INK * sl[..., None]
gate = mask(lambda d: (d.rectangle(box(fx - 4.4, fy - 9, 8.8, 9), 255), d.pieslice(box(fx - 4.4, fy - 13.4, 8.8, 8.8), 180, 360, 255))); img = img * (1 - gate[..., None]) + INK * gate[..., None]; bars = gate * ((np.abs(((X - fx) / 1.9) % 1 - .5) * 1.9 < .22) | (np.abs(((Y - fy) / 2.4) % 1 - .5) * 2.4 < .22)); img = img * (1 - .55 * bars[..., None]) + CREAM * .55 * bars[..., None]
Image.fromarray(np.clip(img, 0, 255).round().astype('uint8')).save(f'{OUT}/n15-board.jpg', quality=91, dpi=(254, 254))
# ---- the letters
f = TTFont(FONT); gs, cm = f.getGlyphSet(), f.getBestCmap(); bp = BoundsPen(gs); gs[cm[ord('H')]].draw(bp); CAP = bp.bounds[3]; items = []
def word(s, cx, base, cap, color, rot=0., gap=0.):
    k = cap / CAP; adv = [gs[cm[ord(c)]].width * k + gap for c in s]; b0 = BoundsPen(gs); gs[cm[ord(s[0])]].draw(b0); b1 = BoundsPen(gs); gs[cm[ord(s[-1])]].draw(b1); left = b0.bounds[0] * k; right = sum(adv[:-1]) + b1.bounds[2] * k; x = -(left + right) / 2; pen = SVGPathPen(gs, lambda v: f'{v:.2f}'); ca, sa = math.cos(rot), math.sin(rot)
    for c, a in zip(s, adv): gs[cm[ord(c)]].draw(TransformPen(pen, (k * ca, k * sa, k * sa, -k * ca, cx + x * ca, base + x * sa))); x += a
    items.append(f'<path d="{pen.getCommands()}" fill="{color}"/>'); return right - left
word('A', 39, 75, 40, CREAMH); word('VER', 39, 34.6, 21, CREAMH)                                       # 1
ox = TW; items.append(f'<path fill-rule="evenodd" fill="{INKH}" d="M{ox + 5} 41a34 34 0 1 0 68 0a34 34 0 1 0 -68 0ZM{ox + 15.5} 41a23.5 31.6 0 1 0 47 0a23.5 31.6 0 1 0 -47 0Z"/>'); word('TOR', ox + 39, 48.3, 14.6, INKH)   # 2
ox = TW * 2; b = 60; items.append(f'<g transform="translate({ox + 39} 41) scale(.79) translate({-ox - 44} -41)">'); items.append(f'<path fill="{CREAMH}" d="M{ox + 5} {b - 30.5}C{ox + 7} {b - 37} {ox + 10} {b - 38} {ox + 15} {b - 38}H{ox + 32.5}V{b - 31.5}H{ox + 27.4}V{b - 8}C{ox + 27.4} {b - 4.4} {ox + 28.6} {b - 3.4} {ox + 32.6} {b - 5.2}L{ox + 33} {b - 3.6}C{ox + 27} {b + 1.6} {ox + 20.6} {b + .8} {ox + 20.6} {b - 7}V{b - 31.5}H{ox + 16.6}C{ox + 16.6} {b - 18} {ox + 16} {b - 7} {ox + 13.4} {b - .2}H{ox + 7.2}C{ox + 11.6} {b - 9} {ox + 13.2} {b - 19} {ox + 13.4} {b - 31.5}C{ox + 9.6} {b - 31.5} {ox + 7.6} {b - 31.2} {ox + 6.2} {b - 29.8}Z"/>'); word('S', ox + 47, b, 38, CREAMH); word('A', ox + 72, b, 38, CREAMH); items.append('</g>')   # 3
word('I', TW * 3 + 64, 64, 45, INKH)                                                                       # 4
word('R', 20, TH + 75, 21, INKH); word('TA', 51, TH + 75, 21, INKH)                                       # 5
t = turned(TW + 41, TH + 25, -.13); q = t(3.2, 7.4); word('SALE', q[0], q[1], 14.8, REDH, -.13); word('R', TW + 19, TH + 75, 21, CREAMH); word('NO', TW + 51, TH + 75, 21, CREAMH)   # 6
word('LO', TW * 2 + 59, TH + 31, 20, INKH); word('E', TW * 2 + 59, TH + 75, 27, INKH)                       # 7
word('P', TW * 3 + 21, TH + 41.6, 30, CREAMH); word('T', TW * 3 + 21, TH + 75, 33, CREAMH); word('OR', TW * 3 + 56.5, TH + 35, 18, CREAMH); word('MO', TW * 3 + 56.5, TH + 75, 18, CREAMH)   # 8
open(f'{OUT}/n15-letters.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}">{"".join(items)}</svg>')

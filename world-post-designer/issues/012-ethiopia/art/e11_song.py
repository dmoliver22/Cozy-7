"""Page 11: the mode ezel chant as Villoteau wrote it down (Description de l'Egypte, Etat moderne I, 1809, p. 753, first three staves), lifted off the paper as cream line art; a spear that goes through the staves without hiding a note;
the Semien mountains from the Space Station (NASA iss016e010784, 16 Nov 2007). Usage: python3 -P art/e11_song.py <out> <page scan> <nasa picture>"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from PIL import Image, ImageOps, ImageEnhance
from scipy.ndimage import gaussian_filter, zoom, rotate
from flat import *
out = sys.argv[1]; RED = '#B5121B'
im = Image.open(sys.argv[2]).convert('L'); s = 3076 / 1138
rows = []                                                            # three staves with their words, each straightened by the lean of its own lines and cut free of the white between them
for y0, y1 in ((415, 497), (531, 620), (648, 727)):
    a = 255 - np.asarray(im.crop((int(44 * s), int(y0 * s), int(880 * s), int(y1 * s))), float); a = np.clip(a - gaussian_filter(a, 42), 0, None)
    best = max((np.sum(np.diff(rotate(a[:, ::4], t, reshape=False, order=1).sum(1)) ** 2), t) for t in np.linspace(-.5, 2.5, 61))[1]; a = rotate(a, best, reshape=True, order=1); print('turned', round(best, 2))
    # the page bulges: follow the staff lines from left to right and lay them flat
    n = 24; w = a.shape[1] // n; prof = [gaussian_filter(a[:, i * w:(i + 1) * w].sum(1), 1.2) for i in range(n)]; sh = [0.]
    ref = prof[0]
    for p_ in prof[1:]:
        k_ = max(range(-7, 8), key=lambda q: float(np.dot(ref, np.roll(p_, -q - int(round(sh[-1])))))); sh.append(sh[-1] + k_); ref = .6 * np.roll(ref, 0) + .4 * np.roll(p_, -int(round(sh[-1])))
    co = np.polyfit([(i + .5) * w for i in range(n)], sh, 3); xs = np.arange(a.shape[1]); dy = np.polyval(co, xs); dy -= dy.min(); print('bulge', round(float(dy.max()), 1), 'px')
    a = np.pad(a, ((50, 30), (0, 0))); yy = np.arange(a.shape[0])
    a = np.stack([np.interp(yy + dy[x], yy, a[:, x], right=0) for x in xs], 1); k = (a > 60).sum(1) > 5; a = a[max(0, k.argmax() - 4):len(k) - k[::-1].argmax() + 4]
    b = gaussian_filter(zoom(a, 2, order=3), 1.15); rows.append(np.clip((b - 24) / 20, 0, 1))
W = max(r.shape[1] for r in rows); free = round(W * 93.1 / 296) - sum(len(r) for r in rows); A = np.vstack([np.pad(r, ((0 if i == 0 else free // 2, 0), (0, W - r.shape[1]))) for i, r in enumerate(rows)])
p = np.zeros((*A.shape, 4), np.uint8); p[..., :3] = (0xfa, 0xf4, 0xe6); p[..., 3] = (A * 255).astype(np.uint8); Image.fromarray(p).save(f'{out}/e11-chant.png', optimize=True); print('chant', A.shape[1], A.shape[0], 'at 296 mm:', round(296 * A.shape[0] / A.shape[1], 1), 'mm high')
# the spear: shaft and leaf blade, 20 x 268 mm
H = 268; c = 10
def q(a, b, c_, n=20): return [tuple((1 - t) ** 2 * u + 2 * (1 - t) * t * v + t * t * w for u, v, w in zip(a, b, c_)) for t in [i / n for i in range(n + 1)]]
R = q((c + 2, 196), (c + 13.5, 222), (c, H)); L = [(2 * c - x, y) for x, y in reversed(R)]
save('e11-spear', 20, H, [shape([(c - 1.9, 0), (c + 1.9, 0), (c + 2, 198), (c - 2, 198)], RED), shape(R + L, RED), line([(c, 199), (c, H - 7)], .7, INK), *[shape([(c - 2.9, y), (c + 2.9, y), (c + 2.9, y + 2.2), (c - 2.9, y + 2.2)], RED) for y in (186, 189.4, 192.8)], *[line([(c - 2.9, y), (c + 2.9, y)], .35, INK) for y in (188.8, 192.2)]])
n = Image.open(sys.argv[3]).convert('RGB').crop((0, 250, 3032, 250 + 1632)); n = ImageOps.autocontrast(n, cutoff=.05, preserve_tone=True); n = ImageEnhance.Color(n).enhance(.9); n.save(f'{out}/e11-semien.jpg', quality=93, dpi=(247, 247)); print(n.size, round(n.width / 312 * 25.4), 'dpi; at 312 wide:', round(312 * n.height / n.width, 1))

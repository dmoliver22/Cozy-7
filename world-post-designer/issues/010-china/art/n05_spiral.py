"""Page 5. The contract for a cat, in English, laid out as the almanac laid it out: the words run round the cat against the clock, from the inside out, and the two gods stand at the sides. The blanks are blank.
The cat is the almanac's own woodcut, traced (n05_cat.py). PYTHONPATH=art python3 -P art/n05_spiral.py cat1.jpg out.svg   (312 x 300 mm)"""
import sys, math, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter as gf, label
from skimage import measure
from brush import column
from ink import css, width, esc
INK, RED = '#141211', '#B5121B'; W, H = 312.0, 300.0; CX, CY = 156.0, 149.0; o = []; a = o.append
im = Image.open(sys.argv[1]).convert('L').crop((108, 192, 246, 306)); z = 12; b = np.asarray(im.resize((im.width * z, im.height * z), Image.BICUBIC)).astype(np.float32); f = 140 - gf(b, 5.0)
lb, n = label(f > 0); sz = np.bincount(lb.ravel()); bad = sz < 1500; bad[0] = False
for k in set(np.unique(lb[:, :3 * z])) | set(np.unique(lb[-3 * z:])): bad[k] = k != 0
f = np.where(bad[lb], -1., f); s = 94 / (im.width * z); ox, oy = CX - 49, CY - 40; P = []
for c in measure.find_contours(np.pad(f, 1, constant_values=-1), 0):
    if len(c) < 40: continue
    c = measure.approximate_polygon(c, .5); P.append('M' + 'L'.join(f'{ox+(p[1]-1)*s:.2f},{oy+(p[0]-1)*s:.2f}' for p in c) + 'Z')
a(f'<path d="{"".join(P)}" fill="{INK}" fill-rule="evenodd"/>')
# the words. {n} is a blank of n mm; *...* is red
T = ('One cat, with black markings. It used to live in the West, in front of the buddhas. The monk Tripitaka brought it home to guard the holy books. It is sold by {46} to a neighbour, {46}, and the money has been paid. '
     'May the seller grow as rich as Shi Chong, and live as long as Peng Zu. From now on the cat shall patrol the grain and never tire. *It shall catch the thieving rats and never rest.* It shall not hurt the hens or the other animals. '
     '*It shall not steal food of any kind.* It shall stay at home day and night and look after things. It shall not wander off to the east side or the west. *If it runs away, it shall own up in front of the hall and be whipped.*')
r0, r1, turns, A0 = 55.0, 117.0, 4.0, math.radians(float(os.environ.get('A0', 128)))           # A0: where it starts, measured on the screen from three o'clock, clockwise; it runs against the clock
import re
bits = []; red = False
for part in re.split(r'(\*|\{\d+\})', T):
    if part == '*': red = not red
    elif part.startswith('{'): bits.append((None, int(part[1:-1]), INK))
    elif part: bits.append((part, None, RED if red else INK))
th = np.linspace(0, turns * 2 * math.pi, 40001); r = r0 + (r1 - r0) * th / th[-1]; ky = 1.0 + .235 * (r - r0) / (r1 - r0) + .06; X, Y = CX + r * np.cos(A0 - th), CY + r * ky * np.sin(A0 - th); L = np.r_[0, np.cumsum(np.hypot(np.diff(X), np.diff(Y)))]
face = lambda c: 'readb' if c == RED else 'read'
lo, hi = 2.0, 14.0
for _ in range(40):
    m = (lo + hi) / 2; tot = sum(width(t, m, face(c)) if t else v for t, v, c in bits); lo, hi = (m, hi) if tot < L[-1] else (lo, m)
size = lo; pos = 0; print('spiral', round(L[-1]), 'mm; type', round(size / .352778, 1), 'pt; turns', turns, 'gap', round((r1 - r0) / turns, 1))
def sub(p0, p1):
    q = np.linspace(p0, p1, max(6, int((p1 - p0) / 1.2))); return 'M' + 'L'.join(f'{x:.2f} {y:.2f}' for x, y in zip(np.interp(q, L, X), np.interp(q, L, Y)))
k = 0
for t, v, col in bits:
    if t is None: a(f'<path d="{sub(pos + 1.5, pos + v - 1.5)}" fill="none" stroke="{INK}" stroke-width=".5"/>'); pos += v; continue
    # word by word, so that the measure never drifts from the curve
    for w in re.findall(r'\S+\s*', t) if not t.startswith(' ') else [' '] + re.findall(r'\S+\s*', t):
        d = width(w, size, face(col))
        if w.strip(): k += 1; a(f'<path id="w{k}" d="{sub(pos, pos + d * 1.12 + 2)}" fill="none"/><text font-family="{face(col)}" font-size="{size:.3f}" fill="{col}"><textPath href="#w{k}">{esc(w.rstrip())}</textPath></text>')
        pos += d
a(column('西王母證見北不遊', 0, 1, 33, RED, step=1.10)); a(column('東王公證見南不去', 279, 1, 33, RED, step=1.10))
open(sys.argv[2], 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W:g} {H:g}" width="{W:g}mm" height="{H:g}mm">{css("read", "readb")}' + ''.join(o) + '</svg>')

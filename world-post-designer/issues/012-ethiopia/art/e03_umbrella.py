"""Page 3: a state umbrella, drawn for the issue: one scarlet dome as wide as the page, cream embroidery and a fringe, a pole down to the man who stood under it.
And three pictures from old books (all free by age): Liqe Mekwas Abate and the Empress Taytu, J.-G. Vanderheym, Une expedition avec le negous Menelik, 1896, pp. 111 and facing 82; the courier Buh, Hugues Le Roux, Menelik et nous, 1902, p. 171."""
import sys, os, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from flat import *
import numpy as np
from PIL import Image
from scipy import ndimage as nd
S = '/tmp/claude-0/s/504754327388/scratchpad/ethiopia/dl-P/'; out = sys.argv[1]
RED = '#B5121B'; DEEP = '#8f1519'
W, H = 312, 447
cx, top, edge = 156, 8, 118         # the dome: apex and the edge of the cloth
R = 155.5
def dome(u): # u -1..1 across -> y of the cloth's silhouette
    return edge - (edge - top) * (1 - abs(u) ** 2.35) ** .62
items = []
# pole first, behind everything
items.append(shape([(cx - 1.5, 60), (cx + 1.5, 60), (cx + 1.5, 447), (cx - 1.5, 447)], INK))
# inside of the far edge (seen below the cloth): a dark ellipse
N = 14                                                      # panels on the near side
sil = [(cx + R * (i / 120 - 1), dome(i / 120 - 1)) for i in range(241)]
def sc(u):                                                   # the scalloped hem, sagging a little at the middle
    p = (u + 1) / 2 * N; f = p - math.floor(p)
    return edge + 11 * math.sqrt(max(0, 1 - u * u)) + 3.2 * math.sin(math.pi * f)
hem = [(cx + R * (1 - i / 240), sc(1 - i / 240)) for i in range(481)]
items.append(shape(sil + hem, RED))
def rib(u, k):                                               # a seam from the apex to the hem
    return [(cx + R * u * math.sin(t * math.pi / 2) ** .92, top + (sc(u) - top) * (1 - math.cos(t * math.pi / 2)) ** .80) for t in [j / 30 for j in range(31)]]
us = [math.sin(math.pi / 2 * (2 * i / N - 1)) for i in range(N + 1)]
us = [2 * i / N - 1 for i in range(N + 1)]
for i, u in enumerate(us[1:-1]): items.append(line(rib(u, i), .55, DEEP))
# band of embroidery above the hem
def band(off, w, col): return line([(cx + R * u, sc(0) * 0 + edge + 11 * math.sqrt(max(0, 1 - u * u)) - off) for u in [i / 150 - 1 for i in range(3, 298)]], w, col)
items.append(band(3.2, .9, CREAM)); items.append(band(15.5, .9, CREAM))
k = 46
for i in range(k):
    u = -1 + (i + .5) * 2 / k
    if abs(u) > .955: continue
    x = cx + R * u; y = edge + 11 * math.sqrt(1 - u * u) - 9.4; r = 2.9
    if i % 2: items.append(shape([(x, y - r - 1), (x + r, y), (x, y + r + 1), (x - r, y)], CREAM)); items.append(circ(x, y, 1.05, RED))
    else: items.append(circ(x, y, 2.3, 'none', CREAM, .8)); items.append(circ(x, y, .9, CREAM))
# fringe
n = 300
for i in range(n + 1):
    u = (i / n * 2 - 1) * .998; x = cx + R * u; y = sc(u); L = 9.5 + 1.1 * math.sin(i * 2.3)
    items.append(line([(x, y - .2), (x + .25 * math.sin(i * 1.7), y + L)], .62, INK if i % 5 == 0 else RED))
# finial
items += [shape([(cx - 2.2, 9.5), (cx + 2.2, 9.5), (cx + 1.2, 5.5), (cx - 1.2, 5.5)], INK), circ(cx, 4.2, 2.1, INK), shape([(cx - .9, 2.6), (cx + .9, 2.6), (cx, .2)], INK)]
open(out + '/e03-umbrella.svg', 'w').write(svg(312, 160, [x for x in items if True]).replace('viewBox="0 0 312 160"', 'viewBox="0 0 312 160"'))
# photographs: the book's tone taken out, black to ink
def grey(im, lo, hi, g=1.0):
    a = np.asarray(im.convert('L'), float); a = np.clip((a - lo) / (hi - lo), 0, 1) ** g; return a
def tint(a):
    ink = np.array([20, 18, 17]); return Image.fromarray((ink + (255 - ink) * a[..., None]).clip(0, 255).astype('uint8'))
t = Image.open(S + 'van_0095.jpg'); box = (106, 262, 1566, 2200); a = grey(t.crop(box), 28, 190, .86); tint(a).save(out + '/e03-taytu.jpg', quality=90); print('taytu', a.shape)
b = Image.open(S + 'ler_171.jpg'); box = (52, 1110, 1745, 2397); a = grey(b.crop(box), 30, 225, .9); tint(a).save(out + '/e03-buh.jpg', quality=90); print('buh', a.shape)
# Abate: the paper taken out to white, the engraver's strokes kept; the pole of the umbrella comes down behind his shoulder
c = Image.open(S + 'van_0125.jpg').crop((985, 600, 1885, 2265)); a = grey(c, 30, 172, 1.0)
h, w = a.shape; W0, H0 = 98., 98. * h / w; k = w / W0; px = int(.625 * w)
yy, xx = np.mgrid[0:h, 0:w]
paper = nd.uniform_filter(a, 15) > .93; a = np.where(paper, 1, a)
for e in (xx, w - 1 - xx, yy, h - 1 - yy): a = 1 - (1 - a) * np.clip(e / 30, 0, 1)
col = nd.uniform_filter1d(a[:, px - 12:px + 12].mean(1), 25); stop = 200 + int(np.argmax(col[200:] < .55)); print('pole stops at row', stop)
pole = (abs(xx - px) < 1.5 * k) & (yy < stop + 6); a = np.where(pole, 0, a)
tint(a).save(out + '/e03-abate.jpg', quality=92); print('abate', a.shape, 'mm', W0, round(H0, 2), 'pole at', round(px / k, 2))

"""Page 11: a room in Purisima del Rincon: two coffins against the wall, and between them the window where the ices were sold. Our own drawing.
python3 -P art/m11_coffins.py images/m11-coffins.svg"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shapely.geometry import Polygon, LineString, Point, box
from engrave import *
random.seed(1891); W, H = 312, 266; o = []; FL = 258
def pd(g): return ''.join('M' + 'L'.join('%.2f %.2f' % c for c in r.coords) + 'Z' for p in getattr(g, 'geoms', [g]) if p.geom_type == 'Polygon' for r in [p.exterior, *p.interiors])
def P(g, f=INK, s=None, w=0): return f'<path d="{pd(g)}" fill="{f}" fill-rule="evenodd"' + (f' stroke="{s}" stroke-width="{w}" stroke-linejoin="round"' if s else '') + '/>'
# the floor: earth
fl = []
for k in range(5):
    x = random.uniform(-4, 6); y = FL + .4 + k * 1.75
    while x < W:
        l = random.uniform(6, 26); p = [(x + l * i / 12, y + .16 * math.sin(i + k)) for i in range(13)]
        if x > 0 and x + l < W: fl.append(swell(p, [(.95 - k * .16) * math.sin(math.pi * (i + .3) / 12.6) for i in range(13)]))
        x += l + random.uniform(1, 5) + k * 3
def coffin(cx, top, sh, ft, y0, k):                                       # a box of planks, standing on its foot
    ys = y0 + (FL - y0) * .235; front = [(cx - top, y0), (cx + top, y0), (cx + sh, ys), (cx + ft, FL), (cx - ft, FL), (cx - sh, ys)]; D = 7 * k
    side = Polygon([front[1], (front[1][0] + D, y0 + 2.2), (front[2][0] + D, ys + 1.4), (front[3][0] + D, FL - .4), front[3], front[2]]) if k > 0 else Polygon([front[0], (front[0][0] + D, y0 + 2.2), (front[5][0] + D, ys + 1.4), (front[4][0] + D, FL - .4), front[4], front[5]])
    F = Polygon(front); s = [P(side, WHITE, INK, 1.1), P(F, INK, INK, 1.1)]; h = []
    a, b, c = (front[1], front[2], front[3]) if k > 0 else (front[0], front[5], front[4])
    for p, q in ((a, b), (b, c)):                                         # hatching on the side board
        n = int(math.hypot(q[0] - p[0], q[1] - p[1]) / 1.5)
        for i in range(n):
            t = (i + .5) / n; x, y = p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t; e = [(x + D * u / 6 * .97, y + 1.7 * u / 6) for u in range(7)]; h.append(swell(e, [(.62 + .2 * math.sin(i * .37)) * (1 - u / 7.4) for u in range(7)]))
    s.append(light(h, INK)); L = []; inn = F.buffer(-2.6, join_style=2); ring = list(inn.exterior.coords)
    for (x0, a0), (x1, a1) in zip(ring, ring[1:]):                        # a moulding round the lid, and nails
        n = max(8, int(math.hypot(x1 - x0, a1 - a0) / 2)); L.append(swell([(x0 + (x1 - x0) * i / n, a0 + (a1 - a0) * i / n) for i in range(n + 1)], [.75 * min(1, .4 + min(i, n - i) / 5) for i in range(n + 1)]))
    for u in (-.52, 0, .52):                                              # planks
        for a, b in ((y0 + 5, ys + 4), (FL - 44, FL - 5)):
            pt = [(cx + u * (sh * .98 if y > ys else top + (sh - top) * (y - y0) / (ys - y0)) * (1 if y < ys else 1 - (y - ys) / (FL - ys) * (1 - ft / sh)), y) for y in [a + (b - a) * i / 20 for i in range(21)]]; up = a < ys
            L.append(swell(pt, [.75 * ((1 - i / 21) if up else i / 21) + .12 for i in range(21)]))
    for _ in range(300):                                                  # grain, only at the head and the foot
        x, y = random.uniform(cx - sh, cx + sh), random.choice((random.uniform(y0 + 5, ys - 4), random.uniform(FL - 38, FL - 8))); l = random.uniform(6, 17); p = LineString([(x, y), (x, y + l)])
        if F.buffer(-5).contains(p) and not any(abs(x - q[0]) < 2.1 and y < q[2] + 2 and q[1] < y + l + 2 for q in N) and (y + l < ys + 2 or y > FL - 42) and all(abs(x - (cx + u * sh * .8)) > .8 for u in (-.52, 0, .52)): N.append((x, y, y + l)); L.append(swell([(x + .3 * math.sin(i * .5 + x), y + l * i / 12) for i in range(13)], [.34 * math.sin(math.pi * (i + .4) / 12.8) for i in range(13)], .06))
    s.append(light(L)); nl = F.buffer(-5.2, join_style=2).exterior
    s += [P(Point(q.x, q.y).buffer(.95), CREAM) for q in [nl.interpolate(d) for d in [i * nl.length / 26 for i in range(26)]]]
    return s
N = []
o += [P(Polygon([(x - 52, FL), (x + 58, FL), (x + 66, FL + 4), (x - 46, FL + 4)]), '#d8d1c4') for x in (74, 238)] + [light(fl, INK)]
o += coffin(74, 32, 64, 42, 5, 1); o += coffin(238, 30, 60, 39, 13, -1)
# the window, with three ices on the sill
wx, wy, ww, wh = 134, 3, 44, 34
o += [P(box(wx, wy, wx + ww, wy + wh), INK), P(box(wx + 2.2, wy + 2.2, wx + ww - 2.2, wy + wh), CREAM), light([swell([(wx + ww / 2 + math.cos(t) * q, wy + 13 + math.sin(t) * q) for q in (7.6, 8.6, 9.6, 10.6, 11.4)], [.15, .8, .9, .6, .12]) for t in [i * math.pi / 10 for i in range(20)]], INK), P(Point(wx + ww / 2, wy + 13).buffer(6, 24), RED), P(box(wx - 3, wy + wh, wx + ww + 3, wy + wh + 3.4), INK)]
for i, dx in enumerate((8.5, 22, 35.5)):
    x, y = wx + dx, wy + wh; o += [P(Polygon([(x - 3.6, y - 8.4), (x + 3.6, y - 8.4), (x + .8, y - 2.4), (x + .8, y - .9), (x + 2.8, y), (x - 2.8, y), (x - .8, y - .9), (x - .8, y - 2.4)]), WHITE, INK, .55), P(Point(x, y - 9.4).buffer(3.4, 20).union(box(x - 3.4, y - 9.4, x + 3.4, y - 8.2)), INK if i == 1 else RED), sw if False else light([swell([(x + 2.3 * math.cos(t), y - 9.6 + 2.3 * math.sin(t)) for t in [math.radians(190 + j * 9) for j in range(9)]], [.55 * math.sin(math.pi * (j + .4) / 8.8) for j in range(9)])])]
open(sys.argv[1], 'w').write(svg(W, H, o))

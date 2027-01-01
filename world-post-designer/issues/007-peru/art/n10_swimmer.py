"""Page 10: a man seen from below, going up into the light, and everybody's letters in his two red socks. 124 x 366 mm, on black. Ours; no photograph of the swim exists. python3 -P art/n10_swimmer.py images"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from flat import *
from shapely.geometry import Polygon, Point
from shapely.ops import unary_union
from shapely import affinity
W, H = 124, 366; o = []; CX, CY = 62, 128
# the light on the surface, a round window in the dark water
for r, c in ((61.5, .10), (57, .24), (52, .46), (46.5, .74)): o.append(circ(CX, CY, r, mix(c)))
o.append(circ(CX, CY, 41, CREAM))
# the man: one black shape against it, arms joined over his head
def limb(pts, ws, k=12):
    P = smooth(pts, k, False); Q = smooth([(i, v) for i, v in enumerate(ws)], k, False); n = len(P); L, Rr = [], []
    for i, (x, y) in enumerate(P):
        a, b = P[max(0, i - 1)], P[min(n - 1, i + 1)]; dx, dy = b[0] - a[0], b[1] - a[1]; m = math.hypot(dx, dy) or 1; h = Q[i][1]; L.append((x - dy / m * h, y + dx / m * h)); Rr.append((x + dy / m * h, y - dx / m * h))
    return unary_union([Polygon(L + Rr[::-1]).buffer(0), Point(P[0]).buffer(ws[0]), Point(P[-1]).buffer(ws[-1])])
def soft(parts, r, c=0):       # many parts, one outline, the corners between them rounded
    g = unary_union(parts).buffer(c or r).buffer(-(c or r)).buffer(-r).buffer(r); g = g.buffer(r * .8).buffer(-r * .8); g = g.simplify(.03)
    return [q for q in (g.geoms if hasattr(g, 'geoms') else [g])]
def path(g, fill): return ''.join('<path d="' + ''.join('M' + 'L'.join(f'{x:.2f} {y:.2f}' for x, y in r.coords) + 'Z' for r in (q.exterior, *q.interiors)) + f'" fill="{fill}" fill-rule="evenodd"/>' for q in g)
B = lambda pts, k=10: Polygon(smooth(pts, k)).buffer(0)
arm = lambda s: limb([(62.5 + s * x, y) for x, y in ((11.4, 141), (16.8, 128), (15, 114), (8, 101), (2.6, 90.5), (1.2, 82))], [4.9, 4.3, 3.7, 3.0, 2.3, 1.3])
head = affinity.scale(Point(62.5, 121.5).buffer(1, 24), 6.9, 8.4)
trunk = B([(59.4, 126), (59, 132), (51.6, 134.6), (47.1, 143), (48.9, 152), (52.4, 161), (51.6, 170), (50.4, 180), (56, 187), (62.5, 185), (69, 187), (74.6, 180), (73.4, 170), (72.6, 161), (76.1, 152), (77.9, 143), (73.4, 134.6), (66, 132), (65.6, 126)])
legs = [limb([(56.4, 177), (52.4, 191), (46.6, 208), (41.6, 224)], [6.0, 6.8, 6.4, 6.4]), limb([(68.6, 177), (74.6, 190), (80.6, 204), (84.6, 216)], [6.0, 6.8, 6.4, 6.4])]
o.append(path(soft([arm(-1), arm(1), head, trunk, *legs, Point(62.5, 184).buffer(9)], 1.2, 2.8), INK))
def sock(pts, ws, foot, seed, n=5):
    r = random.Random(seed); t = pts[0]; a = math.atan2(pts[1][1] - t[1], pts[1][0] - t[0]) - math.pi / 2; c, s = math.cos(a), math.sin(a); T = lambda u, v: (t[0] + u * c - v * s, t[1] + u * s + v * c); w0 = ws[0]; out = []; sheets = []
    for i in range(n):        # the letters: scraps, torn, no two alike, standing up out of the cuff
        x = -w0 * .86 + 1.72 * w0 * i / (n - 1); b = math.radians(x / w0 * 17 + r.uniform(-7, 7)); w = r.uniform(6.6, 9.4); h = r.uniform(8, 17); rot = lambda u, v: T(x + u * math.cos(b) - v * math.sin(b), 6 + u * math.sin(b) + v * math.cos(b))
        top = [rot(-w / 2 + w * j / 5, -h - 6 + r.uniform(-1.3, 1.3)) for j in range(6)]
        it = [shape([rot(-w / 2, 0)] + top + [rot(w / 2, 0)], WHITE if i % 2 else CREAM, INK, .7)]
        for j in range(3): yy = -h - 1.4 + 3.1 * j; it.append(line([rot(-w * .32, yy), rot(-w * .32 + w * r.uniform(.3, .6), yy)], .55, INK))
        sheets.append((r.random(), ''.join(it)))
    out.append(clip(f'pp{seed}', [T(-w0 * 1.7, -40), T(w0 * 1.7, -40), T(w0 * .96, 1.5), T(-w0 * .96, 1.5)], [q for _, q in sorted(sheets)]))
    cut = Polygon([T(-40, 0), T(40, 0), T(40, 200), T(-40, 200)]); out.append(path(soft([limb(pts, ws).intersection(cut), B(foot)], 3, 9), RED))
    out += [line([T(x, .6), T(x * 1.02, 8)], .7, INK) for x in [(-w0 + 1.5) + (2 * w0 - 3) * i / 8 for i in range(9)]]; out.append(curve([T(-w0, 9), T(0, 11), T(w0, 9)], 1.1, INK))
    return out
# the near end of him: two knitted socks, pulled up to the knee, toes pointing down into the dark
o += sock([(41.4, 224), (37.4, 246), (36, 268), (36.6, 288)], [11.6, 12.6, 9.2, 7.2], [(29.6, 280), (28.6, 292), (24.4, 306), (18.6, 320), (19, 331), (25.6, 333.6), (32.4, 326), (38.6, 313), (44.4, 303), (46.4, 294), (44, 284), (38, 276)], 5)
o += sock([(84.6, 216), (89, 238), (90, 260), (89.4, 280)], [11.6, 12.6, 9.2, 7.2], [(82.4, 272), (80, 282), (80.6, 292), (84, 302), (84.6, 314), (87, 325), (93.6, 327), (98, 318), (98.6, 304), (97.4, 290), (96.6, 278), (91, 269)], 9)
# the air he lets go
for x, y, r in ((57, 62, 2.2), (70, 54, 3.4), (60, 45, 4.4), (75, 37, 2.6), (64, 28, 5.6), (80, 18, 3.8), (66, 9, 3.0), (52, 24, 2.2)): o.append(circ(x, y, r, 'none', CREAM, .8)); o.append(f'<path d="M{x - r * .45:.2f} {y - r * .25:.2f}A{r * .55:.2f} {r * .55:.2f} 0 0 1 {x + r * .05:.2f} {y - r * .55:.2f}" fill="none" stroke="{CREAM}" stroke-width=".6"/>')
save('n10-swimmer', W, H, o)

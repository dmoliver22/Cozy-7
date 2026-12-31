"""Page 7: an open boat seen from above, eight at the oars and the captain at the helm; every oar is the rule over a step of the story. 312 x 446 mm.
python3 -P art/n07_boat.py images"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engrave import *
from shapely.geometry import Point, Polygon, LineString, box
from shapely.affinity import scale, rotate, translate
from shapely.ops import unary_union
OUT = sys.argv[1]; W, H = 312.0, 446.0; rnd = random.Random(1827); CX = 156.0; o = []
TOP, END, HALF = 74.0, 440.0, 34.0
ROWS = [132.0, 206.0, 280.0, 354.0]
def bez(p, n=22):
    out = []
    for i in range(n + 1):
        t = i / n; q = list(p)
        while len(q) > 1: q = [((1 - t) * a[0] + t * b[0], (1 - t) * a[1] + t * b[1]) for a, b in zip(q, q[1:])]
        out.append(q[0])
    return out
def pathd(g): return ''.join(d(list(r.coords)) for a in (g.geoms if hasattr(g, 'geoms') else [g]) for r in [a.exterior, *a.interiors])
def solid(g, fill=INK, stroke=None, w=0): o.append(f'<path d="{pathd(g)}" fill="{fill}" fill-rule="evenodd"' + (f' stroke="{stroke}" stroke-width="{w}" stroke-linejoin="round"' if stroke else '') + '/>')
def sw(pts, w, wob=.12):
    n = len(pts); ph = rnd.random() * 9; return swell(pts, [w * math.sin(math.pi * (i + .5) / n) ** .7 * (1 + wob * math.sin(i * 1.9 + ph)) for i in range(n)], .07)
def half(y, k=1.0):                                                     # half the beam at a height on the page
    t = (y - TOP) / (END - TOP)
    return max(0.0, HALF * k * math.sin(math.pi * min(1, max(0, t))) ** .62)
YS = [TOP + (END - TOP) * i / 120 for i in range(121)]
hull = Polygon([(CX - half(y), y) for y in YS] + [(CX + half(y), y) for y in YS[::-1]])
# ---------- the sea: only near the boat, so that the words lie on plain red
c = []
for s in (-1, 1):
    for k, (off, w) in enumerate(((3.6, 1.5), (6.6, 1.0), (9.4, .6))):
        for a, b in ((0, 34), (28, 62), (56, 92), (86, 120)):
            seg = [(CX + s * (half(YS[i]) + off + .7 * math.sin(i * .5 + k)), YS[i] + 4) for i in range(a + k * 3, min(121, b - k * 2))]
            if len(seg) > 6: c.append(sw(seg, w))
o.append(light(c, INK)); c = []
for s in (-1, 1):
    seg = [(CX + s * (half(YS[i]) + 1.9), YS[i] + 2) for i in range(0, 121)]; c.append(sw(seg, 1.1, .3))
o.append(light(c, CREAM))
# ---------- the hull
solid(hull, INK); solid(hull.difference(hull.buffer(-2.5)), CREAM); solid(hull.buffer(-.9).difference(hull.buffer(-1.5)), INK)
c = []
for k in (.86, .74, .60, .44, .27):                                     # planks run from stem to stern
    for s in (-1, 1): c.append(sw([(CX + s * half(y, k), y) for y in YS[4:117]], .75 if k > .5 else .5))
o.append(light(c)); c = []
y = TOP + 26
while y < END - 22:                                                     # ribs across them
    h = half(y) - 3.4; c.append(sw([(CX - h + 2 * h * i / 20, y + 1.8 * math.sin(math.pi * i / 20)) for i in range(21)], 1.0)); y += 12.3
o.append(light(c)); keel = Polygon([(CX - 1.6, TOP + 8), (CX + 1.6, TOP + 8), (CX + 1.6, END - 8), (CX - 1.6, END - 8)]); solid(keel, INK); o.append(light([sw([(CX, y) for y in YS[5:116]], 1.3)]))
# ---------- oars and thwarts
def thwart(y):
    h = half(y) - 2.2; b = box(CX - h, y - 5, CX + h, y + 5); solid(b.buffer(.9), INK); solid(b, CREAM)
    o.append(light([sw([(CX - h + 2 + (2 * h - 4) * i / 24, y + e + .3 * math.sin(i)) for i in range(25)], .5) for e in (-3.2, -1.4, .6, 2.6)], INK))
def oar(y, s):                                                          # the loom comes in over the gunwale to the rower's hands; the blade is at the margin
    x0, x1 = CX + s * 9.5, CX + s * 152.5
    loom = Polygon([(x0, y - 1.05), (x1 - s * 40, y - .75), (x1 - s * 40, y + .75), (x0, y + 1.05)]); blade = Polygon(bez([(x1 - s * 42, y - .8), (x1 - s * 30, y - 1.0), (x1 - s * 24, y - 3.0), (x1, y - 3.0)], 16) + bez([(x1, y + 3.0), (x1 - s * 24, y + 3.0), (x1 - s * 30, y + 1.0), (x1 - s * 42, y + .8)], 16))
    g = loom.union(blade); solid(g.buffer(.45), INK); solid(g, CREAM); o.append(light([sw([(x1 - s * (2 + 26 * i / 16), y + .2) for i in range(17)], .7)], INK))
    solid(box(CX + s * (half(y) - 1.2) - 1.3, y - 2.6, CX + s * (half(y) - 1.2) + 1.3, y + 2.6).difference(box(CX - 200, y - 1.1, CX + 200, y + 1.1)), INK)
# ---------- people from above: a hat, two shoulders, two arms; they face the stern (down)
def rower(x, y, s, dark):
    f, g = (INK, CREAM) if dark else (CREAM, INK); hy = y + 15.5
    back = Polygon(bez([(x - 9.0, y - 1.5), (x - 9.4, y - 7.5), (x - 4, y - 9.5), (x, y - 9.5)], 12) + bez([(x, y - 9.5), (x + 4, y - 9.5), (x + 9.4, y - 7.5), (x + 9.0, y - 1.5)], 12) + bez([(x + 9.0, y - 1.5), (x + 6.6, y + 5.6), (x - 6.6, y + 5.6), (x - 9.0, y - 1.5)], 16))
    legs = unary_union([LineString([(x - 3.4, y + 3), (x - 4.0, y + 21)]).buffer(2.9), LineString([(x + 3.4, y + 3), (x + 4.0, y + 21)]).buffer(2.9)])
    feet = unary_union([scale(Point(x - 4.2, y + 25.4).buffer(1), 2.7, 4.2), scale(Point(x + 4.2, y + 25.4).buffer(1), 2.7, 4.2)])
    solid(unary_union([legs, feet]).buffer(1.0), INK if not dark else CREAM); solid(legs, f); solid(feet, f)
    o.append(light([sw([(x + q * 3.6 + e, y + 6 + 13 * i / 12) for i in range(13)], .5) for q in (-1, 1) for e in (-1.2, .4)], g)); o.append(light([sw([(x + q * 4.2 - 2.0 + 4 * i / 8, y + 22.6) for i in range(9)], .7) for q in (-1, 1)], g))
    arms = unary_union([LineString(bez([(x - 7.6, y - 3), (x - 9.6, y + 5.5), (x - 8.0, y + 11), (x - 2.6, hy)], 14)).buffer(2.5), LineString(bez([(x + 7.6, y - 3), (x + 9.6, y + 5.5), (x + 8.0, y + 11), (x + 2.6, hy)], 14)).buffer(2.5)])
    return arms, back, hy, f, g
def top(x, y, arms, back, hy, f, g):
    solid(arms.union(back).buffer(1.0), g if g == CREAM else INK); solid(arms, f); solid(back, f)
    o.append(light([sw(bez([(x + q * 8.6, y - 1), (x + q * 10.4, y + 6), (x + q * 8.6, y + 11), (x + q * 3.8, hy + .2)], 14), .55) for q in (-1, 1)] + [sw(bez([(x + q * 2.0, y - 8.6), (x + q * 5.2, y - 7.6), (x + q * 7.6, y - 5), (x + q * 7.8, y - .5)], 14), .75) for q in (-1, 1)] + [sw([(x - 5 + 10 * i / 10, y - 7.2 + .25 * math.sin(i)) for i in range(11)], .5)], g))
    for q in (-1, 1): solid(Point(x + q * 2.7, hy).buffer(2.35, 12), g); solid(Point(x + q * 2.7, hy).buffer(1.75, 12), f)
    brim = scale(Point(x, y - .6).buffer(1, 24), 6.9, 6.5); solid(brim.buffer(.95), g); solid(brim, f); crown = scale(Point(x, y - .9).buffer(1, 20), 3.9, 3.7); solid(crown.buffer(.42).difference(crown), g)
    o.append(light([sw([(x + 5.5 * math.cos(a), y - .6 + 5.1 * math.sin(a)) for a in [math.pi * (.15 + .7 * i / 12) + r for i in range(13)]], .6) for r in (0, math.pi)] + [sw([(x - 2.2 + 4.4 * i / 8, y - .9 + e) for i in range(9)], .45) for e in (-1.2, .5)], g))
P2 = []
DARK = {(1, 1), (3, -1)}                                                # two of the eight
for j, y in enumerate(ROWS): thwart(y - 15.5)
for j, y in enumerate(ROWS):
    for s in (-1, 1): P2.append((CX + s * 13.2, y - 15.5, *rower(CX + s * 13.2, y - 15.5, s, (j, s) in DARK)))
for j, y in enumerate(ROWS):
    for s in (-1, 1): oar(y, s)
for p in P2: top(*p)
# ---------- the captain: at the stern, facing the bow (up), one arm along the tiller
x, y = CX, 408.0
rud = Polygon([(CX - 1.3, END - 9), (CX + 1.3, END - 9), (CX + 1.0, END + 4), (CX - 1.0, END + 4)]); solid(rud.buffer(.6), INK); solid(rud, CREAM)
deck = hull.buffer(-2.6).intersection(box(0, y - 11, W, y + 24)); solid(deck.buffer(.8), INK); solid(deck, CREAM)                 # the helmsman's boards, so that her red coat stands on something pale
o.append(light([sw([(CX - half(yy) + 4 + (2 * half(yy) - 8) * i / 24, yy + .1 * math.sin(i)) for i in range(25)], .6) for yy in [y - 8.2 + 3.7 * k for k in range(8)]], INK))
til = LineString([(CX, END - 8), (CX + 13.6, y + 4.6)]).buffer(1.1); solid(til.buffer(.7), INK); solid(til, CREAM)
coat = Polygon([(x + q[0], y - q[1]) for q in bez([(-10.4, 3), (-10.8, -6), (-4, -9.6), (0, -9.6)], 12) + bez([(0, -9.6), (4, -9.6), (10.8, -6), (10.4, 3)], 12) + bez([(10.4, 3), (7.0, 9.6), (-7.0, 9.6), (-10.4, 3)], 16)])
legs = unary_union([LineString([(x - 4, y - 6), (x - 4.6, y - 19)]).buffer(3.1), LineString([(x + 3.8, y - 6), (x + 4.4, y - 18)]).buffer(3.1)]); feet = unary_union([scale(Point(x - 4.8, y - 23.6).buffer(1), 2.8, 4.2), scale(Point(x + 4.6, y - 22.6).buffer(1), 2.8, 4.2)])
ra = LineString(bez([(x + 7.4, y - 3.2), (x + 12.6, y - 4.6), (x + 14.6, y + 1.0), (x + 12.4, y + 6.0)], 16)).buffer(2.5); la = LineString(bez([(x - 7.4, y - 3.2), (x - 12.2, y - 5.2), (x - 11.0, y - 10.6), (x - 5.6, y - 12.6)], 16)).buffer(2.5)
hands = [Polygon([(x + 12.6 + 2.5 * math.cos(t) , y + 6.6 + 2.2 * math.sin(t)) for t in [math.pi * 2 * i / 20 for i in range(20)]]), Polygon([(x - 4.6 + 2.7 * math.cos(t), y - 13.2 + 2.0 * math.sin(t)) for t in [math.pi * 2 * i / 20 for i in range(20)]])]
solid(unary_union([legs, feet]).buffer(1), INK); solid(legs, CREAM); solid(feet, CREAM)
solid(unary_union([ra, la, coat]).buffer(1.15), INK)
for h in hands: solid(h.buffer(1.0), INK)
solid(ra, RED); solid(la, RED); solid(coat, RED)
for h in hands: solid(h, CREAM)
o.append(light([sw([(x + 11.0 + k * 1.3, y + 5.4 + .9 * i) for i in range(4)], .45) for k in (0, 1, 2)] + [sw([(x - 5.8 + k * 1.3, y - 14.4 + .9 * i) for i in range(4)], .45) for k in (0, 1, 2)], INK))
o.append(light([sw(bez([(x + q * 7.0, y - 6.8), (x + q * 9.8, y - 3.2), (x + q * 9.9, y + 1.0), (x + q * 7.4, y + 4.6)], 14), .8) for q in (-1, 1)] + [sw([(x + q * 4.2 + e, y - 10.5 - 6.5 * i / 10) for i in range(11)], .5) for q in (-1, 1) for e in (-1.2, .5)] + [sw([(x + q * 4.6 - 2.1 + 4.2 * i / 8, y - 20.4 + (1 if q > 0 else 0)) for i in range(9)], .7) for q in (-1, 1)], INK))
brim = scale(Point(x, y + 1.2).buffer(1, 28), 7.6, 8.6); solid(brim.buffer(1.0), INK); solid(brim, CREAM); crown = scale(Point(x, y - .4).buffer(1, 24), 4.6, 4.9); solid(crown.buffer(.7), INK); solid(crown, CREAM)   # a sailor's hat, longer behind
o.append(light([sw([(x + .1 * math.sin(i), y - 3.6 + 6.2 * i / 10) for i in range(11)], .75)] + [sw(bez([(x + q * 1.7, y - 3.2), (x + q * 3.1, y - 1.6), (x + q * 3.0, y + .8), (x + q * 1.8, y + 2.6)], 10), .5) for q in (-1, 1)], INK))
o.append(light([sw([(x + 6.2 * math.cos(t), y + 1.2 + 7.1 * math.sin(t)) for t in [math.pi * (.1 + .8 * i / 14) for i in range(15)]], .6)], INK))
open(f'{OUT}/n07-boat.svg', 'w').write(svg('%g' % W, '%g' % H, o)); print(len(''.join(o)) // 1024, 'KB')

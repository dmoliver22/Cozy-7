"""The Kerlogue cut open, page 12: 43.3 m = 300 mm, so a man is 12 mm. 168 men in ink and ten in red, counted. The sea is the lower part of the page.
python3 -P art/n12_ship.py images/n12-ship.svg       312 x 343 mm (page x 10, y 122)"""
import sys, math, random
from shapely.geometry import Polygon, LineString, Point, box
from shapely.ops import unary_union
from shapely import affinity
W, H = 312, 343; INK, RED, CREAM, WHITE = '#141211', '#B5121B', '#faf4e6', '#ffffff'; R = random.Random(1943); out = []; count = {'ink': 0, 'red': 0}
def d_(g):
    gs = [g] if g.geom_type == 'Polygon' else [p for p in getattr(g, 'geoms', []) if p.geom_type == 'Polygon']
    return ''.join('M' + 'L'.join(f'{x:.2f} {y:.2f}' for x, y in r.coords[:-1]) + 'Z' for p in gs for r in [p.exterior, *p.interiors])
def add(g, f):
    if not g.is_empty: out.append(f'<path d="{d_(g)}" fill="{f}" fill-rule="evenodd"/>')
def spl(P, n=30):
    P = [P[0], *P, P[-1]]; o = []
    for i in range(1, len(P) - 2):
        a, b, c, e = P[i-1:i+3]
        for k in range(n + 1):
            t = k/n; o.append(tuple(.5*((2*b[j]) + (-a[j]+c[j])*t + (2*a[j]-5*b[j]+4*c[j]-e[j])*t*t + (-a[j]+3*b[j]-3*c[j]+e[j])*t**3) for j in (0, 1)))
    return o
def cap(x0, y0, x1, y1, r0, r1): return unary_union([Point(x0, y0).buffer(r0, 10), Point(x1, y1).buffer(r1, 10)]).convex_hull
def man(x, y, h=None, pose=None, color=INK, flip=None):     # feet at y
    h = h or R.uniform(11.3, 12.6); s = h / 12; pose = pose or R.choice('aabbcde'); f = flip or R.choice((-1, 1)); p = []
    hd = Point(R.uniform(-.15, .15), -10.9).buffer(.95, 12); p.append(affinity.scale(hd, .88, 1.08))
    p.append(cap(0, -9.6, 0, -9.0, .5, .6))
    p.append(Polygon([(-1.75, -8.9), (-1.2, -9.35), (1.2, -9.35), (1.75, -8.9), (1.35, -5.2), (-1.35, -5.2)]).buffer(.28))
    sp = R.uniform(.35, .75)
    p += [cap(-.62, -5.4, -.62 - sp*.6, -.5, .78, .46), cap(.62, -5.4, .62 + sp*.6, -.5, .78, .46), box(-.95 - sp*.6 - .25, -.45, -.15 - sp*.6 + .1, 0), box(.15 + sp*.6 - .1, -.45, .95 + sp*.6 + .25, 0)]
    A = {'a': [((-1.75, -8.7), (-2.25, -6.6), (-1.9, -4.6)), ((1.75, -8.7), (2.25, -6.6), (1.9, -4.6))],                      # arms hanging
         'b': [((-1.75, -8.7), (-2.4, -6.8), (-.2, -6.7)), ((1.75, -8.7), (2.4, -6.7), (.3, -6.2))],                         # arms folded against the cold
         'c': [((-1.75, -8.7), (-2.3, -6.6), (-1.9, -4.6)), ((1.75, -8.7), (2.9, -7.4), (1.1, -9.6))],                        # a hand to the face
         'd': [((-1.75, -8.7), (-2.3, -6.6), (-1.9, -4.6)), ((1.75, -8.8), (3.6, -8.7), (5.0, -8.9))],                        # an arm on the next man
         'e': [((-1.75, -8.7), (-2.5, -7.0), (-1.2, -5.6)), ((1.75, -8.7), (2.5, -7.0), (1.2, -5.6))],
         'p': [((1.2, -8.8), (3.4, -8.4), (5.6, -7.0)), ((-1.4, -8.8), (1.6, -7.2), (5.4, -6.2))],                            # hauling at the rail
         'u': [((-1.75, -8.7), (-3.0, -10.6), (-3.6, -12.8)), ((1.75, -8.7), (2.3, -6.6), (1.9, -4.6))]}[pose]                  # waving signs
    for a, b, c in A: p += [cap(*a, *b, .52, .44), cap(*b, *c, .44, .36)]
    if color == INK and R.random() < .34: p.append(Polygon([(-1.05, -11.35), (-1.2, -11.9), (1.2, -12.0), (1.05, -11.3)]).buffer(.08))   # some still have their caps
    g = affinity.scale(unary_union(p).buffer(.12).buffer(-.12), f*s, s, origin=(0, 0)); g = affinity.translate(g, x, y); return g, color
def crowd(x0, x1, y, n, reds=(), halo=.3, poses=None, jitter=.35):
    xs = [x0 + (x1 - x0) * (i + .5) / n + R.uniform(-jitter, jitter) for i in range(n)]; order = list(range(n)); R.shuffle(order); figs = []
    for i in order: figs.append((i, *man(xs[i], y, pose=(poses or {}).get(i), color=RED if i in reds else INK)))
    for i, g, c in sorted(figs, key=lambda f: f[0] in reds):
        add(g.buffer(halo), WHITE); add(g, c); count['red' if c == RED else 'ink'] += 1
SEA = 92.0; K = 111.5                                  # the water line and the keel
sea = Polygon([(0, H)] + [(x, SEA + 3.2*math.sin(x/312*2*math.pi*1.55 + 2.4) + 1.3*math.sin(x/312*2*math.pi*3.7)) for x in range(0, 313, 2)] + [(W, H)]); add(sea, INK)
# ---- the hull: stern left, bow right
DK = 86.0                                              # main deck
hull = Polygon(spl([(5.5, DK - 14.5), (7.0, DK - 3), (13, DK + 9), (24, K - 3.5), (38, K), (70, K)]) + [(262, K)] + spl([(262, K), (283, K - 1.5), (291, K - 9), (298, DK - 8), (306.5, DK - 24)]) + [(262, DK - 17.5), (258, DK - 3.5), (128, DK - 3.5), (126, DK - 13)] ).buffer(0)
house = unary_union([box(14, 56, 124, DK), box(30, 41.5, 116, 60)])        # poop and boat-deck houses round the engine casing
wheel = Polygon([(80, 24.6), (117.5, 24.6), (115.5, 42.5), (80, 42.5)])
shell = unary_union([hull, house, wheel])
add(shell.buffer(1.5, join_style=2), WHITE); add(shell.buffer(1.0, join_style=2), INK); add(shell, WHITE)
line = lambda *p, w=.45: add(LineString(p).buffer(w, cap_style=2), INK)
# decks and walls
ER0, ER1 = 20, 82                                      # the engine room, open from the keel to the casing top
line((14, DK), (ER0, DK)); line((ER1, 56.4), (124, 56.4)); line((ER1, 71.2), (124, 71.2)); line((ER1, DK), (128, DK)); line((ER1, 41.5), (ER1, K - .3), w=.6); line((ER0, 56), (ER0, K - 5), w=.6); line((14, 71.2), (ER0, 71.2), w=.35)
line((30, 56), (30, 42)); line((80, 42.2), (117, 42.2)); line((124.6, DK - 14), (124.6, K), w=.6); line((262, DK - 17), (262, K), w=.6); line((262, DK - 3.2), (296.5, DK - 3.2))
L1, L2, L3 = K - 1.0, K - 15.6, K - 30.2               # three gratings of men in the engine room
for y in (L2, L3): line((ER0, y + .35), (ER1, y + .35), w=.3)
# funnel, masts, boat, derrick
add(Polygon([(47, 41.5), (48.5, 21), (61.5, 21), (62, 41.5)]), INK); add(box(48.2, 26, 61.7, 29.5), WHITE)
line((98, 24.6), (98, 3), w=.5); line((92, 9.5), (104, 9.5), w=.3); line((254, DK - 4), (252, 6), w=.75); line((252, 10), (150, 50), w=.42); line((252, 6.4), (302, DK - 25), w=.16); line((252, 6.4), (98, 5), w=.16); line((98, 3.4), (14.5, 56), w=.16)
add(Polygon(spl([(9, 43), (12, 48.6), (18, 50), (24, 48.6), (27.5, 43)]) + [(27.5, 43), (9, 43)]).buffer(.2), INK); line((11.4, 45), (11.4, 63), (14, 63), w=.35); line((25, 47), (25, 56), w=.35)
for x0, x1 in ((133, 190), (197, 252)): add(box(x0, DK - 8, x1, DK - 3.4), INK); add(box(x0 + .8, DK - 7.2, x1 - .8, DK - 6.6), WHITE)
# the cargo: oranges
o = []; y = K - 2.4; r = 1.72; k = 0
while y > DK - 1:
    x = 127.2 + (r if k % 2 else 0)
    while x < 260.6: o.append((x, y)); x += 2*r + .06
    y -= r*1.745; k += 1
for x, y in o:
    c = Point(x, y); add(c.buffer(r, 14), INK); add(c.buffer(r - .26, 14), WHITE); add(Point(x - .5, y - .55).buffer(.17, 6), INK)
# ---- the men. 57 in the engine room, 14 in the wheelhouse, 97 in cabins, stores and passages; the ten in red
crowd(ER0 + 6.5, ER1 - 1.5, L1, 19); crowd(ER0 + 1.5, ER1 - 1.5, L2, 19); crowd(ER0 + 1.5, ER1 - 1.5, L3, 19)       # 57
crowd(81.5, 115.0, 41.8, 15, reds=(12,))                                                                            # 14 + the captain
crowd(83.5, 123.5, DK - .4, 14, reds=(0,), poses={0: 'u'})                                                           # 13 + the engineer, making signs
crowd(83.5, 123.5, 70.8, 14); crowd(83.5, 115.0, 56.0, 12)                                                            # 26
crowd(83.5, 123.6, K - .8, 15)                                                                                       # 15
crowd(32, 79, 56.0 - .0, 0)
crowd(263.6, 290.0, K - 8.0, 11); crowd(263.6, 298.5, DK - 3.7, 14)                                                   # 25
line((262, K - 7.6), (291, K - 7.6), w=.3)
crowd(14.6, 19.6, 70.8, 0); crowd(263, 303.0, DK - 18.8, 2, reds=(0, 1), poses={0: 'a', 1: 'p'})                       # two of the crew on the forecastle
crowd(134, 189, DK - 8.0, 12, reds=(3, 9), poses={3: 'e', 9: 'e'}); crowd(198, 251, DK - 8.0, 12, reds=(1, 4, 7, 10), poses={1: 'p', 4: 'e', 7: 'e', 10: 'p'})   # 17 + 5 on the hatches, by night
json_ = count; need = (168, 10); print(count, 'oranges', len(o))
assert (count['ink'], count['red']) == need, count
open(sys.argv[1], 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}mm" height="{H}mm">' + ''.join(out) + '</svg>')

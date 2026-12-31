"""Page 15: a night sky sown with popcorn, and twelve things that are the answers to riddles. Our own drawings; no animals.
python3 -P art/m15_riddles.py images"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shapely.geometry import LineString, Point, Polygon, box
from shapely.ops import unary_union
from engrave import *
OUT = sys.argv[1]; random.seed(1577)
def pd(g): return ''.join('M' + 'L'.join('%.2f %.2f' % c for c in r.coords) + 'Z' for p in getattr(g, 'geoms', [g]) if p.geom_type == 'Polygon' for r in [p.exterior, *p.interiors])
def P(g, f=INK, s=None, w=0): return f'<path d="{pd(g)}" fill="{f}" fill-rule="evenodd"' + (f' stroke="{s}" stroke-width="{w}" stroke-linejoin="round"' if s else '') + '/>'
def cur(p0, p1, p2, p3, n=24): return [tuple((1 - t) ** 3 * a + 3 * t * (1 - t) ** 2 * b + 3 * t * t * (1 - t) * c + t ** 3 * e for a, b, c, e in zip(p0, p1, p2, p3)) for t in [i / n for i in range(n + 1)]]
def sw(pts, w, col=CREAM): n = len(pts) - 1; return light([swell(pts, [w * math.sin(math.pi * (i + .35) / (n + .7)) for i in range(n + 1)], .05)], col)
# ---- the sky: every star is a piece of popcorn
def corn(x, y, r):
    if r < 1.2: return f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r*.62:.2f}" fill="{WHITE}"/>'
    a, L = random.uniform(0, 6.28), []; end = a + 6.0
    while a < end:                                                        # lobes of very different size, some with a small one on top
        q = r * random.choice((.26, .34, .42, .52, .58)); e = r * random.uniform(.80, 1.02); L.append((x + (e - q) * math.cos(a), y + (e - q) * math.sin(a), q, a))
        if random.random() < .35: u = a + random.uniform(-.5, .5); L.append((x + (e - q * .1) * math.cos(u), y + (e - q * .1) * math.sin(u), q * .42, None))
        a += random.uniform(.75, 1.05) * (q / r / .42) ** .55 + .22
    g = unary_union([Point(c, e).buffer(q, 9) for c, e, q, _ in L] + [Point(x, y).buffer(r * .42)]); g = g.buffer(r * .03).buffer(-r * .06).buffer(r * .03); s = P(g, WHITE)
    if r > 2:                                                               # puffs lying over one another: each is whole where it is on top, and the shade is always below right
        M = [(c, e, q) for c, e, q, t in L if t is not None]; M.sort(key=lambda m: -m[2]); u = random.uniform(0, 6.28); v = random.uniform(.12, .30); M.append((x + r * v * math.cos(u), y + r * v * math.sin(u), r * random.uniform(.34, .46))); n = len(M); s = P(g, WHITE)
        for i, (c, e, q) in enumerate(M):
            above = unary_union([Point(*m[:2]).buffer(m[2], 12) for m in M[i + 1:]]) if i < n - 1 else None
            edge = Point(c, e).buffer(q, 20).exterior; inside = g.buffer(-r * .05); e2 = edge.intersection(inside); e2 = e2.difference(above) if above is not None else e2
            for ln in getattr(e2, 'geoms', [e2]):
                if ln.geom_type != 'LineString' or ln.length < r * .22: continue
                m = max(8, int(ln.length / (r * .06))); pts = [(p.x, p.y) for p in (ln.interpolate(k / m, normalized=True) for k in range(m + 1))]; ws = [r * .105 * max(0, .30 + .70 * math.cos(math.atan2(b2 - e, a2 - c) - .9)) * math.sin(math.pi * (k + .4) / (m + .8)) ** .5 for k, (a2, b2) in enumerate(pts)]; s += light([swell(pts, ws, r * .012)], INK)          # deep below right, gone above left
    return s
W, H = 312, 447; avoid = [Polygon([(-5, -5), (112, -5), (124, 16), (158, 38), (168, 66), (180, 92), (196, 106), (198, 128), (180, 144), (172, 153), (-5, 153)]), box(5, 153, 307, 265), box(5, 270, 307, 445)]
sky = [f'<path d="M0 0H{W}V{H}H0Z" fill="{INK}"/>']; S = []
def lane(x, y): return math.exp(-((x * .42 + y - 168) / 46) ** 2)                 # a milky way, from upper right to lower left
for r, n in ((13, 3), (9.5, 5), (6.6, 9), (4.4, 18), (2.9, 34), (1.9, 60), (1.1, 130), (.7, 230)):
    k = t = 0
    while k < n and t < 30000:
        t += 1; x, y = random.uniform(r + 2, W - r - 2), random.uniform(r + 2, 150)
        away = avoid[0].distance(Point(x, y)) - r
        if away < 1.5 or random.random() > (away / (34 if r > 3 else 20)) ** .8: continue          # thin at the edge of the words: scattered, not cut out
        if any(b.buffer(r + 1.4).contains(Point(x, y)) for b in avoid) or any((x - a) ** 2 + (y - b) ** 2 < (r + q + 1.6 + (3.4 if r > 3 else 0)) ** 2 for a, b, q in S): continue
        S.append((x, y, r)); sky.append(corn(x, y, r)); k += 1
open(OUT + '/m15-sky.svg', 'w').write(svg(W, H, sky))
# ---- twelve things, each in a field of 100 x 100
T = {}
# needle and thread
n0, n1 = (16, 84), (72, 22); ax = lambda u, v: (n0[0] + (n1[0] - n0[0]) * u - (n1[1] - n0[1]) / 83.5 * v, n0[1] + (n1[1] - n0[1]) * u + (n1[0] - n0[0]) / 83.5 * v)
nd = Polygon([ax(u, 3.0 * min(1, u * 1.6 + .02)) for u in [i / 20 for i in range(21)]] + [ax(1.03, 1.6)] + [ax(1.03, -1.6)] + [ax(u, -3.0 * min(1, u * 1.6 + .02)) for u in [i / 20 for i in range(20, -1, -1)]])
eye = LineString([ax(.87, 0), ax(.96, 0)]).buffer(1.25); th = cur(ax(.915, 0), (90, 8), (98, 34), (80, 44)) + cur((80, 44), (62, 54), (52, 70), (70, 76))[1:] + cur((70, 76), (88, 81), (92, 62), (80, 60))[1:] + cur((80, 60), (66, 58), (54, 82), (62, 94))[1:]
T['needle'] = [P(LineString(th).buffer(1.5), RED), P(nd.difference(eye)), sw([ax(u / 20, .9) for u in range(4, 17)], .9), P(LineString([ax(.915, 0), ax(.96, -5)]).buffer(1.3), RED)]
# shirt
half = [(41, 13), (28, 18), (6, 36), (17, 53), (27, 46), (26, 90)]; sh = Polygon(half + [(100 - x, y) for x, y in half[::-1]]).buffer(2).buffer(-2); neck = Polygon([(41, 11), (43, 21), (50, 25), (57, 21), (59, 11)]).buffer(.6)
T['shirt'] = [P(sh.buffer(1).difference(neck)), sw(cur((40, 14), (41, 24), (45, 28), (50, 28.4)), 1.3), sw(cur((60, 14), (59, 24), (55, 28), (50, 28.4)), 1.3)] + [sw(cur(a, b, c, e), w) for a, b, c, e, w in (((30, 44), (31, 58), (31, 70), (30, 86), 1.6), ((70, 44), (69, 58), (69, 70), (70, 86), 1.6), ((50, 32), (50.5, 50), (49.5, 68), (50, 88), 1.2), ((36, 60), (38, 70), (38, 78), (36.5, 87), 1.0), ((63, 58), (61, 70), (61, 80), (63, 87), 1.0), ((13, 40), (18, 36), (24, 32), (30, 24), 1.2), ((87, 40), (82, 36), (76, 32), (70, 24), 1.2))]
# grass fire: flames in front, black ground behind
gr = [P(Polygon([(4, 76), (60, 76), (66, 82), (60, 88), (4, 88)]))] + [light([swell(cur((x, 78), (x + b * .2, 70), (x + b * .6, 64), (x + b, 78 - h)), [2.6 * (1 - i / 25) + .1 for i in range(25)])], INK) for x, b, h in ((8, -3, 14), (13, 4, 20), (19, -2, 12), (25, 5, 17), (31, -4, 15), (37, 2, 10), (42, 5, 14))]
def flame(x, y, w, h, lean): return Polygon(cur((x - w / 2, y), (x - w * .75, y - h * .45), (x + lean * .3 - w * .1, y - h * .55), (x + lean, y - h)) + cur((x + lean, y - h), (x + lean * .8 + w * .1, y - h * .6), (x + w * .85, y - h * .45), (x + w / 2, y))[1:])
fl = [P(flame(52, 84, 20, 40, -4), RED), P(flame(66, 86, 26, 66, 5), RED), P(flame(80, 86, 18, 34, 7), RED), sw(cur((60, 82), (56, 66), (68, 58), (66, 42)), 3), sw(cur((71, 83), (74, 70), (68, 62), (71, 50)), 2), sw(cur((51, 81), (48, 70), (52, 66), (50, 56)), 2), sw(cur((81, 82), (83, 74), (79, 70), (84, 62)), 1.8)]
T['fire'] = gr + fl + [light([swell(cur((x, 88), (x + 1, 80), (x + b * .5, 74), (x + b, 88 - h)), [1.9 * (1 - i / 25) + .1 for i in range(25)])], INK) for x, b, h in ((91, 3, 20), (94, 1, 26), (97, 3, 17))]
# onion
ob = Polygon(cur((50, 44), (44, 50), (18, 52), (20, 72)) + cur((20, 72), (22, 88), (40, 90), (50, 90))[1:] + cur((50, 90), (60, 90), (78, 88), (80, 72))[1:] + cur((80, 72), (82, 52), (56, 50), (50, 44))[1:])
T['onion'] = [light([swell(cur((50 + a, 50), (50 + a * 1.2, 36), (50 + b * .6, 22), (50 + b, h)), [5.4 * (1 - (i / 24) ** 2.2) + .1 for i in range(25)])], INK) for a, b, h in ((-3, -26, 12), (-1, -9, 5), (1.5, 10, 9), (3.4, 28, 19))] + [P(ob, WHITE, INK, 2.2)] + [sw(cur((50 + s * 1, 47), (50 + s * k * .7, 55), (50 + s * k, 72), (50 + s * k * .35, 88)), w, INK) for s in (-1, 1) for k, w in ((9, 1.5), (18, 1.6), (26, 1.8))] + [light([swell(cur((50 + a, 89), (50 + a * 1.6, 92), (50 + a * 2, 94), (50 + a * 2.6, 98)), [1.1 * (1 - i / 25) + .1 for i in range(25)])], INK) for a in (-4, -2, 0, 2.2, 4.4)]
# a hand, its nails
F = [((33, 62), (22, 27), 6.0), ((44, 58), (39, 13), 6.3), ((56, 58), (56, 11), 6.4), ((67, 62), (72, 21), 6.0)]; tb = ((70, 84), (90, 54), 6.8)
hand = unary_union([LineString([a, b]).buffer(r) for a, b, r in [*F, tb]] + [Polygon([(27, 60), (73, 58), (77, 80), (70, 99), (36, 99), (28, 80)]).buffer(1)]); hand = hand.buffer(1.1).buffer(-1.1).intersection(box(0, 0, 100, 98))
gaps = [sw(cur((38.6, 56), (38.8, 59), (39.4, 62), (40, 66)), 1.1), sw(cur((50, 52), (50, 56), (50.2, 60), (50.4, 65)), 1.1), sw(cur((61.6, 56), (61.4, 59), (61, 62), (60.6, 66)), 1.1)]
nails = []
for a, b, r in [*F, tb]:
    g = math.atan2(b[1] - a[1], b[0] - a[0]); c = (b[0] + math.cos(g) * .8, b[1] + math.sin(g) * .8); e = [(c[0] + u * math.cos(g) - v * math.sin(g), c[1] + u * math.sin(g) + v * math.cos(g)) for u, v in [(4.6 * math.cos(t), r * .62 * math.sin(t)) for t in [i * math.pi / 18 for i in range(36)]]]; nails.append(P(Polygon(e), RED))
    for k in (.40, .44): m = (b[0] + (a[0] - b[0]) * k, b[1] + (a[1] - b[1]) * k); nails.append(sw([(m[0] - v * math.sin(g), m[1] + v * math.cos(g)) for v in [r * .7 * (i / 6 - 1) for i in range(13)]], .7))
T['hand'] = [P(hand)] + gaps + nails + [sw(cur((38, 96), (39, 88), (40, 84), (38, 76)), 1), sw(cur((62, 96), (60, 88), (61, 82), (64, 76)), 1)]
# a mouth
up = cur((4, 48), (22, 34), (36, 22), (44, 24)) + cur((44, 24), (48, 25), (52, 25), (56, 24))[1:] + cur((56, 24), (64, 22), (78, 34), (96, 48))[1:]; low = cur((96, 48), (80, 82), (20, 82), (4, 48))
inn = cur((14, 47), (32, 38), (44, 36), (50, 38)) + cur((50, 38), (56, 36), (68, 38), (86, 47))[1:] + cur((86, 47), (72, 68), (28, 68), (14, 47))[1:]; I = Polygon(inn).buffer(0)
teeth = [P(box(18.5 + i * 7.9, 30, 25.9 + i * 7.9, 47.5 + 2.4 * math.sin(math.pi * (i + .5) / 8)).buffer(-.9).buffer(.9).intersection(I), WHITE) for i in range(8)]; ton = Polygon(cur((30, 68), (30, 50), (46, 52), (50, 54)) + cur((50, 54), (54, 52), (70, 50), (70, 68))[1:]).intersection(I)
T['mouth'] = [P(Polygon(up + low[1:]).buffer(0), RED), P(I), *teeth, P(ton, CREAM), sw(cur((50, 55), (50.4, 58), (49.8, 60), (50, 62)), 1, INK), sw(cur((26, 66), (38, 74), (62, 74), (74, 66)), 1.6), sw(cur((30, 32), (36, 28), (40, 26.6), (44, 27.4)), 1.1)]
# an eye and its brow
lid = cur((6, 62), (26, 36), (68, 32), (94, 60)); lo = cur((94, 60), (72, 84), (30, 84), (6, 62)); E = Polygon(lid + lo[1:]).buffer(0); ic = Point(50, 57)
T['eye'] = [P(E, WHITE, INK, 1.4), P(ic.buffer(18, 32).intersection(E)), light([swell([(50 + q * math.cos(t), 57 + q * math.sin(t)) for q in (9.5, 11, 12.5, 14, 15.5)], [.2, .8, 1.1, .8, .2]) for t in [i * math.pi / 13 for i in range(26)] if E.contains(Point(50 + 16 * math.cos(t), 57 + 16 * math.sin(t)))]), P(Point(44.5, 50).buffer(3.4), WHITE), light([swell(lid, [3.8 * math.sin(math.pi * (i + 2) / 28) + .5 for i in range(25)])], INK)] + \
  [light([swell(cur((x, 34 - 17 * math.sin(math.pi * (x - 4) / 104)), (x + 3, 28 - 17 * math.sin(math.pi * (x - 4) / 104)), (x + 8, 23 - 15 * math.sin(math.pi * (x - 4) / 104)), (x + 14, 22 - 13 * math.sin(math.pi * (x - 4) / 104))), [2.6 * (1 - i / 25) + .1 for i in range(25)])], INK) for x in range(8, 84, 4)] + [light([swell([(x, y + 3) for x, y in lo], [1.2 * math.sin(math.pi * (i + 1) / 26) for i in range(25)])], INK)]
# an axe
hl = LineString(cur((24, 96), (30, 70), (44, 40), (52, 6))); bl = Polygon(cur((46, 16), (62, 12), (76, 10), (92, 8)) + cur((92, 8), (99, 20), (99, 34), (90, 46))[1:] + cur((90, 46), (76, 40), (60, 38), (42, 40))[1:])
T['axe'] = [P(hl.buffer(4.6)), P(bl, RED), sw(cur((88, 11), (94, 22), (93, 33), (86, 42)), 1.8), sw(cur((56, 19), (66, 17), (76, 16), (84, 16)), 1.1), sw(cur((56, 34), (66, 34), (74, 35), (82, 38)), 1.1), *[light([swell([(44.4 - k * 1.8 + (u - .5) * 13, 20.5 + k * 5.4 + (u - .5) * 7) for u in [i / 10 for i in range(11)]], [1.7] * 11)]) for k in range(4)], sw(cur((26, 88), (31, 70), (36, 58), (40, 48)), 1.2)]
# a door, its two posts in stone sandals
T['door'] = [P(box(4, 6, 96, 90), WHITE, INK, 2), P(box(4, 6, 96, 17)), *[P(Point(13 + i * 10.6, 11.5).buffer(2.5), CREAM) for i in range(8)], P(box(24, 27, 76, 34)), P(box(36, 34, 64, 90)), P(box(26, 34, 36, 82), RED), P(box(64, 34, 74, 82), RED), *[P(Polygon([(x - 8.5, 90), (x - 7, 80.5), (x + 7, 80.5), (x + 8.5, 90)]), CREAM, INK, 1.6) for x in (31, 69)], *[sw([(x, y) for y in range(38, 79, 4)], 1) for x in (31, 69)], *[line([(10, y), (19, y)], .7) for y in (30, 48, 66, 80)], *[line([(81, y), (90, y)], .7) for y in (38, 56, 74)], line([(2, 91), (98, 91)], 2)]
# a drum made from a log, and its stick
dr = Polygon(cur((8, 50), (8, 42), (12, 38), (18, 38)) + cur((18, 38), (40, 35), (60, 35), (82, 38))[1:] + cur((82, 38), (88, 38), (92, 42), (92, 50))[1:] + cur((92, 50), (93, 62), (92, 68), (84, 71))[1:] + cur((84, 71), (60, 75), (40, 75), (16, 71))[1:] + cur((16, 71), (8, 68), (7, 62), (8, 50))[1:]).buffer(0)
T['drum'] = [P(Polygon([(22, 72), (30, 72), (24, 92), (15, 92)])), P(Polygon([(70, 72), (78, 72), (85, 92), (76, 92)])), P(dr), *[sw([(x, 47 + (38 - 47) * 0 + k * 5.5 + 1.4 * math.sin(x * .09 + k)) for x in range(14 + k * 2, 88 - k * 2, 3)], .9) for k in range(4)], light([swell([(x, 43) for x in range(32, 69, 3)], [1.7] * 13), swell([(32, y) for y in (39, 41, 43, 45, 47)], [1.7] * 5), swell([(68, y) for y in (39, 41, 43, 45, 47)], [1.7] * 5)]), P(LineString([(58, 27), (92, 6)]).buffer(1.7)), P(LineString([(53, 30), (58.5, 26.6)]).buffer(4.6), RED), *[line(cur((50 - k * 5, 24 - k), (45 - k * 5, 20 - k), (43 - k * 5, 17 - k * 1.2), (43 - k * 5, 12 - k)), 1.3) for k in range(3)]]
# a notched bone and what scrapes it
rot = lambda x, y, a=math.radians(-32): (50 + (x - 50) * math.cos(a) - (y - 50) * math.sin(a), 56 + (x - 50) * math.sin(a) + (y - 50) * math.cos(a))
bn = unary_union([LineString([(8, 50), (92, 50)]).buffer(5.4), *[Point(x, y).buffer(6.4) for x, y in ((4, 45), (4, 55), (96, 45.4), (96, 54.6))]]).buffer(2).buffer(-2).difference(unary_union([Polygon([(x - 1.5, 43), (x + 1.5, 43), (x + .4, 49.4), (x - .4, 49.4)]) for x in range(20, 82, 5)]))
T['bone'] = [P(Polygon([rot(*c) for c in bn.exterior.coords])), sw([rot(x, 53) for x in range(12, 90, 3)], 1.1), P(LineString([rot(46, 37), rot(64, 2)]).buffer(3.3), RED), sw([rot(48.4 + k * 1.2, 34 - k * 2.35) for k in range(12)], 1), *[line([rot(*c) for c in cur((26 - k * 5, 34 - k * 2), (22 - k * 5, 30 - k * 2), (21 - k * 5, 26 - k * 2), (22 - k * 5, 21 - k * 2))], 1.3) for k in range(3)]]
# a ladder leaning on a roof
L0, L1, D = (20, 95), (58, 7), (13, 5.4); rung = [LineString([(L0[0] + (L1[0] - L0[0]) * u, L0[1] + (L1[1] - L0[1]) * u), (L0[0] + D[0] + (L1[0] - L0[0]) * u, L0[1] - D[1] * 0 + (L1[1] - L0[1]) * u)]).buffer(1.6) for u in [.1 + i * .125 for i in range(7)]]
T['ladder'] = [P(box(58, 33, 97, 95), WHITE, INK, 2), P(box(53, 24, 99, 34)), P(box(74, 58, 88, 95)), P(box(71, 53, 91, 59), RED), *[line([(63, y), (70, y)], .7) for y in (44, 62, 80)], line([(2, 96), (99, 96)], 2), P(unary_union([LineString([L0, L1]).buffer(2.4), LineString([(L0[0] + D[0], L0[1]), (L1[0] + D[0], L1[1])]).buffer(2.4), *rung]), INK, CREAM, 1.2)]
ORDER = ['eye', 'ladder', 'onion', 'needle', 'drum', 'mouth', 'axe', 'hand', 'fire', 'door', 'shirt', 'bone']
g = [f'<path d="M0 0H296V112H0Z" fill="{CREAM}"/>']; CW, CH, K = 296 / 6, 56, .40
for i, k in enumerate(ORDER): c, r = i % 6, i // 6; g.append(f'<g transform="translate({c*CW + (CW-100*K)/2 + 1.6:.2f} {r*CH + 9:.2f}) scale({K})">{"".join(T[k])}</g>')
g += [f'<path d="M{c*CW:.2f} 0V112" stroke="{INK}" stroke-width=".3"/>' for c in range(1, 6)] + [f'<path d="M0 56H296" stroke="{INK}" stroke-width=".3"/>']
open(OUT + '/m15-things.svg', 'w').write(svg(296, 112, g)); print(len(S), 'stars', ORDER)

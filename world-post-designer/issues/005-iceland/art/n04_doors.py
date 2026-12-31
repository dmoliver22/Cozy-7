"""Pages 4 and 5: one street in Marseille, twenty-one shut doors and one open one. One picture, 664 x 172 mm, cut at the fold.
python3 -P art/n04_doors.py images"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engrave import *
from shapely.geometry import Point, Polygon, LineString, box
from shapely.ops import unary_union
OUT = sys.argv[1]; W, H = 664.0, 172.0; rnd = random.Random(1627); BASE = 148.0
o = []
def bez(p, n=22):
    out = []
    for i in range(n + 1):
        t = i / n; q = list(p)
        while len(q) > 1: q = [((1 - t) * a[0] + t * b[0], (1 - t) * a[1] + t * b[1]) for a, b in zip(q, q[1:])]
        out.append(q[0])
    return out
def pathd(g): return ''.join(d(list(r.coords)) for a in (g.geoms if hasattr(g, 'geoms') else [g]) for r in [a.exterior, *a.interiors])
def solid(g, fill=INK, stroke=None, w=0): o.append(f'<path d="{pathd(g)}" fill="{fill}" fill-rule="evenodd"' + (f' stroke="{stroke}" stroke-width="{w}" stroke-linejoin="round"' if stroke else '') + '/>')
def cut(x0, y0, x1, y1, w, n=14, ends=.55, wob=.12):                   # one hand-cut line, thicker in the middle
    ph = rnd.random() * 9; L = math.hypot(x1 - x0, y1 - y0) or 1; nx, ny = -(y1 - y0) / L, (x1 - x0) / L
    return swell([(x0 + (x1 - x0) * i / n + nx * wob * math.sin(i * 1.7 + ph), y0 + (y1 - y0) * i / n + ny * wob * math.sin(i * 1.7 + ph)) for i in range(n + 1)], [w * (ends + (1 - ends) * math.sin(math.pi * i / n)) * (1 + .14 * math.sin(i * 2.3 + ph)) for i in range(n + 1)], .08)
def arch(cx, w, h, rise, y=BASE):                                       # outline of an opening: feet on the ground, an arch on top
    k = [(cx - w / 2, y), (cx - w / 2, y - h + rise)]
    if rise > .1: k += [(cx + w / 2 * math.cos(t), y - h + rise - rise * math.sin(t)) for t in [math.pi - i * math.pi / 24 for i in range(1, 24)]]
    else: k += []
    return Polygon(k + [(cx + w / 2, y - h + rise), (cx + w / 2, y)])
def surround(cx, w, h, rise, t=3.4):                                    # the stones round a door
    c = []; inner, y0 = w / 2 + .9, BASE - h + rise
    for s in (-1, 1):
        y = BASE - .6; n = max(3, round((h - rise) / 7.4)); st = (h - rise) / n
        for i in range(n):
            tt = t + (1.8 if i % 2 else 0)
            c.append(d([(cx + s * inner, y - .35), (cx + s * (inner + tt), y - .35), (cx + s * (inner + tt), y - st + .55), (cx + s * inner, y - st + .55)])); y -= st
    if rise > .1:
        n = 7 if rise > 6 else 5
        for i in range(n):
            a0, a1 = math.pi - (i + .05) * math.pi / n, math.pi - (i + .95) * math.pi / n; tt = t + (1.7 if i == n // 2 else 0)
            f = lambda a, r: (cx + (w / 2 + r) * math.cos(a), y0 - (rise + r) * math.sin(a))
            c.append(d([f(a0 + (a1 - a0) * j / 5, .9) for j in range(6)] + [f(a1 + (a0 - a1) * j / 5, .9 + tt) for j in range(6)]))
    else: c.append(d([(cx - w / 2 - t - 1.6, y0 - .9), (cx + w / 2 + t + 1.6, y0 - .9), (cx + w / 2 + t + 1.6, y0 - 5), (cx - w / 2 - t - 1.6, y0 - 5)]))
    return c
def stone(c, tone):                                                     # stones seen by night: cream, cut down by lines of shadow
    o.append(f'<path d="{"".join(c)}" fill="{CREAM}"/>')
def night(poly, lean, gap, w):                                          # shadow lines over a lit shape
    (x0, y0, x1, y1) = poly.bounds; c = []; k = x0 - (y1 - y0)
    while k < x1 + (y1 - y0):
        l = LineString([(k, y1), (k + (y1 - y0) * lean, y0)]).intersection(poly)
        for g in (getattr(l, 'geoms', [l])):
            if g.length > .8: (a, b), (e, f) = g.coords[0], g.coords[-1]; c.append(cut(a, b, e, f, w, 8, .7, .05))
        k += gap
    o.append(light(c, INK))
def door(cx, w, h, rise, kind, dim):
    st = surround(cx, w, h, rise); stone(st, dim)
    ring = arch(cx, w + 14, h + 7, rise + 5 if rise > .1 else 0).difference(arch(cx, w + .4, h, rise)); night(ring, .55, 1.55, .62 + dim * .42)
    p = arch(cx, w, h, rise); solid(p, INK); c, y0 = [], BASE - h; q = p.buffer(-.9); topy = lambda x: y0 + (rise - rise * math.sqrt(max(0, 1 - ((x - cx) / (w / 2)) ** 2)) if rise > .1 else 0)
    if kind == 'planks':
        n = 6
        for i in range(n):
            x = cx - w / 2 + (i + .5) * w / n
            for e in (-.62, .05, .72): c.append(cut(x + e, BASE - 1.2, x + e, topy(x + e) + 2.2 + rnd.random() * 2, .34 + .16 * rnd.random()))
        for y in (y0 + h * .30, y0 + h * .74): c.append(cut(cx - w / 2 + .8, y, cx + w / 2 - 1.2, y, 1.5, 14, .85))
        for y in (y0 + h * .30, y0 + h * .74):
            for i in range(n): o_ = Point(cx - w / 2 + (i + .5) * w / n, y + 2.6).buffer(.42, 6); c.append(pathd(o_))
    if kind == 'panels':
        for j, (a, b) in enumerate(((.10, .36), (.42, .66), (.72, .96))):
            for s in (0, 1):
                x0, x1 = (cx - w / 2 + 1.5, cx - .8) if s == 0 else (cx + .8, cx + w / 2 - 1.5); ya, yb = max(y0 + h * a, max(topy(x0), topy(x1)) + 1.6), y0 + h * b
                c += [cut(x0, ya, x1, ya, .5, 8, .9), cut(x0, yb, x1, yb, .8, 8, .9), cut(x0, ya, x0, yb, .42, 8, .9), cut(x1, ya, x1, yb, .7, 8, .9)]
                for e in range(1, 6): xx = x0 + (x1 - x0) * e / 6; c.append(cut(xx, ya + 1.2, xx, yb - 1.4, .2 + .06 * e, 8, .5))
    if kind == 'studs':
        for i in range(5):
            for j in range(9):
                x, y = cx + (i - 2) * w / 5.4, BASE - 3 - j * (h - 5) / 9
                if y > topy(x) + 2: c.append(pathd(Point(x, y).buffer(.62, 8)))
        for x in [cx - w / 2 + 1.1 + i * (w - 2.2) / 10 for i in range(11)]: c.append(cut(x, BASE - 1, x, topy(x) + 1.8, .26))
    if kind == 'double':
        c.append(cut(cx, BASE - .8, cx, y0 + 2, .8, 14, .9))
        for s in (-1, 1):
            for i in range(9):
                y = BASE - 3 - i * (h - rise - 4) / 9; x0, x1 = cx + s * 1.2, cx + s * (w / 2 - 1.2); c.append(cut(x0, y, x1, y - 2.8, .46, 8, .6))
                if rise and i == 8: pass
            for e in (.35, .7): c.append(cut(cx + s * e * w / 2, topy(cx + s * e * w / 2) + 1.6, cx + s * e * w / 2, BASE - h + rise - .6, .4, 8, .6))
    if kind == 'grille':
        gx, gy = 3.0, y0 + h * .30
        o_ = box(cx - gx, gy - 3.4, cx + gx, gy + 3.4); c.append(pathd(o_.buffer(.7).difference(o_.buffer(-.1))))
        for e in (-1.6, 0, 1.6): c.append(cut(cx + e, gy - 3.4, cx + e, gy + 3.4, .5, 6, .9))
        for e in (-1.2, 1.2): c.append(cut(cx - gx, gy + e, cx + gx, gy + e, .5, 6, .9))
        for i in range(12):
            x = cx - w / 2 + 1 + i * (w - 2) / 11
            for a, b in ((BASE - 1, gy + 5.2), (gy - 5, topy(x) + 1.6)):
                if a - b > 2: c.append(cut(x, a, x, b, .36))
    hx, hy = cx + (w * .26 if kind != 'double' else 2.8), BASE - h * .47     # the ring he knocked with
    o.append(light(c)); r = Point(hx, hy).buffer(1.9, 12).difference(Point(hx, hy).buffer(1.05, 12)); solid(Point(hx, hy).buffer(2.7, 12), INK); solid(r, CREAM); solid(Point(hx, hy - 1.9).buffer(.95, 8), CREAM)
    if kind in ('panels', 'double', 'studs') and rnd.random() < .7:     # a step
        o.append(light([cut(cx - w / 2 - 5, BASE + 1.1, cx + w / 2 + 5, BASE + 1.1, 1.5, 12, .9)]))
o.append(f'<rect width="{W}" height="{H}" fill="{INK}"/>')
# ---------- the wall: a few courses of stone, hardly seen
c = []
for j in range(9):
    y = 78 + j * 7.6; x = -20 + rnd.random() * 18
    while x < W:
        L = rnd.uniform(5, 15)
        if rnd.random() < .27 and not (332 < x < 578 and y < 90):      # nothing behind the words of page 5
            g = cut(x, y, x + L, y + rnd.uniform(-.2, .2), .26 + .16 * rnd.random(), 8, .3)
            if not (y < 84 and (x < 200 or 332 < x < 520)): c.append(g)      # none under the headlines
        x += L + rnd.uniform(3, 12)
o.append(f'<g>{light(c)}</g>')
# ---------- the doors
KIND = ['planks', 'panels', 'studs', 'grille', 'double', 'planks', 'studs', 'panels', 'grille', 'planks', 'double', 'panels', 'studs', 'planks', 'grille', 'panels', 'double', 'studs', 'planks', 'panels', 'grille']
N = 21; X0, X1 = 25.0, 566.0; pitch = (X1 - X0) / (N - 1); shut = []
for i in range(N):
    cx = X0 + i * pitch + (0 if i in (0, N - 1) else rnd.uniform(-.8, .8)); w = rnd.uniform(14.2, 16.6) + (1.4 if KIND[i] == 'double' else 0); h = rnd.uniform(37, 50); rise = [w / 2, 0, 3.4][(i * 2 + i // 4) % 3]
    if abs(cx - 332) < 13: cx = 332 - 13.5 if cx < 332 else 332 + 13.5                    # nobody's door in the fold
    shut.append((cx, w, h)); g = arch(cx, w + 15, h + 8, rise + 5 if rise else 0); solid(g, INK); door(cx, w, h, rise, KIND[i], .2 + .5 * (1 - i / N))
# ---------- the street: cobbles
c = []
for j, y in enumerate((151.5, 154.4, 157.8, 161.8, 166.6)):
    x = -8 + (j % 2) * 4; L = 6.4 + j * 1.5
    while x < W + 5:
        near = max(0, 1 - abs(x - 612) / 60); q = L * rnd.uniform(.8, 1.15); r = 1.1 + j * .28
        if rnd.random() < .62 + .38 * near: c.append(swell(bez([(x + .5, y + r * .6), (x + q * .2, y - r), (x + q * .8, y - r), (x + q - .5, y + r * .6)], 10), [(.30 + .16 * j * .5 + .35 * near) * math.sin(math.pi * (i + .5) / 11) for i in range(11)], .06))
        x += q
o.append(light(c))
# ---------- the open door
cx, w, h = 616.0, 27.0, 62.0; rise = 9.5
solid(arch(cx, w + 19, h + 11, rise + 6), INK); stone(surround(cx, w, h, rise, 4.6), 0)
beam = Polygon([(cx - w / 2, BASE), (cx + w / 2, BASE), (cx + w / 2 + 6, H + 1), (cx - w / 2 - 62, H + 1)]); solid(beam, CREAM)
c = []
for j, y in enumerate((151.6, 155.2, 159.6, 164.8, 170.6)):              # cobbles again, now lit, so their joints are dark
    x = 520 + (j % 2) * 5; L = 8 + j * 2.0
    while x < 650:
        q = L * rnd.uniform(.85, 1.1); pts = bez([(x, y + 2), (x + q * .15, y - 1.4), (x + q * .85, y - 1.4), (x + q, y + 2)], 10)
        if beam.buffer(-1).contains(LineString(pts)): c.append(swell(pts, [.55 * math.sin(math.pi * (i + .6) / 11.2) for i in range(11)], .06))
        x += q
o.append(light(c, INK)); solid(arch(cx, w, h, rise), CREAM)
leaf = Polygon([(cx + w / 2, BASE), (cx + w / 2, BASE - h + rise), (cx + w / 2 - 2.0, BASE - h + 5.0), (cx + w / 2 - 6.6, BASE - h + 6.6), (cx + w / 2 - 6.6, BASE + 0)]); solid(leaf, INK)     # the leaf, folded back into the room
o.append(light([cut(cx + w / 2 - e, BASE - 2, cx + w / 2 - e, BASE - h + 10, .3) for e in (1.4, 2.9, 4.4)]))
# ---------- she
s = lambda pts: [(cx - 1.5 + x, BASE - y) for x, y in pts]
skirt = Polygon(s(bez([(-3.2, 27), (-4.6, 18), (-8.4, 8), (-9.4, .2)], 14) + [(7.6, .2)] + bez([(7.6, .2), (7.0, 9), (4.6, 18), (3.4, 27)], 14)))
bodice = Polygon(s(bez([(-3.2, 26.4), (-3.9, 31), (-4.8, 35), (-2.2, 37.4)], 10) + bez([(2.0, 37.6), (5.0, 35.6), (4.4, 31), (3.5, 26.4)], 10)))
arm = LineString(s(bez([(-3.6, 35.0), (-7.0, 30.4), (-8.6, 29.4), (-15.2, 33.4)], 16))).buffer(1.35).union(LineString(s([(-14.8, 33.2), (-17.2, 35.0)])).buffer(.85)).union(LineString(s([(-14.6, 33.2), (-17.6, 33.4)])).buffer(.7))
arm2 = LineString(s(bez([(3.8, 35.0), (6.6, 30), (6.0, 26), (3.0, 23.6)], 16))).buffer(1.35)
head = Polygon(s(bez([(-2.0, 37), (-3.6, 41.6), (-2.4, 46.4), (.6, 46.4)], 12) + bez([(.6, 46.4), (4.2, 46), (4.0, 40.6), (3.0, 36.6)], 12)))
she = unary_union([skirt, bodice, arm, arm2, head]).buffer(.25); solid(she, INK)
apron = [swell(s(bez([(-1.8 + e, 26), (-2.4 + e * 1.3, 18), (-3.6 + e * 1.8, 9), (-4 + e * 2.1, 2)], 14)), [.5 * math.sin(math.pi * (i + .5) / 15) for i in range(15)], .07) for e in (0, 1.5, 3.0, 4.4)]
o.append(light(apron)); o.append(light([swell(s(bez([(-2.9, 38.8), (-2.2, 42.8), (.0, 44.6), (2.6, 44.2)], 14)), [.55 * math.sin(math.pi * (i + .5) / 15) for i in range(15)], .07), swell(s(bez([(-4.0, 27.2), (-1, 26.6), (2, 26.6), (4.0, 27.2)], 10)), [.5] * 11, .05)]))
# ---------- he: small, bareheaded, in the coat he has worn for sixteen weeks
m = lambda pts: [(585.5 + x, 166.0 - y) for x, y in pts]
coat = Polygon(m(bez([(-2.8, 34), (-6.4, 27), (-6.6, 16), (-8.2, 5.6)], 14) + [(-6.4, 6.6), (-4.8, 4.8), (-2.6, 6.4), (-.4, 4.6), (1.8, 6.4), (3.8, 5.0), (5.4, 6.4)] + bez([(5.4, 6.4), (4.4, 16), (4.6, 26), (3.0, 34.4)], 14)))
legs = unary_union([LineString(m([(-3.6, 7), (-4.0, 1.0), (-1.2, .5)])).buffer(1.15), LineString(m([(1.8, 7), (2.4, 1.0), (5.0, .5)])).buffer(1.15)])
hd = Point(m([(1.6, 38.6)])[0]).buffer(3.0, 16).union(Polygon(m([(2.6, 38), (5.4, 35.8), (6.0, 31.8), (3.4, 32.4), (.4, 35)])).buffer(.4))
armh = LineString(m(bez([(1.2, 32.0), (3.6, 25.6), (6.0, 25), (8.8, 28.2)], 14))).buffer(1.5)
staff = LineString(m([(9.4, 34), (10.8, .2)])).buffer(.62)
he = unary_union([coat, legs, hd, armh, staff]); solid(he.buffer(.95), CREAM); solid(he, INK)
folds = [swell(m(bez(p, 16)), [k * math.sin(math.pi * (i + .5) / 17) for i in range(17)], .07) for p, k in (([(-3.4, 31), (-4.6, 24), (-4.4, 15), (-5.6, 8)], .75), ([(-1.6, 30), (-2.4, 22), (-1.8, 14), (-2.6, 8.4)], .6), ([(.6, 24), (.2, 18), (.8, 13), (.4, 8.6)], .55), ([(2.6, 23), (2.8, 17), (2.8, 12), (3.2, 8.4)], .5), ([(-3.0, 21), (0, 20), (2.4, 20.2), (4.2, 21)], .6))]
o.append(light(folds)); o.append(light([swell(m(bez([(-.9, 38), (-.8, 40.6), (1.4, 41.4), (3.6, 40.4)], 12)), [.5 * math.sin(math.pi * (i + .5) / 13) for i in range(13)], .06), swell(m(bez([(3.2, 36.4), (4.6, 35.2), (5.2, 33.8), (5.0, 32.6)], 10)), [.42 * math.sin(math.pi * (i + .5) / 11) for i in range(11)], .06)]))
sh = Polygon(m([(-3, .4), (4, .4), (-9, -6.2), (-22, -6.2)])); solid(sh, INK)
body = ''.join(o)
for n, x0 in (('n04-left', 10), ('n05-right', 332)): open(f'{OUT}/{n}.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x0} 0 322 {H:g}">{body}</svg>')
open(f'{OUT}/../art/n04_whole.svg', 'w').write(svg(664, 172, o)); print('doors shut', len(shut), 'size', len(body) // 1024, 'KB')

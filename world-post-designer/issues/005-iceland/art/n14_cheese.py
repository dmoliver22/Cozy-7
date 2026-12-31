"""Page 14: the slices of a stolen cheese laid back into the mould it was pressed in; the last one, the knife and the belt lie beside it. 312 x 200 mm, on a dark table.
python3 -P art/n14_cheese.py images"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engrave import *
from shapely.geometry import Point, Polygon, LineString, box
from shapely.affinity import rotate, translate
from shapely.ops import unary_union
OUT = sys.argv[1]; W, H = 312.0, 200.0; rnd = random.Random(1280); o = []
def mix(k): return '#%02x%02x%02x' % tuple(round(a + (b - a) * k) for a, b in zip((0x14, 0x12, 0x11), (0xfa, 0xf4, 0xe6)))
def bez(p, n=22):
    out = []
    for i in range(n + 1):
        t = i / n; q = list(p)
        while len(q) > 1: q = [((1 - t) * a[0] + t * b[0], (1 - t) * a[1] + t * b[1]) for a, b in zip(q, q[1:])]
        out.append(q[0])
    return out
def pathd(g): return ''.join(d(list(r.coords)) for a in (g.geoms if hasattr(g, 'geoms') else [g]) if hasattr(a, 'exterior') for r in [a.exterior, *a.interiors])
def solid(g, fill=INK, stroke=None, w=0, extra=''): o.append(f'<path d="{pathd(g)}" fill="{fill}" fill-rule="evenodd"' + (f' stroke="{stroke}" stroke-width="{w}" stroke-linejoin="round"' if stroke else '') + f' {extra}/>')
def sw(pts, w, wob=.12):
    n = len(pts); ph = rnd.random() * 9; return swell(pts, [w * math.sin(math.pi * (i + .5) / n) ** .7 * (1 + wob * math.sin(i * 1.9 + ph)) for i in range(n)], .07)
# ---------- the table: four planks, lit from the upper left
o.append(f'<rect width="{W}" height="{H}" fill="{INK}"/>')
c = []
for k, y0 in enumerate((0, 52, 101, 151)):
    y1 = (52, 101, 151, 200)[k]
    for j in range(9):
        y = y0 + 3 + (y1 - y0 - 6) * j / 8 + rnd.uniform(-1, 1); x = rnd.uniform(-20, 40)
        while x < W:
            L = rnd.uniform(40, 130); ph = rnd.random() * 6; pts = [(x + L * i / 30, y + .9 * math.sin(i * .22 + ph)) for i in range(31) if 2 < x + L * i / 30 < W - 2]
            if len(pts) > 6: c.append(sw(pts, rnd.uniform(.16, .34)))
            x += L + rnd.uniform(10, 60)
o.append(light(c, mix(.30)))
for y in (52, 101, 151): o.append(line([(0, y), (W, y)], .9, '#000000')); o.append(line([(0, y + .8), (W, y + .8)], .25, mix(.36)))
# ---------- the mould
CX, CY, R = 104.0, 100.0, 78.0; C = Point(CX, CY)
solid(translate(C.buffer(R + 13.5, 96), 3.2, 4.2), '#000000')
ring = C.buffer(R + 13, 96); solid(ring, mix(.62)); N = 34; c = []
for i in range(N):
    a = 2 * math.pi * (i + .3 * rnd.random()) / N; u = (math.cos(a), math.sin(a))
    o.append(line([(CX + u[0] * (R + .4), CY + u[1] * (R + .4)), (CX + u[0] * (R + 13), CY + u[1] * (R + 13))], .55, INK))
    for j in range(1, 7):
        b = a + 2 * math.pi / N * j / 7; v = (math.cos(b), math.sin(b)); r0, r1 = R + rnd.uniform(.8, 3), R + rnd.uniform(9, 12.6)
        c.append(sw([(CX + v[0] * (r0 + (r1 - r0) * t / 9), CY + v[1] * (r0 + (r1 - r0) * t / 9)) for t in range(10)], rnd.uniform(.12, .5)))
o.append(light(c, INK))
for r, w, col in ((R + 13, 1.1, INK), (R + 10.6, .5, INK), (R + .6, 2.4, INK)): solid(C.buffer(r, 96), 'none', col, w)
c = []                                                                  # the hoop round the staves, lit from the upper left
for r in (R + 11.2, R + 11.9): c.append(swell([(CX + math.cos(t) * r, CY + math.sin(t) * r) for t in [math.radians(150 + i * 1.5) for i in range(101)]], [.55 * math.sin(math.pi * (i + .5) / 101) for i in range(101)], .06))
o.append(light(c, CREAM))
# ---------- its floor, with the holes the whey ran out of
floor = C.buffer(R - .6, 96); solid(floor, mix(.16))
for q in range(-7, 8):
    for p in range(-7, 8):
        x, y = CX + p * 11 + (q % 2) * 5.5, CY + q * 10
        if math.hypot(x - CX, y - CY) < R - 5: solid(Point(x, y).buffer(1.5, 12), '#000000')
# ---------- the cheese: eight slices, cut by hand and so of unequal size; the seventh is still outside
cuts = [-128, -84, -47, 2, 41, 88, 131, 178]; mid = (CX + 2.5, CY - 1.5)
def slice_(a, b, r):
    p = [mid] + [(CX + math.cos(math.radians(t)) * r, CY + math.sin(math.radians(t)) * r) for t in [a + (b - a) * i / 30 for i in range(31)]]
    g = Polygon(p).buffer(0).buffer(-1.0, join_style=1).buffer(.55, join_style=1); e = [(x + rnd.uniform(-.16, .16), y + rnd.uniform(-.16, .16)) for x, y in g.exterior.segmentize(2.2).coords[:-1]]
    return Polygon(e).buffer(0)
def cheese(g, thick):
    """One slice: its shadow, its cut sides, its pale top with pits and the weave of the cloth it was pressed in."""
    solid(translate(g, thick * .75, thick * 1.0), '#000000')
    side = unary_union([translate(g, thick * .34 * t / 5, thick * .55 * t / 5) for t in range(6)]); solid(side, mix(.70), INK, .5)
    solid(g, CREAM, INK, .45); x0, y0, x1, y1 = g.bounds; inn = g.buffer(-1.6); c = []
    for k in range(int((x1 - x0 + y1 - y0) / 2.1)):                      # cloth marks, faint
        s = LineString([(x0 + k * 2.1, y0 - 2), (x0 + k * 2.1 - (y1 - y0) - 4, y1 + 2)]).intersection(inn)
        for part in getattr(s, 'geoms', [s]):
            if part.length < 7: continue
            t0 = rnd.uniform(0, .5); q = [part.interpolate(part.length * (t0 + min(.5, 14 / part.length) * i / 9)) for i in range(10)]
            c.append(sw([(z.x, z.y) for z in q], .17))
    o.append(light(c, mix(.55)))
    for _ in range(int(g.area / 30)):                                    # pits
        x, y = rnd.uniform(x0, x1), rnd.uniform(y0, y1); z = Point(x, y).buffer(rnd.choice((.28, .35, .45, .7, 1.0)), 7); z = Polygon([(x + (px - x) * rnd.uniform(.8, 1.35), y + (py - y) * rnd.uniform(.6, 1.1)) for px, py in z.exterior.coords[:-1]]).buffer(0)
        if inn.contains(z): solid(z, mix(.42)); 
    e = [(x, y) for x, y in g.buffer(-.5).exterior.segmentize(1).coords]; o.append(light([swell(e[i:i + 40], [.35 * math.sin(math.pi * (j + .5) / 40) for j in range(len(e[i:i + 40]))], .06) for i in range(0, len(e) - 20, 47)], mix(.62)))
OUTER = 5
for i in range(8):
    if i != OUTER: cheese(slice_(cuts[i], cuts[i + 1] if i < 7 else cuts[0] + 360, R - 1.8), 2.0)
last = slice_(cuts[OUTER], cuts[OUTER + 1], R - 1.8); cc = last.centroid
gone = translate(rotate(last, -62, origin=cc), 232 - cc.x, 62 - cc.y); cheese(gone, 6.0)
# ---------- the slave's knife, lying across his belt
belt = LineString(bez([(206, 166), (232, 128), (262, 190), (306, 143)], 60)); bb = belt.buffer(4.1, cap_style=2)
solid(translate(bb, 1.4, 2.0), '#000000'); solid(bb, mix(.40), INK, .5)
for s in (3.1, -3.1):
    q = belt.parallel_offset(abs(s), 'left' if s > 0 else 'right'); o.append(f'<path d="{d(list(q.coords), False)}" fill="none" stroke="{CREAM}" stroke-width=".38" stroke-dasharray="1.7 1.3"/>')
for t in (.80, .85, .90, .95): z = belt.interpolate(t, normalized=True); solid(z.buffer(.75), '#000000')
b0 = belt.interpolate(0); buckle = rotate(box(b0.x - 7.4, b0.y - 6.6, b0.x + 4, b0.y + 6.6).buffer(1.2), -58, origin=(b0.x, b0.y)); inner = rotate(box(b0.x - 5.0, b0.y - 4.6, b0.x + 1.6, b0.y + 4.6), -58, origin=(b0.x, b0.y))
solid(translate(buckle.difference(inner), 1, 1.4), '#000000'); solid(buckle.difference(inner), mix(.82), INK, .45); tong = rotate(box(b0.x - 7.6, b0.y - .7, b0.x + 3, b0.y + .7), -58, origin=(b0.x, b0.y)); solid(tong, mix(.82), INK, .35)
def knife(pts): return [(p[0], p[1]) for p in pts]
K = (258, 146); A = 14
blade = Polygon([(-52, -3.4), (0, -4.4), (0, 4.6), (-30, 4.4)] + bez([(-30, 4.4), (-42, 4.0), (-49, .8), (-52, -3.4)], 14)); grip = Polygon(bez([(0, -4.6), (14, -6.2), (26, -2.8), (40, -5.4)], 18) + bez([(40, -5.4), (43.5, 0), (41, 5.6), (40, 5.4)], 10) + bez([(40, 5.4), (26, 4.4), (14, 6.0), (0, 4.8)], 18))
place = lambda g: translate(rotate(g, A, origin=(0, 0)), *K)
for g in (blade, grip): solid(translate(place(g), 1.6, 2.4), '#000000')
solid(place(blade), CREAM, INK, .45); solid(place(grip), mix(.55), INK, .55)
c = [sw([(-50 + 48 * i / 20, -1.4 + .1 * math.sin(i)) for i in range(21)], .7), sw([(-40 + 38 * i / 20, 3.0) for i in range(21)], .35)]
c += [sw([(2 + 36 * i / 24, y + .7 * math.sin(i * .35 + y)) for i in range(25)], w) for y, w in ((-3.4, .5), (-1.5, .35), (.4, .6), (2.3, .4), (3.9, .5))]
o.append(f'<g transform="translate({K[0]} {K[1]}) rotate({A})">{light(c, INK)}</g>')
for x in (3.0, 5.0): solid(place(LineString([(x, -5.0), (x, 5.0)]).buffer(.45)), INK)
open(f'{OUT}/n14-cheese.svg', 'w').write(svg(W, H, o).replace('viewBox="0 0 312.0 200.0"', 'viewBox="0 5 312 190"')); print(os.path.getsize(f'{OUT}/n14-cheese.svg'))

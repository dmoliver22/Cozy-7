"""Page 14: the stolen cheese put together again in the mould it was pressed in; a hand in a red sleeve brings the last slice; the slave's knife and belt lie in front. 312 x 190 mm.
Seen from the front and a little above: a point (x, y, z) of the table falls at (CX + x, CY + K * y - z).   python3 -P art/n14_cheese.py images"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engrave import *
from shapely.geometry import Point, Polygon, LineString, box
from shapely.affinity import rotate, translate, scale
from shapely.ops import unary_union
OUT = sys.argv[1]; W, H = 312.0, 190.0; rnd = random.Random(1280); o = []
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
CX, CY, K, R, RI, RO = 97.0, 128.0, .55, 79.0, 83.0, 88.0; Z0, Z1, ZM = 4.0, 58.0, 25.0      # the cheese stands from Z0 to Z1, the mould's wall is ZM high
P = lambda x, y, z: (CX + x, CY + K * y - z)
C = lambda a, r, z: P(r * math.cos(math.radians(a)), r * math.sin(math.radians(a)), z)
arc = lambda a, b, r, z, n=40: [C(a + (b - a) * i / n, r, z) for i in range(n + 1)]
# ---------- the table
o.append(f'<rect width="{W}" height="{H}" fill="{INK}"/>')
c = []
for j in range(30):
    y = 62 + 126 * (j / 29) ** 1.25; x = rnd.uniform(-20, 40)
    while x < W:
        L = rnd.uniform(40, 130); ph = rnd.random() * 6; pts = [(x + L * i / 30, y + .7 * math.sin(i * .22 + ph)) for i in range(31) if 1 < x + L * i / 30 < W - 1]
        if len(pts) > 6: c.append(sw(pts, .10 + .22 * j / 29))
        x += L + rnd.uniform(10, 60)
o.append(light(c, mix(.32)))
for y in (92, 133, 181): o.append(line([(0, y), (W, y)], .9, '#000000')); o.append(line([(0, y + .8), (W, y + .8)], .25, mix(.36)))
# ---------- the mould: its shadow, its inside
body = Polygon(arc(0, 180, RO, 0) + arc(180, 360, RO, ZM)); solid(scale(translate(Polygon(arc(0, 360, RO, 0, 90)), 9, 3), 1.02, 1.0), '#000000'); solid(body, mix(.50)); solid(Polygon(arc(0, 360, RO, ZM, 90)), mix(.62), INK, .5); solid(Polygon(arc(0, 360, RI, ZM, 90)), '#000000')
# ---------- the cheese
def pits(g, n, col=.42, flat=.5):
    x0, y0, x1, y1 = g.bounds; inn = g.buffer(-1.4)
    for _ in range(n):
        x, y = rnd.uniform(x0, x1), rnd.uniform(y0, y1); r = rnd.choice((.35, .5, .6, .9, 1.4)); z = Polygon([(x + r * math.cos(t) * rnd.uniform(.85, 1.25), y + r * flat * math.sin(t) * rnd.uniform(.8, 1.2)) for t in [i * .45 for i in range(14)]]).buffer(0)
        if inn.contains(z): solid(z, mix(col))
def hatch(g, step, w, col, dx=0.0, a=.0, b=1.0):
    """Upright strokes in a side face, from the fraction a of its height to b, thinning away."""
    x0, y0, x1, y1 = g.bounds; c = []
    for i in range(int((x1 - x0) / step)):
        x = x0 + (i + rnd.uniform(.2, .8)) * step; s = LineString([(x, y0 - 1), (x + dx, y1 + 1)]).intersection(g.buffer(-.5))
        if s.is_empty or s.geom_type != 'LineString' or s.length < 5: continue
        t0, t1 = a + rnd.uniform(0, .15), b - rnd.uniform(0, .2); q = [s.interpolate(s.length * (t0 + (t1 - t0) * k / 14)) for k in range(15)]; c.append(sw([(z.x, z.y) for z in q], w))
    o.append(light(c, col))
def top(a0, a1, r, shift=(0, 0), apex=.8):
    m = math.radians((a0 + a1) / 2); p = [P(apex * math.cos(m) * 1.4, apex * math.sin(m) * 1.4, Z1)] + arc(a0 + .5, a1 - .5, r, Z1, 30)
    g = Polygon([(x + rnd.uniform(-.12, .12), y + rnd.uniform(-.12, .12)) for x, y in p]).buffer(0).buffer(-.7, join_style=1).buffer(.5, join_style=1); g = translate(g, *shift)
    solid(g, CREAM, INK, .45); x0, y0, x1, y1 = g.bounds; c = []
    for k in range(int((x1 - x0 + 2 * (y1 - y0)) / 2.4)):
        s = LineString([(x0 + k * 2.4, y0 - 1), (x0 + k * 2.4 - 2 * (y1 - y0) - 4, y1 + 1)]).intersection(g.buffer(-1.5))
        for part in getattr(s, 'geoms', [s]):
            if part.length < 8: continue
            t0 = rnd.uniform(0, .5); q = [part.interpolate(part.length * (t0 + min(.5, 13 / part.length) * i / 9)) for i in range(10)]; c.append(sw([(z.x, z.y) for z in q], .17))
    o.append(light(c, mix(.58))); pits(g, int(g.area / 26))
def rind(a0, a1, r, zlow, shift=(0, 0), tone=.80):
    g = translate(Polygon(arc(a0 + .5, a1 - .5, r, Z1 - .5, 30) + arc(a1 - .5, a0 + .5, r, zlow, 30)), *shift); solid(g, mix(tone), INK, .45); hatch(g, 1.5, .34, mix(tone - .34), 0, .02, .72); pits(g, int(g.area / 60), .40, 1.0)
    e = translate(LineString(arc(a0 + 1, a1 - 1, r, Z1 - 2.2, 30)), *shift); o.append(light([sw(list(e.coords), .8)], CREAM)); return g
def cut(a, zlow, shift=(0, 0), tone=.86, sh=.4, r=R):
    """A cut side of the cheese, from the middle to the rim: smooth, with the holes the knife went through."""
    g = translate(Polygon([P(0, 0, Z1), C(a, r, Z1), C(a, r, zlow), P(0, 0, zlow)]), *shift); solid(g, mix(tone), INK, .45); hatch(g, 1.9, .30, mix(tone - sh), 0, .0, .55)
    x0, y0, x1, y1 = g.bounds; inn = g.buffer(-1.5)
    for _ in range(int(g.area / 34)):
        x, y = rnd.uniform(x0, x1), rnd.uniform(y0, y1); q = rnd.choice((.6, .8, 1.1, 1.6, 2.2)); z = Polygon([(x + q * .8 * math.cos(t) * rnd.uniform(.85, 1.2), y + q * math.sin(t) * rnd.uniform(.85, 1.2)) for t in [i * .4 for i in range(16)]]).buffer(0)
        if inn.contains(z): solid(z, mix(.26)); solid(translate(z, -.25, .35).intersection(z).buffer(-.12), mix(.42))
    return g
A0, A1 = 52.0, 100.0; cuts = [100, 141, 190, 228, 269, 318, 359, 412]                # the place of the last slice is open, to the front
floor = Polygon(arc(0, 360, RI, Z0, 90)); solid(floor.intersection(box(CX - 40, 120, CX + 80, H)), mix(.14))
for q in range(1, 9):
    for p in range(-4, 9):
        x, y = p * 9.0 + (q % 2) * 4.5, q * 9.0
        if math.hypot(x, y) < R - 2: solid(scale(Point(P(x, y, Z0)).buffer(1.7, 12), 1, K), '#000000')
cut(A1, Z0, tone=.52, sh=.30); cut(A0, Z0, tone=.90, sh=.36)
for a, b in zip(cuts, cuts[1:]):
    r = R + rnd.uniform(-.8, .5)
    for u, v in ((max(a, 100), min(b, 180)), (max(a, 360), min(b, 412))):
        if v - u > 2: rind(u if u < 360 else u - 360, v if v <= 360 else v - 360, r, Z0, tone=.80 if u < 360 else .66)
    top(a, b, r)
# ---------- the mould's front: staves, two withies, the rim
front = Polygon(arc(0, 180, RO, 0, 60) + arc(180, 0, RO, ZM, 60)); solid(front, mix(.56), INK, .6)
N = 26; c = []; g_ = []
for i in range(N + 1):
    a = 180 * i / N + rnd.uniform(-1.2, 1.2); g_.append(line([C(a, RO, 0), C(a, RO, ZM)], .55, INK))
    for j in range(1, 8):
        b = a + 180 / N * j / 8; z0, z1 = rnd.uniform(1, 8), rnd.uniform(15, 24); c.append(sw([C(b, RO, z0 + (z1 - z0) * t / 11) for t in range(12)], rnd.uniform(.12, .42) * (1.7 if b < 60 else 1)))
o.append(light(c, INK)); o += g_
for z in (5.5, 17.5):
    solid(Polygon(arc(-1, 181, RO + .6, z, 60) + arc(181, -1, RO + .6, z + 4.2, 60)), mix(.20), INK, .4); o.append(light([swell(arc(100, 176, RO + .6, z + 3.1, 40), [.7 * math.sin(math.pi * (i + .5) / 41) for i in range(41)], .06), swell(arc(30, 90, RO + .6, z + 3.1, 40), [.35 * math.sin(math.pi * (i + .5) / 41) for i in range(41)], .06)], CREAM))
    for a in range(6, 180, 9): o.append(line([C(a, RO + .6, z + .4), C(a + 3, RO + .6, z + 3.8)], .3, mix(.5)))
rim = Polygon(arc(-4, 184, RO, ZM, 60) + arc(184, -4, RI, ZM, 60)); solid(rim, mix(.84), INK, .45)
for i in range(N + 1): a = 180 * i / N; o.append(line([C(a, RO, ZM), C(a, RI, ZM)], .4, INK))
def limb(p, r, n=26):
    b = bez(p, n); return unary_union([LineString([b[i], b[i + 1]]).buffer(r[0] + (r[1] - r[0]) * i / n) for i in range(n)]).buffer(.6).buffer(-.6)
SX, SY = 86.0, -40.0; SA0, SA1 = 14.0, 62.0                                             # the slice in the hand: how far it is lifted, how it is turned
FL = CREAM
def shade(g, dirs, step, w, col=INK, lo=0.0, hi=1.0):
    x0, y0, x1, y1 = g.bounds; L = 200; ux, uy = math.cos(math.radians(dirs)), math.sin(math.radians(dirs)); m = g.centroid; c = []
    for i in range(-60, 61):
        px, py = m.x - uy * i * step, m.y + ux * i * step; s = LineString([(px - ux * L, py - uy * L), (px + ux * L, py + uy * L)]).intersection(g.buffer(-.35))
        for part in getattr(s, 'geoms', [s]):
            if part.length < 1.2: continue
            q = [part.interpolate(part.length * (lo + (hi - lo) * k / 12)) for k in range(13)]; c.append(sw([(z.x, z.y) for z in q], w))
    o.append(light(c, col))
# ---------- the slice
sh = (SX, SY); cut(SA1, Z0, sh, tone=.93, sh=.36); rind(SA0, SA1, R, Z0, sh, tone=.74); top(SA0, SA1, R, sh)
# ---------- the hand: a left hand seen from the back, four fingers over the rind, the thumb on top
back = Polygon(bez([(312, 70), (298, 69), (283, 57), (266, 64)], 20) + bez([(266, 64), (260, 80), (261, 96), (267, 113)], 20) + bez([(267, 113), (283, 118), (296, 104), (312, 103)], 20)).buffer(1.5)
thumb = limb([(287, 70), (279, 48), (262, 42), (240, 50)], (8.6, 5.6)); FG = [([(270, 108.5), (258, 108.5), (248, 111), (238, 116)], (6.4, 4.9)), ([(273, 98), (257, 96), (243, 99), (226, 106.5)], (7.4, 5.6)), ([(273, 86), (257, 82.5), (241, 85.5), (221, 94)], (7.8, 5.9)), ([(272, 74), (257, 69.5), (243, 72), (226, 80.5)], (7.6, 5.7))]
fs = [limb(p, r) for p, r in FG]; whole = unary_union([back, thumb, *fs]); solid(translate(whole, -1.6, 3.4).intersection(translate(Polygon(arc(SA0 + .5, SA1 - .5, R, Z1 - .5, 30) + arc(SA1 - .5, SA0 + .5, R, Z0, 30)), SX, SY)), mix(.22))
arm = unary_union([back, thumb]).buffer(1.5).buffer(-1.5); solid(arm, FL, INK, .8)
def under(p, r, t, n0, n1, sides=1):
    """The shaded lower edge of a finger: thin where it leaves the hand, full at the tip."""
    q = bez(p, 100); lo_, hi_ = [], []
    for n in range(n0, 101):
        a, b = q[max(0, n - 1)], q[min(100, n + 1)]; dx, dy = b[0] - a[0], b[1] - a[1]; m = math.hypot(dx, dy) or 1; nx, ny = dy / m, -dx / m; nx, ny = (nx, ny) if ny > 0 else (-nx, -ny)
        rr = r[0] + (r[1] - r[0]) * n / 100 - .3; k = min(1, (n - n0) / (n1 - n0), (100.5 - n) / 24); lo_.append((q[n][0] + nx * rr, q[n][1] + ny * rr)); hi_.append((q[n][0] + nx * (rr - t * k), q[n][1] + ny * (rr - t * k)))
    g = Polygon(lo_ + hi_[::-1]).buffer(0); solid(g, mix(.62)); shade(g, 62, 1.2, .45)
def contour(p, r, n0, w=.95):
    """The line round a finger, from the hand round the tip and back, thinning to nothing at both ends."""
    q = bez(p, 100); a, b = [], []
    for n in range(n0, 101):
        u, v = q[max(0, n - 1)], q[min(100, n + 1)]; dx, dy = v[0] - u[0], v[1] - u[1]; m = math.hypot(dx, dy) or 1; nx, ny = dy / m, -dx / m; rr = r[0] + (r[1] - r[0]) * n / 100
        a.append((q[n][0] + nx * rr, q[n][1] + ny * rr)); b.append((q[n][0] - nx * rr, q[n][1] - ny * rr))
    u = math.atan2(a[-1][1] - q[100][1], a[-1][0] - q[100][0]); sg = -1 if math.cos(u - math.pi / 2) * (q[100][0] - q[98][0]) + math.sin(u - math.pi / 2) * (q[100][1] - q[98][1]) > 0 else 1
    tip = [(q[100][0] + r[1] * math.cos(u + sg * math.pi * t / 20), q[100][1] + r[1] * math.sin(u + sg * math.pi * t / 20)) for t in range(1, 20)]; line_ = a + tip + b[::-1]; N_ = len(line_)
    o.append(light([swell(line_, [w * min(1, k / 26, (N_ - 1 - k) / 26) for k in range(N_)], .05)], INK))
under([(287, 70), (279, 48), (262, 42), (240, 50)], (8.6, 5.6), 3.2, 30, 60)
lb = Polygon(bez([(262, 113.6), (281, 122), (296, 107), (312, 105)], 24) + bez([(312, 101.5), (296, 101), (281, 114), (262, 113.6)], 24)).buffer(0).intersection(arm.buffer(-.4)); solid(lb, mix(.62)); shade(lb, 62, 1.4, .55)
for (p, r), f in zip(FG, fs): solid(f.buffer(-.1), FL); under(p, r, 2.8, 22, 55); contour(p, r, 9)
c = []
for (p, r), k in zip(FG, (0, 1, 2, 3)):
    q = bez(p, 100); up = lambda n: (q[n][1] - q[n + 1][1], q[n + 1][0] - q[n][0])
    for n, L in ((46, .62), (49, .62), (74, .5), (76, .45)):                               # creases over the two joints
        nx, ny = up(n); m = math.hypot(nx, ny); c.append(sw([(q[n][0] + nx / m * r[0] * L * t - .9 * (1 - t * t), q[n][1] + ny / m * r[0] * L * t) for t in [(-1 + 2 * i / 12) for i in range(13)]], .42))
    x, y = q[3]; c.append(sw(bez([(x - 3.5, y - 4.4), (x + 1.5, y - 4.6), (x + 3.4, y - 1.5), (x + 3.0, y + 2.2)], 16), .7)); c.append(sw(bez([(x + 5, y - .4), (x + 11, y - .6), (x + 16, y - 1.6), (x + 21, y - 3.2)], 16), .5))      # the knuckle and its sinew
c.append(sw(bez([(268, 60), (274, 62), (279, 66), (283, 72)], 18), .8))
for x, y, a in ((262, 47.4, 84), (264.6, 47.8, 80), (277, 53.6, 48), (279, 55.6, 46)):
    ux, uy = math.cos(math.radians(a)), math.sin(math.radians(a)); c.append(sw([(x + ux * t, y + uy * t) for t in [(-3.2 + 6.4 * i / 10) for i in range(11)]], .45))
o.append(light(c, INK))
def nail(x, y, a, w, h):      # only the root of the nail, cut as one line: a drawn-in white oval looks like a sticker
    ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a)); o.append(light([sw([(x + w * math.cos(t) * ca - h * math.sin(t) * sa, y + w * math.cos(t) * sa + h * math.sin(t) * ca) for t in [math.radians(-98 + 196 * i / 20) for i in range(21)]], .6)], INK))
nail(238.4, 48.8, -20, 3.3, 2.3)
for (p, r) in FG: x, y = bez(p, 100)[94]; nail(x - 1.4, y - .5, -23, 3.0, r[1] * .46)
# ---------- the sleeve: red, its cuff rolled back
sl = Polygon(bez([(297, 60), (302, 76), (302, 98), (297, 114)], 20) + [(312, 122), (312, 50)]); solid(sl, RED, INK, .8)
cuff = Polygon(bez([(294, 59), (300, 76), (300, 97), (294, 115)], 24) + bez([(303, 118), (309, 97), (309, 76), (303, 55)], 24)).buffer(.6); solid(cuff, RED, INK, .8)
c = [sw(bez([(302, 63), (306, 78), (306, 95), (302, 111)], 24), .55) for k in (0,)] + [sw(bez(p, 20), .8) for p in ([(309, 60), (311, 70), (311, 76), (311.5, 84)], [(309, 112), (310, 104), (311, 98), (311.6, 92)])]
o.append(light(c, INK))
for i in range(11): y = 63 + i * 4.8; x = 296.4 + 3.4 * math.sin(math.pi * (y - 59) / 56); o.append(line([(x + .6, y), (x + 2.6, y + .2)], .5, CREAM))
# ---------- the slave's knife, lying across his belt
belt = LineString(bez([(196, 176), (216, 140), (252, 198), (304, 152)], 60)); bb = unary_union([translate(belt.buffer(3.6, cap_style=2), 0, 0)])
solid(translate(bb, 1.4, 2.0), '#000000'); solid(bb, mix(.46), INK, .5)
for s in (2.7, -2.7):
    q = belt.parallel_offset(abs(s), 'left' if s > 0 else 'right'); o.append(f'<path d="{d(list(q.coords), False)}" fill="none" stroke="{CREAM}" stroke-width=".38" stroke-dasharray="1.7 1.3"/>')
for t in (.80, .85, .90, .95): z = belt.interpolate(t, normalized=True); solid(z.buffer(.7), '#000000')
b0 = belt.interpolate(0); TB = -58; buckle = rotate(box(b0.x - 7.0, b0.y - 6.0, b0.x + 3.6, b0.y + 6.0).buffer(1.2), TB, origin=(b0.x, b0.y)); inner = rotate(box(b0.x - 4.8, b0.y - 4.2, b0.x + 1.5, b0.y + 4.2), TB, origin=(b0.x, b0.y))
solid(translate(buckle.difference(inner), 1, 1.4), '#000000'); solid(buckle.difference(inner), mix(.82), INK, .45); solid(rotate(box(b0.x - 7.2, b0.y - .7, b0.x + 2.8, b0.y + .7), TB, origin=(b0.x, b0.y)), mix(.82), INK, .35)
KN = (252, 162); A = 9
blade = Polygon([(-50, -3.0), (0, -4.0), (0, 4.2), (-28, 4.0)] + bez([(-28, 4.0), (-40, 3.6), (-47, .8), (-50, -3.0)], 14)); grip = Polygon(bez([(0, -4.6), (14, -6.2), (26, -2.8), (40, -5.4)], 18) + bez([(40, -5.4), (43.5, 0), (41, 5.6), (40, 5.4)], 10) + bez([(40, 5.4), (26, 4.4), (14, 6.0), (0, 4.8)], 18))
place = lambda g: translate(rotate(g, A, origin=(0, 0)), *KN)
for g in (blade, grip): solid(translate(place(g), 1.6, 2.4), '#000000')
solid(place(blade), CREAM, INK, .45); solid(place(grip), RED, INK, .55)
c = [sw([(-48 + 46 * i / 20, -1.2 + .1 * math.sin(i)) for i in range(21)], .7), sw([(-38 + 36 * i / 20, 2.8) for i in range(21)], .35)]
c += [sw([(8 + 30 * i / 24, y + .7 * math.sin(i * .35 + y)) for i in range(25)], w) for y, w in ((-2.6, .45), (.4, .6), (2.9, .45))]
o.append(f'<g transform="translate({KN[0]} {KN[1]}) rotate({A})">{light(c, INK)}</g>')
for x in (3.0, 5.0): solid(place(LineString([(x, -5.0), (x, 5.0)]).buffer(.45)), INK)
open(f'{OUT}/n14-cheese.svg', 'w').write(svg(W, H, o).replace('viewBox="0 0 312.0 190.0"', 'viewBox="0 13 312 177"')); print(os.path.getsize(f'{OUT}/n14-cheese.svg'))

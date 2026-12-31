"""Page 10: the bonfire that was never lit. Rented mattresses and a chair, heaped in the street, and one unlit match. 296 x 156 mm, for a red page.
python3 -P art/m10_heap.py images"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shapely.geometry import LineString, Point, Polygon, box
from shapely.ops import unary_union
from engrave import *
OUT = sys.argv[1]; W, H = 296, 128; rnd = random.Random(1922); o = []
def pd(g): return ''.join('M' + 'L'.join('%.2f %.2f' % c for c in r.coords) + 'Z' for p in getattr(g, 'geoms', [g]) if p.geom_type == 'Polygon' for r in [p.exterior, *p.interiors])
def P(g, f=INK, s=None, w=0): return f'<path d="{pd(g)}" fill="{f}" fill-rule="evenodd"' + (f' stroke="{s}" stroke-width="{w}" stroke-linejoin="round"' if s else '') + '/>'
def bez(p, n=60):
    out = []
    for i in range(n + 1):
        q = list(p); t = i / n
        while len(q) > 1: q = [((1 - t) * a[0] + t * b[0], (1 - t) * a[1] + t * b[1]) for a, b in zip(q, q[1:])]
        out.append(q[0])
    return out
def frame(S):
    F = []
    for i, (x, y) in enumerate(S): a, b = S[max(0, i - 1)], S[min(len(S) - 1, i + 1)]; dx, dy = b[0] - a[0], b[1] - a[1]; m = math.hypot(dx, dy) or 1; F.append((x, y, dx / m, dy / m))
    return F
def slab(S, th, every=(1, .35, .35), base=CREAM, dark=INK, sag=.9):
    """A mattress seen from the side: S is its middle line, th its thickness. Ticking stripes run across it and swell with it."""
    F = frame(S); n = len(F) - 1; L = LineString(S).length
    half = lambda t: th / 2 * (min(1, (math.sin(math.pi * min(.5, max(0, min(t, 1 - t)) * 9))) ** .55 if 0 < t < 1 else 0)) * (1 + .035 * math.sin(t * 19))
    def at(t, v):
        q = min(n - 1e-6, max(0, t * n)); i = int(q); f = [a + (b - a) * (q - i) for a, b in zip(F[i], F[i + 1])]; return f[0] - f[3] * half(t) * v, f[1] + f[2] * half(t) * v
    ts = [i / 160 for i in range(161)]; body = Polygon([at(t, -1) for t in ts] + [at(t, 1) for t in reversed(ts)]).buffer(1.6).buffer(-1.2)
    g = [P(body.buffer(1.5), INK), P(body, base)]; st = []; d = 5.0; k = 0
    while d < L - 4:
        w = every[k % len(every)]; t = d / L; pts = [at(min(1, max(0, t + .010 * math.sin(v * 1.6 + t * 9) * sag)), v * .97) for v in [j / 14 - 1 for j in range(29)]]
        st.append(swell(pts, [w * 2.5 * (.62 + .38 * math.cos(v * 1.5)) for v in [j / 14 - 1 for j in range(29)]], .05)); d += (3.4 if k % len(every) == 0 else 2.0 if k % len(every) == 1 else 3.4) ; k += 1
    g.append(light(st, dark))
    for v in (-.80, .80): g.append(line([at(t, v) for t in ts[4:-4]], 1.5, base)); g.append(line([at(t, v) for t in ts[4:-4]], .5, dark))
    return g
# ground
gy = 119
o.append(light([swell([(x0 + l * i / 30, gy + dy + .5 * math.sin(i * .6 + x0)) for i in range(31)], [w * math.sin(math.pi * (i + .5) / 31) for i in range(31)], .05) for x0, l, dy, w in ((4, 74, 1, 1.5), (52, 150, 3.4, 1.9), (170, 118, 1.4, 1.5), (20, 60, 5.6, 1.0), (150, 84, 6.2, 1.1), (238, 54, 4.6, .9), (92, 40, 7.4, .8))], INK))
# the stack, from the ground up
o += slab(bez([(20, 110), (80, 112.5), (150, 109), (214, 111)]), 17.5)
o += slab(bez([(34, 93), (90, 96), (140, 92.5), (198, 95.5)]), 17, (.9, .9, .3), CREAM)
o += slab(bez([(14, 80), (62, 76), (120, 77), (186, 78)]), 16.5, (1, .35, .35))
# one hanging over the edge, seen from above: long stripes
top = [bez([(118, 58), (150, 52), (186, 57), (198, 74)], 40) + bez([(198, 74), (206, 88), (205, 100), (212, 116)], 30)[1:], bez([(120, 74), (146, 69), (168, 74), (174, 86)], 40) + bez([(174, 86), (178, 98), (174, 106), (178, 118)], 30)[1:]]
m = Polygon(top[0] + top[1][::-1]).buffer(2.4).buffer(-.6); o += [P(m.buffer(1.5), INK), P(m, CREAM)]
st = []
for j, w in [(.07, .9), (.13, .35), (.24, 1), (.30, .35), (.36, .35), (.47, 1), (.53, .35), (.59, .35), (.70, 1), (.76, .35), (.82, .35), (.92, .9)]:
    pts = [((1 - j) * a[0] + j * b[0], (1 - j) * a[1] + j * b[1]) for a, b in zip(*top)]; st.append(swell(pts, [w * 1.7 * (.7 + .3 * math.sin(i * .16 + j * 3)) for i in range(len(pts))], .05))
o.append(light(st, INK))
# the chair (bentwood), whole: it stands on the heap with its feet sunk behind the front edge of the top mattress, so it is drawn first
def tube(p, w): return LineString(p).buffer(w / 2)
def R(p): c, a, k = (84, 56), math.radians(-5), .90; return [(c[0] - 6 + k * ((x - c[0]) * math.cos(a) - (y - c[1]) * math.sin(a)), c[1] + k * ((x - c[0]) * math.sin(a) + (y - c[1]) * math.cos(a))) for x, y in p]
E = lambda x, y, a, b, n=60: [(x + a * math.cos(i * 2 * math.pi / n), y + b * math.sin(i * 2 * math.pi / n)) for i in range(n + 1)]
seat = Polygon(R(E(84, 14, 19, 5.4))); rim = LineString(R(E(84, 15.2, 18.4, 5.2))).buffer(1.5)
parts = [tube(R(bez([(68, 17), (67, 30), (64, 44), (60, 60)], 24)), 3.4), tube(R(bez([(100, 17), (101, 30), (104, 44), (108, 60)], 24)), 3.4), tube(R(bez([(76, 18), (75.5, 28), (74, 40), (72.6, 58)], 24)), 2.8), tube(R(bez([(93, 18), (93.5, 28), (95, 40), (96.4, 58)], 24)), 2.8), LineString(R(E(84, 33, 16.4, 3.2))).buffer(1.0),
  tube(R(bez([(69, 12), (63, -16), (66, -27), (84, -27)], 40) + bez([(84, -27), (102, -27), (105, -16), (99, 12)], 40)[1:]), 3.4), tube(R(bez([(76, 9), (72, -10), (74, -17), (84, -17)], 40) + bez([(84, -17), (94, -17), (96, -10), (92, 9)], 40)[1:]), 2.2)]
o += [P(unary_union([seat, rim, *parts]), INK), P(Polygon(R(E(84, 13.6, 15.6, 3.8))), CREAM)]
o += [line(R([(84 + u * 3.2 - 1.2, 11 + .12 * u * u), (84 + u * 3.2 + 1.2, 16.2 - .12 * u * u)]), .45) for u in range(-4, 5)] + [line(R([(84 + u * 3.2 + 1.2, 11 + .12 * u * u), (84 + u * 3.2 - 1.2, 16.2 - .12 * u * u)]), .45) for u in range(-4, 5)]
o.append(light([swell(R(bez([(68.4, 6), (63.6, -16), (66.6, -26), (84, -26.8)], 40)), [.9 * math.sin(math.pi * (i + .5) / 41) for i in range(41)], .05), swell(R(bez([(67.6, 20), (66.6, 31), (63.6, 44), (60, 60)], 30)), [.8 * math.sin(math.pi * (i + .5) / 31) for i in range(31)], .05), swell(R(bez([(99.6, 20), (100.6, 31), (103.6, 44), (107.4, 60)], 30)), [.8 * math.sin(math.pi * (i + .5) / 31) for i in range(31)], .05)]))
o += slab(bez([(26, 63), (60, 59), (104, 63), (150, 58)]), 16, (.9, .9, .3))
# a rolled one, tied with string, on the right
cx, cy, r = 232, 95.5, 21; roll = unary_union([Point(cx, cy).buffer(r, 40), Polygon([(cx, cy - r), (cx + 32, cy - r + 1.2), (cx + 32, cy + r - .6), (cx, cy + r)]), Point(cx + 32, cy).buffer(r - .6, 40)])
o += [P(roll.buffer(1.5), INK), P(roll, CREAM)]
st = []
for k in range(17):
    v = -1 + 2 * (k + .5) / 17; y = cy + r * math.sin(v * math.pi / 2) * .985; x0 = cx + math.sqrt(max(0, r * r - (y - cy) ** 2)); x1 = cx + 32 + math.sqrt(max(0, (r - 1.6) ** 2 - (y - cy) ** 2)); st.append(swell([(x0 + (x1 - x0) * i / 30, y) for i in range(31)], [(1.7 if k % 3 == 0 else .6) * (.55 + .45 * math.cos(v * 1.4)) for i in range(31)], .05))
o.append(light(st, INK)); o.append(P(Point(cx, cy).buffer(r - .3, 40), CREAM, INK, 1.2))
sp = [(cx + (1.6 + q * 2.62) * math.cos(q * 2 * math.pi - .6), cy + (1.6 + q * 2.62) * math.sin(q * 2 * math.pi - .6)) for q in [i / 60 for i in range(0, 60 * 7 + 20)]]
o.append(light([swell(sp, [1.0 + .55 * math.sin(i * .021) for i in range(len(sp))], .05)], INK))
for dx in (10, 26):
    arc = [(cx + dx + r * .34 * math.cos(t) + 6, cy + (r + .9) * math.sin(t)) for t in [-math.pi / 2 + math.pi * i / 30 for i in range(31)]]; o += [line(arc, 2.7, INK), line(arc, 1.3, RED)]
open(OUT + '/m10-heap.svg', 'w').write(svg(W, H + 28, ['<g transform="translate(0 28)">', *o, '</g>']))
# one unlit match, 70 x 9 mm
q = [f'<path d="M8 2.6L69 3.4V6L8 6.4Z" fill="{CREAM}" stroke="{INK}" stroke-width=".9"/>', light([swell([(12 + 55 * i / 40, 4.6 + .25 * math.sin(i * .5)) for i in range(41)], [.5 * math.sin(math.pi * i / 40) for i in range(41)], .05)], INK), f'<ellipse cx="7" cy="4.5" rx="6.2" ry="3.7" fill="{INK}"/>', light([swell([(3 + 6 * i / 12, 3.1 - .5 * math.sin(math.pi * i / 12)) for i in range(13)], [.8 * math.sin(math.pi * (i + .5) / 13) for i in range(13)], .05)])]
open(OUT + '/m10-match.svg', 'w').write(svg(70, 9, q))

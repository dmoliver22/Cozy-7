"""Pages 8 and 9: Ethiopia across the fold, cream on black, and the things seven stories left behind. Land, lakes and rivers: Natural Earth 1:10m. Objects drawn for the issue: no angel, no prophet, no saint, no animal.
Borders as in the file; two stretches dashed (research_notes/H, 1.9). Two sheets, 322 x 447 mm. Usage: python3 -P art/e08_map.py <out> <folder with the map layers>"""
import sys, os, json, math, random; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from flat import *
from shapely.geometry import shape as gs, box as sbox, LineString, Point
from shapely.ops import transform as tf, unary_union
out, M = sys.argv[1], sys.argv[2]; RED = '#B5121B'; rng = random.Random(9)
KY, KX, LON0, LAT0, X0, Y0 = 33., 33. * math.cos(math.radians(9)), 33.0, 14.88, 150, 42
pt = lambda lo, la: (X0 + (lo - LON0) * KX, Y0 + (LAT0 - la) * KY)
pj = lambda x, y, z=None: tuple(zip(*[pt(a, b) for a, b in zip(x, y)])) if hasattr(x, '__len__') else pt(x, y)
load = lambda nm: json.load(open(f'{M}/{nm}.geojson'))['features']
eth = [gs(f['geometry']) for f in load('ne_10m_admin_0_countries') if f['properties'].get('ADMIN') == 'Ethiopia'][0]; E = tf(pj, eth)
polys = lambda g: [g] if g.geom_type == 'Polygon' else [q for q in getattr(g, 'geoms', []) if q.geom_type == 'Polygon']
def area(g, f): return ''.join('<path d="' + ''.join('M' + 'L'.join(f'{x:.2f} {y:.2f}' for x, y in rg.coords[:-1]) + 'Z' for rg in [q.exterior, *q.interiors]) + f'" fill="{f}" fill-rule="evenodd"/>' for q in polys(g.simplify(.05)))
o = [area(E, CREAM)]
box = sbox(32, 3, 49, 16)
# of the water only Lake Tana, where the third story stands: rivers cut by the texts looked like scraps
def ln(g, w, c, extra=''):
    return ''.join(f'<path d="M{"L".join(f"{x:.2f} {y:.2f}" for x, y in k.simplify(.06).coords)}" fill="none" stroke="{c}" stroke-width="{w}" {extra or ' stroke-linecap="round"'} stroke-linejoin="round"/>' for k in ([g] if g.geom_type == 'LineString' else getattr(g, 'geoms', [])) if k.geom_type == 'LineString')
lakes = []
for f in load('ne_10m_lakes'):
    g = gs(f['geometry'])
    if f['properties'].get('name') == 'Lake Tana': k = tf(pj, g.buffer(0)).intersection(E); lakes.append(k); o.append(area(k, INK))
# the two stretches that are not finally settled: the edge is broken up by short gaps
ring = list(eth.exterior.coords)
def stretch(a, b):
    i = min(range(len(ring)), key=lambda j: math.dist(ring[j][:2], a)); j = min(range(len(ring)), key=lambda q: math.dist(ring[q][:2], b)); i, j = sorted((i, j))
    c1, c2 = ring[i:j + 1], ring[j:] + ring[1:i + 1]; L = lambda c: sum(math.dist(c[q][:2], c[q + 1][:2]) for q in range(len(c) - 1)); return LineString([pt(*q[:2]) for q in (c1 if L(c1) < L(c2) else c2)])
for a, b in (((35.25, 5.49), (35.92, 4.62)), ((41.89, 3.98), (47.98, 8.0))):
    s = stretch(a, b); o.append(ln(s, 2.2, INK)); o.append(ln(s, 1.1, CREAM, ' stroke-dasharray="3.2 3.4"')); print('dashed', round(s.length), 'mm')
P = {1: pt(39.29, 14.37), 2: pt(36.72, 11.95), 3: pt(38.8, 9.8), 4: pt(34.6, 8.25), 5: pt(36.6, 8.2), 6: pt(40.70, 7.75), 7: pt(42.12, 9.31)}      # the second stands on the west shore of the lake
# journeys nobody walked
def arc(a, b, h, c): mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2; dx, dy = b[0] - a[0], b[1] - a[1]; L = math.hypot(dx, dy); q = (mx + dy / L * h, my - dx / L * h); return f'<path d="M{a[0]:.1f} {a[1]:.1f} Q{q[0]:.1f} {q[1]:.1f} {b[0]:.1f} {b[1]:.1f}" fill="none" stroke="{c}" stroke-width="1" stroke-linecap="round" stroke-dasharray=".1 2.6"/>'
o += [arc(P[7], P[6], -12, RED)]
lead = lambda *p: line(p, .9, RED)
o += [lead((166, 138.7), P[2]), lead((109, 260.8), P[4]), lead((314, 209.6), P[3]), lead(P[7], (P[7][0], 276.6), (461, 276.6))]
T = lambda x, y, k, a, items: f'<g transform="translate({x} {y}) rotate({a}) scale({k})">{"".join(items)}</g>'
# 1 the broken rope, from the top edge into the air, and six feathers
def rope(x, y0, y1, w, col, dark):
    g = [shape([(x - w / 2, y0), (x + w / 2, y0), (x + w / 2, y1), (x - w / 2, y1)], col)]; y = y0 - w
    while y < y1 + w: g.append(curve([(x - w / 2 - .2, y + w * .95), (x - w * .15, y + w * .62), (x + w * .15, y + w * .33), (x + w / 2 + .2, y)], .75, dark)); y += w * .62
    g = [clip('rope', [(x - w / 2, y0), (x + w / 2, y0), (x + w / 2, y1 - 1), (x - w / 2, y1 - 1)], g)]
    for i in range(23):                                   # the frayed end
        u = i / 22 - .5; L = rng.uniform(5, 13); g.append(curve([(x + u * w * .86, y1 - 3), (x + u * w * 1.3, y1 + L * .3), (x + u * w * (2.1 + rng.uniform(-.3, .6)), y1 + L * .68), (x + u * w * (2.6 + rng.uniform(-.8, .8)) + rng.uniform(-1, 1), y1 + L)], .55, col))
    return g
o += rope(341, -2, 37, 9, CREAM, INK)
def feather(x, y, L, a):
    g = [blob([(0, 0), (L * .11, -L * .2), (L * .13, -L * .55), (L * .05, -L * .9), (0, -L), (-L * .07, -L * .82), (-L * .1, -L * .5), (-L * .07, -L * .18)], '#ffffff'), line([(0, L * .16), (0, -L * .92)], .5, INK)]
    for i in range(7): t = -L * (.16 + i * .1); g += [line([(0, t), (L * .085, t - L * .07)], .25, INK), line([(0, t), (-L * .07, t - L * .07)], .25, INK)]
    g.append(line([(0, 0), (0, L * .18)], .8, '#ffffff')); return T(x, y, 1, a, g)
o += [feather(*q) for q in ((362, 33, 19, 62), (373, 22, 16, -20), (389, 20, 17, 64), (392, 45, 16, -58), (366, 52, 14, 84), (377, 42, 15, 10))]
# 2 stairs going down, seen from the side, red at the bottom: nothing else is shown of hell
n = 11; sx, sy, tw, rh, th = 142, 12, 8.4, 8.4, 3.4
for i in range(n):
    k = i / (n - 1); col = '#%02x%02x%02x' % tuple(round(a + (b - a) * k ** 1.3) for a, b in zip((0xfa, 0xf4, 0xe6), (0xB5, 0x12, 0x1B))); x, y = sx + i * tw, sy + i * rh
    o.append(shape([(x, y), (x + tw + th, y), (x + tw + th, y + rh + th), (x + tw, y + rh + th), (x + tw, y + th), (x, y + th)], col))
# 3 the church door
dx, dy = 374, 192; arch = lambda w, top, bot: [(dx - w, bot), (dx - w, top + w)] + [(dx - w * math.cos(t), top + w - w * math.sin(t)) for t in [math.pi * k / 24 for k in range(1, 24)]] + [(dx + w, top + w), (dx + w, bot)]
o += [shape(arch(15.5, 168, 214), INK), shape(arch(13.2, 170.3, 214), RED), line([(dx, 170.3), (dx, 214)], 1.1, INK)]
for y in (190, 202): o.append(line([(dx - 13.2, y), (dx + 13.2, y)], .9, INK))
for s_ in (-1, 1):
    X = dx + s_ * 6.6
    for y in (196, 208): o += [line([(X, y - 4.2), (X, y + 4.2)], 1, CREAM), line([(X - 4.2, y), (X + 4.2, y)], 1, CREAM)] + [circ(X + a, y + b, .95, CREAM) for a, b in ((0, -4.2), (0, 4.2), (-4.2, 0), (4.2, 0))]
    o += [circ(X - s_ * 1, 182.5, 3.1, 'none', CREAM, .9), circ(X - s_ * 1, 182.5, 1, CREAM)]
o += [shape([(dx - 18.5, 214), (dx + 18.5, 214), (dx + 18.5, 216.4), (dx - 18.5, 216.4)], INK)]
# 4 the necklace that came up out of the river, large: three strands, and no two beads beside each other alike
bx, by = 84, 385; cols = (RED, CREAM, mix(.55), '#ffffff', RED, mix(.32))
for q, (rx, ry, n4, r0) in enumerate(((66, 47, 62, 2.9), (54, 38, 54, 2.55), (43, 29.5, 46, 2.2))):
    for i in range(n4):
        t = -math.pi / 2 + (i + .5) * 2 * math.pi / n4; s1 = (1 + math.sin(t)) / 2; x, y = bx + rx * math.cos(t) * (.55 + .45 * s1 ** .6), by + ry * math.sin(t); r = r0 * (.62 + .5 * s1); c = cols[(i * 5 + q * 2 + (i // 6)) % 6]
        o += [circ(x, y, r, c), circ(x - r * .32, y - r * .36, r * .24, '#ffffff' if c not in ('#ffffff', CREAM) else mix(.6))] + ([circ(x, y, r * .5, 'none', INK, .3)] if (i + q) % 3 == 0 else [])
# 5 a guard's lantern, still burning
lan = [curve([(-6, -14), (-5, -22), (0, -25), (5, -22), (6, -14)], .9, INK), shape([(-7.5, -11), (7.5, -11), (4.5, -15.5), (-4.5, -15.5)], INK), shape([(-7.2, -11), (7.2, -11), (7.2, 10), (-7.2, 10)], INK), shape([(-5.7, -9.6), (5.7, -9.6), (5.7, 8.6), (-5.7, 8.6)], '#ffffff'), blob([(0, -6.5), (2.6, -.5), (2.2, 3.6), (0, 5.2), (-2.2, 3.6), (-2.6, -.5)], RED), blob([(0, -1), (1.1, 2), (0, 4.4), (-1.1, 2)], CREAM), shape([(-1.6, 5), (1.6, 5), (1.6, 8.6), (-1.6, 8.6)], INK), line([(0, -9.6), (0, -7.4)], .3, INK), shape([(-8.4, 10), (8.4, 10), (8.4, 12.6), (-8.4, 12.6)], INK)]
lan += [line([(math.cos(a) * 11.5, -1 + math.sin(a) * 11.5), (math.cos(a) * 15.5, -1 + math.sin(a) * 15.5)], .6, RED) for a in [math.radians(k) for k in (-28, 0, 28, 152, 180, 208)]]
o.append(T(212, 292, .95, 0, lan))
# 6 the rug, its fringe lifting
def wob(x, y): return x + .9 * math.sin(y * .22), y + 2.3 * math.sin(x * .13 + .6) + .8 * math.sin(x * .31)
def quad(x0, y0, x1, y1, c): n = 24; e = [(x0 + (x1 - x0) * i / n, y0) for i in range(n + 1)] + [(x1, y0 + (y1 - y0) * i / 8) for i in range(9)] + [(x1 - (x1 - x0) * i / n, y1) for i in range(n + 1)] + [(x0, y1 - (y1 - y0) * i / 8) for i in range(9)]; return shape([wob(*p) for p in e], c)
rug = [quad(-25, -15, 25, 15, RED), quad(-22.6, -12.8, 22.6, 12.8, INK), quad(-21.6, -11.8, 21.6, 11.8, CREAM), quad(-19.4, -9.8, 19.4, 9.8, RED)]
for k in (-12.6, 0, 12.6): rug += [shape([wob(k + a, b) for a, b in ((0, -7.6), (5.6, 0), (0, 7.6), (-5.6, 0))], CREAM), shape([wob(k + a, b) for a, b in ((0, -4.6), (3.3, 0), (0, 4.6), (-3.3, 0))], INK), circ(*wob(k, 0), 1.1, CREAM)]
for i in range(19):
    y = -14.4 + i * 1.6; a = wob(-25, y); b = wob(25, y); rug += [curve([a, (a[0] - 2.6, a[1] + .8), (a[0] - 5, a[1] - 1.2 + .4 * math.sin(i))], .6, INK), curve([b, (b[0] + 2.6, b[1] - 1), (b[0] + 5, b[1] - 2.6 + .5 * math.sin(i * 1.7))], .6, INK)]
o.append(T(418, 246, .74, -24, rug))
# 7 Harar: the rock called the Navel, and the wall behind it
wall = []
for r in range(5):
    x = -26 + (r % 2) * 2.6; y = -22 + r * 4.6
    while x < 26: w = rng.uniform(4.2, 7); wall.append(shape([(max(-26, x) + .3, y + .3), (min(26, x + w) - .3, y + .3), (min(26, x + w) - .3, y + 4.3), (max(-26, x) + .3, y + 4.3)], mix(rng.choice((.18, .3, .42))))); x += w
merl = [blob([(k - 3, -21.4), (k - 2.7, -25.5), (k, -27.6), (k + 2.7, -25.5), (k + 3, -21.4)], INK) for k in (-22, -13.2, -4.4, 4.4, 13.2, 22)]
rock = [blob([(-17, 11), (-15, 1), (-7, -5), (3, -6.6), (12, -2), (17, 5), (18, 11), (0, 13)], INK), curve([(-10, 0), (-5, -3), (1, -4)], .8, CREAM), circ(2, 2.5, 1.7, RED), curve([(8, 1), (11.6, 4), (12.6, 8)], .6, mix(.5))]
o.append(T(488, 254, .74, 0, [shape([(-26, -22), (26, -22), (26, 1.4), (-26, 1.4)], INK)] + wall + merl + rock))
# places named on other pages
C = {k: pt(*v) for k, v in {'Addis Ababa': (38.75, 9.02), 'Gondar': (37.47, 12.60), 'Maqdala': (39.28, 11.21), 'Harar': (42.12, 9.31), 'Adwa': (38.90, 14.16)}.items()}
o += [circ(*C[k], 1.15, INK) for k in ('Addis Ababa', 'Gondar', 'Maqdala')]
o += [circ(x, y, 6.2, RED, CREAM, .6) for x, y in P.values()]
body = ''.join(o); print({k: (round(x, 1), round(y, 1)) for k, (x, y) in P.items()}); print({k: (round(x, 1), round(y, 1)) for k, (x, y) in C.items()})
for nm, x in (('e08-map', 0), ('e09-map', 322)):
    open(f'{out}/{nm}.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x} 0 322 447"><rect x="{x}" y="0" width="322" height="447" fill="{INK}"/>{body}</svg>')

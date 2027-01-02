"""Pages 8 and 9: Ethiopia across the fold, cream on black, and the nine things people arrived with. Land, lakes and rivers: Natural Earth 1:10m. Objects drawn for the issue: no angel, no prophet, no saint, no animal.
Borders as in the file; two stretches dashed (research_notes/H, 1.9). Two sheets, 322 x 447 mm. Usage: python3 -P art/e08_map.py <out> <folder with the map layers>"""
import sys, os, json, math, random; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from flat import *
from shapely.geometry import shape as gs, box as sbox, LineString, Point
from shapely.ops import transform as tf, unary_union
out, M = sys.argv[1], sys.argv[2]; RED = '#B5121B'; rng = random.Random(9)
KY, KX, LON0, LAT0, X0, Y0 = 35.5, 35.5 * math.cos(math.radians(9)), 33.0, 14.88, 70, 20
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
P = {1: pt(39.29, 14.37), 2: pt(38.95, 14.16), 3: pt(37.40, 11.62), 4: pt(34.6, 8.25), 5: pt(36.6, 8.2), 6: pt(38.8, 9.8), 7: pt(38.85, 8.53), 8: pt(40.70, 7.75), 9: pt(42.12, 9.31)}
P[1] = (P[1][0] + 2, P[1][1] - 1.5); P[2] = (P[2][0] - 2, P[2][1] + 2.5)        # the first two stand so near each other that they are moved 5 mm apart
# journeys nobody walked
def arc(a, b, h, c): mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2; dx, dy = b[0] - a[0], b[1] - a[1]; L = math.hypot(dx, dy); q = (mx + dy / L * h, my - dx / L * h); return f'<path d="M{a[0]:.1f} {a[1]:.1f} Q{q[0]:.1f} {q[1]:.1f} {b[0]:.1f} {b[1]:.1f}" fill="none" stroke="{c}" stroke-width="1" stroke-linecap="round" stroke-dasharray=".1 2.6"/>'
o += [arc(P[9], P[8], -16, RED)]
T = lambda x, y, k, a, items: f'<g transform="translate({x} {y}) rotate({a}) scale({k})">{"".join(items)}</g>'
# 1 the broken rope, from the top edge into the air, and six feathers
def rope(x, y0, y1, w, col, dark):
    g = [shape([(x - w / 2, y0), (x + w / 2, y0), (x + w / 2, y1), (x - w / 2, y1)], col)]; y = y0 - w
    while y < y1 + w: g.append(curve([(x - w / 2 - .2, y + w * .95), (x - w * .15, y + w * .62), (x + w * .15, y + w * .33), (x + w / 2 + .2, y)], .75, dark)); y += w * .62
    g = [clip('rope', [(x - w / 2, y0), (x + w / 2, y0), (x + w / 2, y1 - 1), (x - w / 2, y1 - 1)], g)]
    for i in range(23):                                   # the frayed end
        u = i / 22 - .5; L = rng.uniform(13, 31); g.append(curve([(x + u * w * .86, y1 - 6), (x + u * w * 1.3, y1 + L * .3), (x + u * w * (2.1 + rng.uniform(-.3, .6)), y1 + L * .68), (x + u * w * (3.2 + rng.uniform(-.8, .8)) + rng.uniform(-1, 1), y1 + L)], .62, col))
    return g
o += rope(20, -2, 236, 10.5, CREAM, INK)
def feather(x, y, L, a):
    g = [blob([(0, 0), (L * .11, -L * .2), (L * .13, -L * .55), (L * .05, -L * .9), (0, -L), (-L * .07, -L * .82), (-L * .1, -L * .5), (-L * .07, -L * .18)], '#ffffff'), line([(0, L * .16), (0, -L * .92)], .5, INK)]
    for i in range(7): t = -L * (.16 + i * .1); g += [line([(0, t), (L * .085, t - L * .07)], .25, INK), line([(0, t), (-L * .07, t - L * .07)], .25, INK)]
    g.append(line([(0, 0), (0, L * .18)], .8, '#ffffff')); return T(x, y, 1, a, g)
o += [feather(*q) for q in ((36, 268, 22, 62), (22, 300, 20, -18), (44, 297, 20, 118), (72, 288, 18, 24), (30, 318, 21, 78), (74, 316, 19, -64))]
# 2 the reed pen that took root
def leaf(x, y, L, a, c): return T(x, y, 1, a, [blob([(0, 0), (L * .17, -L * .35), (L * .12, -L * .75), (0, -L), (-L * .12, -L * .75), (-L * .17, -L * .35)], c), line([(0, -L * .05), (0, -L * .8)], .35, INK)])
pen = [shape([(-1.7, 0), (1.7, 0), (1.7, -52), (-1.7, -53.5)], CREAM), shape([(-1.7, 0), (1.7, 0), (.5, 8), (0, 9.6), (-.5, 8)], CREAM), line([(0, 3), (0, 9)], .3, INK), line([(-1.7, -18), (1.7, -18)], .5, INK), line([(-1.7, -37), (1.7, -37)], .5, INK)]
pen += [curve([(0, 9), (-3, 13), (-8, 15)], .7, CREAM), curve([(0, 9), (1, 14), (-1, 19)], .7, CREAM), curve([(0, 9), (4, 12.5), (9, 13.5)], .7, CREAM), curve([(-3, 13), (-4, 17), (-7, 19.5)], .45, CREAM), curve([(4, 12.5), (6, 16), (5, 19)], .45, CREAM)]
pen += [leaf(1.5, -18, 15, 58, RED), leaf(-1.5, -27, 14, -55, RED), leaf(1.5, -37, 17, 48, RED), leaf(-1.5, -46, 15, -42, RED), leaf(.8, -51, 13, 20, RED)]
o.append(T(157, 102, 1, 8, pen))
# 3 two sandals at the water's edge
def sandal(f): return [blob([(f * 0, -13), (f * 4.4, -11), (f * 4.9, -4), (f * 3.3, 3), (f * 3.5, 9), (0, 12.4), (f * -3.4, 9.6), (f * -3.4, 2), (f * -4.4, -6), (f * -3, -11.6)], INK), blob([(0, -11.6), (f * 3.3, -10), (f * 3.7, -4), (f * 2.3, 3), (f * 2.5, 8.6), (0, 11), (f * -2.4, 8.6), (f * -2.4, 2), (f * -3.3, -6), (f * -2, -10.6)], mix(.45)), curve([(f * -4.2, -2), (f * -1.6, -6.4), (0, -9), (f * 2, -6.4), (f * 4.6, -2)], 1.5, RED), curve([(f * -3.5, 4.6), (0, 2.6), (f * 3.4, 4.6)], 1.3, RED)]
o += [T(203, 158, .92, 14, sandal(1)), T(214.5, 161, .92, 20, sandal(-1))]
# 4 the necklace that came out of the river
bx, by = P[4][0] - 17, P[4][1] + 19; n4 = 34; beads = []
for i in range(n4):
    t = -math.pi / 2 + (i + .5) * 2 * math.pi / n4; x, y = bx + 18.5 * math.cos(t), by + 22 * math.sin(t) * (1.12 if math.sin(t) > 0 else .92); r = 1.55 + 1.15 * (1 + math.sin(t)) / 2; c = (RED, INK, mix(.55), '#ffffff')[(i * 7) % 4]; beads += [circ(x, y, r + .3, CREAM), circ(x, y, r, c, INK, .35), circ(x - r * .3, y - r * .35, r * .22, '#ffffff' if c != '#ffffff' else mix(.6))]
o += beads
# 5 a guard's lantern, still burning
lan = [curve([(-6, -14), (-5, -22), (0, -25), (5, -22), (6, -14)], .9, INK), shape([(-7.5, -11), (7.5, -11), (4.5, -15.5), (-4.5, -15.5)], INK), shape([(-7.2, -11), (7.2, -11), (7.2, 10), (-7.2, 10)], INK), shape([(-5.7, -9.6), (5.7, -9.6), (5.7, 8.6), (-5.7, 8.6)], '#ffffff'), blob([(0, -6.5), (2.6, -.5), (2.2, 3.6), (0, 5.2), (-2.2, 3.6), (-2.6, -.5)], RED), blob([(0, -1), (1.1, 2), (0, 4.4), (-1.1, 2)], CREAM), shape([(-1.6, 5), (1.6, 5), (1.6, 8.6), (-1.6, 8.6)], INK), line([(0, -9.6), (0, -7.4)], .3, INK), shape([(-8.4, 10), (8.4, 10), (8.4, 12.6), (-8.4, 12.6)], INK)]
lan += [line([(math.cos(a) * 11.5, -1 + math.sin(a) * 11.5), (math.cos(a) * 15.5, -1 + math.sin(a) * 15.5)], .6, RED) for a in [math.radians(k) for k in (-28, 0, 28, 152, 180, 208)]]
o.append(T(P[5][0] - 27, P[5][1] - 1, .92, 0, lan))
# 6 a censer, swinging
cen = [line([(0, -34), (-4.6, -3)], .5, INK), line([(0, -34), (4.6, -3)], .5, INK), line([(0, -34), (0, -11)], .5, INK), circ(0, -35, 1.5, 'none', INK, .7), blob([(0, -12), (3.2, -8), (5.6, -3), (-5.6, -3), (-3.2, -8)], RED), shape([(-6.4, -3.2), (6.4, -3.2), (6.4, -1.4), (-6.4, -1.4)], INK), blob([(-6, -1.4), (6, -1.4), (5.4, 4), (2.2, 7), (-2.2, 7), (-5.4, 4)], RED), shape([(-2.4, 6.6), (2.4, 6.6), (3.8, 10), (-3.8, 10)], INK)] + [circ(k, -5.6, .55, CREAM) for k in (-2.6, 0, 2.6)] + [circ(k, 2, .7, CREAM) for k in (-3.4, 0, 3.4)]
o.append(T(306, 186, .95, -24, cen))
o += [curve([(290, 190), (287, 184), (291, 178), (287, 171), (290, 165)], .9, mix(.5)), curve([(294, 188), (292, 182), (296, 176), (293, 168)], .7, mix(.6))]
# 7 three walking sticks leaning together
def stick(x0, y0, x1, y1, bend):
    return [line([(x0, y0), (x1, y1)], 2.1, INK), curve([(x1, y1), (x1 + bend * .25, y1 - 3.4), (x1 + bend, y1 - 4.4), (x1 + bend * 1.55, y1 - 1.5)], 2.1, INK)]
q7 = (P[7][0] + 24, P[7][1]); s7 = stick(-11, 19, 3.5, -19, 4.4) + stick(11, 19, -3.5, -19, -4.4) + stick(.5, 21, .2, -21, 4.2) + [line([(-2.4, -9.6), (2.4, -9.6)], 2.6, RED)]
o.append(T(q7[0], q7[1] + 2, .9, 0, s7))
# 8 the rug, its fringe lifting
def wob(x, y): return x + .9 * math.sin(y * .22), y + 2.3 * math.sin(x * .13 + .6) + .8 * math.sin(x * .31)
def quad(x0, y0, x1, y1, c): n = 24; e = [(x0 + (x1 - x0) * i / n, y0) for i in range(n + 1)] + [(x1, y0 + (y1 - y0) * i / 8) for i in range(9)] + [(x1 - (x1 - x0) * i / n, y1) for i in range(n + 1)] + [(x0, y1 - (y1 - y0) * i / 8) for i in range(9)]; return shape([wob(*p) for p in e], c)
rug = [quad(-25, -15, 25, 15, RED), quad(-22.6, -12.8, 22.6, 12.8, INK), quad(-21.6, -11.8, 21.6, 11.8, CREAM), quad(-19.4, -9.8, 19.4, 9.8, RED)]
for k in (-12.6, 0, 12.6): rug += [shape([wob(k + a, b) for a, b in ((0, -7.6), (5.6, 0), (0, 7.6), (-5.6, 0))], CREAM), shape([wob(k + a, b) for a, b in ((0, -4.6), (3.3, 0), (0, 4.6), (-3.3, 0))], INK), circ(*wob(k, 0), 1.1, CREAM)]
for i in range(19):
    y = -14.4 + i * 1.6; a = wob(-25, y); b = wob(25, y); rug += [curve([a, (a[0] - 2.6, a[1] + .8), (a[0] - 5, a[1] - 1.2 + .4 * math.sin(i))], .6, INK), curve([b, (b[0] + 2.6, b[1] - 1), (b[0] + 5, b[1] - 2.6 + .5 * math.sin(i * 1.7))], .6, INK)]
o.append(T(355, 236, .92, -13, rug))
# 9 Harar: the rock called the Navel, and the wall behind it
wall = []
for r in range(5):
    x = -26 + (r % 2) * 2.6; y = -22 + r * 4.6
    while x < 26: w = rng.uniform(4.2, 7); wall.append(shape([(max(-26, x) + .3, y + .3), (min(26, x + w) - .3, y + .3), (min(26, x + w) - .3, y + 4.3), (max(-26, x) + .3, y + 4.3)], mix(rng.choice((.18, .3, .42))))); x += w
merl = [blob([(k - 3, -21.4), (k - 2.7, -25.5), (k, -27.6), (k + 2.7, -25.5), (k + 3, -21.4)], INK) for k in (-22, -13.2, -4.4, 4.4, 13.2, 22)]
rock = [blob([(-17, 11), (-15, 1), (-7, -5), (3, -6.6), (12, -2), (17, 5), (18, 11), (0, 13)], INK), curve([(-10, 0), (-5, -3), (1, -4)], .8, CREAM), circ(2, 2.5, 1.7, RED), curve([(8, 1), (11.6, 4), (12.6, 8)], .6, mix(.5))]
o.append(T(P[9][0] - 24, P[9][1] - 22, .78, 0, [shape([(-26, -22), (26, -22), (26, 1.4), (-26, 1.4)], INK)] + wall + merl + rock))
# places named on other pages
C = {k: pt(*v) for k, v in {'Addis Ababa': (38.75, 9.02), 'Gondar': (37.47, 12.60), 'Maqdala': (39.28, 11.21), 'Harar': (42.12, 9.31), 'Adwa': (38.90, 14.16)}.items()}
o += [circ(*C[k], 1.15, INK) for k in ('Addis Ababa', 'Gondar', 'Maqdala')]
o += [circ(x, y, 5.1, RED, CREAM, .5) for x, y in P.values()]
body = ''.join(o); print({k: (round(x, 1), round(y, 1)) for k, (x, y) in P.items()}); print({k: (round(x, 1), round(y, 1)) for k, (x, y) in C.items()})
for nm, x in (('e08-map', 0), ('e09-map', 322)):
    open(f'{out}/{nm}.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x} 0 322 447"><rect x="{x}" y="0" width="322" height="447" fill="{INK}"/>{body}</svg>')

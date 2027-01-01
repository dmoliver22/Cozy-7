"""Pages 8 and 9: India across the fold, its outline as India claims it (Natural Earth's India point of view), with the Line of Control and the Line of Actual Control dashed
and the parts held by Pakistan and China tinted. The objects stand near the places the messages left from. Two sheets, 322 x 447 mm.
Usage: python3 -P art/n08_map.py <out folder> <folder with the map layers>"""
import sys, os, json; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from flat import *
from shapely.geometry import shape as gs, box as sbox, LineString, Polygon
from shapely.ops import transform as tf, unary_union
from shapely import affinity
M = sys.argv[2]; FOLD, LON0 = 332, 78.6
# Albers equal-area cone, standard parallels 12 and 32 N, meridian 82 E
r = math.radians; n = (math.sin(r(12)) + math.sin(r(32))) / 2; cc = math.cos(r(12)) ** 2 + 2 * n * math.sin(r(12)); rho = lambda la: math.sqrt(cc - 2 * n * math.sin(r(la))) / n
K = 13.45 * 180 / math.pi; R0 = rho(37.1)
def raw(lo, la): t = n * r(lo - 82); return K * rho(la) * math.sin(t), K * (rho(la) * math.cos(t) - R0)
X0 = FOLD - raw(LON0, 23)[0]; Y0 = 23
def pt(lo, la): x, y = raw(lo, la); return X0 + x, Y0 + y
pj = lambda x, y, z=None: tuple(zip(*[pt(a, b) for a, b in zip(x, y)])) if hasattr(x, '__len__') else pt(x, y)
def load(name): return [(tf(pj, gs(f['geometry'])), f['properties']) for f in json.load(open(f'{M}/{name}.geojson'))['features']]
def polys(g): return [g] if g.geom_type == 'Polygon' else [q for q in getattr(g, 'geoms', []) if q.geom_type == 'Polygon']
def path(q): return ''.join('M' + 'L'.join(f'{x:.2f} {y:.2f}' for x, y in rg.coords[:-1]) + 'Z' for rg in [q.exterior, *q.interiors])
def area(g, fill, stroke=None, w=0, tol=.08, least=.25):
    return ''.join(f'<path d="{path(q)}" fill="{fill}" fill-rule="evenodd"' + (f' stroke="{stroke}" stroke-width="{w}" stroke-linejoin="round"' if stroke else '') + '/>' for q in polys(g.simplify(tol)) if q.area > least)
def dash(g, w, c, pat):
    L = [g] if g.geom_type == 'LineString' else list(g.geoms)
    return ''.join('<path d="M' + 'L'.join(f'{x:.2f} {y:.2f}' for x, y in l.simplify(.1).coords) + f'" fill="none" stroke="{c}" stroke-width="{w}" stroke-dasharray="{pat}" stroke-linecap="butt"/>' for l in L)
LAND = mix(.985); P = {k: pt(*v) for k, v in dict(ujjain=(75.776, 23.182), naigaon=(74.04, 18.06), calicut=(75.78, 11.248), sera=(79.892, 29.707),
     sikkim=(88.612, 27.326), guwahati=(91.746, 26.184), imphal=(93.94, 24.81), sambalpur=(83.976, 21.465), cuttack=(85.879, 20.465), nicobar=(93.533, 7.983)).items()}
ind = load('india_claimed')[0][0]
o = [area(ind, LAND, INK, .9), area(ind, LAND)]
for nm in ('administered_by_pakistan_claimed_by_india', 'administered_by_china_claimed_by_india'):
    for g, _ in load(nm): o.append(area(g, mix(.86), least=0))
o.append(area(ind, 'none', INK, .45))
for g, _ in load('line_of_control'): o.append(dash(g, .5, INK, '1.6 .9'))
for g, p in load('line_of_actual_control'): o.append(dash(g, .5, INK, '1.6 .9'))
o.append(line([(341, 65), (353, 65)], .35, INK))
print({k: (round(x), round(y)) for k, (x, y) in P.items()}, [round(v) for v in ind.bounds])
def at(x, y, a, *it): return f'<g transform="translate({x:.1f} {y:.1f}) rotate({a})">' + ''.join(it) + '</g>'
def rect(x, y, w, h, f, rx=0, ex=''): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{f}" rx="{rx}" {ex}/>'
def envelope(w, h, f=mix(1), s=INK): return rect(-w / 2, -h / 2, w, h, f, .6, f'stroke="{s}" stroke-width=".5"') + line([(-w / 2, -h / 2), (0, h * .12), (w / 2, -h / 2)], .5, s)
def spot(k): return circ(*P[k], 1.9, RED, mix(1), .5)
S = []
sc = lambda k, *it: f'<g transform="scale({k})">' + ''.join(it) + '</g>'
# 1 the eye-pencil that set the dot, its tip on Ujjain
x, y = P['ujjain']; S.append(at(x, y, -76, shape([(3.4, 0), (11, -1.5), (44, -2.1), (58, -1.5), (60, 0), (58, 1.5), (44, 2.1), (11, 1.5)], INK), line([(16, -.5), (50, -.7)], .5, mix(.45)), blob([(2.2, 0), (4.6, -1.1), (9.6, -1.5), (9.6, 1.5), (4.6, 1.1)], RED)))
# 2 her letter
x, y = P['naigaon']; S.append(line([(x - 2, y), (x - 28, y + 1)], .7, RED) + at(x - 46, y + 1, -8, envelope(42, 27, mix(1)), circ(0, 4.4, 3, RED)))
# 3 the palm leaf and the iron pen
S.append(at(124, 380, 0, blob([(-111, 0), (-107, -5.4), (-94, -7.2), (-50, -7.9), (40, -7.7), (92, -6.6), (106, -4.6), (111, 0), (106, 4.6), (92, 6.6), (40, 7.7), (-50, 7.9), (-94, 7.2), (-107, 5.4)], mix(.84), INK, .45, 4), circ(-99, 0, 1.4, mix(1), INK, .4), circ(99, 0, 1.4, mix(1), INK, .4)) + at(246, 366, 0, shape([(-19, 9), (-15.4, 5.6), (17, -9.4), (18.6, -6.2), (-13.6, 8.8)], INK)))
# 4 the letter box
x, y = P['sera']; S.append(line([(x + 2, y), (x + 9, y)], .7, RED) + f'<g transform="translate({x + 23:.1f} {y - 19:.1f}) scale(1.1)">' + at(0, 0, 0, rect(-10.5, -14, 21, 43, RED), shape(smooth([(-12, -14), (-10, -20), (0, -23), (10, -20), (12, -14)], 8, False), RED), rect(-13, -15.4, 26, 3.6, mix(.0), .6), rect(-7.4, -8, 14.8, 3, INK, .4), rect(-6.4, 0, 12.8, 9.4, mix(1), .5), *[rect(-4.6, 2 + i * 2.3, 9.2, .8, INK) for i in range(3)], rect(-12.6, 27, 25.2, 5.4, INK, .5), line([(6.4, 13), (6.4, 23)], .5, INK)) + '</g>')
# 5 the rocket
x, y = P['sikkim']
S.append(f'<path d="M{x:.1f} {y:.1f}C{x + 7:.1f} {y - 10:.1f} {x + 20:.1f} {y - 24:.1f} {x + 26.6:.1f} {y - 47:.1f}" fill="none" stroke="{RED}" stroke-width="1.7" stroke-dasharray=".1 3.6" stroke-linecap="round"/>' + at(x + 35, y - 85, 13, sc(1.26, shape([(0, -25), (4.6, -14), (4.6, 14), (-4.6, 14), (-4.6, -14)], mix(.96), INK, .45), shape([(0, -25), (4.6, -14), (-4.6, -14)], RED), rect(-4.6, -5, 9.2, 2.2, INK), shape([(4.6, 5), (9.4, 16), (4.6, 14)], INK), shape([(-4.6, 5), (-9.4, 16), (-4.6, 14)], INK), shape([(-2.6, 15), (0, 24), (2.6, 15)], RED))))
# 6 the poppy seeds, the sand, the arrow
rng = random.Random(4); gx, gy = P['guwahati']
S.append(at(FOLD + 209, 121, 0, sc(1.22, blob([(-5, -13), (5, -13), (7, -8), (15, 5), (12, 15), (0, 17), (-12, 15), (-15, 5), (-7, -8)], mix(.62), INK, .5), rect(-6.6, -11.6, 13.2, 2.6, RED, 1), *[circ(rng.uniform(-9, 9), 18.6 + rng.uniform(-1, 2.6), .8, INK) for _ in range(26)])) + at(FOLD + 238, 125, 8, sc(1.22, rect(-5, -17, 10, 31, mix(.80), 1, f'stroke="{INK}" stroke-width=".5"'), rect(-5, -7, 10, 1.1, mix(.45)), rect(-5, 4, 10, 1.1, mix(.45)), f'<ellipse cx="0" cy="-17" rx="5" ry="1.9" fill="{INK}"/>')))
S.append(at(gx + 14, gy - 27, 118, line([(-24, 0), (21, 0)], 1.1, INK), shape([(21, -2.6), (28, 0), (21, 2.6)], INK), shape([(-24, 0), (-29, -3.2), (-21, -3.2), (-17, 0), (-21, 3.2), (-29, 3.2)], RED), rect(-7, -3.2, 11, 6.4, mix(1), 1, f'stroke="{INK}" stroke-width=".5"'), rect(-2.4, -3.2, 1.6, 6.4, RED)))
# 7 the telegraph key
S.append(at(FOLD + 212, 212, 0, sc(1.18, rect(-19, 6, 38, 5.4, INK, 1), rect(-12, 0, 4, 6.4, mix(.42)), rect(6, 1.6, 4, 4.6, mix(.42)), line([(-17, .6), (15, -1.6)], 2.2, mix(.30)), circ(-10, -.4, 2.3, INK), rect(10.6, -6.6, 2.4, 5, INK), f'<ellipse cx="11.8" cy="-8.4" rx="6.4" ry="2.9" fill="{RED}"/>')))
# 8 the pigeon's feather and its way
(x1, y1), (x2, y2) = P['sambalpur'], P['cuttack']; S.append(line([(x1, y1), (x2, y2)], 1.3, RED) + circ(x2, y2, 1.9, mix(1), RED, 1))
v = lambda s: [(0, -24), (s * 4.6, -19), (s * 7, -8), (s * 6.4, 5), (s * 2.6, 14), (0, 15)]
S.append(at(x1 + 6, y1 - 42, 34, sc(1.5, shape(smooth(v(1), 8, False), mix(.40)), shape(smooth(v(-1), 8, False), mix(.58)), shape([(3, 3), (6.9, 1), (6.2, 5.4), (2.9, 7.4)], INK), shape([(-3, 3), (-6.9, 1), (-6.2, 5.4), (-2.9, 7.4)], mix(.2)), curve([(0, -23), (.4, 0), (-.4, 24)], .8, INK))))
# 9 the cane with its knots, along the foot of both pages: seven pairs and one
CY = 453
def knot(x, f=INK): return at(x, CY, 0, sc(1.45, blob([(-3, -.8), (-1.6, -3.5), (1.7, -3.4), (3, .8), (1.6, 3.5), (-1.7, 3.4)], f), line([(-2, 2), (2, -2)], .5, mix(.8))))
S.append(rect(14, CY - 2.1, 636, 4.2, mix(.58), 2.1, f'stroke="{INK}" stroke-width=".4"') + ''.join(knot(38 + i * 84 + j * 14) for i in range(7) for j in (0, 1)) + knot(38 + 7 * 84, RED))
S += [spot(k) for k in P if k not in ('cuttack', 'ujjain')] + [circ(*P['ujjain'], 3.4, RED, mix(1), .6)]
# 1 the word, and its one dot
W = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'n08-word.json'))); k = 168 / (W['box'][2] - W['box'][0])
S.append(f'<g transform="translate({10 - W["box"][0] * k:.2f} {152}) scale({k:.5f})">' + ''.join(f'<path d="{d}" fill="{INK}"/>' for d in W['word']) + ''.join(f'<path d="{d}" fill="{RED}"/>' for d in W['dot']) + '</g>')
for name, x0 in (('n08-map', 10), ('n09-map', FOLD)):
    save(name, 322, 447, [f'<g transform="translate({-x0} -18)">' + ''.join(o + S) + '</g>'])

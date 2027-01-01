"""Pages 8 and 9: India across the fold, its outline as India claims it (Natural Earth's India point of view), with the Line of Control and the Line of Actual Control dashed
and the parts held by Pakistan and China tinted. Twelve objects stand where the letters came from. Two sheets, 322 x 447 mm.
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
LAND = mix(.985); P = {k: pt(*v) for k, v in dict(delhi=(77.1, 28.63), ajmer=(74.64, 26.45), ujjain=(75.776, 23.182), indore=(75.833, 22.718), naigaon=(74.04, 18.06), calicut=(75.78, 11.248), sera=(79.892, 29.707),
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
# 1 a prison window with a letter coming out
x, y = P['delhi']; S.append(f'<g transform="translate({x - 25:.1f} {y - 9:.1f}) scale(.8)">' + at(0, 0, 0, rect(-16, -19, 32, 38, INK, 1), *[rect(-12.4 + i * 5.6, -15, 2.4, 30, mix(.72)) for i in range(5)], rect(-16, 11, 32, 4, mix(.42)), rect(-16, -15, 32, 2.6, mix(.42))) + at(13, 8, -14, envelope(22, 14)) + '</g>')
# 2 a tent, shut for the night
x, y = P['ajmer']; T = lambda a, b: [(0, -20), (a, 0), (b, 0)]
S.append(at(x - 27, y + 3, 0, shape([(0, -25), (-23, -3), (-20, 9), (20, 9), (23, -3)], INK), *[shape([(0, -25), (-23 + 46 * i / 8, -3), (-20 + 40 * i / 8, 9), (-20 + 40 * (i + 1) / 8, 9), (-23 + 46 * (i + 1) / 8, -3)], RED if i % 2 else mix(.96), INK, .3) for i in range(8)], shape([(0, -12), (-4.4, 9), (4.4, 9)], INK), line([(0, -25), (0, -32)], .8, INK), shape([(0, -32), (8, -29.6), (0, -27.4)], RED)))
# 4 the seat with four bows
x, y = P['indore']
def bow(f): return f'<g transform="scale({f} 1)">' + curve([(0, -14), (7.5, -7), (8.8, 0), (7.5, 7), (0, 14)], 1.5, RED) + line([(0, -14), (0, 14)], .45, INK) + line([(-7, 0), (9, 0)], .7, INK) + shape([(-7, -1.6), (-11, 0), (-7, 1.6)], INK) + '</g>'
S.append(at(x + 2, y + 40, 0, rect(-15, -4, 30, 13, INK, 1.4), rect(-17, 6, 34, 4, mix(.35), 1), *[rect(-12.6 + i * 6.6, -1.6, 4, 6.4, mix(.55), .6) for i in range(4)], at(-19, -9, -24, bow(-1)), at(19, -9, 24, bow(1)), at(-9, -17, -8, bow(-1)), at(9, -17, 8, bow(1))))
# 5 two people on their way, and nothing of them but their feet
def foot(x, y, a, m, f): return at(x, y, a, f'<g transform="scale({m} 1)">' + blob([(-1.7, -3.9), (.7, -4.6), (2.1, -2.3), (1.5, .6), (1.3, 3.5), (-.2, 4.9), (-1.6, 3.4), (-1.5, .3)], f) + '</g>')
x, y = P['naigaon']; F = []
for i in range(5):
    for j, f in ((0, INK), (1, RED)): F.append(foot(x - 9 - i * 9.4, y - 3 + j * 11 + (2.7 if i % 2 else -2.7) + i * .9, -96, 1 if i % 2 else -1, f))
S.append(''.join(F)); S.append(at(x - 63, y + 7, -8, envelope(20, 12.6)))
# 6 the palm leaf and the iron pen
S.append(at(122, 405, 0, blob([(-112, 0), (-106, -6.6), (-60, -7.6), (40, -7.4), (104, -6), (112, 0), (104, 6), (40, 7.4), (-60, 7.6), (-106, 6.6)], mix(.84), INK, .45, 4), circ(-98, 0, 1.3, mix(1), INK, .4), circ(98, 0, 1.3, mix(1), INK, .4)) + at(240, 388, 0, line([(-22, -6), (16, 12)], 1.5, INK), shape([(-22, -7.2), (-25.5, -9.4), (-21.4, -4.9)], INK)))
# 7 the letter box
x, y = P['sera']; S.append(f'<g transform="translate({x + 25:.1f} {y - 21:.1f}) scale(.92)">' + at(0, 0, 0, rect(-10.5, -14, 21, 43, RED), shape(smooth([(-12, -14), (-10, -20), (0, -23), (10, -20), (12, -14)], 8, False), RED), rect(-13, -15.4, 26, 3.6, mix(.0), .6), rect(-7.4, -8, 14.8, 3, INK, .4), rect(-6.4, 0, 12.8, 9.4, mix(1), .5), *[rect(-4.6, 2 + i * 2.3, 9.2, .8, INK) for i in range(3)], rect(-12.6, 27, 25.2, 5.4, INK, .5), line([(6.4, 13), (6.4, 23)], .5, INK)) + '</g>')
# 8 the rocket
x, y = P['sikkim']
S.append(f'<path d="M{x:.1f} {y:.1f}C{x + 5:.1f} {y - 26:.1f} {x + 12:.1f} {y - 46:.1f} {x + 25:.1f} {y - 66:.1f}" fill="none" stroke="{RED}" stroke-width="1.5" stroke-dasharray=".1 3.2" stroke-linecap="round"/>' + at(x + 33, y - 84, 24, shape([(0, -25), (4.6, -14), (4.6, 14), (-4.6, 14), (-4.6, -14)], mix(.96), INK, .5), shape([(0, -25), (4.6, -14), (-4.6, -14)], RED), rect(-4.6, -5, 9.2, 2.2, INK), shape([(4.6, 5), (10, 16), (4.6, 14)], INK), shape([(-4.6, 5), (-10, 16), (-4.6, 14)], INK), shape([(-2.6, 15), (0, 24), (2.6, 15)], RED)))
# 9 the poppy seeds, the sand, the arrow
x, y = P['guwahati']; rng = random.Random(4)
S.append(at(x + 46, y - 37, 0, blob([(-5, -13), (5, -13), (7, -8), (15, 5), (12, 15), (0, 17), (-12, 15), (-15, 5), (-7, -8)], mix(.62), INK, .5), rect(-6.6, -11.6, 13.2, 2.6, RED, 1), *[circ(rng.uniform(-9, 9), 18.4 + rng.uniform(-1, 2.4), .75, INK) for _ in range(26)]) + at(x + 74, y - 33, 9, rect(-5, -17, 10, 31, mix(.80), 1, f'stroke="{INK}" stroke-width=".5"'), rect(-5, -7, 10, 1.1, mix(.45)), rect(-5, 4, 10, 1.1, mix(.45)), f'<ellipse cx="0" cy="-17" rx="5" ry="1.9" fill="{INK}"/>'))
S.append(at(x + 16, y - 31, 118, line([(-24, 0), (21, 0)], 1, INK), shape([(21, -2.4), (28, 0), (21, 2.4)], INK), shape([(-24, 0), (-29, -3), (-21, -3), (-17, 0), (-21, 3), (-29, 3)], RED), rect(-7, -3, 11, 6, mix(1), 1, f'stroke="{INK}" stroke-width=".5"'), rect(-2.4, -3, 1.6, 6, RED)))
# 10 the telegraph key
x, y = P['imphal']; S.append(at(x + 21, y + 27, 0, rect(-19, 6, 38, 5.4, INK, 1), rect(-12, 0, 4, 6.4, mix(.42)), rect(6, 1.6, 4, 4.6, mix(.42)), line([(-17, .6), (15, -1.6)], 2.2, mix(.30)), circ(-10, -.4, 2.3, INK), rect(10.6, -6.6, 2.4, 5, INK), f'<ellipse cx="11.8" cy="-8.4" rx="6.4" ry="2.9" fill="{RED}"/>'))
# 11 the pigeon's feather and its way
(x1, y1), (x2, y2) = P['sambalpur'], P['cuttack']; S.append(line([(x1, y1), (x2, y2)], 1.3, RED) + circ(x2, y2, 1.9, mix(1), RED, 1))
v = lambda s: [(0, -24), (s * 4.6, -19), (s * 7, -8), (s * 6.4, 5), (s * 2.6, 14), (0, 15)]
S.append(at(x1 + 1, y1 - 30, 34, shape(smooth(v(1), 8, False), mix(.40)), shape(smooth(v(-1), 8, False), mix(.58)), shape([(3, 3), (6.9, 1), (6.2, 5.4), (2.9, 7.4)], INK), shape([(-3, 3), (-6.9, 1), (-6.2, 5.4), (-2.9, 7.4)], mix(.2)), curve([(0, -23), (.4, 0), (-.4, 24)], .8, INK)))
# 12 the cane with its knots: seven pairs and one
cane = lambda x0, x1_, y_: rect(x0, y_ - 1.5, x1_ - x0, 3, mix(.58), 1.5, f'stroke="{INK}" stroke-width=".4"')
def knot(x, y_, f=INK): return blob([(x - 3, y_ - .8), (x - 1.6, y_ - 3.5), (x + 1.7, y_ - 3.4), (x + 3, y_ + .8), (x + 1.6, y_ + 3.5), (x - 1.7, y_ + 3.4)], f) + line([(x - 2, y_ + 2), (x + 2, y_ - 2)], .5, mix(.8))
S.append(cane(FOLD + 12, FOLD + 320, 452) + ''.join(knot(FOLD + 24 + i * 41 + j * 9.5, 452) for i in range(7) for j in (0, 1)) + knot(FOLD + 24 + 7 * 41, 452, RED))
S += [spot(k) for k in P if k not in ('cuttack', 'indore')] + [circ(*P['indore'], 1.9, RED, mix(1), .5)]
# 1 the word, and its one dot
W = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'n08-word.json'))); k = 168 / (W['box'][2] - W['box'][0])
S.append(f'<g transform="translate({10 - W["box"][0] * k:.2f} {152}) scale({k:.5f})">' + ''.join(f'<path d="{d}" fill="{INK}"/>' for d in W['word']) + ''.join(f'<path d="{d}" fill="{RED}"/>' for d in W['dot']) + '</g>')
for name, x0 in (('n08-map', 10), ('n09-map', FOLD)):
    save(name, 322, 447, [f'<g transform="translate({-x0} -18)">' + ''.join(o + S) + '</g>'])

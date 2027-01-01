"""Pages 8 and 9: Peru in red, eleven hiding places on it, and a twelfth that has no mark. Country, rivers and lake: Natural Earth 1:10m (public domain), the land border as it stands in the file, nothing altered, no line in the sea. Places: GeoNames (CC BY 4.0). Objects ours.
The die of Ollape is drawn at its real size (26 mm high, base 22, top 14, lines cut across it: P. Solis to Andina, 20 September 2026). python3 -P art/n08_map.py <folder of Natural Earth files> images poster"""
import sys, os, json; GEO, OUT, POST = sys.argv[1:4]; sys.argv = ['x', OUT]; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from flat import *
from shapely.geometry import shape as geo
K = 24.1; X0, Y0 = 196, 20; C = math.cos(math.radians(9.2)); XY = lambda la, lo: (X0 + (lo + 81.33) * K * C, Y0 - la * K)
feats = lambda f: json.load(open(f'{GEO}/{f}.geojson'))['features']
peru = [geo(f['geometry']) for f in feats('ne_10m_admin_0_countries') if f['properties'].get('ADM0_A3') == 'PER'][0]
polys = lambda g: list(g.geoms) if hasattr(g, 'geoms') else [g]
ring = lambda r: 'M' + 'L'.join('%.2f %.2f' % XY(la, lo) for lo, la, *_ in r.coords) + 'Z'
land = ''.join(ring(r) for p in polys(peru) for r in (p.exterior, *p.interiors))
lake = ''.join(ring(p.exterior) for f in feats('ne_10m_lakes') if f['properties'].get('name') and 'Titicaca' in f['properties']['name'] for p in polys(geo(f['geometry']).intersection(peru)) if p.geom_type == 'Polygon')
from shapely.ops import transform, unary_union
from shapely.geometry import box
mm = lambda g: transform(lambda lo, la, *z: XY(la, lo), g)
LABELS = unary_union([box(*b) for b in ((280, 179, 318, 189), (354, 141, 386, 151), (270, 206, 298, 216), (345, 312, 378, 322), (367, 389, 400, 399), (392, 299, 431, 309), (418, 411, 444, 421), (446, 404, 464, 421), (272, 213, 308.5, 249))])      # the rivers stop where the names stand
riv = []
inner = mm(peru).buffer(-2.2)      # a river that is itself the border is left to the border
for f in feats('ne_10m_rivers_lake_centerlines'):
    if f['geometry'] is None: continue
    for l in polys(mm(geo(f['geometry'])).intersection(inner).difference(LABELS)):
        if l.is_empty: continue
        b = l.bounds; span = math.hypot(b[2] - b[0], b[3] - b[1])
        if os.environ.get('V'): print('river', round(l.length), round(span), [round(v) for v in b])      # short loose pieces are left out
        if l.geom_type == 'LineString' and span > 30: riv.append('M' + 'L'.join('%.2f %.2f' % c[:2] for c in l.coords))
R = random.Random(4); S = json.load(open(f'{POST}/n08-stops.json'))
def g(x, y, items, r=0, s=1): return f'<g transform="translate({x} {y}) rotate({r}) scale({s})">{"".join(items)}</g>'
W_ = 1.1
def die():       # front and side of a small tapering block of sandstone
    f = [(-11, 13), (11, 13), (7, -13), (-7, -13)]; sd = [(11, 13), (17, 8.5), (11.6, -15.4), (7, -13)]; tp = [(-7, -13), (7, -13), (11.6, -15.4), (-1.6, -15.4)]; o = [shape(f, CREAM, INK, W_), shape(sd, mix(.62), INK, W_), shape(tp, WHITE, INK, W_)]
    for t in (.2, .4, .6, .8): y = -13 + 26 * t; h = 7 + 4 * t; o.append(line([(-h * .78, y), (h * .78, y)], 1.3, INK))
    for t in (.33, .66): a = (7 + 4 * t, -13 + 26 * t); b = (11.6 + 5.4 * t, -15.4 + 23.9 * t); o.append(line([(a[0] + (b[0] - a[0]) * .2, a[1] + (b[1] - a[1]) * .2), (a[0] + (b[0] - a[0]) * .8, a[1] + (b[1] - a[1]) * .8)], 1.1, INK))
    return o
def book():      # open, and nothing on the pages
    L = smooth([(0, -11), (-7, -14), (-15, -13.5), (-22, -11)], 8, False) + [(-22, 13)] + smooth([(-22, 13), (-15, 10.5), (-7, 10), (0, 13)], 8, False); cov = [(-24, -9), (-24, 15.5), (0, 16), (24, 15.5), (24, -9)]
    return [shape(cov, INK), shape(L, CREAM, INK, W_), shape(mir(L, 0), CREAM, INK, W_), line([(0, -11), (0, 13)], 1, INK), line([(-3.4, 11.6), (-3.4, -11.9)], .4, INK), line([(3.4, 11.6), (3.4, -11.9)], .4, INK)]
def chair():     # every chair in Trujillo: back, leather seat, tin nails
    o = [shape([(-13, -25), (-9.6, -25), (-9.6, 24), (-13, 24)], INK), shape([(9.6, -25), (13, -25), (13, 24), (9.6, 24)], INK), circ(-11.3, -26.5, 2.4), circ(11.3, -26.5, 2.4), shape([(-10, -21), (10, -21), (10, -9), (-10, -9)], RED, INK, W_), shape([(-16, 2), (16, 2), (14, -4), (-14, -4)], RED, INK, W_), shape([(-16, 2), (16, 2), (16, 6), (-16, 6)], INK), shape([(-10, 13), (10, 13), (10, 15.4), (-10, 15.4)], INK)]
    o += [circ(-14 + 4 * i, 4, .95, WHITE) for i in range(8)]; o += [circ(x, y, .8, WHITE) for x in (-8.4, 8.4) for y in (-19, -15, -11)]; o += [circ(-5.6 + 3.7 * i, -19.4, .8, WHITE) for i in range(4)]
    return o
def hands():     # the left arm over the right, modelled in clay on a wall, under a niche: after the relief of Kotosh
    def arm(s):
        a = [(-17, -10.5), (-15, -14.5), (-3, -6), (7, 1.5), (14, 4.5), (16.5, 7.4), (14.8, 9), (16, 11), (13.5, 12), (13, 14), (10, 13.4), (8.4, 14.8), (4.4, 10.4), (-5, 1.6)]; q = blob(a, CREAM, INK, W_, 6); f = [line([(9.6, 7.4), (14.4, 9)], .8, INK), line([(8, 9.2), (13.2, 11.8)], .8, INK), line([(6.4, 10.4), (10.2, 13.2)], .8, INK)]
        return f'<g transform="scale({s} 1)">{q}{"".join(f)}</g>'
    return [shape([(-23, -23), (23, -23), (23, 19), (-23, 19)], mix(.3), INK, W_), shape([(-10, -20.5), (10, -20.5), (10, -14), (-10, -14)], INK), arm(-1), arm(1)] + [circ(R.uniform(-22, 22), 19 - R.random() ** 1.6 * 7, R.uniform(.5, 1.0), CREAM) for _ in range(150)]
def barrel():
    l = smooth([(-10, -15), (-13.6, -6), (-14.4, 2), (-13.6, 10), (-10, 18)], 8, False); b = l + mir(l, 0)[::-1]; o = [shape(b, RED, INK, W_)]
    o.append(clip('bar', b, [line([(x, -15), (x * 1.42, 2), (x, 18)], .7, INK) for x in (-7, -2.4, 2.4, 7)] + [line(smooth([(-16, y - 1.2), (0, y + 1), (16, y - 1.2)], 6, False), 2.4, INK) for y in (-8.4, 12)]))
    o.append(f'<ellipse cx="0" cy="-15" rx="10" ry="3.6" fill="{WHITE}" stroke="{INK}" stroke-width="{W_}"/>'); o += [f'<ellipse cx="{R.uniform(-7, 7):.1f}" cy="{-15 + R.uniform(-1.8, 1.8):.1f}" rx="1" ry=".45" fill="{CREAM}" stroke="{INK}" stroke-width=".3" transform="rotate(0)"/>' for _ in range(22)]
    o += [line([(1.5, -15), (2.4, -25), (5, -35)], 1.1, INK)]      # the one ear of wheat
    for i in range(6):
        x, y = 2.9 + i * .55, -26.5 - i * 2.4
        for s in (-1, 1): o.append(f'<ellipse cx="{x + s * 2:.1f}" cy="{y:.1f}" rx="2.3" ry="1.15" fill="{INK}" transform="rotate({-62 if s > 0 else 242} {x + s * 1.2:.1f} {y:.1f})"/>'); o.append(line([(x + s * 2, y - 1), (x + s * 4.6, y - 6)], .4, INK))
    return o
def reeds():     # cut canes standing in a lagoon
    o = []
    for i in range(13): x = -18 + 3 * i + R.uniform(-.5, .5); h = R.uniform(17, 30); o.append(shape([(x - .95, 12), (x - .95, -h + 15), (x + .95, -h + 11), (x + .95, 12)], RED if i % 3 == 1 else INK)); o += [line([(x - 1, 12 - k), (x + 1, 12 - k)], .45, WHITE) for k in range(5, int(h) - 5, 6)]
    return o + [line(smooth([(-21 + 3.5 * j, 12 + k + (.8 if j % 2 else -.8)) for j in range(13)], 5, False), 1, INK) for k in (0, 3.6)]
def altar():     # the cloth, the candles, and under the cloth a small stone
    o = [shape([(-15, -4), (15, -4), (14, 13), (-14, 13)], INK), shape([(-17, -8), (17, -8), (17, -4), (-17, -4)], CREAM, INK, W_)]
    o += [shape(smooth([(-17, -4), (-17, 9), (-11, 11), (-5, 3), (-1, -4)], 6, False), CREAM, INK, W_), shape(smooth([(17, -4), (17, 9), (11, 11), (5, 3), (1, -4)], 6, False), CREAM, INK, W_)]
    for x in (-10, 10): o += [shape([(x - 1, -8), (x - 1, -17), (x + 1, -17), (x + 1, -8)], WHITE, INK, .8), blob([(x, -22.5), (x + 1.5, -19.4), (x, -17.4), (x - 1.5, -19.4)], CREAM, INK, .6)]
    return o + [line([(0, -9), (0, -20)], 1.9, INK), line([(-3.6, -16.4), (3.6, -16.4)], 1.9, INK), blob([(-3.6, 13), (-4, 8), (-2.8, 5), (0, 3.8), (2.8, 5), (4, 8), (3.6, 13)], RED, CREAM, 1, 8), circ(-1.3, 7.6, .6, CREAM), circ(1.3, 7.6, .6, CREAM)]
def hat():       # a soldier's hat and sword; under the brim, a pair of scissors' work: a lock of hair
    br = [(-22, 3), (-14, -1.6), (0, -2.6), (14, -3), (23, -6), (17, 3.6), (4, 7), (-10, 7.4)]; cr = smooth([(-10, 1), (-10.6, -8), (-7, -14), (0, -15), (7, -14), (10, -8), (10.4, .4)], 8, False)
    o = [line([(-20, 16), (22, 9)], 2.6, INK), line([(-20, 16), (22, 9)], 1.3, CREAM), line([(13.6, 4.6), (16.2, 16)], 2.2, INK), circ(25.2, 8.5, 2.5, INK), line([(18, 9.8), (24, 8.7)], 2.4, INK)]
    o += [blob(br, INK, CREAM, .9, 8), shape(cr + [(10.4, 1.6), (-10, 2.2)], INK, CREAM, .9), line([(-10.4, -.6), (0, .6), (10.4, -1)], 2.2, CREAM)]
    return o + [blob([(9, -2), (13, -12), (8, -22), (-3, -25), (4, -20), (5.6, -13)], CREAM, INK, .9, 8), line(smooth([(9, -3), (9.6, -12), (4.4, -20), (-1, -24)], 6, False), .7, INK)]
def frame():     # the painting over the painting, lifted at the corner
    o = [shape([(-16, -20), (16, -20), (16, 20), (-16, 20)], CREAM, INK, W_), shape([(-12.6, -16.6), (12.6, -16.6), (12.6, 16.6), (-12.6, 16.6)], INK, INK, .6)]
    o += [circ(x, y, .9, RED, INK, .4) for x in (-14.3, 14.3) for y in range(-18, 19, 4)] + [circ(x, y, .9, RED, INK, .4) for y in (-18.3, 18.3) for x in range(-10, 11, 4)]
    tri = [(-8, 16.6), (-1.6, -6.6), (1.6, -6.6), (8, 16.6)]; o += [line([(0, -14.5), (0, 16)], 2, mix(.55)), line([(-9, -8.4), (9, -8.4)], 2, mix(.55)), shape(tri, mix(.55))]      # a cross, and the wide skirt the Christ of Cusco wears
    o += [shape([(-12.6, 16.6), (-12.6, 1.4), (5.6, 16.6)], CREAM), shape([(-12.6, 1.4), (5.6, 16.6), (1.6, 2.2)], WHITE, INK, .8), f'<ellipse cx="-7.2" cy="11.4" rx="3.1" ry="1.7" fill="{WHITE}" stroke="{INK}" stroke-width=".9"/>', circ(-7.0, 11.4, 1.35), line(smooth([(-11, 8.6), (-7.4, 7.2), (-4, 8.8)], 5, False), 1, INK)]
    return o
def card():
    return [shape([(-23, -12), (23, -12), (23, 12), (-23, 12)], WHITE, INK, W_)]
def beads(x, y):
    o = []; P = smooth([(x, y), (x + 14, y - 5), (x + 24, y - 18), (x + 40, y - 21), (x + 52, y - 33), (x + 70, y - 35)], 12, False); L = [0]
    for a, b in zip(P, P[1:]): L.append(L[-1] + math.hypot(b[0] - a[0], b[1] - a[1]))
    n = 16
    for i in range(1, n):
        t = L[-1] * i / (n - .5); j = next(k for k in range(1, len(L)) if L[k] >= t); u = (t - L[j - 1]) / (L[j] - L[j - 1]); q = [P[j - 1][k] + (P[j][k] - P[j - 1][k]) * u for k in (0, 1)]; o.append(circ(q[0], q[1], 1.9, CREAM, INK, .8))
    return o
DRAW = dict(die=die, book=book, chair=chair, hands=hands, barrel=barrel, reeds=reeds, altar=altar, hat=hat, frame=frame, card=card)
def layer(off):
    s = f'<path d="{land}" fill="{RED}" fill-rule="evenodd" stroke="{RED}" stroke-width=".2"/><g fill="none" stroke="{INK}" stroke-width=".55" stroke-linejoin="round" opacity="1">' + ''.join(f'<path d="{p}"/>' for p in riv) + f'</g><path d="{lake}" fill="{WHITE}" stroke="{INK}" stroke-width=".55"/>'
    for q in S:
        x, y = XY(q['lat'], q['lon'])
        if q['draw'] == 'beads': s += ''.join(beads(x, y))
        else:
            ox, oy = q['at']; s += line([(x, y), *map(tuple, q.get('via', [])), tuple(q.get('tip', (ox, oy)))], .9, INK); s += g(ox, oy, DRAW[q['draw']](), q.get('turn', 0), q.get('scale', 1))
    for q in S: x, y = XY(q['lat'], q['lon']); k = .55 if q['name'] in ('Lima', 'Huachipa') else 1; s += circ(x, y, 2.5 * k, WHITE) + circ(x, y, 1.7 * k, INK)      # Lima and Huachipa lie 2.6 mm apart
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{off} 18 322 447" width="322mm" height="447mm"><defs><clipPath id="c"><rect x="{off}" y="18" width="322" height="447"/></clipPath></defs><g clip-path="url(#c)">{s}</g></svg>'
st = R.getstate()
for n, off in (('n08-peru', 10), ('n09-peru', 332)): R.setstate(st); open(f'{OUT}/{n}.svg', 'w').write(layer(off))
for q in S: print(q['name'], [round(c, 1) for c in XY(q['lat'], q['lon'])])

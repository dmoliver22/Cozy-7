"""Pages 8 and 9: Egypt as a letter. The Nile is a line of ink that runs from an inkpot in the south into a black sea.
python3 -P art/n08_ink.py <geo dir> images      writes n08-ink-L.svg, n08-ink-R.svg (each 332 x 447 mm, page x 0..332, y 18..465) and art/n08_ink.json (mm per place)
Coast, Nile and Red Sea: Natural Earth 1:10m (public domain). No borders and no names of countries: everything that is land is paper."""
import json, math, sys, os, random
G, OUT = sys.argv[1], sys.argv[2]; HERE = os.path.dirname(os.path.abspath(__file__))
from shapely.geometry import shape, box, LineString, Polygon, MultiPolygon
from shapely.ops import unary_union
INK, CREAM, RED = '#141211', '#faf4e6', '#B5121B'
W, H, Y0 = 664.0, 447.0, 18.0
# equirectangular at 27 N is within 2 % here and keeps north up everywhere
LAT_TOP, Y_TOP, MMKM = 31.6, 92.0, .352      # latitude 31.6 lies 92 mm under the top of the frame
LON0, X0 = 31.25, 366.0      # the whole river lies on the right-hand page; the fold runs between Alexandria and Rosetta
def P(lat, lon): return (X0 + (lon - LON0) * 111.32 * math.cos(math.radians(27)) * MMKM, Y_TOP + (LAT_TOP - lat) * 110.8 * MMKM)
def load(n): return json.load(open(f'{G}/{n}.geojson', encoding='utf-8'))['features']
def ll(x, y): return (LAT_TOP - (y - Y_TOP) / (110.8 * MMKM), LON0 + (x - X0) / (111.32 * math.cos(math.radians(27)) * MMKM))
lat1, lon0 = ll(0, 0); lat0, lon1 = ll(W, H); view = box(lon0 - 1, lat0 - 1, lon1 + 1, lat1 + 1)
def tr(g):
    from shapely import transform
    import numpy as np
    return transform(g, lambda c: np.array([P(y, x) for x, y in c]))
land = unary_union([shape(f['geometry']).buffer(0).intersection(view) for f in load('ne_10m_admin_0_countries') if shape(f['geometry']).intersects(view)])
frame = box(0, 0, W, H)
L = tr(land).intersection(frame).buffer(.25).buffer(-.25)
sea = frame.difference(L)
nile = []
for f in load('ne_10m_rivers_lake_centerlines'):
    p = f['properties']; g = shape(f['geometry'])
    if g.intersects(view) and (p.get('name') or '') and any(k in (p.get('name') or '') + (p.get('name_alt') or '') for k in ('Nile', 'Nil', 'Rosetta', 'Damietta', 'Rashid', 'Bahr')):
        nile.append((p['name'], g.intersection(view)))

def smooth(p, n=3):
    for _ in range(n):
        q = [p[0]]
        for a, b in zip(p, p[1:]): q += [(.75*a[0]+.25*b[0], .75*a[1]+.25*b[1]), (.25*a[0]+.75*b[0], .25*a[1]+.75*b[1])]
        p = q + [p[-1]]
    return p
def resample(p, step):
    l = LineString(p); n = max(2, int(l.length / step)); return [tuple(l.interpolate(i / n, normalized=True).coords[0]) for i in range(n + 1)]
R = random.Random(8)
def stroke(p, w0, w1, wob=.16, step=.7):
    """An ink line of changing width: a chain of discs, joined."""
    q = resample(smooth(p), step); n = len(q); ph = [R.uniform(0, 6.28) for _ in range(4)]
    out = []
    for i, (x, y) in enumerate(q):
        t = i / max(1, n - 1); w = (w0 + (w1 - w0) * t) * (1 + wob * math.sin(i * .11 + ph[0]) * math.sin(i * .037 + ph[1]) + .06 * math.sin(i * .53 + ph[2]))
        out.append((x, y, w))
    parts = []
    from shapely.geometry import Point
    for a, b in zip(out, out[1:]): parts.append(unary_union([Point(a[:2]).buffer(a[2] / 2, 12), Point(b[:2]).buffer(b[2] / 2, 12)]).convex_hull)
    return unary_union(parts)
def pts(*ll): return [P(a, b) for a, b in ll]
def river():
    main = []
    for n, g in nile:
        if n == 'Nile': main += [list(l.coords) for l in (g.geoms if g.geom_type.startswith('Multi') else [g])]
    main = [[P(b, a) for a, b in l] for l in main if len(l) > 1]
    from shapely.ops import linemerge
    m = linemerge([LineString(l) for l in main]); m = [m] if m.geom_type == 'LineString' else list(m.geoms)
    return m
def path(g, o=0):
    polys = [g] if g.geom_type == 'Polygon' else [q for q in g.geoms if q.geom_type == 'Polygon']
    d = ''
    for q in polys:
        for r in [q.exterior, *q.interiors]: d += 'M' + 'L'.join(f'{x - o:.2f} {y:.2f}' for x, y in r.coords[:-1]) + 'Z'
    return d
PLACES = {'Alexandria': (31.20, 29.92), 'Cairo': (30.01, 31.23), 'Memphis': (29.87, 31.21), 'Karanis': (29.52, 30.90), 'Philadelphia': (29.45, 31.08), 'Fayum': (29.31, 30.84), 'El-Hiba': (28.80, 30.92), 'Oxyrhynchus': (28.54, 30.66), 'Thebes': (25.73, 32.60), 'Aswan': (24.09, 32.90)}
LEAD = {'Karanis': (38.8, 170.2), 'Philadelphia': (38.8, 175.3), 'Fayum': (38.8, 180.3), 'Oxyrhynchus': (22.6, 211.3)}   # a hairline from the dot to its name, page 9 (names: poster/letters.mjs)
def dots(o):
    r = ''
    for n, (u, v) in LEAD.items():
        x, y = P(*PLACES[n])
        if o: r += f'<path d="M{x - o:.2f} {y:.2f}L{u} {v}" stroke="{INK}" stroke-width=".45"/>'
    for n, (a, b) in PLACES.items():
        x, y = P(a, b)
        if -3 < x - o < 335: r += f'<circle cx="{x - o:.2f}" cy="{y:.2f}" r="1.75" fill="{INK}" stroke="{CREAM}" stroke-width=".7"/>'
    return r
if __name__ == '__main__':
    print('view', round(lat0, 2), round(lat1, 2), round(lon0, 2), round(lon1, 2)); print([(n, g.geom_type, round(g.length, 2), [round(v, 2) for v in g.bounds]) for n, g in nile])
    m = river(); print([(round(l.length), [round(v) for v in l.bounds]) for l in m])
    ink = [stroke(list(l.coords), 2.6, 2.6) for l in m]
    for n, g in nile:
        if 'Branch' in n: ink.append(stroke([P(b, a) for a, b in g.coords], 2.2, 1.7))
    I = unary_union([sea.buffer(0), *ink]).intersection(frame)
    for side, o in (('L', 0), ('R', 332)):
        s = I.intersection(box(o, 0, o + 332, H))
        x0 = 10 if side == 'L' else 0             # framed: 10 mm of white paper at the outer edges
        open(f'{OUT}/n08-ink-{side}.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x0} 0 322 {H}" width="322mm" height="{H}mm"><rect x="{x0}" width="322" height="{H}" fill="{CREAM}"/><path d="{path(s, o)}" fill="{RED}" fill-rule="evenodd"/>{dots(o)}</svg>')

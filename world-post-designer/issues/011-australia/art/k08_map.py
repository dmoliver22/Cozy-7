"""Pages 8 and 9: Australia across the fold. Black: the land today (Natural Earth 1:10m). Red: the shelf, sea less than 200 m deep
(everything that Natural Earth's 200 m depth polygons, ne_10m_bathymetry_K_200, leave out). Two sheets, 322 x 447 mm.
Usage: python3 -P art/k08_map.py <out folder> <folder with the map layers> <ne_10m_bathymetry_K_200.shp>"""
import sys, os, json, math, struct; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from flat import *
import numpy as np
from shapely.geometry import shape as gs, box as sbox, Polygon, Point
from shapely.ops import transform as tf, unary_union
M, SHELF = sys.argv[2], sys.argv[3]
FOLD, LON0, KD, TOP = 322, 131.9, 12.35, -9.0          # the fold stands at 131.9 E; 12.35 mm to a degree of latitude; the sheet begins a little south of 9 S
r = math.radians; s1, s2 = r(18), r(36); n = (math.sin(s1) + math.sin(s2)) / 2; cc = math.cos(s1) ** 2 + 2 * n * math.sin(s1)
rho = lambda la: math.sqrt(cc - 2 * n * math.sin(r(-la))) / n
K = KD * 180 / math.pi; R0 = rho(TOP)
def raw(lo, la): t = n * r(lo - 134); return K * rho(la) * math.sin(t), K * (R0 - rho(la) * math.cos(t))
X0 = FOLD - raw(LON0, -25)[0]; Y0 = 0
def pt(lo, la): x, y = raw(lo, la); return X0 + x, Y0 + y
pj = lambda x, y, z=None: tuple(zip(*[pt(a, b) for a, b in zip(x, y)])) if hasattr(x, '__len__') else pt(x, y)
def polys(g): return [g] if g.geom_type == 'Polygon' else [q for q in getattr(g, 'geoms', []) if q.geom_type == 'Polygon']
def path(q): return ''.join('M' + 'L'.join(f'{x:.2f} {y:.2f}' for x, y in rg.coords[:-1]) + 'Z' for rg in [q.exterior, *q.interiors])
def area(g, fill, tol=.06, least=.0): return ''.join(f'<path d="{path(q)}" fill="{fill}" fill-rule="evenodd"/>' for q in polys(g.simplify(tol)) if q.area > least)
W = sbox(105, -47, 161, -5)
ll = [gs(f['geometry']).intersection(W) for nm in ('ne_10m_admin_0_countries', 'ne_10m_minor_islands') for f in json.load(open(f'{M}/{nm}.geojson'))['features'] if gs(f['geometry']).intersects(W)]
ll = polys(unary_union(ll))
land = [(q, tf(pj, q)) for q in ll]
# the shelf
def shp(fn):
    d = open(fn, 'rb').read(); p = 100
    while p < len(d):
        L = struct.unpack('>i', d[p + 4:p + 8])[0] * 2; c = d[p + 8:p + 8 + L]; p += 8 + L
        if struct.unpack('<i', c[:4])[0] not in (5, 15): continue
        x0, y0, x1, y1 = struct.unpack('<4d', c[4:36]); np_, nn = struct.unpack('<2i', c[36:44]); parts = list(struct.unpack(f'<{np_}i', c[44:44 + 4 * np_])) + [nn]
        if x1 < 105 or x0 > 161 or y1 < -47 or y0 > -5: continue
        v = np.frombuffer(c[44 + 4 * np_:44 + 4 * np_ + 16 * nn], '<f8').reshape(-1, 2); yield [v[a:b] for a, b in zip(parts, parts[1:])]
deep = Polygon()
for rings in shp(SHELF):
    for k in rings: deep = deep.symmetric_difference(Polygon(k).buffer(0).intersection(W))
sh = unary_union([q for q in polys(W.difference(deep)) if q.contains(Point(134, -24)) or q.intersects(Point(146.5, -42).buffer(.2))])
shelf = tf(pj, sh); shelf = unary_union([Polygon(q.exterior, [h for h in q.interiors if Polygon(h).area > 45]) for q in polys(shelf)]).buffer(-.08, join_style=2).buffer(.08, join_style=2); sheet = sbox(0, 0, 644, 447)
print('shelf', [round(v) for v in shelf.bounds], 'Australia', [round(v) for v in max(land, key=lambda t: t[1].area if t[0].centroid.y < -12 else 0)[1].bounds])
def mine(q): c = q.centroid; return (c.y < -10.75 and not (c.x > 147 and c.y > -12)) or (c.y < -9.15 and 141.5 < c.x < 144.6)           # Australia and its islands; the rest is New Guinea, Timor and their neighbours
au = unary_union([g for q, g in land if mine(q) and q.intersects(sh.buffer(.6))]); other = unary_union([g for q, g in land if not mine(q)])
o = [area(shelf.intersection(sheet), RED), area(other.intersection(shelf.buffer(4)).intersection(sheet), mix(.62), least=.2), area(au.intersection(sheet), INK)]
# islands too small to see at this size get a dot of their own: the Torres Strait and the reef islands
small = [g.centroid for q, g in land if mine(q) and g.area < .5 and sheet.contains(g.centroid) and g.centroid.within(shelf.buffer(3)) and q.centroid.x > 141.3 and q.centroid.y > -11]
o += [circ(p.x, p.y, .55, INK) for p in small]
P = {k: pt(*v) for k, v in dict(noongar=(115.5, -32.0), gaagudju=(133.0, -12.3), pennefather=(141.72, -12.23), mer=(144.05, -9.92), yidinji=(145.99, -16.93), albert=(146.69, -38.67), cox=(146.23, -43.49), boandik=(140.70, -38.05), ngurunderi=(138.7, -35.6)).items()}
P['noongar'] = (P['noongar'][0] - 4, P['noongar'][1]); P['gaagudju'] = (338.5, P['gaagudju'][1]); P['cox'] = (P['cox'][0], 427.5)          # the first is moved 5 mm off the fold, the second 2 mm up from the foot
print({k: (round(x), round(y)) for k, (x, y) in P.items()})
C = {k: pt(*v) for k, v in dict(Perth=(115.86, -31.95), Darwin=(130.84, -12.46), Brisbane=(153.03, -27.47), Sydney=(151.21, -33.87), Melbourne=(144.96, -37.81), Adelaide=(138.60, -34.93)).items()}
print({k: (round(x, 1), round(y, 1)) for k, (x, y) in C.items()})
o += [circ(x, y, 1.15, CREAM) for x, y in C.values()]
a, b = (267, 356), P['ngurunderi']; o.append(f'<path d="M{a[0]} {a[1]} L{b[0]:.1f} {b[1]:.1f}" stroke="{INK}" stroke-width=".45"/>')     # story 9 stands on the other page: a line leads to its number
o += [circ(x, y, 5.1, mix(1), INK, .5) for x, y in P.values()]
body = ''.join(o)
for nm, x in (('k08-map', 0), ('k09-map', 322)):
    open(f'{sys.argv[1]}/{nm}.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x} 0 322 447">{body}</svg>')

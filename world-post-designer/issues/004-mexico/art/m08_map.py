"""Pages 8 and 9: Mexico as the native painters of about 1580 drew land: hills for towns, footprints for roads, a band of water round it all. Our own drawing.
Coastline: Natural Earth 1:10m (public domain). No borders are drawn. Spread coordinates in mm; the panel is x 10-654, y 18-465.
python3 -P art/m08_map.py <ne_10m_admin_0_countries.geojson> images poster"""
import sys, os, math, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from shapely.geometry import shape, box, LineString
from shapely.ops import unary_union
from shapely import transform
from signs import foot, INK, CREAM, RED
GEO, OUT, POST = sys.argv[1:4]; WHITE = '#ffffff'; S = 22.0; C = math.cos(math.radians(23))
proj = lambda lat, lon: (332 + (lon + 102) * C * S, 233 - (lat - 23.5) * S)
cl = box(-125, 5, -78, 42); fs = json.load(open(GEO))['features']
land = unary_union([shape(f['geometry']).buffer(0).intersection(cl) for f in fs if shape(f['geometry']).intersects(cl)])
land = transform(land, lambda c: np.array([proj(y, x) for x, y in c])).buffer(.6).buffer(-.6).simplify(.3)
P = box(10, 18, 654, 465); big = unary_union([g for g in getattr(land, 'geoms', [land]) if g.area > 400]).buffer(0)
big = big.buffer(2.2).buffer(-3.6).buffer(1.4); big = unary_union([type(g)(g.exterior) for g in getattr(big, 'geoms', [big])])                              # the painter's hand: no small inlets
sea = big.buffer(7.2).difference(big).intersection(P); L = big.intersection(P)
def d(g):
    o = ''
    for p in getattr(g, 'geoms', [g]):
        if p.geom_type != 'Polygon' or p.area < .5: continue
        for r in [p.exterior, *p.interiors]: o += 'M' + 'L'.join('%.1f %.1f' % c for c in r.coords) + 'Z'
    return o
def spiral(x, y, r, a, m): return 'M' + 'L'.join('%.2f %.2f' % (x + r * (1 - i / 34 * .86) * math.cos(a + m * i / 34 * 3.3 * math.pi), y + r * (1 - i / 34 * .86) * math.sin(a + m * i / 34 * 3.3 * math.pi)) for i in range(35))
o = [f'<path d="M10 18H654V465H10Z" fill="{CREAM}"/>', f'<path d="{d(sea)}" fill="{INK}" fill-rule="evenodd"/>', f'<path d="{d(L)}" fill="{WHITE}" fill-rule="evenodd"/>', f'<path d="{d(L)}" fill="none" stroke="{INK}" stroke-width=".9" stroke-linejoin="round"/>']
curls = ''; used = []
mid = big.buffer(3.7)
for g in getattr(mid, 'geoms', [mid]):
    for ring in [g.exterior, *g.interiors]:
        n = int(ring.length / 6.4); m = 1
        for i in range(n):
            q = ring.interpolate((i + .5) * ring.length / n)
            if not (13 < q.x < 651 and 21 < q.y < 462) or abs(q.x - 332) < 3.4 or not sea.contains(q.buffer(2.5)) or any((q.x - a) ** 2 + (q.y - b) ** 2 < 32 for a, b in used): continue
            t = ring.interpolate(((i + .5) * ring.length / n + .5) % ring.length); used.append((q.x, q.y)); curls += spiral(q.x, q.y, 2.35, math.atan2(t.y - q.y, t.x - q.x), m); m = -m
o.append(f'<path d="{curls}" fill="none" stroke="{CREAM}" stroke-width=".55" stroke-linecap="round" stroke-linejoin="round"/>')
def hill(x, y, h):
    k = h / 100
    b = 'M-33 -12C-20 -20 -33 -28 -33 -40C-33 -47 -40 -50 -38 -58C-37 -66 -31 -66 -31 -72C-29 -92 -14 -101 0 -101S29 -92 31 -72C31 -66 37 -66 38 -58C40 -50 33 -47 33 -40C33 -28 20 -20 33 -12Z'
    s = (f'<path d="{b}" fill="{WHITE}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
         f'<path d="M-46 0H46V-12H-46Z" fill="{RED}" stroke="{INK}" stroke-width="5.5" stroke-linejoin="round"/>'
         + ''.join(f'<path d="M{s*31} -12C{s*46} -14 {s*56} -24 {s*48} -32C{s*41} -38 {s*33} -31 {s*40} -25" fill="none" stroke="{INK}" stroke-width="5.5" stroke-linecap="round"/>' for s in (-1, 1)))
    return f'<g transform="translate({x:.2f} {y:.2f}) scale({k:.4f})">{s}</g>'
T = [('Fresnillo', 23.17, -102.87, 0, 0), ('Tlaltenango', 21.78, -103.31, 0, 0), ('Tamazula', 19.68, -103.25, -3, 4), ('Pátzcuaro', 19.51, -101.61, 12, 11), ('Cuitzeo', 19.97, -101.14, 13, 0), ('Querétaro', 20.59, -100.39, 10, -4),
     ('Huejutla', 21.14, -98.42, 1, 0), ('Tetela', 18.89, -98.73, 8, 1), ('Tepoztlán', 18.98, -99.10, -7, 2), ('Ajuchitlán', 18.15, -100.49, -4, 5), ('Ayutla', 16.96, -99.10, 0, 1), ('San Pablo Coatlán', 16.22, -96.78, -5, -4),
     ('Huatulco', 15.83, -96.32, 11, -2), ('Santa María de la Victoria', 18.5, -92.6, 0, 8), ('Tekit', 20.53, -89.33, -4, 3), ('Tulum', 20.21, -87.43, -2, 11), ('Dzonot', 21.14, -88.15, 0, 5), ('Kampocolché', 19.9, -88.3, -7, 18)]
pos = [(n, *[a + b for a, b in zip(proj(la, lo), (dx, dy))]) for n, la, lo, dx, dy in T]
# the road through the answers: footprints from town to town, in the order of the numbers
def road(a, b, bend):
    (x0, y0), (x1, y1) = a, b; dx, dy = x1 - x0, y1 - y0; q = math.hypot(dx, dy); c = ((x0 + x1) / 2 - dy / q * bend, (y0 + y1) / 2 + dx / q * bend)
    A = [((1 - t) ** 2 * x0 + 2 * t * (1 - t) * c[0] + t * t * x1, (1 - t) ** 2 * y0 + 2 * t * (1 - t) * c[1] + t * t * y1) for t in [i / 60 for i in range(61)]]
    l = LineString(A); return l
HH, r = 15.5, []
hills = [box(x - 9.4, y - HH - 1.6, x + 9.4, y + 2) for _, x, y in pos]; left = True
bends = [2, 6, 4, 2, 2, 5, -7, 0, 4, 5, 6, 0, 12, 14, 7, 3, 4]
for i in range(len(pos) - 1):
    a, b = pos[i][1:], pos[i + 1][1:]; l = road((a[0], a[1] - 3), (b[0], b[1] - 3), bends[i]); D = 0
    while D < l.length:
        p = l.interpolate(D); t = l.interpolate(min(l.length, D + .4)); t0 = l.interpolate(max(0, D - .4)); D += 4.0
        if any(h.contains(p) for h in hills) or abs(p.x - 332) < 2.2 or sea.buffer(1).contains(p): left = not left; continue
        dx, dy = t.x - t0.x, t.y - t0.y; q = math.hypot(dx, dy) or 1; s = -1 if left else 1
        r.append(foot(p.x - dy / q * 1.15 * s, p.y + dx / q * 1.15 * s, math.degrees(math.atan2(dx, -dy)), 4.3, left)); left = not left
o += r; o += [hill(x, y, HH) for _, x, y in pos]
# the key, in the empty north: a hill, a road, the water
o.append(hill(352, 127, HH)); k = LineString([(343, 144), (361, 140)])
for i in range(5):
    p = k.interpolate(i * 4.2 + .6); s = -1 if i % 2 else 1; o.append(foot(p.x + .25 * s, p.y + 1.15 * s, 77, 4.3, i % 2 == 1))
o.append(f'<path d="M345 155.4H359.5" stroke="{INK}" stroke-width="7.2" stroke-linecap="round"/><path d="{spiral(346.2,155.4,2.35,2.6,1)}{spiral(352.3,155.4,2.35,2.6,-1)}{spiral(358.4,155.4,2.35,2.6,1)}" fill="none" stroke="{CREAM}" stroke-width=".55" stroke-linecap="round"/>')
body = ''.join(o)
for n, x in (('L', 10), ('R', 332)): open(f'{OUT}/m08-map-{n}.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x} 18 322 447">{body}</svg>')
json.dump({n: [round(x, 2), round(y, 2)] for n, x, y in pos}, open(POST + '/n08-towns.json', 'w'), ensure_ascii=False)
free = P.difference(big.buffer(8.6)); json.dump([[[round(a, 1), round(b, 1)] for a, b in g.exterior.simplify(1).coords] for g in getattr(free, 'geoms', [free]) if g.area > 2000], open('/tmp/claude-0/s/504754327388/scratchpad/mexico/ex/free.json', 'w'))
print(len(r), 'footprints'); open('/tmp/claude-0/s/504754327388/scratchpad/mexico/ex/map.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="10 18 644 447">{body}</svg>')

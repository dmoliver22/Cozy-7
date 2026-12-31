"""Pages 8 and 9: Mexico as the native painters of about 1580 drew land: hills for towns, footprints for roads, a band of water round it all. Our own drawing.
Coastline: Natural Earth 1:10m (public domain). No borders are drawn. Spread coordinates in mm; the panel is x 10-654, y 18-465.
python3 -P art/m08_map.py <ne_10m_admin_0_countries.geojson> images poster"""
import sys, os, math, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from shapely.geometry import shape, box, LineString, Point, Polygon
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
big = unary_union([big, Polygon([(594, 450), (700, 440), (700, 540), (640, 540), (624, 482), (612, 467), (602, 459.5)]), Point(597.5, 398.5).buffer(6.5)]).buffer(3).buffer(-3)                      # the coast leaves the sheet cleanly at the foot (it would run along the frame for 25 mm), and no blind inlet at the Gulf of Honduras
sea = big.buffer(7.2).difference(big).intersection(P); L = big.intersection(P)
def d(g):
    o = ''
    for p in getattr(g, 'geoms', [g]):
        if p.geom_type != 'Polygon' or p.area < .5: continue
        for r in [p.exterior, *p.interiors]: o += 'M' + 'L'.join('%.1f %.1f' % c for c in r.coords) + 'Z'
    return o
def spiral(x, y, r, a, m): return 'M' + 'L'.join('%.2f %.2f' % (x + r * (1 - i / 34 * .86) * math.cos(a + m * i / 34 * 3.3 * math.pi), y + r * (1 - i / 34 * .86) * math.sin(a + m * i / 34 * 3.3 * math.pi)) for i in range(35))
o = [f'<path d="M10 18H654V465H10Z" fill="{WHITE}"/>', f'<path d="{d(sea)}" fill="{INK}" fill-rule="evenodd"/>', f'<path d="{d(L)}" fill="{CREAM}" fill-rule="evenodd"/>', f'<path d="{d(L)}" fill="none" stroke="{INK}" stroke-width=".9" stroke-linejoin="round"/>']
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
def hill(x, y, h, f=WHITE):
    k = h / 100
    b = 'M-33 -12C-20 -20 -33 -28 -33 -40C-33 -47 -40 -50 -38 -58C-37 -66 -31 -66 -31 -72C-29 -92 -14 -101 0 -101S29 -92 31 -72C31 -66 37 -66 38 -58C40 -50 33 -47 33 -40C33 -28 20 -20 33 -12Z'
    s = (f'<path d="{b}" fill="{f}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
         f'<path d="M-46 0H46V-12H-46Z" fill="{RED}" stroke="{INK}" stroke-width="5.5" stroke-linejoin="round"/>'
         + ''.join(f'<path d="M{s*31} -12C{s*46} -14 {s*56} -24 {s*48} -32C{s*41} -38 {s*33} -31 {s*40} -25" fill="none" stroke="{INK}" stroke-width="5.5" stroke-linecap="round"/>' for s in (-1, 1)))
    return f'<g transform="translate({x:.2f} {y:.2f}) scale({k:.4f})">{s}</g>'
# twelve towns of the eighteen first chosen; the crowded middle is drawn wider than it is, as the painters did
T = [('Fresnillo', 302, 243), ('Tamazula', 296, 316), ('Pátzcuaro', 357, 347), ('Cuitzeo', 354, 313), ('Querétaro', 386, 296), ('Tetela', 421, 326),
     ('Tepoztlán', 391, 331), ('Ajuchitlán', 381, 367), ('San Pablo Coatlán', 437, 385), ('Tekit', 580, 309), ('Dzonot', 610, 299), ('Kampocolché', 600, 343)]
HH, NM = 17.0, 7.2
WAY = [[(302, 252), (299, 268), (295, 284), (294, 297)], [(308, 313), (322, 323), (342, 336)], [(355, 328), (354, 322)], [(365.5, 305), (372, 300)], [(398, 290), (410, 293), (418, 300), (421, 306)],
       [(410, 322), (403, 324)], [(389, 340), (386, 344), (383, 349)], [(393, 362), (404, 366), (414, 371), (425, 377)], [(449, 382), (480, 384), (510, 377), (540, 361), (562, 343), (575, 326), (578, 319)], [(592, 304), (600, 299)], [(612, 307), (611, 316), (606, 323)]]
hills = [box(x - 10.6, y - HH - 1, x + 10.6, y + NM) for _, x, y in T]
for w in WAY:
    l = LineString(w); l = LineString(l.simplify(0).coords)
    n = max(2, round(l.length / 4.8)); left = True
    P_ = [l.interpolate(i / 40, normalized=True) for i in range(41)]
    for _ in range(4): P_ = [P_[0]] + [type(P_[0])((a.x + b.x + c.x) / 3, (a.y + b.y + c.y) / 3) for a, b, c in zip(P_, P_[1:], P_[2:])] + [P_[-1]]
    l = LineString([(p.x, p.y) for p in P_])
    for i in range(n):
        D = l.length * (i + .5) / n; p = l.interpolate(D); t = l.interpolate(min(l.length, D + .5)); t0 = l.interpolate(max(0, D - .5))
        if abs(p.x - 332) < 2.4: left = not left; continue
        dx, dy = t.x - t0.x, t.y - t0.y; q = math.hypot(dx, dy) or 1; s = -1 if left else 1
        o.append(foot(p.x - dy / q * 1.4 * s, p.y + dx / q * 1.4 * s, math.degrees(math.atan2(dx, -dy)), 5.4, left)); left = not left
pos = T
o += [hill(x, y, HH, RED if n == 'Tepoztlán' else WHITE) for n, x, y in T]
bad = [n for (n, *_), h in zip(T, hills) if sea.buffer(.4).intersects(box(h.bounds[0], h.bounds[1] + 1, h.bounds[2], h.bounds[3] - NM))]; print('hills in the water:', bad)
body = ''.join(o)
for n, x in (('L', 10), ('R', 332)): open(f'{OUT}/m08-map-{n}.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x} 18 322 447">{body}</svg>')
json.dump({n: [round(x, 2), round(y, 2)] for n, x, y in pos}, open(POST + '/n08-towns.json', 'w'), ensure_ascii=False)
free = P.difference(big.buffer(8.6)); json.dump([[[round(a, 1), round(b, 1)] for a, b in g.exterior.simplify(1).coords] for g in getattr(free, 'geoms', [free]) if g.area > 2000], open('/tmp/claude-0/s/504754327388/scratchpad/mexico/ex/free.json', 'w'))
open('/tmp/claude-0/s/504754327388/scratchpad/mexico/ex/map.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="10 18 644 447">{body}</svg>')

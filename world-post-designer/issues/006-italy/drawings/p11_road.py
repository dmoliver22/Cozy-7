"""Page 11: the battlefield of Solferino and the road of the wounded to Brescia, 24-30 June 1859.
Places: GeoNames (CC BY 4.0), the IT extract read 29 Dec 2026 (populated places, PPLA2/PPLA3/PPL). Lake Garda and the Mincio:
Natural Earth 1:10m (public domain). Everything the map says about 1859 comes from Henry Dunant, A Memory of Solferino, in the
English translation of 1911 (Gutenberg #50968, public domain):
- the allied orders for 24 June: the Sardinians from Desenzano to Pozzolengo; Baraguey d'Hilliers on Solferino, MacMahon on
  Cavriana, Niel to Guidizzolo, Canrobert to Medole, the Guard to Castiglione; the Austrians held "all the heights between Pozzolengo,
  Solferino, Cavriana and Guidizzolo", their right at Cavriana, Pozzolengo and San Martino, their left near Volta, Guidizzolo, Medole;
- "The line of battle is ten miles long"; prisoners and wounded sent to Brescia "through Castiglione and Montechiaro";
- Castiglione, the Chiesa Maggiore: "Nearly five hundred soldiers are crowded together on the straw";
- Montechiaro: "three small hospitals are under the care of the women of the people"; Guidizzolo: "about one thousand invalids are
  placed in a large castle"; Volta: "some hundreds of Austrians" in an old monastery; Brescia: population "forty thousand ...
  suddenly almost doubled".
The roads are drawn straight: the map shows which way the wounded went, not the line of the road.
Run: python3 p11_road.py out.svg"""
import sys, os, json, math
sys.path.insert(0, os.path.dirname(__file__))
from common import INK, RED, SOFT, PALE, SAND, CRUMB, CLAY, GRAVEL, PINK, start, text, P, finish

SCR = os.environ.get('SCR', '/tmp/claude-0/s/504754327388/scratchpad')
NE = os.environ.get('NE', f'{SCR}/geo')
W, H, o = start('206.67x146')
o[1] = f'<rect width="{W}" height="{H}" fill="{SAND}"/>'
LON0, LAT1 = 10.150, 45.588                    # the top-left corner
S = 1000 / 225000 * 1000                        # mm on the map per km: 1:225,000
KX, KY = 111.32 * math.cos(math.radians(45.42)), 110.57
def pr(lat, lon): return ((lon - LON0) * KX * S, (LAT1 - lat) * KY * S)

PL = {  # GeoNames
    'Brescia': (45.53558, 10.21472), 'Rezzato': (45.51182, 10.31731), 'Castenedolo': (45.4743, 10.29131),
    'Calcinato': (45.45739, 10.40949), 'Montichiari': (45.41317, 10.39799), 'Ghedi': (45.40204, 10.27681),
    'Carpenedolo': (45.36169, 10.43124), 'Castiglione delle Stiviere': (45.3902, 10.48619), 'Lonato': (45.46079, 10.47732),
    'Desenzano': (45.47127, 10.53559), 'Sirmione': (45.49744, 10.60507), 'Peschiera': (45.43912, 10.68614),
    'San Martino': (45.43832, 10.60053), 'Pozzolengo': (45.40515, 10.6304), 'Solferino': (45.37236, 10.56648),
    'Cavriana': (45.34766, 10.59598), 'Medole': (45.32588, 10.51357), 'Guidizzolo': (45.32056, 10.57801),
    'Volta Mantovana': (45.32192, 10.65891), 'Monzambano': (45.38534, 10.69331), 'Castel Goffredo': (45.29403, 10.473),
}
def xy(name): return pr(*PL[name])

def jload(p): return json.load(open(p, encoding='utf-8'))

# ---- Lake Garda and the Mincio (Natural Earth)
for f in jload(f'{NE}/ne_10m_lakes.geojson')['features']:
    if 'Garda' in (f['properties'].get('name') or ''):
        ring = [pr(la, lo) for lo, la in f['geometry']['coordinates'][0]]
        o.append('<clipPath id="lake"><polygon points="' + P(ring) + '"/></clipPath>')
        o.append(f'<polygon points="{P(ring)}" fill="#fff" stroke="none"/>')
        for k in range(0, 40):                          # water lines
            yy = 1.2 + k * 1.6
            o.append(f'<line x1="0" y1="{yy:.2f}" x2="{W}" y2="{yy:.2f}" stroke="{PALE}" stroke-width="0.14" clip-path="url(#lake)"/>')
        o.append(f'<polygon points="{P(ring)}" fill="none" stroke="{SOFT}" stroke-width="0.3"/>')
for f in jload(f'{NE}/ne_10m_rivers_lake_centerlines.geojson')['features']:
    if 'Mincio' in (f['properties'].get('name') or ''):
        g = f['geometry']; lines = [g['coordinates']] if g['type'] == 'LineString' else g['coordinates']
        for ln in lines:
            o.append(f'<polyline points="{P([pr(la, lo) for lo, la in ln])}" fill="none" stroke="{SOFT}" stroke-width="0.45"/>')

# ---- the battlefield: the ground between the villages the two armies fought over, shaded pink

pts = [xy(n) for n in ('San Martino', 'Pozzolengo', 'Cavriana', 'Guidizzolo', 'Medole', 'Solferino')]
def hull(ps):
    ps = sorted(set(ps))
    def cross(o_, a, b): return (a[0] - o_[0]) * (b[1] - o_[1]) - (a[1] - o_[1]) * (b[0] - o_[0])
    lo, up = [], []
    for p in ps:
        while len(lo) >= 2 and cross(lo[-2], lo[-1], p) <= 0: lo.pop()
        lo.append(p)
    for p in reversed(ps):
        while len(up) >= 2 and cross(up[-2], up[-1], p) <= 0: up.pop()
        up.append(p)
    return lo[:-1] + up[:-1]
from shapely.geometry import MultiPoint
blob = MultiPoint(pts).convex_hull.buffer(1.4 * S, quad_segs=12)   # 1.4 km round the villages
grow = list(blob.exterior.coords)[:-1]
def smooth(pts):
    n = len(pts); d = f'M{pts[0][0]:.2f},{pts[0][1]:.2f}'
    for i in range(n):
        p0, p1, p2, p3 = pts[i - 1], pts[i], pts[(i + 1) % n], pts[(i + 2) % n]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6); c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d += f' C{c1[0]:.2f},{c1[1]:.2f} {c2[0]:.2f},{c2[1]:.2f} {p2[0]:.2f},{p2[1]:.2f}'
    return d + ' Z'
o.append(f'<polygon points="{P(grow)}" fill="{PINK}" stroke="{RED}" stroke-width="0.25" stroke-dasharray="1.2 0.8"/>')

# ---- the allied advance on the morning of 24 June: thin arrows
def arrow(a, b, cut0=3.0, cut1=3.2, col=INK, w=0.35):
    (x0, y0), (x1, y1) = a, b; d = math.hypot(x1 - x0, y1 - y0); ux, uy = (x1 - x0) / d, (y1 - y0) / d
    xa, ya = x0 + ux * cut0, y0 + uy * cut0; xb, yb = x1 - ux * cut1, y1 - uy * cut1
    o.append(f'<line x1="{xa:.2f}" y1="{ya:.2f}" x2="{xb - ux * 1.2:.2f}" y2="{yb - uy * 1.2:.2f}" stroke="{col}" stroke-width="{w}"/>')
    px, py = -uy, ux
    o.append(f'<polygon points="{P([(xb, yb), (xb - ux * 2.0 + px * 0.9, yb - uy * 2.0 + py * 0.9), (xb - ux * 2.0 - px * 0.9, yb - uy * 2.0 - py * 0.9)])}" fill="{col}"/>')

# ---- the road of the wounded: red dots, from the battlefield to Castiglione, then to Montichiari and Brescia
def dots(a, b, step=1.55, r=0.62, cut0=2.6, cut1=2.6):
    (x0, y0), (x1, y1) = a, b; d = math.hypot(x1 - x0, y1 - y0); n = int((d - cut0 - cut1) / step)
    for i in range(n + 1):
        t = (cut0 + i * step) / d
        o.append(f'<circle cx="{x0 + (x1 - x0) * t:.2f}" cy="{y0 + (y1 - y0) * t:.2f}" r="{r}" fill="{RED}"/>')
dots(xy('Solferino'), xy('Castiglione delle Stiviere'), cut0=3.0, cut1=3.6)
dots(xy('Medole'), xy('Castiglione delle Stiviere'), cut0=3.0, cut1=3.6)
dots(xy('Castiglione delle Stiviere'), xy('Montichiari'), cut0=3.6)
dots(xy('Montichiari'), xy('Brescia'), cut1=3.4)

# ---- towns
def town(name, dx, dy, anchor='start', size=2.9, weight=500, big=False, fill=INK):
    x, y = xy(name)
    r = 1.25 if big else 0.85
    o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r}" fill="#fff" stroke="{INK}" stroke-width="0.35"/>')
    text(o, x + dx, y + dy, name, size=size, anchor=anchor, fam='Oswald', weight=weight, fill=fill, ls=0.1, halo=SAND, hw=1.4)
town('Brescia', 2.4, -1.6, size=4.0, weight=600, big=True)
town('Rezzato', 1.8, -1.2, size=2.5, weight=400, fill=SOFT)
town('Castenedolo', -1.8, 2.4, 'end', size=2.5, weight=400, fill=SOFT)
town('Calcinato', 1.8, -1.2, size=2.5, weight=400, fill=SOFT)
town('Montichiari', 1.8, -1.8, size=3.2, weight=600)
town('Castiglione delle Stiviere', -2.0, 4.2, 'end', size=3.6, weight=600, big=True)
town('Lonato', -1.8, -1.4, 'end', size=2.5, weight=400, fill=SOFT)
town('Desenzano', -1.6, 3.6, 'end', size=2.7, weight=500)
town('Sirmione', 1.6, -1.0, size=2.5, weight=400, fill=SOFT)
town('Peschiera', -1.6, 3.0, 'end', size=2.5, weight=400, fill=SOFT)
town('Monzambano', -1.6, 2.8, 'end', size=2.5, weight=400, fill=SOFT)
town('San Martino', -1.8, -1.6, 'end', size=2.9)
town('Pozzolengo', 1.8, 1.0, size=2.9)
town('Solferino', 1.6, -1.8, size=3.4, weight=600)
town('Cavriana', 1.8, 1.0, size=2.9)
town('Guidizzolo', 1.8, 2.6, size=2.9)
town('Medole', -1.8, 2.8, 'end', size=2.9)
town('Volta Mantovana', 1.8, 1.0, size=2.9)

# ---- water names
x, y = pr(45.535, 10.640); text(o, x, y, 'LAKE  GARDA', size=3.0, anchor='middle', italic=True, fill=SOFT, ls=0.6)
x, y = pr(45.336, 10.712); text(o, x + 1.6, y, 'Mincio', size=2.7, anchor='start', italic=True, fill=SOFT, halo=SAND, hw=1.2)

# ---- notes from Dunant
def note(x, y, lines, anchor='start', head=None, col=INK):
    yy = y
    if head:
        text(o, x, yy, head, size=2.55, anchor=anchor, fam='Oswald', weight=600, fill=col, ls=0.15, halo=SAND, hw=1.6); yy += 3.1
    for s in lines:
        text(o, x, yy, s, size=2.6, anchor=anchor, italic=True, fill=INK, halo=SAND, hw=1.1); yy += 3.15
cx_, cy_ = xy('Castiglione delle Stiviere')
note(cx_ - 2.0, cy_ + 8.8, ['“Nearly five hundred soldiers are', 'crowded together on the straw”', 'in one church, the Chiesa Maggiore'], 'end', 'THE CHURCH', RED)
bx_, by_ = xy('Brescia')
note(bx_ + 19.0, by_ - 3.2, ['A town of “forty thousand”, “suddenly', 'almost doubled” by the wounded and sick'])
mx_, my_ = xy('Montichiari')
note(mx_ - 2.0, my_ + 4.4, ['“three small hospitals are under the', 'care of the women of the people”'], 'end')
gx_, gy_ = xy('Guidizzolo')
note(gx_ + 1.8, gy_ + 5.8, ['“about one thousand invalids”', 'in a large castle'])

# the battlefield's label, and the road's
x, y = (150.5, 82.5)
text(o, x - 0.5, y + 0.6, 'THE BATTLEFIELD', size=3.0, anchor='middle', fam='Oswald', weight=600, fill=RED, ls=0.5, halo=PINK, hw=1.4)
text(o, x - 0.5, y + 3.8, '24 June 1859, from three', size=2.5, anchor='middle', italic=True, fill=INK, halo=PINK, hw=1.4)
text(o, x - 0.5, y + 6.8, 'in the morning: a line', size=2.5, anchor='middle', italic=True, fill=INK, halo=PINK, hw=1.4)
text(o, x - 0.5, y + 9.8, '“ten miles long”', size=2.5, anchor='middle', italic=True, fill=INK, halo=PINK, hw=1.4)
ax, ay = xy('Montichiari'); bx2, by2 = xy('Brescia')
ang = math.degrees(math.atan2(ay - by2, ax - bx2))     # from Brescia down to Montichiari, so the words read upright
mx2, my2 = (ax + bx2) / 2, (ay + by2) / 2
nxp, nyp = -math.sin(math.radians(ang)), math.cos(math.radians(ang))
text(o, mx2 - nxp * 2.6, my2 - nyp * 2.6, 'THE ROAD OF THE WOUNDED', size=2.7, anchor='middle', fam='Oswald', weight=600, fill=RED, ls=0.4, rotate=ang, halo=SAND, hw=1.4)

# ---- title, key, scale, north
text(o, 4.0, 8.5, 'SOLFERINO, 24 JUNE 1859', size=4.6, fam='Oswald', weight=600, ls=0.25, halo=SAND, hw=1.6)
text(o, 4.0, 13.2, 'And where the wounded were taken in the days after,', size=2.7, italic=True, fill=SOFT, halo=SAND, hw=1.6)
text(o, 4.0, 16.4, 'as Henry Dunant saw it. Roads drawn straight.', size=2.7, italic=True, fill=SOFT, halo=SAND, hw=1.6)
KX0, KY0 = 4.0, H - 19.0
for i in range(3):
    o.append(f'<circle cx="{KX0 + 1.0 + i * 1.6:.2f}" cy="{KY0}" r="0.62" fill="{RED}"/>')
text(o, KX0 + 7.5, KY0 + 0.9, 'The way the wounded went', size=2.6, halo=SAND, hw=1.4)
o.append(f'<rect x="{KX0}" y="{KY0 + 3.0}" width="6" height="3.0" fill="{PINK}" stroke="{RED}" stroke-width="0.25" stroke-dasharray="1.2 0.8"/>')
text(o, KX0 + 7.5, KY0 + 5.4, 'The ground fought over on 24 June', size=2.6, halo=SAND, hw=1.4)
sx0, sy0 = KX0, H - 5.0
for i in range(10):
    o.append(f'<rect x="{sx0 + i * S:.2f}" y="{sy0}" width="{S:.2f}" height="1.0" fill="{INK if i % 2 == 0 else "#fff"}" stroke="{INK}" stroke-width="0.2"/>')
for v in (0, 5, 10):
    text(o, sx0 + v * S, sy0 - 1.2, f'{v}' + (' km' if v == 10 else ''), size=2.4, anchor='middle', fam='Oswald', fill=SOFT, halo=SAND, hw=1.2)
nx, ny = W - 8.0, 12.0
o.append(f'<polygon points="{P([(nx, ny - 5.0), (nx + 1.6, ny), (nx, ny - 1.2), (nx - 1.6, ny)])}" fill="{INK}"/>')
text(o, nx, ny + 3.6, 'N', size=2.8, anchor='middle', fam='Oswald', weight=600)
o.append(f'<rect x="0.15" y="0.15" width="{W - 0.3}" height="{H - 0.3}" fill="none" stroke="{INK}" stroke-width="0.3"/>')
finish(o, sys.argv[1], 'p11 road')

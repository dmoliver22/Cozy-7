"""The World Post wall map of Japan: a 624 x 318 mm spread drawn from Natural Earth (public domain).
python3 -I mapgen.py <geo dir> out.svg   (prints the chosen rotation and scale)"""
import json, math, sys
G = sys.argv[1]; OUT = sys.argv[2]
import os
W, H = (float(v) for v in os.environ.get('SIZE', '624x318').split('x'))
INK = '#1d1b18'; RED = '#B5121B'; LAND = '#f3eee2'; FOREIGN = '#ebe6d9'; SEA = '#ffffff'; GREY = '#8d877b'
def load(n): return json.load(open(f'{G}/{n}.geojson', encoding='utf-8'))

# ---------- projection: Lambert conformal conic on a sphere, then a rotation so the archipelago runs across the spread
R = 6371.0; p1, p2, p0, l0 = map(math.radians, (32, 42, 37, 137))
n = math.log(math.cos(p1) / math.cos(p2)) / math.log(math.tan(math.pi/4 + p2/2) / math.tan(math.pi/4 + p1/2))
F = math.cos(p1) * math.tan(math.pi/4 + p1/2) ** n / n
rho0 = R * F / math.tan(math.pi/4 + p0/2) ** n
def lcc(lat, lon):
    la, lo = math.radians(lat), math.radians(lon)
    rho = R * F / math.tan(math.pi/4 + la/2) ** n
    return rho * math.sin(n * (lo - l0)), rho0 - rho * math.cos(n * (lo - l0))
THETA = [0.0]; K = [1.0]; OX = [0.0]; OY = [0.0]
def proj(lat, lon):
    x, y = lcc(lat, lon); t = THETA[0]
    xr, yr = x * math.cos(t) - y * math.sin(t), x * math.sin(t) + y * math.cos(t)
    return OX[0] + xr * K[0], OY[0] - yr * K[0]

# ---------- data
countries = load('ne_10m_admin_0_countries')['features']
def polys(feature):
    g = feature['geometry']
    return g['coordinates'] if g['type'] == 'MultiPolygon' else [g['coordinates']]
japan = [f for f in countries if f['properties']['ADMIN'] == 'Japan'][0]
others = [f for f in countries if f['properties']['ADMIN'] in ('Russia', 'South Korea', 'North Korea', 'China', 'Taiwan')]
prefs = [f for f in load('ne_10m_admin_1_states_provinces')['features'] if f['properties'].get('admin') == 'Japan']
minor = load('ne_10m_minor_islands')['features']
biwa = [f for f in load('ne_10m_lakes')['features'] if f['properties'].get('name') == 'Biwa Ko']
def inbox(ring, lo0, la0, lo1, la1):
    return any(lo0 <= x <= lo1 and la0 <= y <= la1 for x, y in ring)
def clip_ring(ring, lo0, la0, lo1, la1):
    # Sutherland-Hodgman clip of a lon/lat ring to a rectangle, so offscreen continents cost nothing
    def clip(pts, inside, inter):
        out = []
        for i, cur in enumerate(pts):
            prev = pts[i - 1]
            if inside(cur):
                if not inside(prev): out.append(inter(prev, cur))
                out.append(cur)
            elif inside(prev): out.append(inter(prev, cur))
        return out
    def ix(a, b, x):  # intersection with vertical line lon = x
        t = (x - a[0]) / (b[0] - a[0]); return (x, a[1] + t * (b[1] - a[1]))
    def iy(a, b, y):
        t = (y - a[1]) / (b[1] - a[1]); return (a[0] + t * (b[0] - a[0]), y)
    pts = [tuple(p) for p in ring]
    for inside, inter in ((lambda p: p[0] >= lo0, lambda a, b: ix(a, b, lo0)), (lambda p: p[0] <= lo1, lambda a, b: ix(a, b, lo1)),
                          (lambda p: p[1] >= la0, lambda a, b: iy(a, b, la0)), (lambda p: p[1] <= la1, lambda a, b: iy(a, b, la1))):
        pts = clip(pts, inside, inter)
        if not pts: return []
    return pts
MAIN = (128.0, 29.8, 149.5, 46.6)        # the main islands' box (lon0, lat0, lon1, lat1)
def main_rings(feature):
    return [poly for poly in polys(feature) if inbox(poly[0], *MAIN)]

# ---------- choose rotation and scale so the main islands fill the spread
def fit(theta, margin=(14, 12, 14, 12)):   # left, top, right, bottom in mm
    THETA[0] = theta; K[0] = 1.0; OX[0] = OY[0] = 0.0
    pts = [proj(y, x) for poly in main_rings(japan) for x, y in poly[0][::4]]
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    bw, bh = max(xs) - min(xs), max(ys) - min(ys)
    k = min((W - margin[0] - margin[2]) / bw, (H - margin[1] - margin[3]) / bh)
    return k, min(xs), max(xs), min(ys), max(ys)
import os
MARG = tuple(float(v) for v in os.environ.get('MARGINS', '16,20,30,16').split(','))   # left, top, right, bottom (mm)
if os.environ.get('ROT'):
    deg = float(os.environ['ROT']); k, x0, x1, y0, y1 = fit(math.radians(deg), MARG)
else:
    best = None
    for deg in range(-60, -10):
        k, x0, x1, y0, y1 = fit(math.radians(deg), MARG)
        if best is None or k > best[0]: best = (k, deg, x0, x1, y0, y1)
    k, deg, x0, x1, y0, y1 = best
THETA[0] = math.radians(deg); K[0] = k
# centre the fitted box horizontally; keep a little more air at the foot for the scale bar
OX[0] = MARG[0] + (W - MARG[0] - MARG[2] - (x1 - x0) * k) / 2 - x0 * k
OY[0] = MARG[1] + (H - MARG[1] - MARG[3] - (y1 - y0) * k) / 2 - y0 * k
scale_1_to = round(1 / (k / 1e6))      # k mm per km -> 1 : (1e6 / k)
print('rotation', deg, 'deg; scale 1 :', scale_1_to, '; 100 km =', round(100 * k, 1), 'mm')
print('fold check (x mm):', {n: round(proj(a, b)[0]) for n, a, b in (('Nagoya', 35.18, 136.91), ('Hamamatsu', 34.71, 137.73), ('Shizuoka', 34.98, 138.38), ('Tokyo', 35.68, 139.76), ('Nemuro', 43.33, 145.58), ('Yakushima', 30.35, 130.52))},
      'top/bottom y mm:', {n: round(proj(a, b)[1]) for n, a, b in (('Wakkanai', 45.42, 141.67), ('Yakushima', 30.35, 130.52), ('Sakhalin tip', 46.0, 142.1))})

# ---------- svg helpers
o = []
def path_of(rings, step=1):
    d = []
    for ring in rings:
        pts = [proj(y, x) for x, y in ring[::step]]
        if len(pts) < 3: continue
        d.append('M' + ' L'.join(f'{x:.2f},{y:.2f}' for x, y in pts) + 'Z')
    return ''.join(d)
def feature_path(feature, box=None, step=1):
    rings = []
    for poly in polys(feature):
        if box and not inbox(poly[0], *box): continue
        for ring in poly:
            r = clip_ring(ring, *box) if box else ring
            if len(r) >= 3: rings.append(r)
    return path_of(rings, step)
VIEW = (124.0, 27.5, 150.5, 48.5)
jp_path = feature_path(japan, VIEW)
other_path = ''.join(feature_path(f, VIEW, 1) for f in others)
minor_path = path_of([poly[0] for f in minor for poly in polys(f) if inbox(poly[0], *VIEW)])
pref_path = ''.join(feature_path(f, VIEW) for f in prefs)
biwa_path = feature_path(biwa[0]) if biwa else ''

o.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="Newsreader" fill="{INK}">')
o.append(f'<rect width="{W}" height="{H}" fill="{SEA}"/>')
# the Japan Trench: hatched band offshore
trench = [(34.6, 141.9), (35.6, 142.4), (36.5, 142.8), (37.5, 143.4), (38.5, 143.9), (39.5, 144.3), (40.4, 144.7), (41.2, 145.2), (42.0, 146.0), (42.8, 147.1), (43.6, 148.4)]
tp = [proj(a, b) for a, b in trench]
for off in (-2.4, -1.2, 0, 1.2, 2.4):
    d = 'M' + ' L'.join(f'{x:.2f},{y+off:.2f}' for x, y in tp)
    o.append(f'<path d="{d}" fill="none" stroke="#b9b3a6" stroke-width="0.22" stroke-dasharray="0.5 0.7"/>')
o.append('<defs><path id="trenchlab" d="M' + ' L'.join(f'{x:.2f},{y-4:.2f}' for x, y in tp[2:]) + '"/></defs>')
o.append(f'<text font-size="3.4" font-style="italic" letter-spacing="0.6" fill="#8d877b"><textPath href="#trenchlab" startOffset="8%">Japan Trench</textPath></text>')
# shoreline vignette: successively narrower, darker strokes under the land
for wdt, col in ((3.2, '#f2f0ea'), (2.2, '#e9e6de'), (1.4, '#dfdbd1'), (0.8, '#d3cec2')):
    o.append(f'<path d="{jp_path}{other_path}{minor_path}" fill="none" stroke="{col}" stroke-width="{wdt}" stroke-linejoin="round"/>')
o.append(f'<path d="{other_path}" fill="{FOREIGN}" stroke="{INK}" stroke-width="0.22"/>')
o.append(f'<path d="{minor_path}" fill="{LAND}" stroke="{INK}" stroke-width="0.2"/>')
o.append(f'<path d="{pref_path}" fill="{LAND}" stroke="{GREY}" stroke-width="0.2" stroke-dasharray="0.25 0.7" fill-rule="evenodd"/>')
o.append(f'<path d="{jp_path}" fill="none" stroke="{INK}" stroke-width="0.26" stroke-linejoin="round"/>')
if biwa_path: o.append(f'<path d="{biwa_path}" fill="{SEA}" stroke="{INK}" stroke-width="0.2"/>')

# ---------- region and sea names (drawn under the detail, in a light grey)
def region(text, la, lo, size=5.2, rot=0, italic=False, fill='#a39d91', ls=1.2, anchor='middle'):
    x, y = proj(la, lo)
    st = ' font-style="italic"' if italic else ' font-family="Oswald" font-weight="400"'
    o.append(f'<text x="{x:.2f}" y="{y:.2f}" text-anchor="{anchor}" font-size="{size}" letter-spacing="{ls}" fill="{fill}"{st} transform="rotate({rot} {x:.2f} {y:.2f})">{text}</text>')
region('HONSHU', 37.25, 140.25, 6.0); region('HOKKAIDO', 44.35, 142.35, 6.0); region('KYUSHU', 32.55, 131.45, 5.0); region('SHIKOKU', 33.55, 134.1, 4.6)
def off_fold(la, lo, halfwidth, step=-0.25):
    # slide a label west until it no longer straddles the fold at x = 312
    for _ in range(80):
        x = proj(la, lo)[0]
        if x + halfwidth < 312 - 4 or x - halfwidth > 312 + 4: return lo
        lo += step
    return lo
region('SEA OF JAPAN', 39.2, off_fold(39.2, 135.5, 34), 6.5, italic=True, fill='#b3ada1', ls=2.0)
region('PACIFIC OCEAN', 32.6, off_fold(32.6, 139.3, 38), 6.5, italic=True, fill='#b3ada1', ls=2.0)
print('sea labels at x', round(proj(39.2, off_fold(39.2, 135.5, 34))[0]), round(proj(32.6, off_fold(32.6, 139.3, 38))[0]))
region('EAST CHINA SEA', 30.6, 126.8, 4.5, italic=True, fill='#b3ada1'); region('SEA OF OKHOTSK', 45.4, 144.4, 4.5, italic=True, fill='#b3ada1')
region('Korea Strait', 34.0, 128.3, 3.2, italic=True, fill='#9d978b', ls=0.4); region('Tsugaru Strait', 41.45, 141.2, 2.8, italic=True, fill='#9d978b', ls=0.4)
region('Seto Inland Sea', 34.25, 133.5, 3.0, italic=True, fill='#9d978b', ls=0.4); region('Sanriku coast', 39.35, 142.75, 3.0, italic=True, fill='#9d978b', ls=0.4)
region('SOUTH KOREA', 35.9, 127.9, 4.0, fill='#8d877b'); region('SAKHALIN', 46.7, 142.4, 3.4, fill='#8d877b'); region('Kuril Islands', 44.5, 147.0, 3.2, italic=True, fill='#8d877b', ls=0.5)
region('Sado', 38.05, 138.35, 2.6, italic=True, ls=0.3, fill='#6f6a60'); region('Tsushima', 34.45, 129.35, 2.6, italic=True, ls=0.3, fill='#6f6a60'); region('Izu Islands', 33.8, 139.3, 2.6, italic=True, ls=0.3, fill='#6f6a60'); region('Noto', 37.3, 137.0, 2.6, italic=True, ls=0.3, fill='#6f6a60')
region('Yakushima', 30.1, 130.5, 2.4, italic=True, ls=0.3, fill='#6f6a60'); region('Gotō Islands', 32.6, 128.6, 2.4, italic=True, ls=0.3, fill='#6f6a60'); region('Awaji', 34.38, 134.82, 2.2, italic=True, ls=0.2, fill='#6f6a60')


# ---------- Shinkansen (double line)
LINES = {
 'tokaido': [(35.681,139.767),(35.507,139.617),(35.256,139.155),(35.104,139.078),(35.126,138.911),(35.142,138.663),(34.972,138.389),(34.769,138.015),(34.704,137.735),(34.763,137.382),(35.171,136.882),(35.316,136.686),(35.315,136.290),(34.986,135.759),(34.734,135.500)],
 'sanyo': [(34.734,135.500),(34.706,135.196),(34.667,134.959),(34.827,134.690),(34.804,134.468),(34.666,133.918),(34.618,133.690),(34.489,133.362),(34.398,133.082),(34.398,132.475),(34.183,132.167),(34.052,131.805),(34.094,131.397),(34.014,130.964),(33.886,130.882),(33.590,130.421)],
 'kyushu': [(33.590,130.421),(33.317,130.520),(32.790,130.689),(32.532,130.619),(32.085,130.350),(31.815,130.300),(31.584,130.542)],
 'nishikyushu': [(33.195,130.019),(33.10,129.99),(32.845,130.047),(32.753,129.871)],
 'tohoku': [(35.681,139.767),(35.906,139.624),(36.313,139.806),(36.559,139.898),(36.930,140.027),(37.398,140.388),(37.754,140.459),(38.260,140.882),(38.573,140.957),(38.930,141.133),(39.288,141.113),(39.701,141.137),(40.512,141.488),(40.827,140.693),(41.40,140.35),(41.905,140.648)],
 'joetsu': [(35.906,139.624),(36.323,139.013),(36.935,138.808),(37.447,138.851),(37.912,139.062)],
 'hokuriku': [(36.323,139.013),(36.343,138.636),(36.643,138.189),(37.045,137.862),(36.701,137.213),(36.578,136.648),(36.062,136.223),(35.645,136.067)],
 'akita': [(39.701,141.137),(39.70,140.73),(39.717,140.129)],
 'yamagata': [(37.754,140.459),(37.912,140.117),(38.248,140.327),(38.763,140.302)],
}
for name, pts in LINES.items():
    d = 'M' + ' L'.join(f'{x:.2f},{y:.2f}' for x, y in (proj(a, b) for a, b in pts))
    thin = name in ('akita', 'yamagata')
    o.append(f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{0.55 if thin else 0.8}" stroke-linejoin="round"/>')
    o.append(f'<path d="{d}" fill="none" stroke="#fff" stroke-width="{0.2 if thin else 0.3}" stroke-linejoin="round"/>')

# ---------- mountains: (name, height, lat, lon, active volcano?)
MOUNTAINS = [('Fuji',3776,35.36,138.73,1),('Kita-dake',3193,35.67,138.24,0),('Hotaka',3190,36.29,137.65,0),('Ontake',3067,35.89,137.48,1),
 ('Tateyama',3015,36.57,137.62,0),('Hakusan',2702,36.15,136.77,1),('Asama',2568,36.40,138.52,1),('Hiuchi',2356,36.95,139.28,1),
 ('Daisen',1729,35.37,133.54,0),('Ishizuchi',1982,33.77,133.12,0),('Tsurugi',1955,33.85,134.09,0),
 ('Aso',1592,32.88,131.10,1),('Kujū',1791,33.09,131.25,1),('Kirishima',1700,31.93,130.86,1),('Sakurajima',1117,31.58,130.66,1),('Unzen',1483,32.76,130.30,1),
 ('Iwate',2038,39.85,141.00,1),('Chōkai',2236,39.10,140.05,1),('Zaō',1841,38.14,140.44,1),('Bandai',1816,37.60,140.07,1),('Nasu',1915,37.12,139.96,1),
 ('Hakkōda',1585,40.66,140.88,1),('Iwaki',1625,40.66,140.30,1),('Usu',733,42.54,140.84,1),('Yōtei',1898,42.83,140.81,1),
 ('Asahi-dake',2291,43.66,142.85,1),('Tokachi',2077,43.42,142.69,1),('Tarumae',1041,42.69,141.38,1),('Meakan',1499,43.39,144.01,1),('Rausu',1661,44.08,145.12,1),('Ōshima',758,34.72,139.40,1)]
for name, hgt, la, lo, act in MOUNTAINS:
    x, y = proj(la, lo)
    tri = f'M{x:.2f},{y-1.5:.2f} L{x+1.4:.2f},{y+0.9:.2f} L{x-1.4:.2f},{y+0.9:.2f}Z'
    o.append(f'<path d="{tri}" fill="{"none" if act else INK}" stroke="{INK}" stroke-width="0.3"/>')
    o.append(f'<text x="{x+2.0:.2f}" y="{y+0.9:.2f}" font-size="2.3" font-style="italic">{name} <tspan font-style="normal" font-family="Oswald" font-size="2.0" fill="#55504a">{hgt}</tspan></text>')

# ---------- cities (small dots), with the label side: E, W, N, S
CITIES = [('Tokyo',35.68,139.76,'E',3.2),('Yokohama',35.44,139.64,'W',2.4),('Ōsaka',34.69,135.50,'W',3.0),('Nagoya',35.18,136.91,'S',3.0),('Fukuoka (Hakata)',33.59,130.40,'N',2.6),
 ('Sendai',38.27,140.87,'E',2.6),('Kōbe',34.69,135.20,'N',2.4),('Kanazawa',36.56,136.66,'N',2.4),('Niigata',37.92,139.04,'N',2.4),('Kagoshima',31.60,130.56,'W',2.4),
 ('Kumamoto',32.80,130.71,'S',2.4),('Okayama',34.66,133.92,'N',2.4),('Matsuyama',33.84,132.77,'S',2.4),('Kōchi',33.56,133.53,'S',2.4),('Takamatsu',34.34,134.05,'S',2.4),
 ('Aomori',40.82,140.74,'N',2.4),('Morioka',39.70,141.15,'S',2.4),('Akita',39.72,140.10,'W',2.4),('Hakodate',41.77,140.73,'E',2.4),('Asahikawa',43.77,142.37,'E',2.4),
 ('Kushiro',42.98,144.38,'S',2.4),('Wakkanai',45.42,141.67,'E',2.4),('Shizuoka',34.98,138.38,'S',2.4),('Nagano',36.65,138.18,'E',2.4),('Hamamatsu',34.71,137.73,'S',2.4),
 ('Ryōri (Ōfunato)',39.05,141.78,'E',2.2),('Yūbari',43.06,141.97,'N',2.2),('Nemuro',43.33,145.58,'S',2.2),('Nara',34.69,135.80,'E',2.2),('Busan',35.10,129.04,'W',2.4)]
for name, la, lo, side, fs in CITIES:
    x, y = proj(la, lo)
    o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="0.75" fill="{INK}"/>')
    dx, dy, anc = {'E': (1.6, 0.9, 'start'), 'W': (-1.6, 0.9, 'end'), 'N': (0, -1.6, 'middle'), 'S': (0, 3.1, 'middle')}[side]
    o.append(f'<text x="{x+dx:.2f}" y="{y+dy:.2f}" text-anchor="{anc}" font-size="{fs}" font-family="Oswald" font-weight="400" letter-spacing="0.15">{name}</text>')

# ---------- story sites: number, lat, lon, nudge (mm) away from the exact point
SITES = [(1,39.53,142.03,(5,-3)),(2,32.734,129.870,(-5,1)),(3,36.08,140.11,(5,-4)),(4,34.62,135.02,(-4,5)),(5,35.36,138.73,(-4,-5)),(6,35.86,139.90,(4,-6)),
 (7,35.68,139.76,(0,-6)),(8,43.06,141.35,(-1,-6)),(9,34.614,135.734,(0,6)),(10,41.05,140.57,(-5,-3)),(11,33.72,129.73,(-4,-4)),(12,43.10,144.37,(0,-6)),
 (13,35.57,139.37,(-6,2)),(14,34.03,135.17,(-5,3)),(15,36.42,137.30,(0,-6)),(16,32.76,130.30,(-6,3)),(17,30.35,130.52,(5,2)),(18,35.89,140.50,(6,3)),
 (19,35.01,135.77,(0,-6)),(20,34.39,132.46,(-3,-5)),(21,34.31,132.99,(4,-5)),(22,35.53,139.70,(-1,6)),(23,33.73,132.48,(-5,2)),(24,34.23,133.79,(0,6))]
for num, la, lo, (dx, dy) in SITES:
    x, y = proj(la, lo); cx, cy = x + dx, y + dy
    o.append(f'<line x1="{x:.2f}" y1="{y:.2f}" x2="{cx:.2f}" y2="{cy:.2f}" stroke="{RED}" stroke-width="0.3"/>')
    o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="0.6" fill="{RED}"/>')
    o.append(f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="2.5" fill="{RED}" stroke="#fff" stroke-width="0.3"/>')
    o.append(f'<text x="{cx:.2f}" y="{cy+1.05:.2f}" text-anchor="middle" font-size="3.0" font-family="Oswald" font-weight="700" fill="#fff">{num}</text>')

# ---------- Ryūkyū inset at half scale, bottom left
IW, IH = 150.0, 84.0; TALL = os.environ.get('LAYOUT') == 'tall'
IX, IY = (10.0, 10.0) if TALL else (10.0, H - IH - 10.0)
o.append(f'<rect x="{IX}" y="{IY}" width="{IW}" height="{IH}" fill="{SEA}" stroke="{INK}" stroke-width="0.3"/>')
saved = (THETA[0], K[0], OX[0], OY[0])
K[0] = saved[1] / 2
cx, cy = proj(26.5, 127.0)
OX[0] += (IX + IW * 0.52) - cx; OY[0] += (IY + IH * 0.55) - cy
RYU = (122.5, 23.5, 131.5, 30.0)
o.append(f'<clipPath id="inset"><rect x="{IX}" y="{IY}" width="{IW}" height="{IH}"/></clipPath><g clip-path="url(#inset)">')
ryu_path = feature_path(japan, RYU) + ''.join(feature_path(f, (119, 21, 123, 26)) for f in others if f['properties']['ADMIN'] == 'Taiwan')
ryu_minor = path_of([poly[0] for f in minor for poly in polys(f) if inbox(poly[0], *RYU)])
for wdt, col in ((2.2, '#eeece6'), (1.3, '#e2ded5'), (0.7, '#d3cec2')):
    o.append(f'<path d="{ryu_path}{ryu_minor}" fill="none" stroke="{col}" stroke-width="{wdt}" stroke-linejoin="round"/>')
o.append(f'<path d="{ryu_path}{ryu_minor}" fill="{LAND}" stroke="{INK}" stroke-width="0.24"/>')
for name, la, lo, side in [('Naha',26.21,127.68,'S'),('Okinawa',26.75,128.3,'N'),('Amami Ōshima',28.3,129.4,'S'),('Miyako',24.8,125.3,'S'),('Ishigaki',24.4,124.2,'S'),('Yonaguni',24.45,123.0,'N'),('Taiwan',24.6,121.9,'E')]:
    x, y = proj(la, lo)
    if name == 'Naha': o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="0.7" fill="{INK}"/>')
    dx, dy, anc = {'E': (1.6, 0.9, 'start'), 'W': (-1.6, 0.9, 'end'), 'N': (0, -1.6, 'middle'), 'S': (0, 3.0, 'middle')}[side]
    o.append(f'<text x="{x+dx:.2f}" y="{y+dy:.2f}" text-anchor="{anc}" font-size="2.3" font-style="italic">{name}</text>')
region('EAST CHINA SEA', 27.6, 125.4, 3.6, italic=True, fill='#b3ada1')
o.append('</g>')
o.append(f'<text x="{IX+3}" y="{IY+5.5}" font-size="3.6" font-family="Oswald" font-weight="500" letter-spacing="0.8">THE RYŪKYŪ ISLANDS</text>')
o.append(f'<text x="{IX+3}" y="{IY+9.5}" font-size="2.6" font-style="italic" fill="#4a463f">drawn at half the scale of the main map; the chain runs 1,200 km south-west from Kyushu towards Taiwan</text>')
THETA[0], K[0], OX[0], OY[0] = saved

# ---------- title, scale bar, compass
o.append(f'<g transform="translate({505 if TALL else W-14},{H-30 if TALL else H-24})" text-anchor="end">')
o.append(f'<text font-family="Playfair Display" font-weight="900" font-style="italic" font-size="16">Japan</text>')
o.append(f'<text y="7" font-family="Oswald" font-weight="500" font-size="3.4" letter-spacing="1.4" fill="#4a463f">THE WORLD POST · ISSUE 001 · WHERE THE STORIES HAPPENED</text>')
o.append(f'<text y="12.5" font-size="3.0" font-style="italic" fill="#4a463f">Numbers in circles are listed on page 8. Coastlines and prefectural boundaries after Natural Earth.</text></g>')
# scale bar just left of the fold
bx, by = 312 - 12 - 200 * k, H - 14
o.append(f'<g font-family="Oswald" font-size="2.4" text-anchor="middle">')
for i in range(4):
    o.append(f'<rect x="{bx + i*50*k:.2f}" y="{by}" width="{50*k:.2f}" height="1.4" fill="{INK if i % 2 == 0 else "#fff"}" stroke="{INK}" stroke-width="0.25"/>')
    o.append(f'<text x="{bx + i*50*k:.2f}" y="{by-1.2}">{i*50}</text>')
o.append(f'<text x="{bx + 200*k:.2f}" y="{by-1.2}">200 km</text>')
o.append(f'<text x="{bx + 100*k:.2f}" y="{by+5.2}" font-size="2.4" letter-spacing="0.6">SCALE ABOUT 1 : {round(scale_1_to, -5):,}</text></g>')
# compass just right of the fold: true north is tilted by the rotation
nx, ny = 312 + 24, H - 18
ang = -deg   # degrees clockwise from the page's up direction to true north
o.append(f'<g transform="translate({nx},{ny}) rotate({ang})"><path d="M0,-11 L2.6,2 L0,0 L-2.6,2Z" fill="{INK}"/><path d="M0,11 L2.6,-2 L0,0 L-2.6,-2Z" fill="none" stroke="{INK}" stroke-width="0.3"/>')
o.append(f'<text y="-12.5" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="4">N</text></g>')
o.append(f'<line x1="312" y1="0" x2="312" y2="{H}" stroke="none"/>')
o.append('</svg>')
open(OUT, 'w', encoding='utf-8').write('\n'.join(o))
print('svg', len('\n'.join(o))//1024, 'KB')

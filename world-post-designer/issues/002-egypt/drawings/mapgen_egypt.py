"""The World Post wall map of Egypt: a 624 x 318 mm spread (624 x 425 for the tall layout) drawn from Natural Earth (public domain),
with a hand-drawn plan of Greater Cairo and a locator of the whole Nile.
python3 -I mapgen_egypt.py <geo dir> out.svg     env: SIZE=624x318  LAYOUT=tall"""
import json, math, os, sys
G = sys.argv[1]; OUT = sys.argv[2]
W, H = (float(v) for v in os.environ.get('SIZE', '624x318').split('x'))
TALL = os.environ.get('LAYOUT') == 'tall'
INK = '#1d1b18'; RED = '#B5121B'; LAND = '#f3eee2'; FOREIGN = '#ebe6d9'; SEA = '#ffffff'; GREY = '#8d877b'; SOFT = '#4a463f'
def load(n): return json.load(open(f'{G}/{n}.geojson', encoding='utf-8'))

# ---------- projection: Lambert conformal conic, north up, the fold on the meridian 30.4 E
L0D = 30.4
R = 6371.0; p1, p2, p0, l0 = map(math.radians, (24, 30, 27, L0D))
n = math.log(math.cos(p1) / math.cos(p2)) / math.log(math.tan(math.pi/4 + p2/2) / math.tan(math.pi/4 + p1/2))
F = math.cos(p1) * math.tan(math.pi/4 + p1/2) ** n / n
rho0 = R * F / math.tan(math.pi/4 + p0/2) ** n
def lcc(lat, lon):
    la, lo = math.radians(lat), math.radians(lon)
    rho = R * F / math.tan(math.pi/4 + la/2) ** n
    return rho * math.sin(n * (lo - l0)), rho0 - rho * math.cos(n * (lo - l0))
K = [1.0]; OX = [0.0]; OY = [0.0]
def proj(lat, lon):
    x, y = lcc(lat, lon)
    return OX[0] + x * K[0], OY[0] - y * K[0]
MT, MB = (22.0, 16.0) if TALL else (26.0, 14.0)
LAT0, LAT1 = 21.55, 31.85
K[0] = (H - MT - MB) / (lcc(LAT1, L0D)[1] - lcc(LAT0, L0D)[1])
OX[0] = W / 2 - lcc(27, L0D)[0] * K[0]
OY[0] = MT + lcc(LAT1, L0D)[1] * K[0]
k = K[0]; scale_1_to = round(1 / (k / 1e6))
print('scale 1 :', scale_1_to, '; 100 km =', round(100 * k, 1), 'mm; view lon', round(L0D - (W/2) / (k * 111 * math.cos(math.radians(27))), 1), 'to', round(L0D + (W/2) / (k * 111 * math.cos(math.radians(27))), 1))

# ---------- data
countries = load('ne_10m_admin_0_countries')['features']
def polys(feature):
    g = feature['geometry']
    return g['coordinates'] if g['type'] == 'MultiPolygon' else [g['coordinates']]
def lines(feature):
    g = feature['geometry']
    return g['coordinates'] if g['type'] == 'MultiLineString' else [g['coordinates']]
egypt = [f for f in countries if f['properties']['ADMIN'] == 'Egypt'][0]
NEIGH = ('Libya', 'Sudan', 'Israel', 'Palestine', 'Jordan', 'Saudi Arabia', 'Lebanon', 'Syria', 'Iraq', 'Cyprus', 'Chad', 'Bir Tawil', 'Greece', 'Turkey')
others = [f for f in countries if f['properties']['ADMIN'] in NEIGH]
govs = [f for f in load('ne_10m_admin_1_states_provinces')['features'] if f['properties'].get('admin') == 'Egypt']
lakes = load('ne_10m_lakes')['features']
rivers = load('ne_10m_rivers_lake_centerlines')['features']
def inbox(ring, lo0, la0, lo1, la1):
    return any(lo0 <= x <= lo1 and la0 <= y <= la1 for x, y in ring)
def clip_ring(ring, lo0, la0, lo1, la1):
    def clip(pts, inside, inter):
        out = []
        for i, cur in enumerate(pts):
            prev = pts[i - 1]
            if inside(cur):
                if not inside(prev): out.append(inter(prev, cur))
                out.append(cur)
            elif inside(prev): out.append(inter(prev, cur))
        return out
    def ix(a, b, x):
        t = (x - a[0]) / (b[0] - a[0]); return (x, a[1] + t * (b[1] - a[1]))
    def iy(a, b, y):
        t = (y - a[1]) / (b[1] - a[1]); return (a[0] + t * (b[0] - a[0]), y)
    pts = [tuple(p[:2]) for p in ring]
    for inside, inter in ((lambda p: p[0] >= lo0, lambda a, b: ix(a, b, lo0)), (lambda p: p[0] <= lo1, lambda a, b: ix(a, b, lo1)),
                          (lambda p: p[1] >= la0, lambda a, b: iy(a, b, la0)), (lambda p: p[1] <= la1, lambda a, b: iy(a, b, la1))):
        pts = clip(pts, inside, inter)
        if not pts: return []
    return pts
o = []
def path_of(rings, step=1):
    d = []
    for ring in rings:
        pts = [proj(y, x) for x, y, *_ in ring[::step]]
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
def line_path(feature, box):
    lo0, la0, lo1, la1 = box; d = []
    for part in lines(feature):
        run = []
        for x, y, *_ in part:
            if lo0 <= x <= lo1 and la0 <= y <= la1: run.append(proj(y, x))
            else:
                if len(run) > 1: d.append('M' + ' L'.join(f'{a:.2f},{b:.2f}' for a, b in run))
                run = []
        if len(run) > 1: d.append('M' + ' L'.join(f'{a:.2f},{b:.2f}' for a, b in run))
    return ''.join(d)
VIEW = (14.0, 19.5, 46.0, 34.5)
eg_path = feature_path(egypt, VIEW)
other_path = ''.join(feature_path(f, VIEW) for f in others)
gov_path = ''.join(feature_path(f, VIEW) for f in govs)
lake_path = ''.join(feature_path(f, VIEW) for f in lakes if f['properties'].get('name') in ('Lake Nasser', 'Great Bitter Lake'))
nile_path = ''.join(line_path(f, VIEW) for f in rivers if (f['properties'].get('name') or '') == 'Nile' and f['properties'].get('featurecla') == 'River')
branch_path = ''.join(line_path(f, VIEW) for f in rivers if (f['properties'].get('name') or '') in ('Rosetta Branch', 'Damietta Branch'))
canal_path = ''.join(line_path(f, VIEW) for f in rivers if (f['properties'].get('name') or '') == 'Suez Canal')
# small lakes that Natural Earth leaves out, sketched by hand (lon, lat)
HAND_LAKES = {
 'Qarun': [(30.40,29.47),(30.50,29.52),(30.62,29.55),(30.75,29.52),(30.83,29.47),(30.76,29.45),(30.62,29.47),(30.50,29.45)],
 'Manzala': [(31.85,31.45),(32.05,31.50),(32.28,31.35),(32.25,31.10),(32.00,31.05),(31.85,31.20)],
 'Burullus': [(30.62,31.45),(30.80,31.57),(31.10,31.58),(31.12,31.45),(30.90,31.40),(30.65,31.40)],
 'Mariout': [(29.78,31.08),(29.90,31.17),(30.00,31.15),(29.95,31.03)],
 'Bardawil': [(32.72,31.10),(33.00,31.18),(33.45,31.13),(33.40,31.05),(33.00,31.07)],
 'Little Bitter': [(32.38,30.28),(32.45,30.30),(32.48,30.20),(32.42,30.16),(32.37,30.22)],
 'Timsah': [(32.27,30.59),(32.32,30.61),(32.35,30.57),(32.30,30.55)],
}
hand_lake_path = path_of([v for v in HAND_LAKES.values()])

o.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="Newsreader" fill="{INK}">')
o.append(f'<rect width="{W}" height="{H}" fill="{SEA}"/>')
for wdt, col in ((3.2, '#f2f0ea'), (2.2, '#e9e6de'), (1.4, '#dfdbd1'), (0.8, '#d3cec2')):
    o.append(f'<path d="{eg_path}{other_path}" fill="none" stroke="{col}" stroke-width="{wdt}" stroke-linejoin="round"/>')
o.append(f'<path d="{other_path}" fill="{FOREIGN}" stroke="{INK}" stroke-width="0.22"/>')
o.append(f'<path d="{gov_path}" fill="{LAND}" stroke="{GREY}" stroke-width="0.2" stroke-dasharray="0.25 0.7" fill-rule="evenodd"/>')
o.append(f'<path d="{eg_path}" fill="none" stroke="{INK}" stroke-width="0.3" stroke-linejoin="round"/>')
o.append(f'<path d="{lake_path}{hand_lake_path}" fill="{SEA}" stroke="{INK}" stroke-width="0.22"/>')
o.append(f'<path d="{nile_path}" fill="none" stroke="{INK}" stroke-width="0.75" stroke-linejoin="round" stroke-linecap="round"/>')
o.append(f'<path d="{branch_path}" fill="none" stroke="{INK}" stroke-width="0.45" stroke-linejoin="round"/>')
o.append(f'<path d="{canal_path}" fill="none" stroke="{INK}" stroke-width="0.5" stroke-linejoin="round"/>')

# ---------- names of regions and seas
def region(text, la, lo, size=5.2, rot=0, italic=False, fill='#a39d91', ls=1.2, anchor='middle', xy=None):
    x, y = xy or proj(la, lo)
    st = ' font-style="italic"' if italic else ' font-family="Oswald" font-weight="400"'
    o.append(f'<text x="{x:.2f}" y="{y:.2f}" text-anchor="{anchor}" font-size="{size}" letter-spacing="{ls}" fill="{fill}"{st} transform="rotate({rot} {x:.2f} {y:.2f})">{text}</text>')
region('MEDITERRANEAN SEA', 32.1, 28.2, 6.0, italic=True, fill='#b3ada1', ls=2.0)
region('RED SEA', 25.4, 35.6, 6.0, rot=52, italic=True, fill='#b3ada1', ls=2.0)
region('WESTERN DESERT', 27.6, 27.9, 6.2); region('(THE LIBYAN DESERT)', 27.1, 27.9, 3.4, ls=0.8)
region('EASTERN DESERT', 26.4, 33.55, 4.6, rot=62)
region('SINAI', 29.4, 33.9, 5.6); region('NUBIA', 22.5, 30.9, 4.4)
region('GREAT SAND SEA', 27.3, 26.0, 4.0, rot=80, italic=True, fill='#b3ada1', ls=1.4)
region('GILF KEBIR', 23.35, 25.95, 3.2, italic=True, fill='#9d978b', ls=0.6)
region('Qattara Depression', 29.75, 27.6, 3.4, italic=True, fill='#9d978b', ls=0.4); region('133 m below the sea', 29.45, 27.6, 2.6, italic=True, fill='#9d978b', ls=0.3)
region('THE DELTA', 30.95, 30.78, 3.0, ls=0.8)
region('LIBYA', 24.7, 20.6, 5.0, fill='#8d877b'); region('SUDAN', 21.95, 28.6, 5.0, fill='#8d877b'); region('SAUDI ARABIA', 25.2, 38.6, 5.0, fill='#8d877b')
region('JORDAN', 30.4, 36.6, 3.6, fill='#8d877b'); region('ISRAEL', 31.3, 34.95, 2.8, fill='#8d877b', ls=0.6); region('CHAD', 21.95, 21.6, 3.6, fill='#8d877b')
region('Gulf of Suez', 28.35, 33.05, 3.0, rot=55, italic=True, fill='#9d978b', ls=0.4); region('Gulf of Aqaba', 28.55, 34.55, 3.0, rot=58, italic=True, fill='#9d978b', ls=0.4)
region('Lake Nasser', 22.75, 32.55, 2.8, rot=62, italic=True, fill='#6f6a60', ls=0.3)
region('Suez Canal', 30.88, 32.17, 2.6, rot=85, italic=True, fill='#6f6a60', ls=0.3)
region('Qarun', 29.6, 30.6, 2.2, italic=True, fill='#6f6a60', ls=0.2); region('Manzala', 31.3, 32.07, 2.2, italic=True, fill='#6f6a60', ls=0.2)
region('Bardawil', 31.25, 33.1, 2.2, italic=True, fill='#6f6a60', ls=0.2); region('Burullus', 31.65, 30.87, 2.2, italic=True, fill='#6f6a60', ls=0.2)
region('Hala’ib Triangle, run by Egypt, claimed by Sudan', 23.0, 35.7, 2.1, italic=True, fill='#8d877b', ls=0.2)
region('Bir Tawil, claimed by neither', 21.75, 33.8, 2.1, italic=True, fill='#8d877b', ls=0.2)
region('Wadi Natrun', 30.45, 30.0, 2.2, italic=True, fill='#6f6a60', ls=0.2, anchor='end')

# ---------- railways: single thin lines
RAIL = [
 [(31.20,29.95),(31.05,30.47),(30.79,31.00),(30.47,31.18),(30.12,31.25)],
 [(30.05,31.25),(29.08,31.09),(28.49,30.81),(28.09,30.75),(27.73,30.84),(27.19,31.18),(26.55,31.70),(26.33,31.88),(26.15,32.72),(25.70,32.65),(25.29,32.55),(24.98,32.87),(24.47,32.95),(24.09,32.90)],
 [(30.12,31.25),(30.47,31.18),(30.58,31.52),(30.59,32.26),(30.75,32.30),(31.26,32.29)],
 [(30.59,32.26),(30.0,32.55)], [(30.05,31.25),(30.0,31.74),(30.0,32.55)],
 [(31.20,29.95),(30.82,28.95),(31.03,28.43),(31.35,27.23),(31.5,26.1),(31.57,25.15)],
 [(30.79,31.0),(31.05,31.38),(31.42,31.82)], [(26.15,32.72),(26.73,33.93)], [(29.08,31.09),(29.31,30.84)],]
for pts in RAIL:
    d = 'M' + ' L'.join(f'{x:.2f},{y:.2f}' for x, y in (proj(a, b) for a, b in pts))
    o.append(f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="0.3" stroke-linejoin="round"/>')
    o.append(f'<path d="{d}" fill="none" stroke="#fff" stroke-width="0.1" stroke-dasharray="1.2 1.2"/>')

# ---------- Hassanein's camel journey of 1923, Sollum to Uweinat and on to Darfur
ROUTE = [(31.57,25.15),(30.6,24.9),(29.75,24.52),(29.3,23.4),(29.03,21.55),(27.9,22.0),(26.2,22.9),(24.2,23.29),(23.0,24.3),(22.25,24.75),(21.9,24.97),(21.5,24.75)]
d = 'M' + ' L'.join(f'{x:.2f},{y:.2f}' for x, y in (proj(a, b) for a, b in ROUTE))
o.append(f'<path d="{d}" fill="none" stroke="{RED}" stroke-width="0.55" stroke-dasharray="1.6 1.1" stroke-linejoin="round"/>')
ex, ey = proj(21.5, 24.75)
o.append(f'<path d="M{ex-1.6:.2f},{ey-2.6:.2f} L{ex:.2f},{ey+0.4:.2f} L{ex+1.6:.2f},{ey-2.6:.2f}" fill="none" stroke="{RED}" stroke-width="0.5"/>')
for name, la, lo, side in [('Jaghbub', 29.75, 24.52, 'E'), ('Jalo', 29.03, 21.55, 'E'), ('Kufra', 24.2, 23.29, 'W'), ('Arkenu', 22.25, 24.75, 'W')]:
    x, y = proj(la, lo)
    o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="0.7" fill="{RED}"/>')
    dx, anc = (1.6, 'start') if side == 'E' else (-1.6, 'end')
    o.append(f'<text x="{x+dx:.2f}" y="{y+0.9:.2f}" text-anchor="{anc}" font-size="2.4" font-style="italic" fill="{RED}">{name}</text>')
rx, ry = proj(26.9, 22.6)
o.append(f'<text x="{rx:.2f}" y="{ry:.2f}" text-anchor="middle" font-size="2.8" font-family="Oswald" font-weight="500" letter-spacing="0.8" fill="{RED}" transform="rotate(-72 {rx:.2f} {ry:.2f})">HASSANEIN BY CAMEL, 1923</text>')
o.append(f'<text x="{ex+3.0:.2f}" y="{ey+0.2:.2f}" font-size="2.3" font-style="italic" fill="{RED}">on to El Fasher and El Obeid, 1,400 km further south</text>')

# ---------- oases: a palm, then the name
def palm(x, y, s=1.0):
    o.append(f'<g transform="translate({x:.2f},{y:.2f}) scale({s})" fill="none" stroke="{INK}" stroke-width="0.3" stroke-linecap="round">'
             f'<path d="M0,0.4 L0,-2.2"/><path d="M0,-2.2 q-1.4,-0.6 -2.2,0.6 M0,-2.2 q1.4,-0.6 2.2,0.6 M0,-2.2 q-0.6,-1.4 -1.8,-1.6 M0,-2.2 q0.6,-1.4 1.8,-1.6 M0,-2.2 q0,-1.6 0.3,-2.4"/></g>')
OASES = [('Siwa', 29.2, 25.52, 'S'), ('Bahariya', 28.35, 28.87, 'E'), ('Farafra', 27.06, 27.97, 'E'), ('Dakhla', 25.5, 28.98, 'S'), ('Kharga', 25.44, 30.55, 'E'), ('Wadi Natrun', 30.4, 30.33, None)]
for name, la, lo, side in OASES:
    x, y = proj(la, lo); palm(x, y)
    if side == 'E': o.append(f'<text x="{x+2.8:.2f}" y="{y+0.8:.2f}" font-size="2.6" font-style="italic">{name}</text>')
    elif side == 'S': o.append(f'<text x="{x:.2f}" y="{y+3.4:.2f}" text-anchor="middle" font-size="2.6" font-style="italic">{name}</text>')
for la, lo in [(24.2, 23.29), (29.75, 24.52), (29.1, 21.4)]:
    x, y = proj(la, lo); palm(x, y - 0.6, 0.8)

# ---------- mountains
MOUNTAINS = [('Mt Catherine', 2629, 28.51, 33.95), ('Shayib el-Banat', 2187, 26.98, 33.48), ('Jebel Uweinat', 1934, 21.9, 24.97), ('Gebel Elba', 1437, 22.18, 36.35), ('Gebel Hamata', 1977, 24.2, 35.0)]
for name, hgt, la, lo in MOUNTAINS:
    x, y = proj(la, lo)
    o.append(f'<path d="M{x:.2f},{y-1.6:.2f} L{x+1.5:.2f},{y+0.9:.2f} L{x-1.5:.2f},{y+0.9:.2f}Z" fill="{INK}" stroke="{INK}" stroke-width="0.3"/>')
    side = -1 if name in ('Jebel Uweinat',) else 1
    o.append(f'<text x="{x+2.0*side:.2f}" y="{y+0.9:.2f}" text-anchor="{"start" if side>0 else "end"}" font-size="2.3" font-style="italic">{name} <tspan font-style="normal" font-family="Oswald" font-size="2.0" fill="#55504a">{hgt}</tspan></text>')

# ---------- cities
CITIES = [('Alexandria',31.20,29.95,'S',3.0),('Port Said',31.26,32.29,'E',2.6),('Suez',30.0,32.55,'E',2.6),('Ismailia',30.59,32.26,'E',2.4),('Luxor',25.70,32.65,'E',2.8),('Aswan',24.09,32.90,'E',2.8),
 ('Asyut',27.19,31.18,'E',2.6),('Minya',28.09,30.75,'E',2.4),('Sohag',26.55,31.70,'W',2.4),('Qena',26.15,32.72,'N',2.4),('Tanta',30.79,31.00,'E',2.2),('Mansoura',31.05,31.38,'E',2.2),('Damietta',31.42,31.82,'N',2.2),
 ('Zagazig',30.58,31.52,'E',2.2),('Beni Suef',29.08,31.09,'E',2.2),('Fayum',29.31,30.84,'S',2.2),('Hurghada',27.23,33.83,'E',2.4),('Sharm el-Sheikh',27.91,34.33,'E',2.2),('El Arish',31.13,33.80,'N',2.2),
 ('Marsa Matruh',31.35,27.23,'N',2.4),('Sallum',31.57,25.15,'N',2.2),('El Alamein',30.82,28.95,'N',2.2),('Safaga',26.73,33.93,'E',2.0),('Quseir',26.10,34.28,'E',2.0),('Marsa Alam',25.07,34.90,'E',2.0),
 ('Halaib',22.22,36.60,'N',2.0),('Wadi Halfa',21.80,31.35,'E',2.0),('Kom Ombo',24.47,32.95,'E',2.0),('Edfu',24.98,32.87,'W',2.0),('Esna',25.29,32.55,'W',2.0),('Amarna',27.65,30.90,'E',2.0),('Abydos',26.18,31.92,'W',2.0),
 ('Tobruk',32.08,23.96,'E',2.2),('Tabuk',28.38,36.55,'E',2.2),('Aqaba',29.53,35.08,'E',2.0),('Gaza',31.53,34.45,'E',2.2),('Jerusalem',31.78,35.21,'E',2.4),('Amman',31.95,35.93,'E',2.4),('Beersheba',31.25,34.83,'E',2.0),
 ('Medina',24.50,39.58,'W',2.4),('Yanbu',24.09,38.05,'E',2.0),('Al Wajh',26.23,36.46,'E',2.0),('New Capital',30.0,31.74,'E',2.0),('El Tor',28.24,33.62,'E',2.0),('Kafr el-Sheikh',31.11,30.94,'N',2.0)]
for name, la, lo, side, fs in CITIES:
    x, y = proj(la, lo)
    o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="0.75" fill="{INK}"/>')
    dx, dy, anc = {'E': (1.6, 0.9, 'start'), 'W': (-1.6, 0.9, 'end'), 'N': (0, -1.6, 'middle'), 'S': (0, 3.1, 'middle')}[side]
    o.append(f'<text x="{x+dx:.2f}" y="{y+dy:.2f}" text-anchor="{anc}" font-size="{fs}" font-family="Oswald" font-weight="400" letter-spacing="0.15">{name}</text>')
# Cairo: a double ring, and a red frame that the inset enlarges
cx, cy = proj(30.05, 31.25)
o.append(f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="1.5" fill="none" stroke="{INK}" stroke-width="0.4"/><circle cx="{cx:.2f}" cy="{cy:.2f}" r="0.6" fill="{INK}"/>')
o.append(f'<text x="{cx+2.6:.2f}" y="{cy-1.4:.2f}" font-size="3.6" font-family="Oswald" font-weight="500" letter-spacing="0.3">CAIRO</text>')
fx0, fy0 = proj(30.15, 31.037); fx1, fy1 = proj(29.86, 31.503)
o.append(f'<rect x="{fx0:.2f}" y="{fy0:.2f}" width="{fx1-fx0:.2f}" height="{fy1-fy0:.2f}" fill="none" stroke="{RED}" stroke-width="0.45"/>')
o.append(f'<text x="{fx1+1.2:.2f}" y="{fy1+0.6:.2f}" font-size="2.2" font-style="italic" fill="{RED}">see the plan of Cairo</text>')

# ---------- story sites: number, lat, lon, nudge (mm); the Cairo ones are drawn in the inset instead
SITES = [(1,30.33,32.38,(7,2)),(3,31.20,29.95,(-7,-4)),(4,26.14,32.67,(-6,2)),(5,31.26,32.29,(5,-5)),(8,24.10,32.885,(-6,-2)),(9,28.53,30.65,(7,-2)),(10,29.27,30.04,(-6,-3)),
 (11,31.15,30.35,(-6,-5)),(12,30.57,30.86,(-6,-2)),(14,21.9,24.97,(6,-4)),(15,25.73,32.60,(-6,-3)),(16,29.50,31.21,(6,2)),(18,29.20,25.52,(-5,-4)),(19,28.89,32.68,(6,-2)),(21,22.34,31.63,(6,2))]
INSET_SITES = [(2,30.040,31.218,(-5,-4)),(6,30.093,31.360,(5,-4)),(7,30.063,31.247,(5,-4)),(13,30.006,31.231,(5,3)),(17,30.007,31.2255,(-6,3)),(20,29.93,31.30,(5,3))]
def site(x, y, dx, dy, num, r=2.5, fs=3.0):
    o.append(f'<line x1="{x:.2f}" y1="{y:.2f}" x2="{x+dx:.2f}" y2="{y+dy:.2f}" stroke="{RED}" stroke-width="0.3"/>')
    o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="0.6" fill="{RED}"/>')
    o.append(f'<circle cx="{x+dx:.2f}" cy="{y+dy:.2f}" r="{r}" fill="{RED}" stroke="#fff" stroke-width="0.3"/>')
    o.append(f'<text x="{x+dx:.2f}" y="{y+dy+fs*0.35:.2f}" text-anchor="middle" font-size="{fs}" font-family="Oswald" font-weight="700" fill="#fff">{num}</text>')
fold = {}
for num, la, lo, (dx, dy) in SITES:
    x, y = proj(la, lo); site(x, y, dx, dy, num); fold[num] = round(x + dx)
print('site marker x (fold at 312):', fold)

# ---------- the plan of Greater Cairo, drawn by hand at about fourteen times the scale
IW, IH = (140.0, 100.0) if TALL else (150.0, 108.0)
IX, IY = W - 10 - IW, 10.0
LA1, LA0 = 30.15, 29.86
ky = IH / (LA1 - LA0); kx = ky * math.cos(math.radians(30.0)); LO0 = 31.27 - (IW / kx) / 2
def ip(la, lo): return IX + (lo - LO0) * kx, IY + (LA1 - la) * ky
o.append(f'<clipPath id="cairo"><rect x="{IX}" y="{IY}" width="{IW}" height="{IH}"/></clipPath>')
o.append(f'<g clip-path="url(#cairo)"><rect x="{IX}" y="{IY}" width="{IW}" height="{IH}" fill="{LAND}"/>')
NILE_C = [(29.86,31.305),(29.90,31.29),(29.93,31.275),(29.96,31.25),(29.99,31.235),(30.01,31.226),(30.04,31.226),(30.07,31.218),(30.10,31.212),(30.13,31.205),(30.15,31.19)]
nd = 'M' + ' L'.join(f'{x:.2f},{y:.2f}' for x, y in (ip(a, b) for a, b in NILE_C))
o.append(f'<path d="{nd}" fill="none" stroke="{INK}" stroke-width="3.0" stroke-linejoin="round" stroke-linecap="round"/><path d="{nd}" fill="none" stroke="{SEA}" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round"/>')
for la_a, la_b, lo, wkm, ang in [(30.003, 30.030, 31.2255, 0.5, 2), (30.035, 30.075, 31.222, 0.9, 4), (30.095, 30.125, 31.215, 0.7, 6)]:
    x0, y0 = ip(la_b, lo); x1, y1 = ip(la_a, lo); cxm, cym = (x0 + x1) / 2, (y0 + y1) / 2
    o.append(f'<ellipse cx="{cxm:.2f}" cy="{cym:.2f}" rx="{wkm/2*kx/96.5:.2f}" ry="{(y1-y0)/2:.2f}" fill="{LAND}" stroke="{INK}" stroke-width="0.25" transform="rotate({ang} {cxm:.2f} {cym:.2f})"/>')
# the Giza pyramids, the Step Pyramid, the Citadel
for la, lo, s in [(29.979,31.134,1.3),(29.976,31.131,1.1),(29.972,31.128,0.8),(29.871,31.216,0.9)]:
    x, y = ip(la, lo); o.append(f'<path d="M{x:.2f},{y-s*1.3:.2f} L{x+s:.2f},{y+s*0.6:.2f} L{x-s:.2f},{y+s*0.6:.2f}Z" fill="{INK}"/>')
x, y = ip(30.029, 31.260); o.append(f'<rect x="{x-1:.2f}" y="{y-1:.2f}" width="2" height="2" fill="{INK}"/>')
def ilabel(text, la, lo, size=2.6, italic=True, fill='#6f6a60', anchor='middle', ls=0.6, rot=0):
    x, y = ip(la, lo)
    st = ' font-style="italic"' if italic else ' font-family="Oswald" font-weight="400"'
    o.append(f'<text x="{x:.2f}" y="{y:.2f}" text-anchor="{anchor}" font-size="{size}" letter-spacing="{ls}" fill="{fill}"{st} transform="rotate({rot} {x:.2f} {y:.2f})">{text}</text>')
for text, la, lo in [('HELIOPOLIS',30.095,31.315),('NASR CITY',30.055,31.345),('MAADI',29.962,31.262),('DOWNTOWN',30.052,31.246),('ZAMALEK',30.058,31.213),('DOKKI',30.038,31.205),('GIZA',30.005,31.19),('IMBABA',30.08,31.2),('SHUBRA',30.11,31.25),('OLD CAIRO',29.998,31.24),('MOKATTAM',30.015,31.29),('NEW CAIRO',30.03,31.46),('TURA',29.935,31.30),('HELWAN',29.87,31.33),('BULAQ',30.067,31.235)]:
    ilabel(text, la, lo, 2.3, False, '#8d877b', ls=0.7)
ilabel('Pyramids of Giza', 29.965, 31.134, 2.4); ilabel('Saqqara', 29.882, 31.216, 2.4); ilabel('Citadel', 30.029, 31.272, 2.2, anchor='start'); ilabel('Cairo Airport', 30.122, 31.405, 2.4)
ilabel('Roda', 30.017, 31.2255, 2.0, fill=INK, rot=-80); ilabel('Gezira', 30.055, 31.222, 2.0, fill=INK, rot=-80); ilabel('Warraq', 30.11, 31.215, 1.9, fill=INK, rot=-78)
ilabel('Nile', 29.935, 31.268, 2.6, fill='#6f6a60', rot=-55); ilabel('Delta Barrage 12 km north', 30.136, 31.17, 2.0, anchor='end')
for num, la, lo, (dx, dy) in INSET_SITES:
    x, y = ip(la, lo); site(x, y, dx, dy, num, 2.4, 2.9)
o.append('</g>')
o.append(f'<rect x="{IX}" y="{IY}" width="{IW}" height="{IH}" fill="none" stroke="{INK}" stroke-width="0.35"/>')
o.append(f'<text x="{IX+3}" y="{IY+5.8}" font-size="3.8" font-family="Oswald" font-weight="500" letter-spacing="0.8">GREATER CAIRO</text>')
o.append(f'<text x="{IX+3}" y="{IY+9.6}" font-size="2.5" font-style="italic" fill="{SOFT}">enlarged {round((ky/111)/k):d} times from the main map; the river and islands drawn by hand</text>')
bx, by = IX + IW - 3 - 5 / (ky / 111) * 1, IY + IH - 5   # 5 km bar
bw = 5 * ky / 111
o.append(f'<rect x="{IX+IW-3-bw:.2f}" y="{by:.2f}" width="{bw:.2f}" height="1.2" fill="{INK}"/><text x="{IX+IW-3-bw/2:.2f}" y="{by-1.2:.2f}" text-anchor="middle" font-size="2.2" font-family="Oswald">5 km</text>')

# ---------- the whole Nile, a locator at about one-sixth the scale
NW, NH = 72.0, 150.0; NX, NY = 10.0, 10.0; CAP = 27.0
NLA1, NLA0 = 32.5, -3.5; nky = NH / (NLA1 - NLA0); nkx = nky * math.cos(math.radians(15)); NLO0 = 34.3 - (NW / nkx) / 2
def npj(la, lo): return NX + (lo - NLO0) * nkx, NY + (NLA1 - la) * nky
NBOX = (NLO0 - 1, NLA0 - 1, NLO0 + NW / nkx + 1, NLA1 + 1)
def npath(feature, box, step=3):
    d = []
    for poly in polys(feature):
        if not inbox(poly[0], *box): continue
        for ring in poly:
            r = clip_ring(ring, *box)
            if len(r) >= 3:
                pts = [npj(y, x) for x, y in r[::step]]
                if len(pts) >= 3: d.append('M' + ' L'.join(f'{x:.2f},{y:.2f}' for x, y in pts) + 'Z')
    return ''.join(d)
def nline(feature, box, step=2):
    lo0, la0, lo1, la1 = box; d = []
    for part in lines(feature):
        run = [npj(y, x) for x, y, *_ in part[::step] if lo0 <= x <= lo1 and la0 <= y <= la1]
        if len(run) > 1: d.append('M' + ' L'.join(f'{a:.2f},{b:.2f}' for a, b in run))
    return ''.join(d)
o.append(f'<clipPath id="nile"><rect x="{NX}" y="{NY}" width="{NW}" height="{NH}"/></clipPath><g clip-path="url(#nile)">')
o.append(f'<rect x="{NX}" y="{NY}" width="{NW}" height="{NH}" fill="{SEA}"/>')
allc = ''.join(npath(f, NBOX) for f in countries if f['properties']['ADMIN'] != 'Egypt')
o.append(f'<path d="{allc}" fill="{FOREIGN}" stroke="{INK}" stroke-width="0.15"/>')
o.append(f'<path d="{npath(egypt, NBOX)}" fill="{LAND}" stroke="{INK}" stroke-width="0.25"/>')
nlakes = ''.join(npath(f, NBOX, 2) for f in lakes if f['properties'].get('name') in ('Lake Victoria', 'Lake Tana', 'Lake Albert', 'Lake Kyoga', 'Lake Nasser'))
o.append(f'<path d="{nlakes}" fill="{SEA}" stroke="{INK}" stroke-width="0.2"/>')
NILES = ('Nile', 'El Bahr el Abyad', 'El Bahr el Azraq', 'Abay', 'Atbara', 'Bahr el Jebel', 'Albert Nile', 'Victoria Nile', 'Kagera')
for f in rivers:
    nm = f['properties'].get('name') or ''
    if nm in NILES:
        o.append(f'<path d="{nline(f, NBOX)}" fill="none" stroke="{INK}" stroke-width="{0.55 if nm == "Nile" else 0.35}" stroke-linejoin="round"/>')
for name, la, lo, anc in [('Cairo',30.05,31.25,'start'),('Khartoum',15.59,32.53,'start'),('Juba',4.83,31.58,'start'),('Kampala',0.32,32.58,'end'),('Aswan',24.09,32.9,'start'),('Addis Ababa',9.04,38.7,'end')]:
    x, y = npj(la, lo); o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="0.6" fill="{INK}"/><text x="{x+(1.3 if anc=="start" else -1.3):.2f}" y="{y+0.8:.2f}" text-anchor="{anc}" font-size="2.1" font-family="Oswald">{name}</text>')
for text, la, lo, size in [('EGYPT',26.5,29.0,3.0),('SUDAN',18.0,29.5,2.6),('SOUTH SUDAN',7.5,28.3,2.0),('ETHIOPIA',8.5,39.0,2.4),('UGANDA',1.9,32.0,1.9),('KENYA',0.8,37.3,2.0),('TANZANIA',-3.0,34.0,2.0),('LIBYA',26.0,24.0,2.4),('SAUDI ARABIA',24.5,41.0,2.0),('CHAD',16.0,23.6,2.2)]:
    x, y = npj(la, lo); o.append(f'<text x="{x:.2f}" y="{y:.2f}" text-anchor="middle" font-size="{size}" font-family="Oswald" letter-spacing="0.6" fill="#8d877b">{text}</text>')
for text, la, lo, rot in [('White Nile',11.5,32.2,-80),('Blue Nile',14.5,34.6,-45),('Atbara',16.5,36.2,-35),('Lake Victoria',-1.3,33.1,0),('Lake Tana',12.0,37.3,0),('Red Sea',21.0,37.8,-55),('Mediterranean',32.0,29.0,0)]:
    x, y = npj(la, lo); o.append(f'<text x="{x:.2f}" y="{y:.2f}" text-anchor="middle" font-size="1.9" font-style="italic" fill="#6f6a60" transform="rotate({rot} {x:.2f} {y:.2f})">{text}</text>')
o.append('</g>')
o.append(f'<rect x="{NX}" y="{NY+NH}" width="{NW}" height="{CAP}" fill="#fff"/><line x1="{NX}" y1="{NY+NH}" x2="{NX+NW}" y2="{NY+NH}" stroke="{GREY}" stroke-width="0.2"/>')
o.append(f'<rect x="{NX}" y="{NY}" width="{NW}" height="{NH+CAP}" fill="none" stroke="{INK}" stroke-width="0.35"/>')
o.append(f'<text x="{NX+3}" y="{NY+5.8}" font-size="3.8" font-family="Oswald" font-weight="500" letter-spacing="0.8">THE WHOLE RIVER</text>')
o.append(f'<text x="{NX+3}" y="{NY+NH+5}" font-size="2.4" font-style="italic" fill="{SOFT}">About 6,650 km from the hills of Burundi and</text>')
o.append(f'<text x="{NX+3}" y="{NY+NH+8.4}" font-size="2.4" font-style="italic" fill="{SOFT}">Rwanda to the sea. Egypt has the last 1,500 km,</text>')
o.append(f'<text x="{NX+3}" y="{NY+NH+11.8}" font-size="2.4" font-style="italic" fill="{SOFT}">and almost none of the rain that feeds it: the</text>')
o.append(f'<text x="{NX+3}" y="{NY+NH+15.2}" font-size="2.4" font-style="italic" fill="{SOFT}">summer flood the Nilometer measured (page 13)</text>')
o.append(f'<text x="{NX+3}" y="{NY+NH+18.6}" font-size="2.4" font-style="italic" fill="{SOFT}">came down the Blue Nile from Ethiopia.</text>')
o.append(f'<text x="{NX+3}" y="{NY+NH+22.4}" font-size="2.2" font-family="Oswald" letter-spacing="0.5" fill="{SOFT}">DRAWN AT ONE-{ {5: 'FIFTH', 6: 'SIXTH', 7: 'SEVENTH', 8: 'EIGHTH', 9: 'NINTH', 10: 'TENTH'}[round(k / (nky / 111))] } THE SCALE OF THE MAIN MAP</text>')
print('nile inset scale ratio', round(k / (nky / 111), 1))

# ---------- key to the symbols
LX, LY, LW, LH = IX + IW - 74, IY + IH + 8, 74.0, 46.0
o.append(f'<rect x="{LX}" y="{LY}" width="{LW}" height="{LH}" fill="#fff" stroke="{INK}" stroke-width="0.3"/>')
o.append(f'<text x="{LX+3}" y="{LY+5.2}" font-size="3.2" font-family="Oswald" font-weight="500" letter-spacing="0.8">KEY</text>')
ky0 = LY + 10.5
def krow(i, text):
    o.append(f'<text x="{LX+14}" y="{ky0+i*5.6+0.9:.2f}" font-size="2.5" font-style="italic" fill="{SOFT}">{text}</text>')
site(LX + 4, ky0, 3.5, 0, '8', 2.2, 2.6); krow(0, 'where a story in this issue happened (page 8)')
o.append(f'<line x1="{LX+3}" y1="{ky0+5.6:.2f}" x2="{LX+11}" y2="{ky0+5.6:.2f}" stroke="{RED}" stroke-width="0.55" stroke-dasharray="1.6 1.1"/>'); krow(1, 'Ahmed Hassanein\u2019s camel journey of 1923 (page 10)')
o.append(f'<line x1="{LX+3}" y1="{ky0+11.2:.2f}" x2="{LX+11}" y2="{ky0+11.2:.2f}" stroke="{INK}" stroke-width="0.3"/><line x1="{LX+3}" y1="{ky0+11.2:.2f}" x2="{LX+11}" y2="{ky0+11.2:.2f}" stroke="#fff" stroke-width="0.1" stroke-dasharray="1.2 1.2"/>'); krow(2, 'main railway')
o.append(f'<line x1="{LX+3}" y1="{ky0+16.8:.2f}" x2="{LX+11}" y2="{ky0+16.8:.2f}" stroke="{GREY}" stroke-width="0.2" stroke-dasharray="0.25 0.7"/>'); krow(3, 'governorate boundary')
palm(LX + 7, ky0 + 23.2); krow(4, 'oasis')
o.append(f'<path d="M{LX+7:.2f},{ky0+26.4:.2f} L{LX+8.5:.2f},{ky0+28.9:.2f} L{LX+5.5:.2f},{ky0+28.9:.2f}Z" fill="{INK}"/>'); krow(5, 'mountain, height in metres')

# ---------- title, scale bar, compass
o.append(f'<g transform="translate({W-14},{H-24})" text-anchor="end">')
o.append(f'<text font-family="Playfair Display" font-weight="900" font-style="italic" font-size="16">Egypt</text>')
o.append(f'<text y="7" font-family="Oswald" font-weight="500" font-size="3.4" letter-spacing="1.4" fill="{SOFT}">THE WORLD POST · ISSUE 002 · WHERE THE STORIES HAPPENED</text>')
o.append(f'<text y="12.5" font-size="3.0" font-style="italic" fill="{SOFT}">Numbers in circles are listed on page 8. Coastlines and boundaries after Natural Earth; the plan of Cairo drawn by hand.</text></g>')
bx, by = 312 - 12 - 200 * k, H - 14
o.append(f'<g font-family="Oswald" font-size="2.4" text-anchor="middle">')
for i in range(4):
    o.append(f'<rect x="{bx + i*50*k:.2f}" y="{by}" width="{50*k:.2f}" height="1.4" fill="{INK if i % 2 == 0 else "#fff"}" stroke="{INK}" stroke-width="0.25"/>')
    o.append(f'<text x="{bx + i*50*k:.2f}" y="{by-1.2}">{i*50}</text>')
o.append(f'<text x="{bx + 200*k:.2f}" y="{by-1.2}">200 km</text>')
o.append(f'<text x="{bx + 100*k:.2f}" y="{by+5.2}" font-size="2.4" letter-spacing="0.6">SCALE ABOUT 1 : {round(scale_1_to, -5):,}</text></g>')
nx, ny = LX + LW - 7, LY + LH - 14
o.append(f'<g transform="translate({nx},{ny})"><path d="M0,-11 L2.6,2 L0,0 L-2.6,2Z" fill="{INK}"/><path d="M0,11 L2.6,-2 L0,0 L-2.6,-2Z" fill="none" stroke="{INK}" stroke-width="0.3"/>')
o.append(f'<text y="-12.5" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="4">N</text></g>')
o.append('</svg>')
open(OUT, 'w', encoding='utf-8').write('\n'.join(o))
print('svg', len('\n'.join(o))//1024, 'KB')

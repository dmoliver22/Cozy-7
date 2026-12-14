"""Hassanein's camel journey of 1923, Sollum to El Obeid, on a small map of the Libyan Desert. 80 x 81 mm.
python3 -I route.py <geo dir> out.svg"""
import json, math, sys
G = sys.argv[1]; OUT = sys.argv[2]
W, H = (float(sys.argv[3]), float(sys.argv[4])) if len(sys.argv) > 4 else (80.0, 81.0)
S = W / 80.0  # type scales with the width
INK = '#1d1b18'; RED = '#B5121B'; LAND = '#f3eee2'; FOREIGN = '#ebe6d9'; SEA = '#ffffff'; GREY = '#8d877b'; SOFT = '#4a463f'
def load(n): return json.load(open(f'{G}/{n}.geojson', encoding='utf-8'))
R = 6371.0; L0D = 27.0; p1, p2, p0, l0 = map(math.radians, (15, 30, 22, L0D))
n = math.log(math.cos(p1) / math.cos(p2)) / math.log(math.tan(math.pi/4 + p2/2) / math.tan(math.pi/4 + p1/2))
F = math.cos(p1) * math.tan(math.pi/4 + p1/2) ** n / n
rho0 = R * F / math.tan(math.pi/4 + p0/2) ** n
def lcc(lat, lon):
    la, lo = math.radians(lat), math.radians(lon)
    rho = R * F / math.tan(math.pi/4 + la/2) ** n
    return rho * math.sin(n * (lo - l0)), rho0 - rho * math.cos(n * (lo - l0))
MT, MB = 4.0, 9.0; LAT0, LAT1 = 12.3, 32.4
K = (H - MT - MB) / (lcc(LAT1, L0D)[1] - lcc(LAT0, L0D)[1])
OX = W / 2 - lcc(22, L0D)[0] * K; OY = MT + lcc(LAT1, L0D)[1] * K
def proj(lat, lon):
    x, y = lcc(lat, lon); return OX + x * K, OY - y * K
countries = load('ne_10m_admin_0_countries')['features']
rivers = load('ne_10m_rivers_lake_centerlines')['features']
lakes = load('ne_10m_lakes')['features']
def polys(f):
    g = f['geometry']; return g['coordinates'] if g['type'] == 'MultiPolygon' else [g['coordinates']]
def lines(f):
    g = f['geometry']; return g['coordinates'] if g['type'] == 'MultiLineString' else [g['coordinates']]
BOX = (10.0, 9.0, 44.0, 36.0)
def inbox(ring): return any(BOX[0] <= x <= BOX[2] and BOX[1] <= y <= BOX[3] for x, y, *_ in ring)
def ppath(f, step=3):
    d = []
    for poly in polys(f):
        if not inbox(poly[0]): continue
        for ring in poly:
            pts = [proj(y, x) for x, y, *_ in ring[::step]]
            if len(pts) >= 3: d.append('M' + ' L'.join(f'{a:.2f},{b:.2f}' for a, b in pts) + 'Z')
    return ''.join(d)
def lpath(f, step=2):
    d = []
    for part in lines(f):
        pts = [proj(y, x) for x, y, *_ in part[::step] if BOX[0] <= x <= BOX[2] and BOX[1] <= y <= BOX[3]]
        if len(pts) > 1: d.append('M' + ' L'.join(f'{a:.2f},{b:.2f}' for a, b in pts))
    return ''.join(d)
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="Newsreader" fill="{INK}">', f'<rect width="{W}" height="{H}" fill="{SEA}"/>']
egypt = [f for f in countries if f['properties']['ADMIN'] == 'Egypt'][0]
o.append(f'<path d="{"".join(ppath(f) for f in countries if f["properties"]["ADMIN"] != "Egypt")}" fill="{FOREIGN}" stroke="{INK}" stroke-width="0.15"/>')
o.append(f'<path d="{ppath(egypt, 2)}" fill="{LAND}" stroke="{INK}" stroke-width="0.25"/>')
o.append(f'<path d="{"".join(ppath(f, 2) for f in lakes if f["properties"].get("name") in ("Lake Nasser", "Lake Tana"))}" fill="{SEA}" stroke="{INK}" stroke-width="0.15"/>')
for f in rivers:
    nm = f['properties'].get('name') or ''
    if nm in ('Nile', 'El Bahr el Abyad', 'El Bahr el Azraq', 'Atbara') and f['properties'].get('featurecla') == 'River':
        o.append(f'<path d="{lpath(f)}" fill="none" stroke="{INK}" stroke-width="{0.45 if nm == "Nile" else 0.3}" stroke-linejoin="round"/>')
# the journey: Sollum, Jaghbub, Jalo, Kufra, Arkenu, Uweinat, then south-east across Darfur to El Fasher and east to El Obeid
ROUTE = [(31.57,25.15),(30.6,24.9),(29.75,24.52),(29.3,23.4),(29.03,21.55),(27.9,22.0),(26.2,22.9),(24.2,23.29),(23.0,24.3),(22.25,24.75),(21.9,24.97),(20.0,24.3),(17.5,24.4),(15.2,24.9),(13.63,25.35),(13.4,27.5),(13.18,30.22)]
d = 'M' + ' L'.join(f'{x:.2f},{y:.2f}' for x, y in (proj(a, b) for a, b in ROUTE))
o.append(f'<path d="{d}" fill="none" stroke="{RED}" stroke-width="0.6" stroke-dasharray="1.3 0.9" stroke-linejoin="round"/>')
STOPS = [('Sollum',31.57,25.15,'E',0),('Jaghbub',29.75,24.52,'E',0),('Jalo',29.03,21.55,'W',0),('Kufra',24.2,23.29,'W',0),('Arkenu',22.25,24.75,'W',0),('Uweinat',21.9,24.97,'E',1),('El Fasher',13.63,25.35,'S',0),('El Obeid',13.18,30.22,'E',0)]
for name, la, lo, side, big in STOPS:
    x, y = proj(la, lo)
    o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{0.9 if big else 0.7}" fill="{RED}"/>')
    dx, dy, anc = {'E': (1.4, 0.7, 'start'), 'W': (-1.4, 0.7, 'end'), 'S': (0, 2.6, 'middle')}[side]
    o.append(f'<text x="{x+dx:.2f}" y="{y+dy:.2f}" text-anchor="{anc}" font-size="{2.1*S:.2f}" font-family="Oswald" font-weight="500" fill="{RED}">{name}</text>')
for name, la, lo, anc in [('Cairo',30.05,31.25,'start'),('Khartoum',15.59,32.53,'start'),('Alexandria',31.2,29.95,'end'),('Aswan',24.09,32.9,'start'),('Benghazi',32.12,20.07,'start')]:
    x, y = proj(la, lo); o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="0.6" fill="{INK}"/><text x="{x+(1.3 if anc=="start" else -1.3):.2f}" y="{y+0.7:.2f}" text-anchor="{anc}" font-size="{2.0*S:.2f}" font-family="Oswald">{name}</text>')
def lab(text, la, lo, size=2.6, italic=False, fill=GREY, ls=0.6, rot=0):
    x, y = proj(la, lo); st = ' font-style="italic"' if italic else ' font-family="Oswald"'
    o.append(f'<text x="{x:.2f}" y="{y:.2f}" text-anchor="middle" font-size="{size*S:.2f}" letter-spacing="{ls}" fill="{fill}"{st} transform="rotate({rot} {x:.2f} {y:.2f})">{text}</text>')
lab('LIBYA', 26.5, 19.3, 2.8); lab('EGYPT', 27.0, 30.0, 2.8); lab('SUDAN', 17.5, 30.5, 2.8); lab('CHAD', 17.0, 20.0, 2.6)
lab('Libyan Desert', 25.8, 26.0, 2.4, True, '#9d978b', 0.3); lab('Darfur', 15.0, 24.0, 2.2, True, '#9d978b', 0.3); lab('Great Sand Sea', 26.9, 26.1, 1.9, True, '#9d978b', 0.2, -75)
lab('Mediterranean Sea', 32.25, 29.8, 2.4, True, '#b3ada1', 0.6); lab('Red Sea', 23.6, 35.1, 2.4, True, '#b3ada1', 0.6, 62)
# scale bar and note
bx, by = 4, H - 7.5
o.append(f'<rect x="{bx}" y="{by}" width="{500*K:.2f}" height="1.1" fill="{INK}"/><text x="{bx+500*K/2:.2f}" y="{by-1.0:.2f}" text-anchor="middle" font-size="{2.0*S:.2f}" font-family="Oswald">500 km</text>')
o.append(f'<text x="{W-3}" y="{H-2.6}" text-anchor="end" font-size="{1.9*S:.2f}" font-family="Oswald" font-weight="500" letter-spacing="0.3" fill="{RED}">SOLLUM TO EL OBEID, 1922 TO 1923: ABOUT 3,500 KM</text>')
o.append(f'<rect x="0.2" y="0.2" width="{W-0.4}" height="{H-0.4}" fill="none" stroke="{INK}" stroke-width="0.3"/></svg>')
open(OUT, 'w', encoding='utf-8').write('\n'.join(o)); print('route ok, scale 1 :', round(1e6 / K))

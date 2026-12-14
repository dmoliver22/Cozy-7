"""The World Post wall map of Ireland: a 624 x 318 mm spread (624 x 425 for the tall layout) drawn from Natural Earth (public domain),
the whole island with the border, a plan of Dublin and an inset of the south-west: the Blaskets and the Skelligs.
python3 -I mapgen_ireland.py <geo dir> out.svg     env: SIZE=624x318  LAYOUT=tall"""
import json, math, os, sys
G = sys.argv[1]; OUT = sys.argv[2]
W, H = (float(v) for v in os.environ.get('SIZE', '624x318').split('x'))
TALL = os.environ.get('LAYOUT') == 'tall'
INK = '#1d1b18'; RED = '#B5121B'; LAND = '#f3eee2'; FOREIGN = '#ebe6d9'; SEA = '#ffffff'; GREY = '#8d877b'; SOFT = '#4a463f'
def load(n): return json.load(open(f'{G}/{n}.geojson', encoding='utf-8'))

# ---------- projection: Lambert conformal conic, north up, the fold on the meridian 8.0 W
L0D = -8.0
R = 6371.0; p1, p2, p0, l0 = map(math.radians, (52, 55, 53.4, L0D))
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
MT, MB = (24.0, 20.0) if TALL else (22.0, 18.0)
LAT0, LAT1 = 51.25, 55.55
K[0] = (H - MT - MB) / (lcc(LAT1, L0D)[1] - lcc(LAT0, L0D)[1])
OX[0] = W / 2 - lcc(53.4, L0D)[0] * K[0]
OY[0] = MT + lcc(LAT1, L0D)[1] * K[0]
k = K[0]; scale_1_to = round(1 / (k / 1e6))
print('scale 1 :', scale_1_to, '; 100 km =', round(100 * k, 1), 'mm')

# ---------- data
countries = load('ne_10m_admin_0_countries')['features']
def polys(feature):
    g = feature['geometry']
    return g['coordinates'] if g['type'] == 'MultiPolygon' else [g['coordinates']]
def lines(feature):
    g = feature['geometry']
    return g['coordinates'] if g['type'] == 'MultiLineString' else [g['coordinates']]
ireland = [f for f in countries if f['properties']['ADMIN'] == 'Ireland'][0]
uk = [f for f in countries if f['properties']['ADMIN'] == 'United Kingdom'][0]
others = [f for f in countries if f['properties']['ADMIN'] in ('United Kingdom', 'Isle of Man', 'France')]
admin1 = load('ne_10m_admin_1_states_provinces')['features']
counties = [f for f in admin1 if f['properties'].get('admin') == 'Ireland']
ni = [f for f in admin1 if f['properties'].get('admin') == 'United Kingdom' and f['properties'].get('region') == 'Northern Ireland']
lakes = load('ne_10m_lakes')['features']
rivers = load('ne_10m_rivers_lake_centerlines')['features']
islands = load('ne_10m_minor_islands')['features']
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
def path_of(rings, step=1, pj=None):
    pj = pj or proj; d = []
    for ring in rings:
        pts = [pj(y, x) for x, y, *_ in ring[::step]]
        if len(pts) < 3: continue
        d.append('M' + ' L'.join(f'{x:.2f},{y:.2f}' for x, y in pts) + 'Z')
    return ''.join(d)
def feature_path(feature, box=None, step=1, pj=None):
    rings = []
    for poly in polys(feature):
        if box and not inbox(poly[0], *box): continue
        for ring in poly:
            r = clip_ring(ring, *box) if box else ring
            if len(r) >= 3: rings.append(r)
    return path_of(rings, step, pj)
def line_path(feature, box, pj=None):
    pj = pj or proj; lo0, la0, lo1, la1 = box; d = []
    for part in lines(feature):
        run = []
        for x, y, *_ in part:
            if lo0 <= x <= lo1 and la0 <= y <= la1: run.append(pj(y, x))
            else:
                if len(run) > 1: d.append('M' + ' L'.join(f'{a:.2f},{b:.2f}' for a, b in run))
                run = []
        if len(run) > 1: d.append('M' + ' L'.join(f'{a:.2f},{b:.2f}' for a, b in run))
    return ''.join(d)
# the view: everything the spread can show at this scale
half_w_deg = (W / 2) / (k * 111 * math.cos(math.radians(53.4)))
VIEW = (L0D - half_w_deg - 0.5, LAT0 - 1.0, L0D + half_w_deg + 0.5, LAT1 + 1.0)
ie_path = feature_path(ireland, VIEW)
other_path = ''.join(feature_path(f, VIEW) for f in others)
county_path = ''.join(feature_path(f, VIEW) for f in counties)
ni_path = ''.join(feature_path(f, VIEW) for f in ni)
island_path = ''.join(feature_path(f, VIEW) for f in islands)
def lake_centre(f):
    ring = polys(f)[0][0]; return sum(p[0] for p in ring) / len(ring), sum(p[1] for p in ring) / len(ring)
lake_path = ''.join(feature_path(f, VIEW) for f in lakes if -10.8 < lake_centre(f)[0] < -5.4 and 51.3 < lake_centre(f)[1] < 55.5)
shannon_path = ''.join(line_path(f, VIEW) for f in rivers if (f['properties'].get('name') or '') == 'Shannon')
# rivers Natural Earth leaves out at this scale, sketched by hand from the towns they pass (lon, lat)
HAND_RIVERS = {
 'Liffey': [(-6.21,53.35),(-6.30,53.345),(-6.42,53.34),(-6.52,53.30),(-6.56,53.22),(-6.53,53.13),(-6.45,53.10)],
 'Boyne': [(-6.33,53.72),(-6.42,53.70),(-6.53,53.69),(-6.68,53.65),(-6.78,53.56),(-6.90,53.50),(-7.05,53.45)],
 'Lee': [(-8.28,51.88),(-8.47,51.90),(-8.65,51.91),(-8.90,51.90),(-9.05,51.92)],
 'Blackwater': [(-7.85,51.95),(-7.88,52.05),(-7.93,52.14),(-8.10,52.15),(-8.28,52.14),(-8.50,52.14),(-8.64,52.13),(-8.90,52.15),(-9.05,52.10)],
 'Suir': [(-6.98,52.25),(-7.12,52.26),(-7.30,52.28),(-7.50,52.34),(-7.70,52.355),(-7.90,52.38),(-7.92,52.52),(-7.85,52.65),(-7.81,52.75)],
 'Nore': [(-6.95,52.38),(-7.05,52.45),(-7.14,52.53),(-7.25,52.65),(-7.33,52.78),(-7.42,52.90)],
 'Barrow': [(-6.95,52.38),(-6.93,52.52),(-6.92,52.72),(-6.93,52.84),(-6.98,52.99),(-7.05,53.10),(-7.17,53.16)],
 'Slaney': [(-6.46,52.34),(-6.52,52.43),(-6.57,52.50),(-6.62,52.62),(-6.70,52.75)],
 'Corrib': [(-9.05,53.27),(-9.08,53.33)],
 'Moy': [(-9.16,54.17),(-9.16,54.11),(-9.12,54.00),(-9.10,53.92)],
 'Erne': [(-8.19,54.50),(-8.05,54.50),(-7.80,54.44),(-7.64,54.34),(-7.55,54.25),(-7.45,54.15),(-7.38,54.05),(-7.36,53.99)],
 'Foyle': [(-7.33,55.00),(-7.38,54.92),(-7.47,54.83),(-7.55,54.75),(-7.60,54.65)],
 'Bann': [(-6.67,55.13),(-6.60,55.00),(-6.45,54.85),(-6.42,54.78)],
 'Lagan': [(-5.93,54.60),(-6.05,54.51),(-6.20,54.45),(-6.25,54.38)],
 'Upper Bann': [(-6.42,54.48),(-6.40,54.40),(-6.27,54.35),(-6.13,54.25)],
}
hand_river_path = ''.join('M' + ' L'.join(f'{x:.2f},{y:.2f}' for x, y in (proj(la, lo) for lo, la in pts)) for pts in HAND_RIVERS.values())
# lakes Natural Earth leaves out at this scale, as ellipses: name, lat, lon, half-length km, half-width km, rotation (0 = north-south, negative leans the top to the west)
ELLIPSE_LAKES = [('Lough Corrib', 53.45, -9.27, 12.5, 4.0, -20), ('Lough Mask', 53.60, -9.37, 8.0, 3.2, -5), ('Lough Conn', 54.03, -9.25, 6.5, 2.0, 0),
 ('Lower Lough Erne', 54.47, -7.85, 11.0, 3.5, -45), ('Lough Leane', 52.03, -9.56, 2.8, 1.8, 60), ('Lough Gill', 54.25, -8.35, 4.0, 1.2, 80), ('Lough Melvin', 54.42, -8.15, 4.0, 1.2, 70), ('Lough Arrow', 54.06, -8.33, 3.0, 1.2, 10), ('Lough Sheelin', 53.80, -7.32, 3.0, 1.8, 70)]
def ellipse_lakes(pj, kk):
    out = []
    for name, la, lo, a, b, rot in ELLIPSE_LAKES:
        x, y = pj(la, lo)
        out.append(f'<ellipse cx="{x:.2f}" cy="{y:.2f}" rx="{b*kk:.2f}" ry="{a*kk:.2f}" transform="rotate({rot} {x:.2f} {y:.2f})" fill="{SEA}" stroke="{INK}" stroke-width="0.22"/>')
    return ''.join(out)

o.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="Newsreader" fill="{INK}">')
o.append(f'<rect width="{W}" height="{H}" fill="{SEA}"/>')
for wdt, col in ((3.2, '#f2f0ea'), (2.2, '#e9e6de'), (1.4, '#dfdbd1'), (0.8, '#d3cec2')):
    o.append(f'<path d="{ie_path}{other_path}{island_path}" fill="none" stroke="{col}" stroke-width="{wdt}" stroke-linejoin="round"/>')
o.append(f'<path d="{other_path}" fill="{FOREIGN}" stroke="{INK}" stroke-width="0.22"/>')
o.append(f'<path d="{ni_path}" fill="{FOREIGN}" stroke="none"/>')
o.append(f'<path d="{county_path}" fill="{LAND}" stroke="{GREY}" stroke-width="0.2" stroke-dasharray="0.25 0.7" fill-rule="evenodd"/>')
o.append(f'<path d="{island_path}" fill="{LAND}" stroke="{INK}" stroke-width="0.25"/>')
o.append(f'<path d="{ie_path}" fill="none" stroke="{INK}" stroke-width="0.3" stroke-linejoin="round"/>')
# the border: Ireland's outline where it meets the United Kingdom, drawn heavier and dashed
o.append(f'<path d="{ie_path}" fill="none" stroke="{INK}" stroke-width="0.55" stroke-dasharray="2.2 1.1" stroke-linejoin="round" clip-path="url(#landonly)"/>')
o.append(f'<clipPath id="landonly"><path d="{other_path}"/></clipPath>')
o.append(f'<path d="{shannon_path}" fill="none" stroke="{INK}" stroke-width="0.6" stroke-linejoin="round" stroke-linecap="round"/>')
o.append(f'<path d="{hand_river_path}" fill="none" stroke="{INK}" stroke-width="0.3" stroke-linejoin="round" stroke-linecap="round"/>')
o.append(f'<path d="{lake_path}" fill="{SEA}" stroke="{INK}" stroke-width="0.22"/>')
o.append(ellipse_lakes(proj, k))

# ---------- names of regions and seas
def region(text, la, lo, size=5.2, rot=0, italic=False, fill='#a39d91', ls=1.2, anchor='middle', xy=None):
    x, y = xy or proj(la, lo)
    st = ' font-style="italic"' if italic else ' font-family="Oswald" font-weight="400"'
    o.append(f'<text x="{x:.2f}" y="{y:.2f}" text-anchor="{anchor}" font-size="{size}" letter-spacing="{ls}" fill="{fill}"{st} transform="rotate({rot} {x:.2f} {y:.2f})">{text}</text>')
region('ATLANTIC OCEAN', 53.6, -11.3, 6.0, rot=-80, italic=True, fill='#b3ada1', ls=2.0)
region('IRISH SEA', 53.6, -5.1, 5.4, rot=-80, italic=True, fill='#b3ada1', ls=2.0)
region('CELTIC SEA', 51.1, -8.0, 5.0, italic=True, fill='#b3ada1', ls=2.0)
region('St George’s Channel', 52.2, -5.85, 3.0, rot=-62, italic=True, fill='#9d978b', ls=0.4)
region('North Channel', 55.05, -5.6, 3.0, rot=-55, italic=True, fill='#9d978b', ls=0.4)
region('ULSTER', 54.65, -7.4, 5.6); region('CONNACHT', 53.7, -8.95, 5.6); region('LEINSTER', 53.05, -7.05, 5.6); region('MUNSTER', 52.25, -8.75, 5.6)
region('NORTHERN IRELAND', 54.78, -6.55, 3.4, ls=0.9, fill='#8d877b'); region('(UNITED KINGDOM)', 54.68, -6.55, 2.6, ls=0.6, fill='#8d877b')
region('SCOTLAND', 55.4, -4.9, 4.4, fill='#8d877b'); region('WALES', 52.45, -4.3, 4.0, fill='#8d877b'); region('ENGLAND', 53.35, -2.55, 4.4, fill='#8d877b'); region('ISLE OF MAN', 54.25, -4.55, 2.6, fill='#8d877b', ls=0.6)
region('THE BURREN', 53.10, -9.02, 3.0, ls=0.8); region('CONNEMARA', 53.45, -9.7, 3.0, ls=0.8)
region('Wicklow Mountains', 53.06, -6.30, 2.6, rot=-70, italic=True, fill='#9d978b', ls=0.3); region('Mourne Mts', 54.13, -6.02, 2.2, italic=True, fill='#9d978b', ls=0.3)
region('Bog of Allen', 53.3, -7.1, 2.6, italic=True, fill='#9d978b', ls=0.3); region('Golden Vale', 52.45, -8.35, 2.6, italic=True, fill='#9d978b', ls=0.3)
region('Donegal Bay', 54.52, -8.6, 2.8, italic=True, fill='#9d978b', ls=0.3); region('Galway Bay', 53.17, -9.25, 2.8, italic=True, fill='#9d978b', ls=0.3)
region('Clew Bay', 53.86, -9.80, 2.6, italic=True, fill='#9d978b', ls=0.3); region('Dingle Bay', 52.06, -9.95, 2.6, italic=True, fill='#9d978b', ls=0.3)
region('Bantry Bay', 51.62, -9.74, 2.6, italic=True, fill='#9d978b', ls=0.3)
region('Shannon Estuary', 52.55, -9.55, 2.4, italic=True, fill='#9d978b', ls=0.3); region('Lough Neagh', 54.62, -6.4, 2.6, italic=True, fill='#6f6a60', ls=0.3)
region('Lough Derg', 52.93, -8.33, 2.4, rot=-60, italic=True, fill='#6f6a60', ls=0.2); region('Lough Ree', 53.55, -7.97, 2.4, rot=-70, italic=True, fill='#6f6a60', ls=0.2)
region('Lough Corrib', 53.46, -9.27, 2.4, rot=-45, italic=True, fill='#6f6a60', ls=0.2); region('Lough Erne', 54.42, -7.85, 2.4, rot=-35, italic=True, fill='#6f6a60', ls=0.2)
region('Lough Foyle', 55.1, -7.1, 2.3, italic=True, fill='#9d978b', ls=0.2); region('Lough Swilly', 55.17, -7.65, 2.2, rot=-60, italic=True, fill='#9d978b', ls=0.2)
region('Belfast Lough', 54.71, -5.80, 2.2, rot=-35, italic=True, fill='#9d978b', ls=0.2); region('Strangford Lough', 54.47, -5.57, 2.0, rot=-75, italic=True, fill='#9d978b', ls=0.2)
region('Carlingford Lough', 54.03, -6.13, 2.0, rot=-35, italic=True, fill='#9d978b', ls=0.2)
region('the Shannon', 53.2, -8.05, 2.4, rot=-78, italic=True, fill='#6f6a60', ls=0.2)
region('Aran Islands', 53.06, -9.75, 2.4, italic=True, fill='#6f6a60', ls=0.2); region('Achill Island', 53.93, -10.1, 2.4, italic=True, fill='#6f6a60', ls=0.2, anchor='end')
region('Rathlin Island', 55.33, -6.2, 2.2, italic=True, fill='#6f6a60', ls=0.2); region('Tory Island', 55.3, -8.25, 2.2, italic=True, fill='#6f6a60', ls=0.2)
region('Blasket Islands', 52.03, -10.55, 2.2, italic=True, fill='#6f6a60', ls=0.2); region('Skellig Michael', 51.73, -10.54, 2.2, italic=True, fill='#6f6a60', ls=0.2)
region('Mizen Head', 51.40, -9.82, 2.2, italic=True, fill='#6f6a60', ls=0.2); region('Malin Head', 55.42, -7.37, 2.2, italic=True, fill='#6f6a60', ls=0.2)
region('Loop Head', 52.52, -9.95, 2.2, italic=True, fill='#6f6a60', ls=0.2); region('Hook Head', 52.08, -6.93, 2.2, italic=True, fill='#6f6a60', ls=0.2)
region('Cliffs of Moher', 52.95, -9.6, 2.2, italic=True, fill='#6f6a60', ls=0.2); region('Giant’s Causeway', 55.28, -6.52, 2.2, italic=True, fill='#6f6a60', ls=0.2)

sx, sy = proj(51.771, -10.540); o.append(f'<circle cx="{sx:.2f}" cy="{sy:.2f}" r="0.5" fill="{INK}"/>')

# ---------- mountains
MOUNTAINS = [('Carrauntoohil', 1038, 51.999, -9.743, 1), ('Lugnaquilla', 925, 52.967, -6.465, -1), ('Slieve Donard', 850, 54.180, -5.921, 1), ('Mweelrea', 814, 53.633, -9.833, -1),
 ('Errigal', 751, 55.034, -8.113, 1), ('Croagh Patrick', 764, 53.760, -9.659, -1), ('Benbulbin', 526, 54.366, -8.475, 1), ('Galtymore', 919, 52.366, -8.182, 1), ('Mount Brandon', 952, 52.235, -10.254, -1), ('Nephin', 806, 54.016, -9.370, 1)]
for name, hgt, la, lo, side in MOUNTAINS:
    x, y = proj(la, lo)
    o.append(f'<path d="M{x:.2f},{y-1.6:.2f} L{x+1.5:.2f},{y+0.9:.2f} L{x-1.5:.2f},{y+0.9:.2f}Z" fill="{INK}" stroke="{INK}" stroke-width="0.3"/>')
    o.append(f'<text x="{x+2.0*side:.2f}" y="{y+0.9:.2f}" text-anchor="{"start" if side>0 else "end"}" font-size="2.3" font-style="italic">{name} <tspan font-style="normal" font-family="Oswald" font-size="2.0" fill="#55504a">{hgt}</tspan></text>')

# ---------- railways: the main lines out of Dublin, single thin lines
RAIL = [
 [(-6.25,53.35),(-6.35,53.71),(-6.40,54.00),(-6.34,54.18),(-6.44,54.42),(-6.05,54.51),(-5.93,54.60)],              # Dublin - Belfast
 [(-5.93,54.60),(-6.21,54.72),(-6.28,54.86),(-6.67,55.13),(-7.33,55.00)],                                           # Belfast - Derry
 [(-5.93,54.60),(-5.82,54.85)], [(-5.93,54.60),(-5.67,54.66)],                                                       # Larne, Bangor
 [(-6.25,53.35),(-6.59,53.38),(-6.91,53.16),(-7.30,53.03),(-7.81,52.68),(-8.20,52.49),(-8.64,52.13),(-8.47,51.90)],  # Dublin - Cork
 [(-8.20,52.49),(-8.62,52.67),(-8.99,52.85),(-8.82,53.07),(-8.75,53.30),(-9.05,53.27)],                              # Limerick Junction - Limerick - Ennis - Galway
 [(-6.91,53.16),(-7.49,53.27),(-7.94,53.42),(-8.75,53.30)],                                                          # Dublin - Galway via Athlone
 [(-7.94,53.42),(-8.18,53.63),(-8.49,53.77),(-9.00,53.72),(-9.30,53.86),(-9.52,53.80)],                              # Athlone - Westport
 [(-6.59,53.38),(-7.34,53.53),(-7.80,53.73),(-8.09,53.94),(-8.30,53.97),(-8.48,54.27)],                              # Dublin - Sligo
 [(-6.91,53.16),(-6.93,52.84),(-7.25,52.65),(-7.11,52.26)],                                                          # Kildare - Waterford
 [(-6.25,53.35),(-6.10,53.20),(-6.05,52.98),(-6.15,52.79),(-6.57,52.50),(-6.46,52.34),(-6.34,52.25)],                # Dublin - Rosslare
 [(-8.20,52.49),(-7.70,52.355),(-7.41,52.35),(-7.11,52.26)],                                                         # Limerick Junction - Waterford
 [(-8.64,52.13),(-9.51,52.06),(-9.70,52.27)], [(-8.47,51.90),(-8.30,51.85)],                                         # Mallow - Tralee; Cork - Cobh
]
for pts in RAIL:
    d = 'M' + ' L'.join(f'{x:.2f},{y:.2f}' for x, y in (proj(a, b) for b, a in pts))
    o.append(f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="0.3" stroke-linejoin="round"/>')
    o.append(f'<path d="{d}" fill="none" stroke="#fff" stroke-width="0.1" stroke-dasharray="1.2 1.2"/>')

# ---------- ferries: Dublin - Holyhead, Rosslare - Pembroke, Belfast - Cairnryan
for a, b in [((53.35,-6.20),(53.31,-4.63)), ((52.25,-6.34),(51.69,-4.95)), ((54.62,-5.88),(54.97,-5.02))]:
    (x0, y0), (x1, y1) = proj(*a), proj(*b)
    o.append(f'<line x1="{x0:.2f}" y1="{y0:.2f}" x2="{x1:.2f}" y2="{y1:.2f}" stroke="{GREY}" stroke-width="0.3" stroke-dasharray="0.6 1.2"/>')

# ---------- cities and towns
CITIES = [('Cork',51.898,-8.47,'S',3.0),('Limerick',52.665,-8.623,'W',3.0),('Galway',53.272,-9.049,'N',3.0),('Waterford',52.258,-7.112,'S',2.8),('Derry / Londonderry',55.0,-7.33,'S',2.6),
 ('Drogheda',53.714,-6.35,'E',2.4),('Dundalk',54.0,-6.4,'E',2.4),('Sligo',54.27,-8.48,'E',2.6),('Kilkenny',52.655,-7.252,'E',2.4),('Tralee',52.27,-9.70,'E',2.4),('Killarney',52.06,-9.51,'E',2.4),
 ('Wexford',52.336,-6.463,'E',2.4),('Athlone',53.424,-7.94,'E',2.4),('Ennis',52.846,-8.986,'W',2.2),('Letterkenny',54.95,-7.73,'W',2.2),('Navan',53.65,-6.68,'E',2.0),('Carlow',52.84,-6.93,'E',2.2),
 ('Mullingar',53.526,-7.34,'E',2.2),('Tullamore',53.27,-7.49,'E',2.0),('Portlaoise',53.03,-7.30,'E',2.0),('Naas',53.22,-6.66,'E',2.0),('Bray',53.20,-6.10,'E',2.0),('Arklow',52.79,-6.15,'E',2.0),('Wicklow',52.98,-6.05,'E',2.0),
 ('Clonmel',52.355,-7.70,'S',2.2),('Thurles',52.68,-7.81,'E',2.2),('Cashel',52.52,-7.89,'E',2.0),('Mallow',52.13,-8.64,'N',2.0),('Youghal',51.95,-7.85,'E',2.0),('Cobh',51.85,-8.30,'E',2.2),('Kinsale',51.71,-8.52,'S',2.0),
 ('Bantry',51.68,-9.45,'E',2.0),('Skibbereen',51.55,-9.27,'S',2.0),('Dingle',52.14,-10.27,'N',2.2),('Listowel',52.45,-9.49,'E',2.0),('Kilrush',52.64,-9.485,'S',2.2),('Lisdoonvarna',53.03,-9.29,'S',2.0),
 ('Clifden',53.49,-10.02,'W',2.0),('Westport',53.80,-9.52,'E',2.2),('Castlebar',53.86,-9.30,'E',2.2),('Ballina',54.11,-9.16,'E',2.2),('Belmullet',54.22,-9.99,'W',2.0),('Carrick-on-Shannon',53.94,-8.09,'E',2.0),
 ('Enniskillen',54.34,-7.64,'W',2.4),('Armagh',54.35,-6.65,'E',2.4),('Newry',54.18,-6.34,'W',2.2),('Downpatrick',54.33,-5.72,'E',2.0),('Bangor',54.66,-5.67,'S',2.0),('Larne',54.85,-5.82,'E',2.0),('Ballymena',54.86,-6.28,'E',2.0),
 ('Coleraine',55.13,-6.67,'N',2.0),('Omagh',54.60,-7.30,'W',2.2),('Strabane',54.83,-7.47,'W',2.0),('Dungannon',54.50,-6.77,'S',2.0),('Birr',53.10,-7.91,'E',2.2),('Trim',53.55,-6.79,'S',2.0),('Kells',53.73,-6.88,'N',2.0),
 ('Cavan',53.99,-7.36,'E',2.2),('Longford',53.73,-7.80,'E',2.0),('Roscommon',53.63,-8.18,'W',2.0),('Tuam',53.51,-8.85,'E',2.0),('Ballinasloe',53.33,-8.22,'S',2.0),('Nenagh',52.86,-8.20,'E',2.0),('Dungarvan',52.09,-7.62,'S',2.0),
 ('New Ross',52.40,-6.94,'W',2.0),('Enniscorthy',52.50,-6.57,'E',2.0),('Rosslare',52.25,-6.34,'E',2.0),('Cahersiveen',51.95,-10.22,'N',2.0),('Foynes',52.61,-9.11,'S',2.0),('Ballyshannon',54.50,-8.19,'E',2.0),
 ('Donegal',54.65,-8.11,'E',2.2),('Killybegs',54.63,-8.45,'S',2.0),('Buncrana',55.14,-7.46,'E',2.0),('Monaghan',54.25,-6.97,'E',2.2),('Portadown',54.42,-6.44,'E',2.0),('Newcastle',54.21,-5.89,'N',2.0),
 ('Maynooth',53.38,-6.59,'N',2.0),('Kildare',53.16,-6.91,'S',2.0),('Clonakilty',51.62,-8.89,'S',2.0),('Macroom',51.90,-8.96,'N',2.0),('Fermoy',52.14,-8.28,'N',2.0),
 ('Kenmare',51.88,-9.58,'S',2.0),('Castletownbere',51.65,-9.91,'S',2.0),('Glengarriff',51.75,-9.55,'N',2.0),('Portrush',55.20,-6.65,'N',2.0),('Ballycastle',55.20,-6.24,'N',2.0),('Antrim',54.72,-6.21,'E',2.0),
 ('Lisburn',54.51,-6.05,'S',2.0),('Newtownards',54.59,-5.69,'E',2.0),('Kilkee',52.68,-9.65,'N',2.0),('Doolin',53.01,-9.38,'W',2.0),('Westport',53.80,-9.52,'S',2.2),
 ('Cairnryan',54.97,-5.02,'E',2.0),('Holyhead',53.31,-4.63,'E',2.0),('Liverpool',53.41,-2.99,'E',2.4),('Pembroke',51.69,-4.95,'E',2.0),('Douglas',54.15,-4.48,'E',2.0),('Campbeltown',55.43,-5.60,'E',2.0),('Fishguard',52.00,-4.98,'E',2.0)]
seen = set()
for name, la, lo, side, fs in CITIES:
    if name in seen: continue
    seen.add(name)
    x, y = proj(la, lo)
    o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="0.75" fill="{INK}"/>')
    dx, dy, anc = {'E': (1.6, 0.9, 'start'), 'W': (-1.6, 0.9, 'end'), 'N': (0, -1.6, 'middle'), 'S': (0, 3.1, 'middle')}[side]
    o.append(f'<text x="{x+dx:.2f}" y="{y+dy:.2f}" text-anchor="{anc}" font-size="{fs}" font-family="Oswald" font-weight="400" letter-spacing="0.15">{name}</text>')
# Dublin and Belfast: a double ring; a red frame round Dublin that the inset enlarges
for name, la, lo, fs in (('DUBLIN', 53.347, -6.26, 3.8), ('BELFAST', 54.597, -5.93, 3.4)):
    cx, cy = proj(la, lo)
    o.append(f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="1.5" fill="none" stroke="{INK}" stroke-width="0.4"/><circle cx="{cx:.2f}" cy="{cy:.2f}" r="0.6" fill="{INK}"/>')
    o.append(f'<text x="{cx+2.6:.2f}" y="{cy-1.4:.2f}" font-size="{fs}" font-family="Oswald" font-weight="500" letter-spacing="0.3">{name}</text>')
fx0, fy0 = proj(53.42, -6.42); fx1, fy1 = proj(53.27, -6.04)
o.append(f'<rect x="{fx0:.2f}" y="{fy0:.2f}" width="{fx1-fx0:.2f}" height="{fy1-fy0:.2f}" fill="none" stroke="{RED}" stroke-width="0.45"/>')
o.append(f'<text x="{fx1+1.2:.2f}" y="{(fy0+fy1)/2+0.8:.2f}" font-size="2.2" font-style="italic" fill="{RED}">see the plan of Dublin</text>')

# ---------- story sites: number, lat, lon, nudge (mm); filled in from the page plan
SITES = json.loads(os.environ.get('SITES', '[]'))
INSET_SITES = json.loads(os.environ.get('INSET_SITES', '[]'))
def site(x, y, dx, dy, num, r=2.5, fs=3.0):
    o.append(f'<line x1="{x:.2f}" y1="{y:.2f}" x2="{x+dx:.2f}" y2="{y+dy:.2f}" stroke="{RED}" stroke-width="0.3"/>')
    o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="0.6" fill="{RED}"/>')
    o.append(f'<circle cx="{x+dx:.2f}" cy="{y+dy:.2f}" r="{r}" fill="{RED}" stroke="#fff" stroke-width="0.3"/>')
    o.append(f'<text x="{x+dx:.2f}" y="{y+dy+fs*0.35:.2f}" text-anchor="middle" font-size="{fs}" font-family="Oswald" font-weight="700" fill="#fff">{num}</text>')
fold = {}
for num, la, lo, (dx, dy) in SITES:
    x, y = proj(la, lo); site(x, y, dx, dy, num); fold[num] = round(x + dx)
print('site marker x (fold at 312):', fold)

# ---------- the plan of Dublin, drawn by hand at about ten times the scale
IW, IH = (140.0, 100.0) if TALL else (150.0, 108.0)
IX, IY = W - 10 - IW, 10.0
LO0, LO1 = -6.42, -6.42 + IW / (IH / (0.163 * (150 / IW))) * 0  # placeholder, set below
ky = IH / 0.163 * (IW / 150.0) ; kx = ky * math.cos(math.radians(53.35))
LA1 = 53.43; LA0 = LA1 - IH / ky; LO0 = -6.42; LO1 = LO0 + IW / kx
def ip(la, lo): return IX + (lo - LO0) * kx, IY + (LA1 - la) * ky
o.append(f'<clipPath id="dublin"><rect x="{IX}" y="{IY}" width="{IW}" height="{IH}"/></clipPath>')
o.append(f'<g clip-path="url(#dublin)"><rect x="{IX}" y="{IY}" width="{IW}" height="{IH}" fill="{SEA}"/>')
# the mainland shore from Portmarnock round the bay to Killiney, with Howth Head on its isthmus (lon, lat)
SHORE = [(-6.60,53.60),(-6.14,53.60),(-6.13,53.43),(-6.12,53.42),(-6.125,53.405),(-6.12,53.395),(-6.105,53.393),(-6.07,53.392),(-6.05,53.39),(-6.032,53.383),(-6.04,53.37),(-6.055,53.36),(-6.08,53.363),(-6.10,53.372),(-6.115,53.38),(-6.122,53.385),
 (-6.14,53.378),(-6.16,53.368),(-6.19,53.362),(-6.215,53.357),(-6.225,53.352),(-6.20,53.349),(-6.185,53.347),(-6.195,53.343),(-6.215,53.342),(-6.21,53.333),(-6.20,53.322),(-6.19,53.312),(-6.175,53.302),
 (-6.15,53.297),(-6.13,53.296),(-6.115,53.29),(-6.095,53.28),(-6.10,53.27),(-6.115,53.255),(-6.12,53.20),(-6.60,53.20)]
o.append(f'<path d="{"M" + " L".join(f"{x:.2f},{y:.2f}" for x, y in (ip(la, lo) for lo, la in SHORE))}Z" fill="{LAND}" stroke="{INK}" stroke-width="0.35" stroke-linejoin="round"/>')
BULL = [(-6.145,53.362),(-6.13,53.37),(-6.118,53.378),(-6.122,53.381),(-6.138,53.374),(-6.15,53.366)]
o.append(f'<path d="{"M" + " L".join(f"{x:.2f},{y:.2f}" for x, y in (ip(la, lo) for lo, la in BULL))}Z" fill="{LAND}" stroke="{INK}" stroke-width="0.3"/>')
def iline(pts, wdt, col=INK, dash=None):
    d = 'M' + ' L'.join(f'{x:.2f},{y:.2f}' for x, y in (ip(la, lo) for lo, la in pts))
    o.append(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{wdt}" stroke-linejoin="round" stroke-linecap="round"{" stroke-dasharray=" + chr(34) + dash + chr(34) if dash else ""}/>')
LIFFEY = [(-6.45,53.352),(-6.40,53.355),(-6.35,53.350),(-6.31,53.347),(-6.293,53.346),(-6.274,53.346),(-6.259,53.347),(-6.253,53.348),(-6.23,53.347),(-6.20,53.345),(-6.18,53.344)]
iline(LIFFEY, 1.6); iline(LIFFEY, 1.1, SEA)
iline([(-6.225,53.343),(-6.233,53.33),(-6.245,53.315),(-6.28,53.298),(-6.33,53.28)], 0.3)          # Dodder
iline([(-6.23,53.36),(-6.27,53.372),(-6.31,53.385),(-6.36,53.395)], 0.3)                            # Tolka
iline([(-6.24,53.35),(-6.255,53.36),(-6.27,53.362),(-6.33,53.375),(-6.40,53.382),(-6.45,53.385)], 0.3, SOFT, '0.8 0.5')   # Royal Canal
iline([(-6.235,53.34),(-6.25,53.333),(-6.265,53.33),(-6.29,53.333),(-6.33,53.336),(-6.38,53.342),(-6.45,53.345)], 0.3, SOFT, '0.8 0.5')  # Grand Canal
iline([(-6.185,53.347),(-6.155,53.342)], 0.5); iline([(-6.145,53.362),(-6.165,53.350)], 0.5)                     # the Great South Wall, the Bull Wall
PARK = [(-6.36,53.372),(-6.32,53.368),(-6.295,53.360),(-6.30,53.352),(-6.33,53.347),(-6.355,53.352),(-6.365,53.362)]
o.append(f'<path d="{"M" + " L".join(f"{x:.2f},{y:.2f}" for x, y in (ip(la, lo) for lo, la in PARK))}Z" fill="none" stroke="{INK}" stroke-width="0.3" stroke-dasharray="0.4 0.4"/>')
def ilabel(text, la, lo, size=2.6, italic=True, fill='#6f6a60', anchor='middle', ls=0.6, rot=0):
    x, y = ip(la, lo)
    st = ' font-style="italic"' if italic else ' font-family="Oswald" font-weight="400"'
    o.append(f'<text x="{x:.2f}" y="{y:.2f}" text-anchor="{anchor}" font-size="{size}" letter-spacing="{ls}" fill="{fill}"{st} transform="rotate({rot} {x:.2f} {y:.2f})">{text}</text>')
for text, la, lo in [('HOWTH',53.395,-6.075),('CLONTARF',53.368,-6.20),('DRUMCONDRA',53.372,-6.255),('GLASNEVIN',53.378,-6.29),('FINGLAS',53.392,-6.305),('SANTRY',53.405,-6.245),('RAHENY',53.385,-6.175),
 ('CABRA',53.365,-6.30),('BALLYFERMOT',53.342,-6.365),('THE LIBERTIES',53.339,-6.282),('RATHMINES',53.323,-6.265),('CRUMLIN',53.322,-6.31),('RATHFARNHAM',53.298,-6.285),('DUNDRUM',53.292,-6.245),
 ('SANDYMOUNT',53.330,-6.215),('BLACKROCK',53.305,-6.185),('DÚN LAOGHAIRE',53.288,-6.135),('DALKEY',53.276,-6.10),('TALLAGHT',53.29,-6.36),('CLONDALKIN',53.32,-6.395),('BLANCHARDSTOWN',53.39,-6.38),('STILLORGAN',53.288,-6.20)]:
    ilabel(text, la, lo, 2.2, False, '#8d877b', ls=0.7)
ilabel('Phoenix Park', 53.362, -6.33, 2.3); ilabel('Dublin Bay', 53.325, -6.16, 2.8, fill='#9d978b', ls=0.8); ilabel('Bull Island', 53.368, -6.13, 2.0, rot=-28)
ilabel('Howth Head', 53.372, -6.06, 2.0); ilabel('Liffey', 53.3535, -6.37, 2.0, rot=-3); ilabel('Dodder', 53.318, -6.252, 1.9, rot=50); ilabel('Tolka', 53.389, -6.335, 1.9, rot=-18, anchor='start')
ilabel('Royal Canal', 53.378, -6.36, 1.9, rot=-5); ilabel('Grand Canal', 53.3365, -6.35, 1.9, rot=-3); ilabel('to the airport, 10 km', 53.425, -6.25, 2.0, anchor='start'); ilabel('Dalkey Island', 53.272, -6.082, 1.8)
# the harbour arms of Dún Laoghaire, the Poolbeg chimneys, the Baily lighthouse
iline([(-6.145,53.294),(-6.142,53.300),(-6.135,53.3045)], 0.45); iline([(-6.118,53.293),(-6.12,53.300),(-6.128,53.304)], 0.45)
px, py = ip(53.3405, -6.188); o.append(f'<rect x="{px-0.5:.2f}" y="{py-3.2:.2f}" width="0.8" height="3.2" fill="{INK}"/><rect x="{px+0.9:.2f}" y="{py-3.2:.2f}" width="0.8" height="3.2" fill="{INK}"/>')
for num, la, lo, (dx, dy) in INSET_SITES:
    x, y = ip(la, lo); site(x, y, dx, dy, num, 2.4, 2.9)
o.append('</g>')
o.append(f'<rect x="{IX}" y="{IY}" width="{IW}" height="{IH}" fill="none" stroke="{INK}" stroke-width="0.35"/>')
o.append(f'<text x="{IX+3}" y="{IY+5.8}" font-size="3.8" font-family="Oswald" font-weight="500" letter-spacing="0.8">DUBLIN</text>')
o.append(f'<text x="{IX+3}" y="{IY+9.6}" font-size="2.5" font-style="italic" fill="{SOFT}">enlarged {round((ky/111)/k):d} times from the main map; the shore, the rivers and the canals drawn by hand</text>')
bw = 5 * ky / 111; by = IY + IH - 5
o.append(f'<rect x="{IX+IW-3-bw:.2f}" y="{by:.2f}" width="{bw:.2f}" height="1.2" fill="{INK}"/><text x="{IX+IW-3-bw/2:.2f}" y="{by-1.2:.2f}" text-anchor="middle" font-size="2.2" font-family="Oswald">5 km</text>')

# ---------- the North Atlantic, a locator at about one-twentieth the scale
NW, NH = 165.0, 118.0; NX, NY = 10.0, 150.0; CAP = 24.0
NL0 = -36.0
np1, np2, np0 = map(math.radians, (42, 62, 52))
nn = math.log(math.cos(np1) / math.cos(np2)) / math.log(math.tan(math.pi/4 + np2/2) / math.tan(math.pi/4 + np1/2))
nF = math.cos(np1) * math.tan(math.pi/4 + np1/2) ** nn / nn
nrho0 = R * nF / math.tan(math.pi/4 + np0/2) ** nn
def nlcc(lat, lon):
    la, lo = math.radians(lat), math.radians(lon - NL0)
    rho = R * nF / math.tan(math.pi/4 + la/2) ** nn
    return rho * math.sin(nn * lo), nrho0 - rho * math.cos(nn * lo)
nk = (NW - 4) / (nlcc(45, 10)[0] - nlcc(45, -79)[0])
ncx = NX + NW / 2; ncy = NY + NH / 2
def npj(la, lo):
    x, y = nlcc(la, lo); return ncx + x * nk, ncy - (y - nlcc(49.5, NL0)[1]) * nk
NBOX = (-80, 30, 20, 72)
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
o.append(f'<clipPath id="atl"><rect x="{NX}" y="{NY}" width="{NW}" height="{NH}"/></clipPath><g clip-path="url(#atl)">')
o.append(f'<rect x="{NX}" y="{NY}" width="{NW}" height="{NH}" fill="{SEA}"/>')
allc = ''.join(npath(f, NBOX) for f in countries if f['properties']['ADMIN'] != 'Ireland')
o.append(f'<path d="{allc}" fill="{FOREIGN}" stroke="{INK}" stroke-width="0.15"/>')
o.append(f'<path d="{npath(ireland, NBOX, 1)}" fill="{LAND}" stroke="{INK}" stroke-width="0.3"/>')
# three crossings: the cable of 1866, the flight of 1919, the emigrant ships
def gc(a, b, nseg=40):
    (la1, lo1), (la2, lo2) = (map(math.radians, a), map(math.radians, b))
    d = 2 * math.asin(math.sqrt(math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2))
    pts = []
    for i in range(nseg + 1):
        f = i / nseg; A = math.sin((1 - f) * d) / math.sin(d); B = math.sin(f * d) / math.sin(d)
        x = A * math.cos(la1) * math.cos(lo1) + B * math.cos(la2) * math.cos(lo2); y = A * math.cos(la1) * math.sin(lo1) + B * math.cos(la2) * math.sin(lo2); z = A * math.sin(la1) + B * math.sin(la2)
        pts.append(npj(math.degrees(math.atan2(z, math.sqrt(x * x + y * y))), math.degrees(math.atan2(y, x))))
    return 'M' + ' L'.join(f'{x:.2f},{y:.2f}' for x, y in pts)
CROSSINGS = json.loads(os.environ.get('CROSSINGS', '[]'))   # [{"from":[lat,lon],"to":[lat,lon],"label":"...","style":"cable|flight|ship","at":0.5,"dy":-1.5}]
for c in CROSSINGS:
    style = {'cable': (INK, 0.45, '1.4 0.8'), 'flight': (RED, 0.5, '1.6 1.0'), 'ship': (GREY, 0.45, '0.5 1.0')}[c.get('style', 'ship')]
    o.append(f'<path d="{gc(c["from"], c["to"])}" fill="none" stroke="{style[0]}" stroke-width="{style[1]}" stroke-dasharray="{style[2]}"/>')
    for la, lo in (c['from'], c['to']):
        x, y = npj(la, lo); o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="0.6" fill="{style[0]}"/>')
    if c.get('label'):
        pts_ = gc(c['from'], c['to'], 40).replace('M', '').split(' L'); mid = pts_[max(0, min(40, round(c.get('at', 0.5) * 40)))].split(',')
        o.append(f'<text x="{float(mid[0]):.2f}" y="{float(mid[1]) + c.get("dy", -1.5):.2f}" text-anchor="middle" font-size="2.1" font-style="italic" fill="{style[0]}">{c["label"]}</text>')
for name, la, lo, anc in [('New York',40.71,-74.0,'start'),('St John’s',47.56,-52.71,'start'),('Reykjavík',64.14,-21.9,'start'),('London',51.5,-0.12,'start'),('Lisbon',38.72,-9.14,'start'),('Boston',42.36,-71.06,'start'),('Halifax',44.65,-63.57,'end')]:
    x, y = npj(la, lo); o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="0.6" fill="{INK}"/><text x="{x+(1.3 if anc=="start" else -1.3):.2f}" y="{y+0.8-(2.6 if name=="Boston" else 0):.2f}" text-anchor="{anc}" font-size="2.1" font-family="Oswald">{name}</text>')
for text, la, lo, size in [('IRELAND',51.0,-9.5,2.6),('BRITAIN',54.0,-2.0,2.4),('FRANCE',47.0,2.0,2.4),('SPAIN',40.5,-3.5,2.4),('ICELAND',65.0,-18.5,2.4),('GREENLAND',63.0,-44.0,2.4),('NEWFOUNDLAND',49.0,-56.5,2.0),('CANADA',52.0,-70.0,2.6),('UNITED STATES',43.5,-76.0,2.4),('NORTH ATLANTIC OCEAN',48.0,-33.0,3.4),('PORTUGAL',39.5,-8.2,1.8)]:
    x, y = npj(la, lo); o.append(f'<text x="{x:.2f}" y="{y:.2f}" text-anchor="middle" font-size="{size}" font-family="Oswald" letter-spacing="0.7" fill="#8d877b">{text}</text>')
o.append('</g>')
o.append(f'<rect x="{NX}" y="{NY+NH}" width="{NW}" height="{CAP}" fill="#fff"/><line x1="{NX}" y1="{NY+NH}" x2="{NX+NW}" y2="{NY+NH}" stroke="{GREY}" stroke-width="0.2"/>')
o.append(f'<rect x="{NX}" y="{NY}" width="{NW}" height="{NH+CAP}" fill="none" stroke="{INK}" stroke-width="0.35"/>')
o.append(f'<rect x="{NX+0.2}" y="{NY+0.2}" width="78" height="8" fill="#fff" opacity="0.85"/><text x="{NX+3}" y="{NY+5.8}" font-size="3.8" font-family="Oswald" font-weight="500" letter-spacing="0.8">THE LAST LAND BEFORE AMERICA</text>')
ATL_CAPTION = json.loads(os.environ.get('ATL_CAPTION', '[]'))
for i, line in enumerate(ATL_CAPTION):
    o.append(f'<text x="{NX+3}" y="{NY+NH+5+i*3.4}" font-size="2.4" font-style="italic" fill="{SOFT}">{line}</text>')
print('atlantic inset scale ratio', round((nk / 1.0) and (k / nk), 1))

# ---------- two islands at the edge: a plan of the Great Blasket and a profile of Skellig Michael
PX, PY, PW, PH = 10.0, 10.0, 150.0, 118.0
o.append(f'<rect x="{PX}" y="{PY}" width="{PW}" height="{PH}" fill="#fff" stroke="{INK}" stroke-width="0.35"/>')
o.append(f'<text x="{PX+3}" y="{PY+5.8}" font-size="3.8" font-family="Oswald" font-weight="500" letter-spacing="0.8">TWO ISLANDS AT THE EDGE</text>')
o.append(f'<text x="{PX+3}" y="{PY+9.6}" font-size="2.4" font-style="italic" fill="{SOFT}">Left, the Great Blasket and its sound, drawn to scale and simplified; right, Skellig Michael in profile from the south, heights doubled for clarity.</text>')
# the Blasket plan: kilometres east and north of the island’s north-eastern tip
BS = 8.6; BX0, BY0 = PX + 48.0, PY + 44.0
def bp(x, y): return BX0 + x * BS, BY0 - y * BS
def bpoly(pts, fill, stroke=INK, wdt=0.3, dash=None):
    d = 'M' + ' L'.join(f'{x:.2f},{y:.2f}' for x, y in (bp(*q) for q in pts)) + 'Z'
    o.append(f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{wdt}"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>')
o.append(f'<rect x="{PX+2}" y="{PY+12}" width="78" height="66" fill="{SEA}"/>')
o.append(f'<clipPath id="blasketclip"><rect x="{PX+2}" y="{PY+12}" width="78" height="66"/></clipPath><g clip-path="url(#blasketclip)">')
island = [(0,0),(-0.25,0.32),(-0.8,0.48),(-1.5,0.40),(-2.2,0.12),(-2.9,-0.32),(-3.5,-0.85),(-4.1,-1.55),(-4.65,-2.35),(-4.45,-2.62),(-3.8,-2.15),(-3.15,-1.6),(-2.5,-1.1),(-1.8,-0.75),(-1.1,-0.5),(-0.5,-0.32),(-0.15,-0.2)]
bpoly(island, LAND)
mainland = [(1.15,0.55),(1.45,0.42),(1.75,0.55),(1.9,0.95),(2.25,1.3),(2.45,1.75),(2.3,2.2),(2.6,2.7),(3.2,3.2),(4.5,3.4),(4.5,-3.5),(3.3,-2.4),(2.6,-1.6),(2.15,-1.1),(1.85,-0.6),(1.6,-0.1),(1.3,0.2)]
bpoly(mainland, LAND)
bpoly([(0.55,1.05),(0.85,1.2),(1.05,1.08),(0.95,0.85),(0.65,0.82)], LAND)   # Beginish
o.append('</g>')
o.append(f'<rect x="{PX+2}" y="{PY+12}" width="78" height="66" fill="none" stroke="{INK}" stroke-width="0.25"/>')
def blabel(text, x, y, size=2.3, italic=True, fill=SOFT, anchor='middle', rot=0, fam=None, ls=0):
    px_, py_ = bp(x, y)
    st = f'font-size="{size}" fill="{fill}" text-anchor="{anchor}"' + (' font-style="italic"' if italic else '') + (f' font-family="{fam}"' if fam else '') + (f' letter-spacing="{ls}"' if ls else '')
    tr = f' transform="rotate({rot} {px_:.2f} {py_:.2f})"' if rot else ''
    o.append(f'<text x="{px_:.2f}" y="{py_:.2f}" {st}{tr}>{text}</text>')
blabel('AN BLASCAOD MÓR · THE GREAT BLASKET', -2.4, -1.05, 2.4, False, INK, rot=29, fam='Oswald', ls=0.5)
blabel('An Trá Bhán, the White Strand', -0.9, 0.85, 2.0)
o.append(f'<line x1="{bp(-0.55,0.42)[0]:.2f}" y1="{bp(-0.55,0.42)[1]:.2f}" x2="{bp(-0.75,0.72)[0]:.2f}" y2="{bp(-0.75,0.72)[1]:.2f}" stroke="{SOFT}" stroke-width="0.2"/>')
vx, vy = bp(-0.55, 0.05)
for i in range(7):   # the village, a handful of roofs on the north-facing slope
    o.append(f'<rect x="{vx-2.6+ (i%4)*1.3:.2f}" y="{vy-0.9+(i//4)*1.1:.2f}" width="0.8" height="0.6" fill="{INK}"/>')
blabel('the village, left in 1953', 0.15, -0.62, 2.0, anchor='start')
blabel('Beginish', 0.8, 1.42, 1.9)
blabel('Blasket Sound', 1.05, -1.75, 2.4, rot=-62)
blabel('Dunmore Head', 1.75, 0.2, 2.0, anchor='start')
blabel('Dún Chaoin · Dunquin', 2.75, 2.35, 2.2, anchor='start', italic=False, fill=INK, fam='Oswald')
o.append(f'<circle cx="{bp(2.55,2.3)[0]:.2f}" cy="{bp(2.55,2.3)[1]:.2f}" r="0.7" fill="{INK}"/>')
blabel('the pier', 2.65, 1.75, 1.9, anchor='start')
blabel('Slea Head', 2.3, -1.45, 2.0, anchor='start')
blabel('THE MAINLAND', 3.35, -1.6, 2.4, False, '#a39d91', fam='Oswald', ls=0.8, rot=-90)
blabel('ATLANTIC', -3.4, 0.15, 2.6, False, '#a39d91', fam='Oswald', ls=1.2)
bx0, by0 = bp(-4.6, -3.1)
o.append(f'<rect x="{bx0:.2f}" y="{by0:.2f}" width="{BS:.2f}" height="1.0" fill="{INK}"/><rect x="{bx0+BS:.2f}" y="{by0:.2f}" width="{BS:.2f}" height="1.0" fill="#fff" stroke="{INK}" stroke-width="0.25"/>')
o.append(f'<text x="{bx0:.2f}" y="{by0-1.0:.2f}" font-size="2.0" font-family="Oswald" text-anchor="middle">0</text><text x="{bx0+2*BS:.2f}" y="{by0-1.0:.2f}" font-size="2.0" font-family="Oswald" text-anchor="middle">2 km</text>')
o.append(f'<text x="{PX+3}" y="{PY+PH-3.2}" font-size="2.2" font-style="italic" fill="{SOFT}">Great Blasket: 5.2 km long, 160 people in 1911, 21 on the day it was left. Skellig Michael: 12 km out, 21.9 hectares, peaks of 218 and 185 m.</text>')
# the Skellig profile, from the south: metres across and up, with the height doubled
SKX, SKY = PX + 84.0, PY + 70.0
sk = 0.078; vex = 2.0
def sp(xm, hm): return SKX + xm * sk, SKY - hm * sk * vex
o.append(f'<rect x="{PX+82}" y="{PY+12}" width="66" height="66" fill="none" stroke="{INK}" stroke-width="0.25"/>')
o.append(f'<text x="{PX+84}" y="{PY+16.2}" font-size="2.6" font-family="Oswald" font-weight="500" letter-spacing="0.6">SCEILG MHICHÍL · SKELLIG MICHAEL</text>')
prof = [(0,0),(30,40),(70,95),(110,140),(150,185),(190,218),(230,205),(270,170),(300,150),(330,135),(360,130),(390,140),(430,160),(470,178),(510,185),(545,178),(580,150),(620,110),(660,70),(700,35),(740,0)]
d = 'M' + ' L'.join(f'{x:.2f},{y:.2f}' for x, y in (sp(*q) for q in prof)) + 'Z'
o.append(f'<path d="{d}" fill="{LAND}" stroke="{INK}" stroke-width="0.35"/>')
o.append(f'<rect x="{PX+82}" y="{SKY:.2f}" width="66" height="{PY+78-SKY:.2f}" fill="{SEA}"/><line x1="{PX+82}" y1="{SKY:.2f}" x2="{PX+148}" y2="{SKY:.2f}" stroke="{INK}" stroke-width="0.3"/>')
for h in (50, 100, 150, 200):
    x, y = sp(0, h); o.append(f'<line x1="{PX+82.5}" y1="{y:.2f}" x2="{PX+85}" y2="{y:.2f}" stroke="{SOFT}" stroke-width="0.2"/><text x="{PX+85.6}" y="{y+0.7:.2f}" font-size="1.9" fill="{SOFT}">{h} m</text>')
# the steps: from Blind Man’s Cove on the east side up to the saddle and on to the monastery
steps = [(700,30),(640,80),(560,115),(470,125),(400,130),(360,130),(420,152),(480,172),(510,180)]
o.append(f'<path d="M' + ' L'.join(f'{x:.2f},{y:.2f}' for x, y in (sp(*q) for q in steps)) + f'" fill="none" stroke="{RED}" stroke-width="0.5" stroke-dasharray="0.7 0.6"/>')
for i, (xm, hm) in enumerate([(500,186),(515,188),(530,186),(508,192),(523,193)]):   # the beehive cells on the shelf
    x, y = sp(xm, hm); o.append(f'<path d="M{x-1.1:.2f},{y:.2f} a1.1,1.1 0 0 1 2.2,0Z" fill="#fff" stroke="{INK}" stroke-width="0.25"/>')
lx, ly = sp(120, 56); o.append(f'<rect x="{lx-0.6:.2f}" y="{ly-3.2:.2f}" width="1.2" height="3.2" fill="#fff" stroke="{INK}" stroke-width="0.25"/>')
def slabel(text, xm, hm, size=2.0, anchor='middle', fill=SOFT, italic=True, dx=0, dy=0):
    x, y = sp(xm, hm); o.append(f'<text x="{x+dx:.2f}" y="{y+dy:.2f}" font-size="{size}" text-anchor="{anchor}" fill="{fill}"' + (' font-style="italic"' if italic else '') + f'>{text}</text>')
slabel('South Peak, 218 m', 190, 218, dy=-1.6)
slabel('the hermitage', 232, 200, 1.8, anchor='start', dx=1.5, dy=4.0)
slabel('Christ’s Saddle, 130 m', 362, 130, 1.9, dy=5.5)
slabel('the monastery: six cells, two oratories', 515, 196, 1.9, dy=-2.2)
slabel('about 600 steps', 470, 120, 1.9, fill=RED, dy=5.5)
slabel('Blind Man’s Cove, the landing', 700, 30, 1.8, anchor='end', dx=-1.5, dy=-1)
slabel('the lighthouse, 1826', 120, 56, 1.8, anchor='start', dx=1.5, dy=-2.2)
slabel('SEA LEVEL', 10, 0, 1.8, anchor='start', dy=2.6, italic=False)
o.append(f'<rect x="{sp(560,0)[0]:.2f}" y="{SKY+2.2:.2f}" width="{100*sk:.2f}" height="0.9" fill="{INK}"/><rect x="{sp(660,0)[0]:.2f}" y="{SKY+2.2:.2f}" width="{100*sk:.2f}" height="0.9" fill="#fff" stroke="{INK}" stroke-width="0.25"/><text x="{sp(548,0)[0]:.2f}" y="{SKY+3.1:.2f}" font-size="1.8" font-family="Oswald" text-anchor="end">200 m across</text>')
o.append(f'<text x="{PX+84}" y="{PY+76.6}" font-size="1.9" font-style="italic" fill="{SOFT}">Schematic; the steps and buildings are placed, not surveyed.</text>')
# the facts beneath, in two columns
for col, lines_ in enumerate([
    ['THE GREAT BLASKET, CO. KERRY', 'Three miles off Dún Chaoin at the end of the Dingle', 'peninsula. A village of fishermen and Irish speakers', 'that produced three of the best books in the language', 'between 1929 and 1936. After a young man died in', 'January 1947 with no boat able to cross for a doctor,', 'the islanders asked to be moved; the state took the', 'last of them off on 17 November 1953. Page 11.'],
    ['SKELLIG MICHAEL, CO. KERRY', 'A sandstone pyramid 12 km into the Atlantic. Monks', 'built six stone cells on its shelf some time before', 'the ninth century; the Annals of Ulster record the', 'Vikings carrying off the abbot Étgal in 824. A', 'lighthouse since 1826; a World Heritage Site since', '1996; 180 visitors a day between mid-May and the', 'end of September, when the sea allows. Page 11.']]):
    for i, line in enumerate(lines_):
        bold = (i == 0)
        o.append(f'<text x="{PX+3+col*74}" y="{PY+83.5+i*3.3:.2f}" font-size="{2.4 if bold else 2.2}"' + (' font-family="Oswald" font-weight="500" letter-spacing="0.5"' if bold else f' font-style="italic" fill="{SOFT}"') + f'>{line}</text>')

# ---------- key to the symbols
LX, LY, LW, LH = IX + IW - 74, IY + IH + 8, 74.0, 50.0
o.append(f'<rect x="{LX}" y="{LY}" width="{LW}" height="{LH}" fill="#fff" stroke="{INK}" stroke-width="0.3"/>')
o.append(f'<text x="{LX+3}" y="{LY+5.2}" font-size="3.2" font-family="Oswald" font-weight="500" letter-spacing="0.8">KEY</text>')
ky0 = LY + 10.5
def krow(i, text):
    o.append(f'<text x="{LX+14}" y="{ky0+i*5.6+0.9:.2f}" font-size="2.5" font-style="italic" fill="{SOFT}">{text}</text>')
site(LX + 4, ky0, 3.5, 0, '8', 2.2, 2.6); krow(0, 'where a story in this issue happened (page 8)')
o.append(f'<line x1="{LX+3}" y1="{ky0+5.6:.2f}" x2="{LX+11}" y2="{ky0+5.6:.2f}" stroke="{INK}" stroke-width="0.55" stroke-dasharray="2.2 1.1"/>'); krow(1, 'the border: Northern Ireland is in the United Kingdom')
o.append(f'<line x1="{LX+3}" y1="{ky0+11.2:.2f}" x2="{LX+11}" y2="{ky0+11.2:.2f}" stroke="{GREY}" stroke-width="0.2" stroke-dasharray="0.25 0.7"/>'); krow(2, 'county boundary')
o.append(f'<line x1="{LX+3}" y1="{ky0+16.8:.2f}" x2="{LX+11}" y2="{ky0+16.8:.2f}" stroke="{INK}" stroke-width="0.3"/><line x1="{LX+3}" y1="{ky0+16.8:.2f}" x2="{LX+11}" y2="{ky0+16.8:.2f}" stroke="#fff" stroke-width="0.1" stroke-dasharray="1.2 1.2"/>'); krow(3, 'railway')
o.append(f'<line x1="{LX+3}" y1="{ky0+22.4:.2f}" x2="{LX+11}" y2="{ky0+22.4:.2f}" stroke="{GREY}" stroke-width="0.3" stroke-dasharray="0.6 1.2"/>'); krow(4, 'ferry to Britain')
o.append(f'<path d="M{LX+7:.2f},{ky0+26.4:.2f} L{LX+8.5:.2f},{ky0+28.9:.2f} L{LX+5.5:.2f},{ky0+28.9:.2f}Z" fill="{INK}"/>'); krow(5, 'mountain, height in metres')
o.append(f'<ellipse cx="{LX+7:.2f}" cy="{ky0+33.6:.2f}" rx="3.2" ry="1.3" fill="{SEA}" stroke="{INK}" stroke-width="0.22"/>'); krow(6, 'lough')

# ---------- title, scale bar, compass
o.append(f'<g transform="translate({W-14},{H-24})" text-anchor="end">')
o.append(f'<text font-family="Playfair Display" font-weight="900" font-style="italic" font-size="16">Ireland</text>')
o.append(f'<text y="7" font-family="Oswald" font-weight="500" font-size="3.4" letter-spacing="1.4" fill="{SOFT}">THE WORLD POST · ISSUE 003 · WHERE THE STORIES HAPPENED</text>')
o.append(f'<text y="12.5" font-size="3.0" font-style="italic" fill="{SOFT}">Numbers in circles are listed on page 8. Coastlines and boundaries after Natural Earth; the smaller rivers and lakes, and the plan of Dublin, drawn by hand.</text></g>')
bx, by = 312 - 12 - 200 * k, H - 14
o.append(f'<g font-family="Oswald" font-size="2.4" text-anchor="middle">')
for i in range(4):
    o.append(f'<rect x="{bx + i*50*k:.2f}" y="{by}" width="{50*k:.2f}" height="1.4" fill="{INK if i % 2 == 0 else "#fff"}" stroke="{INK}" stroke-width="0.25"/>')
    o.append(f'<text x="{bx + i*50*k:.2f}" y="{by-1.2}">{i*50}</text>')
o.append(f'<text x="{bx + 200*k:.2f}" y="{by-1.2}">200 km</text>')
o.append(f'<text x="{bx + 100*k:.2f}" y="{by+5.2}" font-size="2.4" letter-spacing="0.6">SCALE ABOUT 1 : {round(scale_1_to, -5):,}</text></g>')
nx, ny = W - 22, 206
o.append(f'<g transform="translate({nx},{ny})"><path d="M0,-11 L2.6,2 L0,0 L-2.6,2Z" fill="{INK}"/><path d="M0,11 L2.6,-2 L0,0 L-2.6,-2Z" fill="none" stroke="{INK}" stroke-width="0.3"/>')
o.append(f'<text y="-12.5" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="4">N</text></g>')
o.append('</svg>')
open(OUT, 'w', encoding='utf-8').write('\n'.join(o))
print('svg', len('\n'.join(o))//1024, 'KB')

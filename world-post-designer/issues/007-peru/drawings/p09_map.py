"""Issue 007 page 9: the map of Peru, 312 x 420 mm, standing on one page.

Projection: Lambert conformal conic, standard parallels 3 and 15 S, origin 9.2 S, central meridian 75 W, at 1:5,000,000
(one millimetre to 5 km).
Data:
- Coast: the OSM-derived 250 m land polygons (data (c) OpenStreetMap contributors, ODbL), split into Peru and the rest along
  Natural Earth's 1:10m borders, unaltered (geoprep/peru_land.py), with river channels under about 2 km closed
  (geoprep/peru_prep.py). No line is drawn at sea.
- Height bands: GeoNames heights (CC BY 4.0) gridded and contoured at 500, 1,500, 3,000 and 4,500 m (geoprep/peru_relief.py,
  tidied in peru_prep.py). They show the shape of the land, not exact heights.
- Borders, regions, rivers, Lake Titicaca: Natural Earth 1:10m (public domain).
- Every position: GeoNames (CC BY 4.0), the Peru extract, except foreign capitals, which come from Natural Earth's populated places.
- The section line: the waypoints of p08_section.py.
Run: python3 p09_map.py out.svg   (render with render.mjs at 312 x 420)
"""
import json, math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from common import start, finish, text as _text, P, INK, RED, SOFT, PALE, SAND, CRUMB, CLAY, GRAVEL

OUT = sys.argv[1]
SCR = '/tmp/claude-0/s/504754327388/scratchpad'
GEO = os.environ.get('GEO', f'{SCR}/issue007/geo2')
NE = os.environ.get('NE', f'{SCR}/geo')
W, H, o = start('312x420')
del o[2]                                     # no frame


def text(o, x, y, s, size=2.4, anchor='start', fam='Newsreader', weight=400, fill=INK, italic=False, ls=0, rotate=None, halo=None, hw=0.6):
    if halo is None: halo = italic
    _text(o, x, y, s, size, anchor, fam, weight, fill, italic, ls, rotate, halo, hw)


# ---------- projection
R = 6371.0
p1, p2, p0, l0 = map(math.radians, (-3.0, -15.0, -9.2, -75.0))
n = math.log(math.cos(p1) / math.cos(p2)) / math.log(math.tan(math.pi/4 + p2/2) / math.tan(math.pi/4 + p1/2))
F = math.cos(p1) * math.tan(math.pi/4 + p1/2) ** n / n
rho0 = R * F / math.tan(math.pi/4 + p0/2) ** n
def lcc(lat, lon):
    rho = R * F / math.tan(math.pi/4 + math.radians(lat)/2) ** n
    t = n * (math.radians(lon) - l0)
    return rho * math.sin(t), rho0 - rho * math.cos(t)
K = 1 / 5.0                                   # mm per km
X_N, Y_N = lcc(-0.04, -75.2)                  # near Peru's northern tip, on the Putumayo
CX = 157.4
def pr(lat, lon):
    x, y = lcc(lat, lon); return CX + x * K, 7.0 + (Y_N - y) * K


# ---------- helpers
def ring_d(ring, minstep=0.2):
    pts, last = [], None
    for lo, la in ring:
        x, y = pr(la, lo)
        if last is None or abs(x - last[0]) + abs(y - last[1]) >= minstep:
            pts.append((x, y)); last = (x, y)
    if len(pts) < 3: return ''
    return 'M' + ' L'.join(f'{a:.2f},{b:.2f}' for a, b in pts) + ' Z'
def geom_polys(g):
    if g['type'] == 'Polygon': return [g['coordinates']]
    if g['type'] == 'MultiPolygon': return g['coordinates']
    if g['type'] == 'GeometryCollection': return [p for gg in g['geometries'] for p in geom_polys(gg)]
    return []
def geom_d(g, minstep=0.2, holes=True):
    d = []
    for poly in geom_polys(g):
        for k, ring in enumerate(poly):
            if k and not holes: break
            s = ring_d(ring, minstep)
            if s: d.append(s)
    return ' '.join(d)
def line_pts(coords):
    return [pr(la, lo) for lo, la in coords]
def label(x, y, s, size, fam='Oswald', weight=400, fill=SOFT, italic=False, ls=0, anchor='middle', rotate=None, halo=None, hw=0.6):
    text(o, x, y, s, size, anchor, fam, weight, fill, italic, ls, rotate, halo, hw)
def jload(p): return json.load(open(p, encoding='utf-8'))
def geom_of(p):
    d = jload(p); return d['geometry'] if 'geometry' in d else d['features'][0]['geometry']

peru = geom_of(f'{GEO}/peru_closed.geojson')
rest = geom_of(f'{GEO}/rest_closed.geojson')
peru_d = geom_d(peru, holes=False)
rest_d = geom_d(rest, holes=False)
o.append('<defs>')
o.append(f'<clipPath id="peru"><path d="{peru_d}"/></clipPath>')
o.append(f'<clipPath id="land"><path d="{peru_d} {rest_d}"/></clipPath>')
o.append('<pattern id="dots" width="1.1" height="1.1" patternUnits="userSpaceOnUse"><circle cx="0.55" cy="0.55" r="0.17" fill="#6b665c"/></pattern>')
o.append('</defs>')


# ---------- the graticule: every two degrees, under the land
for lat in range(0, -20, -2):
    pts = [pr(lat, lo / 4) for lo in range(-84 * 4, -65 * 4)]
    o.append(f'<polyline points="{P(pts)}" fill="none" stroke="{GRAVEL}" stroke-width="0.14"/>')
for lon in range(-84, -64, 2):
    pts = [pr(la / 10, lon) for la in range(5, -200, -1)]
    o.append(f'<polyline points="{P(pts)}" fill="none" stroke="{GRAVEL}" stroke-width="0.14"/>')


# ---------- land: the neighbours pale, Peru in sand, its heights in bands
o.append(f'<path d="{rest_d}" fill="{CRUMB}" stroke="none"/>')
o.append(f'<path d="{peru_d}" fill="{SAND}" stroke="none"/>')
rel = {f['properties']['above']: f['geometry'] for f in jload(f'{GEO}/relief_clean.geojson')['features']}
BANDS = [(500, CLAY), (1500, GRAVEL), (3000, PALE), (4500, PALE)]
o.append('<g clip-path="url(#peru)">')
for e, col in BANDS:
    o.append(f'<path d="{geom_d(rel[e], 0.25)}" fill="{col}" fill-rule="evenodd" stroke="none"/>')
o.append(f'<path d="{geom_d(rel[4500], 0.25)}" fill="url(#dots)" fill-rule="evenodd" stroke="none"/>')
o.append('</g>')
# Peru's regions, in white
regs = jload(f'{GEO}/../geo/regions.geojson')['features'] if os.path.exists(f'{GEO}/../geo/regions.geojson') else []
rd = ' '.join(geom_d(f['geometry'], 0.3, holes=False) for f in regs)
o.append(f'<g clip-path="url(#peru)"><path d="{rd}" fill="none" stroke="#fff" stroke-width="0.4"/></g>')
# the neighbours' borders, clipped to the land so the coast is the OSM coast
ne0 = jload(f'{NE}/ne_10m_admin_0_countries.geojson')['features']
NEIGH = ['Ecuador', 'Colombia', 'Brazil', 'Bolivia', 'Chile', 'Venezuela', 'Argentina', 'Paraguay']
bd = ' '.join(geom_d(f['geometry'], 0.3, holes=False) for f in ne0 if f['properties']['ADMIN'] in NEIGH)
o.append(f'<g clip-path="url(#land)"><path d="{bd}" fill="none" stroke="{PALE}" stroke-width="0.3"/></g>')
# rivers
rivers = jload(f'{NE}/ne_10m_rivers_lake_centerlines.geojson')['features']
RIV = ('Amazonas', 'Ucayali', 'Marañón', 'Huallaga', 'Napo', 'Putumayo', 'Madre de Dios', 'Purús', 'Javari', 'Juruá', 'Tambo',
       'Santiago', 'Tumbes', 'Santa', 'Pisco', 'Ocoña', 'Caquetá', 'Japurá')
o.append('<g clip-path="url(#peru)">')
for f in rivers:
    if f['properties'].get('name') in RIV and f['geometry']:
        g = f['geometry']; lines = [g['coordinates']] if g['type'] == 'LineString' else g['coordinates']
        wdt = 0.45 if f['properties'].get('name') in ('Amazonas', 'Ucayali', 'Marañón') else 0.28
        for ln in lines:
            o.append(f'<polyline points="{P(line_pts(ln))}" fill="none" stroke="{SOFT}" stroke-width="{wdt}" stroke-linejoin="round"/>')
o.append('</g>')
# Lake Titicaca
lakes = jload(f'{NE}/ne_10m_lakes.geojson')['features']
lk = [geom_d(f['geometry'], 0.15) for f in lakes if f['properties'].get('name') == 'Lago Titicaca']
o.append(f'<path d="{" ".join(lk)}" fill="#fff" stroke="{SOFT}" stroke-width="0.22"/>')
# coasts and Peru's border
o.append(f'<path d="{rest_d}" fill="none" stroke="{SOFT}" stroke-width="0.22"/>')
o.append(f'<path d="{peru_d}" fill="none" stroke="{INK}" stroke-width="0.35"/>')


# ---------- positions (GeoNames, Peru extract; decimal degrees)
GN = {
    'Lima': (-12.04318, -77.02824), 'Callao': (-12.05162, -77.13452), 'Cusco': (-13.53188, -71.96701),
    'Machu Picchu': (-13.16357, -72.54574), 'Pisac': (-13.4225, -71.84667), 'Quehue': (-14.38, -71.455),
    'Puno': (-15.84003, -70.02198), 'Chincha Islands': (-13.63514, -76.39772), 'Cerro de Pasco': (-10.66577, -76.25309),
    'La Oroya': (-11.51893, -75.89935), 'Paita': (-5.08917, -81.11444), 'Yungay': (-9.13833, -77.74361),
    'Huascarán': (-9.12191, -77.60412), 'Nazca': (-14.83098, -74.93895), 'Tinta': (-14.145, -71.40694),
    'Tungasuca': (-14.16389, -71.47667), 'Atalaya': (-10.73067, -73.75867),
    'Pacasmayo': (-7.40056, -79.57139),
    'Arequipa': (-16.39899, -71.53747), 'Trujillo': (-8.11599, -79.02998), 'Chiclayo': (-6.77008, -79.85495),
    'Piura': (-5.18192, -80.65715), 'Iquitos': (-3.74814, -73.2529), 'Pucallpa': (-8.37915, -74.55387),
    'Huancayo': (-12.06866, -75.21027), 'Ayacucho': (-13.1638, -74.22345), 'Tacna': (-18.01465, -70.25362),
    'Puerto Maldonado': (-12.58946, -69.19948), 'Cajamarca': (-7.16378, -78.50027), 'Huaraz': (-9.52614, -77.52869),
    'Tumbes': (-3.55592, -80.44258), 'Juliaca': (-15.5, -70.13333), 'Chachapoyas': (-6.23169, -77.86903),
    'Moyobamba': (-6.03441, -76.97423), 'Huánuco': (-9.92882, -76.23989), 'Ica': (-14.07538, -75.73422),
    'Abancay': (-13.63426, -72.8838), 'Moquegua': (-17.19747, -70.93587),
}
ppl = jload(f'{NE}/ne_10m_populated_places.geojson')['features']
def ne_city(name, country):
    for f in ppl:
        p = f['properties']
        if p.get('NAME') == name and p.get('ADM0NAME') == country:
            lo, la = f['geometry']['coordinates'][:2]; return la, lo
    raise KeyError(name)
FOREIGN = {'Quito': ne_city('Quito', 'Ecuador')}


# ---------- the sea, the neighbours, the mountains, the rivers
label(44, 236, 'P A C I F I C', 5.2, 'Oswald', 400, PALE, ls=2.4)
label(44, 243.5, 'O C E A N', 5.2, 'Oswald', 400, PALE, ls=2.4)
for c, x, y, sz in (('ECUADOR', 64, 44, 3.6), ('COLOMBIA', 236, 20, 3.6), ('BRAZIL', 295, 257, 4.4),
                    ('BOLIVIA', 297, 336, 3.8), ('CHILE', 290, 413, 3.0)):
    label(x, y, c, sz, 'Oswald', 400, PALE, ls=1.6)
x, y = pr(-7.0, -78.25); label(x, y, 'THE ANDES', 3.6, 'Oswald', 400, SOFT, ls=1.6, rotate=-62, halo=True, hw=0.8)
x, y = pr(-15.35, -73.3); label(x, y, 'THE ANDES', 3.6, 'Oswald', 400, SOFT, ls=1.6, rotate=-30, halo=True, hw=0.8)
for nm, la, lo, rot in (('Amazon', -3.55, -72.3, 18), ('Ucayali', -7.2, -75.0, -62), ('Marañón', -4.55, -75.6, 8),
                        ('Napo', -2.3, -74.3, -40), ('Putumayo', -1.6, -72.6, 22), ('Madre de Dios', -11.95, -70.6, 28),
                        ('Huallaga', -7.7, -76.25, -68), ('Purús', -10.3, -71.0, -40)):
    x, y = pr(la, lo); text(o, x, y, nm, 2.6 if nm in ('Amazon', 'Ucayali', 'Marañón') else 2.2, 'middle', 'Newsreader', 400, SOFT, italic=True, rotate=rot)


# ---------- towns for finding your way (unnumbered)
def town(nm, la, lo, side, size=2.6, cap=False, italic=False):
    x, y = pr(la, lo)
    if cap: o.append(f'<rect x="{x-1.3:.2f}" y="{y-1.3:.2f}" width="2.6" height="2.6" fill="{INK}" stroke="#fff" stroke-width="0.3"/>')
    else: o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="0.75" fill="{INK}" stroke="#fff" stroke-width="0.25"/>')
    dx, dy, anc = {'e': (1.7, 1.0, 'start'), 'w': (-1.7, 1.0, 'end'), 'n': (0, -1.8, 'middle'), 's': (0, 3.6, 'middle')}[side]
    text(o, x + dx, y + dy, nm, size, anc, 'Newsreader', 400, INK, italic=italic, halo=True, hw=0.6)
for nm, side in (('Arequipa', 'w'), ('Trujillo', 'w'), ('Chiclayo', 'w'), ('Piura', 'e'), ('Iquitos', 'n'), ('Pucallpa', 'e'),
                 ('Huancayo', 'e'), ('Ayacucho', 'w'), ('Tacna', 'w'), ('Puerto Maldonado', 's'), ('Cajamarca', 'e'),
                 ('Huaraz', 'e'), ('Tumbes', 'e'), ('Juliaca', 'w'), ('Chachapoyas', 'e'), ('Huánuco', 'e'), ('Ica', 'w'),
                 ('Moquegua', 'w')):
    town(nm, *GN[nm], side)
for nm, side in (('Quito', 'e'),):
    town(nm, *FOREIGN[nm], side, 2.4, italic=True)


# ---------- the section on page 8
SEC = jload(f'{SCR}/issue007/geo2/section.json')['way']
sp = [pr(la, lo) for _, la, lo in SEC]
o.append(f'<polyline points="{P(sp)}" fill="none" stroke="#fff" stroke-width="1.1" stroke-linejoin="round"/>')
o.append(f'<polyline points="{P(sp)}" fill="none" stroke="{RED}" stroke-width="0.45" stroke-dasharray="1.6,0.9" stroke-linejoin="round"/>')
x, y = sp[-1]
text(o, x + 1.6, y + 3.6, 'The section', 2.3, 'start', 'Newsreader', 400, RED, italic=True)
text(o, x + 1.6, y + 6.4, 'on page 8', 2.3, 'start', 'Newsreader', 400, RED, italic=True)


# ---------- mountains named in the issue
def peak(nm, la, lo, side='e', sub=None):
    x, y = pr(la, lo); s = 1.25
    o.append(f'<path d="M{x-s:.2f},{y+s*0.72:.2f} L{x:.2f},{y-s:.2f} L{x+s:.2f},{y+s*0.72:.2f} Z" fill="{INK}" stroke="#fff" stroke-width="0.3"/>')
    anc = 'start' if side == 'e' else 'end'; dx = 1.9 if side == 'e' else -1.9
    text(o, x + dx, y + 0.6, nm, 2.4, anc, 'Newsreader', 400, INK, italic=True)
    if sub: text(o, x + dx, y + 3.3, sub, 2.1, anc, 'Newsreader', 400, SOFT, italic=True)
peak('Huascarán', *GN['Huascarán'], 'e', '6,768 m')


# ---------- the numbered places
def marker(x, y, num, r=2.3, fs=2.7):
    o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r}" fill="{RED}" stroke="#fff" stroke-width="0.45"/>')
    text(o, x, y + fs * 0.36, str(num), fs, 'middle', 'Oswald', 600, '#fff', halo=False)
OFF = {'e': (4.4, 0), 'w': (-4.4, 0), 'n': (0, -4.4), 's': (0, 4.4), 'ne': (3.3, -3.3), 'nw': (-3.3, -3.3),
       'se': (3.3, 3.3), 'sw': (-3.3, 3.3)}
def site(num, name, page, x, y, side='e', dx=0, dy=0, tside=None, r=2.3, fs=2.7, ns=3.1, ps=2.3):
    o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="0.9" fill="{RED}" stroke="#fff" stroke-width="0.2"/>')
    k = r / 2.3
    mx_, my_ = x + OFF[side][0] * k + dx, y + OFF[side][1] * k + dy
    o.append(f'<line x1="{x:.2f}" y1="{y:.2f}" x2="{mx_:.2f}" y2="{my_:.2f}" stroke="{RED}" stroke-width="0.3"/>')
    marker(mx_, my_, num, r, fs)
    ts = tside or ('w' if side in ('w', 'nw', 'sw') else 'e')
    if ts in ('e', 'w'):
        right = ts == 'e'; tx = mx_ + ((r + 0.9) if right else -(r + 0.9)); anc = 'start' if right else 'end'
        text(o, tx, my_ + 0.2, name, ns, anc, 'Fraunces', 600, INK, halo=True, hw=0.7)
        if page: text(o, tx, my_ + 0.2 + ps * 1.4, page, ps, anc, 'Newsreader', 400, SOFT, italic=True, halo=True, hw=0.6)
    else:
        ty = my_ - (r + 1.1) if ts == 'n' else my_ + r + 3.7
        if ts == 'n':
            text(o, mx_, ty - (ps * 1.3 if page else 0), name, ns, 'middle', 'Fraunces', 600, INK, halo=True, hw=0.7)
            if page: text(o, mx_, ty, page, ps, 'middle', 'Newsreader', 400, SOFT, italic=True, halo=True, hw=0.6)
        else:
            text(o, mx_, ty, name, ns, 'middle', 'Fraunces', 600, INK, halo=True, hw=0.7)
            if page: text(o, mx_, ty + ps * 1.35, page, ps, 'middle', 'Newsreader', 400, SOFT, italic=True, halo=True, hw=0.6)

# the capital, under its marker
cx, cy = pr(*GN['Lima'])
o.append(f'<rect x="{cx-1.4:.2f}" y="{cy-1.4:.2f}" width="2.8" height="2.8" fill="{INK}" stroke="#fff" stroke-width="0.3"/>')

# (number, name, pages, place, side, dx, dy, text side). The Cusco places are drawn in the inset.
PLACES = json.loads(os.environ['PLACES']) if os.environ.get('PLACES') else [
    [2, 'Yungay', 'pages 1, 11', 'Yungay', 'w', -1, 0, None],
    [4, 'Lima', 'pages 3, 4, 7, 10, 13, 14', 'Lima', 'w', -1, 0, None],
    [5, 'Chincha Islands', 'pages 3, 10', 'Chincha Islands', 'w', -1, 0, None],
    [7, 'Lake Titicaca', 'pages 6, 12', 'Puno', 'sw', -2, 3, 'w'],
    [9, 'Cerro de Pasco', 'page 7', 'Cerro de Pasco', 'e', 1, 0, None],
    [10, 'La Oroya', 'pages 7, 8', 'La Oroya', 'e', 1, 1, None],
    [11, 'Paita', 'page 10', 'Paita', 'w', -1, 0, None],
    [12, 'Pacasmayo', 'page 10', 'Pacasmayo', 'w', -1, 0, None],
    [13, 'Nazca', 'page 12', 'Nazca', 'w', -1, 0, None],
]
for num, name, page, key, side, dx, dy, ts in PLACES:
    site(num, name, page, *pr(*GN[key]), side, dx, dy, ts)


# ---------- around Cusco, twice as large, over Brazil
BX, BY, BW, BH = 206.0, 118.0, 102.0, 78.0
CLA, CLO = -13.72, -71.98                            # the inset's centre
KB = 2 * K
def pb(lat, lon):
    x, y = lcc(lat, lon); x0, y0 = lcc(CLA, CLO)
    return BX + BW / 2 + (x - x0) * KB, BY + 6 + (BH - 6) / 2 - (y - y0) * KB
# its outline on the main map, and two thin lines to the inset
(ax, ay), (bx, by) = pb(-12.75, -73.2), pb(-14.75, -70.9)
def inv(px, py):
    lo_la = None
    best = None
    for la10 in range(-1560, -1180, 2):
        for lo10 in range(-7440, -6960, 3):
            q = pb(la10 / 100, lo10 / 100)
            dd = (q[0] - px) ** 2 + (q[1] - py) ** 2
            if best is None or dd < best[0]: best = (dd, la10 / 100, lo10 / 100)
    return best[1], best[2]
la0, lo0 = inv(BX, BY + 6); la1, lo1 = inv(BX + BW, BY + BH)
mx0, my0 = pr(la0, lo0); mx1, my1 = pr(la1, lo1)
o.append(f'<rect x="{mx0:.2f}" y="{my0:.2f}" width="{mx1-mx0:.2f}" height="{my1-my0:.2f}" fill="none" stroke="{INK}" stroke-width="0.25"/>')
o.append(f'<line x1="{mx0:.2f}" y1="{my0:.2f}" x2="{BX:.2f}" y2="{BY+BH:.2f}" stroke="{SOFT}" stroke-width="0.2"/>')
o.append(f'<line x1="{mx1:.2f}" y1="{my0:.2f}" x2="{BX+BW:.2f}" y2="{BY+BH:.2f}" stroke="{SOFT}" stroke-width="0.2"/>')
o.append(f'<rect x="{BX:.2f}" y="{BY:.2f}" width="{BW:.2f}" height="{BH:.2f}" fill="#fff" stroke="{INK}" stroke-width="0.35"/>')
o.append(f'<clipPath id="inset"><rect x="{BX:.2f}" y="{BY+6:.2f}" width="{BW:.2f}" height="{BH-6:.2f}"/></clipPath>')
def ring_b(ring):
    pts = [pb(la, lo) for lo, la in ring]
    return 'M' + ' L'.join(f'{a:.2f},{b:.2f}' for a, b in pts) + ' Z'
def geom_b(g):
    return ' '.join(ring_b(r) for poly in geom_polys(g) for r in poly[:1])
o.append('<g clip-path="url(#inset)">')
o.append(f'<path d="{geom_b(peru)}" fill="{SAND}"/>')
for e, col in BANDS:
    o.append(f'<path d="{" ".join(ring_b(r) for poly in geom_polys(rel[e]) for r in poly)}" fill="{col}" fill-rule="evenodd"/>')
o.append(f'<path d="{" ".join(ring_b(r) for poly in geom_polys(rel[4500]) for r in poly)}" fill="url(#dots)" fill-rule="evenodd"/>')
o.append(f'<path d="{" ".join(ring_b(r) for f in regs for poly in geom_polys(f["geometry"]) for r in poly[:1])}" fill="none" stroke="#fff" stroke-width="0.45"/>')
for f in rivers:
    if f['properties'].get('name') in RIV and f['geometry']:
        g = f['geometry']; lines = [g['coordinates']] if g['type'] == 'LineString' else g['coordinates']
        for ln in lines:
            o.append(f'<polyline points="{P([pb(la, lo) for lo, la in ln])}" fill="none" stroke="{SOFT}" stroke-width="0.35"/>')
o.append('</g>')
text(o, BX + 2.5, BY + 4.6, 'AROUND CUSCO', 2.8, 'start', 'Oswald', 500, INK, ls=0.7)
text(o, BX + BW - 2.5, BY + 4.6, 'twice as large', 2.2, 'end', 'Newsreader', 400, SOFT, italic=True)
o.append(f'<line x1="{BX:.2f}" y1="{BY+6:.2f}" x2="{BX+BW:.2f}" y2="{BY+6:.2f}" stroke="{INK}" stroke-width="0.25"/>')
x, y = pb(*GN['Abancay']); o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="0.7" fill="{INK}"/>')
text(o, x - 1.5, y + 0.9, 'Abancay', 2.4, 'end', 'Newsreader', 400, INK, halo=True)
cx, cy = pb(*GN['Cusco'])
CUSCO = json.loads(os.environ['CUSCO']) if os.environ.get('CUSCO') else [
    [1, 'Machu Picchu', 'pages 1, 2, 14', 'Machu Picchu', (-2.0, -8.0), 'w'],
    [3, 'Cusco', 'pages 2–6, 12, 13', 'Cusco', (-6.0, 7.0), 'w'],
    [6, 'Q’eswachaka', 'page 5', 'Quehue', (-11.0, -1.5), 'w'],
    [8, 'Pisac', 'page 6', 'Pisac', (6.0, -7.0), 'e'],
    [14, 'Tungasuca', 'page 13', 'Tungasuca', (8.0, -3.0), 'e'],
]
for num, name, page, key, (ddx, ddy), ts in CUSCO:
    x, y = pb(*GN[key])
    o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="0.8" fill="{RED}" stroke="#fff" stroke-width="0.2"/>')
    mx_, my_ = x + ddx, y + ddy
    o.append(f'<line x1="{x:.2f}" y1="{y:.2f}" x2="{mx_:.2f}" y2="{my_:.2f}" stroke="{RED}" stroke-width="0.3"/>')
    marker(mx_, my_, num, 2.1, 2.5)
    right = ts == 'e'; tx = mx_ + (3.0 if right else -3.0); anc = 'start' if right else 'end'
    text(o, tx, my_ + 0.2, name, 2.9, anc, 'Fraunces', 600, INK, halo=True, hw=0.7)
    text(o, tx, my_ + 3.2, page, 2.2, anc, 'Newsreader', 400, SOFT, italic=True, halo=True, hw=0.6)
sx, sy = BX + BW - 14.0, BY + BH - 3.0
o.append(f'<line x1="{sx:.2f}" y1="{sy:.2f}" x2="{sx + 25*KB:.2f}" y2="{sy:.2f}" stroke="{INK}" stroke-width="0.4"/>')
text(o, sx + 12.5 * KB, sy - 1.0, '25 km', 1.9, 'middle', 'Oswald', 400, INK)
# the main map's marker for the inset's places
x, y = pr(*GN['Cusco'])
o.append(f'<rect x="{x-0.9:.2f}" y="{y-0.9:.2f}" width="1.8" height="1.8" fill="{RED}" stroke="#fff" stroke-width="0.25"/>')
text(o, x + 1.8, y + 1.0, 'Cusco', 2.6, 'start', 'Newsreader', 400, INK, halo=True)


# ---------- the key and the scale (bottom left)
KX, KY, KW, KH = 2.0, 322.0, 122.0, 92.0
o.append(f'<rect x="{KX:.2f}" y="{KY:.2f}" width="{KW:.2f}" height="{KH:.2f}" fill="#fff" stroke="{INK}" stroke-width="0.35"/>')
text(o, KX + 4, KY + 6.4, 'HOW TO READ THE MAP', 3.0, 'start', 'Oswald', 500, INK, ls=0.8)
def krow(i, draw, s1, s2=None):
    y = KY + 13.0 + i * 7.0; x = KX + 9
    draw(x, y)
    text(o, x + 7, y + (1.0 if not s2 else -0.3), s1, 2.6, 'start', 'Newsreader', 400, INK)
    if s2: text(o, x + 7, y + 2.6, s2, 2.6, 'start', 'Newsreader', 400, INK)
krow(0, lambda x, y: marker(x, y, 3), 'a place in this issue, numbered as in the', 'list on page 8')
krow(1, lambda x, y: (o.append(f'<rect x="{x-5:.2f}" y="{y-1.3:.2f}" width="2.6" height="2.6" fill="{INK}"/>'),
                      o.append(f'<circle cx="{x+2:.2f}" cy="{y:.2f}" r="0.8" fill="{INK}"/>')), 'the capital; another town, to find your way')
krow(2, lambda x, y: (o.append(f'<line x1="{x-4:.2f}" y1="{y-1:.2f}" x2="{x+4:.2f}" y2="{y-1:.2f}" stroke="{INK}" stroke-width="0.4"/>'),
                      o.append(f'<line x1="{x-4:.2f}" y1="{y+1.2:.2f}" x2="{x+4:.2f}" y2="{y+1.2:.2f}" stroke="{PALE}" stroke-width="0.6"/>')),
     'Peru’s coast and border; the borders of', 'its regions, in white')
# height bands
hy = KY + 35.0
text(o, KX + 4, hy + 1.0, 'HEIGHT', 2.3, 'start', 'Oswald', 500, INK, ls=0.5)
for i, (lab, col, dots) in enumerate((('0', SAND, False), ('500', CLAY, False), ('1,500', GRAVEL, False), ('3,000', PALE, False), ('4,500 m', PALE, True))):
    bx = KX + 18 + i * 20
    o.append(f'<rect x="{bx:.2f}" y="{hy - 2.4:.2f}" width="19" height="4.4" fill="{col}" stroke="{PALE}" stroke-width="0.2"/>')
    if dots: o.append(f'<rect x="{bx:.2f}" y="{hy - 2.4:.2f}" width="19" height="4.4" fill="url(#dots)"/>')
    text(o, bx, hy + 5.4, lab, 2.1, 'start', 'Oswald', 400, INK)
text(o, KX + 4, hy + 10.8, 'The bands are drawn from the heights of named places,', 2.2, 'start', 'Newsreader', 400, SOFT, italic=True)
text(o, KX + 4, hy + 13.6, 'so they give the shape of the land, not exact heights.', 2.2, 'start', 'Newsreader', 400, SOFT, italic=True)
sx0, sy0 = KX + 6, KY + 60
seg = 50 * K
for i in range(4):
    o.append(f'<rect x="{sx0 + i*seg:.2f}" y="{sy0:.2f}" width="{seg:.2f}" height="1.2" fill="{INK if i % 2 == 0 else "#fff"}" stroke="{INK}" stroke-width="0.22"/>')
for i in range(0, 5):
    text(o, sx0 + i*seg, sy0 - 1.1, str(i * 50), 2.1, 'middle', 'Oswald', 400, INK)
text(o, sx0 + 4*seg + 2, sy0 + 1.1, 'KM', 2.1, 'start', 'Oswald', 400, INK, ls=0.5)
text(o, KX + 4, KY + 67.5, 'One millimetre on this map is 5 kilometres on the ground:', 2.4, 'start', 'Newsreader', 400, INK, italic=True)
text(o, KX + 4, KY + 70.7, 'a scale of 1:5,000,000.', 2.4, 'start', 'Newsreader', 400, INK, italic=True)
text(o, KX + 4, KY + KH - 9.4, 'Lambert conformal conic projection, true to scale along 3° and', 2.1, 'start', 'Newsreader', 400, SOFT, italic=True)
text(o, KX + 4, KY + KH - 6.6, '15° south. The lines of latitude and longitude are two degrees', 2.1, 'start', 'Newsreader', 400, SOFT, italic=True)
text(o, KX + 4, KY + KH - 3.8, 'apart. No borders at sea are drawn.', 2.1, 'start', 'Newsreader', 400, SOFT, italic=True)


# ---------- graticule numbers
for lat in range(0, -20, -2):
    lon_edge = -82.0
    x, y = pr(lat, -81.95)
    if 2 < x < 40 and 10 < y < 300:
        text(o, 1.0, y - 0.8, f'{-lat}°S' if lat else '0°', 2.0, 'start', 'Oswald', 400, SOFT)
for lon in range(-82, -66, 2):
    x, y = pr(-18.9, lon)
    if 230 < x < 310: text(o, x + 0.8, 418.0, f'{-lon}°W', 2.0, 'start', 'Oswald', 400, SOFT)


# ---------- guides for the page blocks (proofs only)
if os.environ.get('GUIDES'):
    for gx, gy, gw, gh in [tuple(map(float, b.split(','))) for b in os.environ['GUIDES'].split(';') if b.count(',') == 3]:
        o.append(f'<rect x="{gx}" y="{gy}" width="{gw}" height="{gh}" fill="#fff" fill-opacity="0.85" stroke="{RED}" stroke-width="0.4" stroke-dasharray="2 1"/>')

finish(o, OUT, 'p09_map')

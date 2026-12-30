"""Issue 008 page 9: the far north of the page 8 map, enlarged. 206.67 x 145 mm.

Projection: equirectangular, longitudes shrunk by cos 34.7 N, about 1:3,700,000. The area is small enough for that.
Data (as on page 8; see p08_map.py): India's outline as India claims it, the neighbours as India's view draws them, the Line of
Control (Natural Earth land boundary lines 509-511) and line 431 beyond its end across the Siachen Glacier, the Line of Actual
Control in Ladakh (record 24), the areas held by Pakistan and by China: Natural Earth 5.1.1, India point of view
(research_notes/V5-law-and-map-check.md §3c). Glaciers: Natural Earth 1:10m glaciated areas (public domain), clipped by
scripts M_glaciers.py. Rivers and lakes: Natural Earth 1:10m.
Towns: GeoNames India and Pakistan extracts (ids below). Chalunka: GeoNames 1181619, the last village the 1949 agreement
names before "thence north to the glaciers" (Khor, named with it, is not in GeoNames at that place).
Lines 432, 139 and 441 are not drawn.
"""
import json, math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from common import start, finish, text as _text, P, INK, RED, SOFT, PALE, SAND, CRUMB, CLAY, GRAVEL

OUT = sys.argv[1]
SCR = '/tmp/claude-0/s/504754327388/scratchpad'
V5 = f'{SCR}/issue008/dl-V5/map'
GEO = f'{SCR}/issue008/geo'
NE = f'{SCR}/geo'
W, H, o = start('206.67x145')   # drawn at 172 x 124.5 for the strip on the spread map, shown at 150 wide
del o[2]


def text(o, x, y, s, size=2.6, anchor='start', fam='Newsreader', weight=400, fill=INK, italic=False, ls=0, rotate=None, halo=None, hw=0.7):
    if halo is None: halo = True
    _text(o, x, y, s, size, anchor, fam, weight, fill, italic, ls, rotate, halo, hw)


LON0, LON1, LAT0, LAT1 = 72.45, 80.85, 32.25, 37.15
CS = math.cos(math.radians(34.7))
S = W / ((LON1 - LON0) * CS)                     # mm per degree of latitude
def pr(lat, lon): return (lon - LON0) * CS * S, (LAT1 - lat) * S
KM = S / 111.2                                   # mm per km


def jload(p): return json.load(open(p, encoding='utf-8'))
def geoms(p):
    d = jload(p)
    return [f['geometry'] for f in d['features']] if 'features' in d else [d['geometry']]
def geom_polys(g):
    if g['type'] == 'Polygon': return [g['coordinates']]
    if g['type'] == 'MultiPolygon': return g['coordinates']
    if g['type'] == 'GeometryCollection': return [p for gg in g['geometries'] for p in geom_polys(gg)]
    return []
def ring_d(ring, minstep=0.15):
    pts, last = [], None
    for lo, la in ring:
        x, y = pr(la, lo)
        if last is None or abs(x - last[0]) + abs(y - last[1]) >= minstep:
            pts.append((x, y)); last = (x, y)
    if len(pts) < 3: return ''
    return 'M' + ' L'.join(f'{a:.2f},{b:.2f}' for a, b in pts) + ' Z'
def geom_d(g, minstep=0.15, holes=True):
    d = []
    for poly in geom_polys(g):
        for k, ring in enumerate(poly):
            if k and not holes: break
            s = ring_d(ring, minstep)
            if s: d.append(s)
    return ' '.join(d)
def lines_of(g):
    if g['type'] == 'LineString': return [g['coordinates']]
    if g['type'] == 'MultiLineString': return g['coordinates']
    return []
def line_pts(coords): return [pr(la, lo) for lo, la in coords]


india = geoms(f'{V5}/india_claimed.geojson')
neigh = jload(f'{V5}/neighbours.geojson')['features']
held_pk = geoms(f'{V5}/administered_by_pakistan_claimed_by_india.geojson')
held_cn = geoms(f'{V5}/administered_by_china_claimed_by_india.geojson')
loc = {jf['properties'].get('ne_record_index'): jf['geometry'] for jf in jload(f'{V5}/line_of_control.geojson')['features']}
lac = geoms(f'{V5}/line_of_actual_control.geojson')
india_d = ' '.join(geom_d(g, holes=False) for g in india)
neigh_d = ' '.join(geom_d(f['geometry'], holes=False) for f in neigh)
o.append('<defs>')
o.append(f'<clipPath id="india"><path d="{india_d}"/></clipPath>')
o.append(f'<clipPath id="land"><path d="{india_d} {neigh_d}"/></clipPath>')
o.append(f'<clipPath id="frame"><rect x="0" y="0" width="{W}" height="{H}"/></clipPath>')
o.append('<pattern id="dots" width="1.3" height="1.3" patternUnits="userSpaceOnUse"><circle cx="0.65" cy="0.65" r="0.2" fill="#6b665c"/></pattern>')
o.append(f'<pattern id="hpk" width="1.9" height="1.9" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line x1="0.95" y1="0" x2="0.95" y2="1.9" stroke="{RED}" stroke-width="0.32"/></pattern>')
o.append(f'<pattern id="hcn" width="1.9" height="1.9" patternUnits="userSpaceOnUse" patternTransform="rotate(-45)"><line x1="0.95" y1="0" x2="0.95" y2="1.9" stroke="{RED}" stroke-width="0.32"/></pattern>')
o.append('</defs>')
o.append(f'<rect width="{W}" height="{H}" fill="{CRUMB}"/>')
o.append('<g clip-path="url(#frame)">')

# graticule, every degree
for lat in range(33, 38):
    x0, y = pr(lat, LON0); x1, _ = pr(lat, LON1)
    o.append(f'<line x1="{x0:.2f}" y1="{y:.2f}" x2="{x1:.2f}" y2="{y:.2f}" stroke="{GRAVEL}" stroke-width="0.15"/>')
for lon in range(73, 81):
    x, y0 = pr(LAT1, lon); _, y1 = pr(LAT0, lon)
    o.append(f'<line x1="{x:.2f}" y1="{y0:.2f}" x2="{x:.2f}" y2="{y1:.2f}" stroke="{GRAVEL}" stroke-width="0.15"/>')

# land: India in sand, glaciers in white (no height bands here: almost all of it is above 2,000 m)
o.append(f'<path d="{india_d}" fill="{SAND}" stroke="none"/>')
glac = jload(f'{GEO}/glaciers_north.geojson')['features']
gd = ' '.join(ring_d(r, 0.12) for f in glac for r in f['geometry']['coordinates'])
o.append(f'<g clip-path="url(#land)"><path d="{gd}" fill="#fff" stroke="{SOFT}" stroke-width="0.18" fill-rule="evenodd"/></g>')
# who holds what: hatching
o.append(f'<path d="{" ".join(geom_d(g, holes=False) for g in held_pk)}" fill="url(#hpk)" stroke="none"/>')
o.append(f'<path d="{" ".join(geom_d(g, holes=False) for g in held_cn)}" fill="url(#hcn)" stroke="none"/>')
# rivers and lakes
o.append('<g clip-path="url(#land)">')
for f in jload(f'{NE}/ne_10m_rivers_lake_centerlines.geojson')['features']:
    g = f['geometry']
    if not g: continue
    for ln in lines_of(g):
        if any(LON0 - 1 < c[0] < LON1 + 1 and LAT0 - 1 < c[1] < LAT1 + 1 for c in ln):
            wdt = 0.55 if f['properties'].get('name') == 'Indus' else 0.35
            o.append(f'<polyline points="{P(line_pts(ln))}" fill="none" stroke="{SOFT}" stroke-width="{wdt}"/>')
for f in jload(f'{NE}/ne_10m_lakes.geojson')['features']:
    g = f['geometry']
    cs = [c for p in geom_polys(g) for r in p for c in r]
    if any(LON0 < c[0] < LON1 and LAT0 < c[1] < LAT1 for c in cs):
        o.append(f'<path d="{geom_d(g, 0.12)}" fill="#fff" stroke="{SOFT}" stroke-width="0.25"/>')
o.append('</g>')
# borders: the neighbours' in pale, India's claimed frontier in ink
for f in neigh:
    o.append(f'<path d="{geom_d(f["geometry"], 0.2, holes=False)}" fill="none" stroke="{PALE}" stroke-width="0.35"/>')
o.append(f'<path d="{india_d}" fill="none" stroke="{INK}" stroke-width="0.6"/>')
# the Line of Control (509-511), then 431 beyond its end; the Line of Actual Control
def dashed(geom, dash, w=0.75):
    for ln in lines_of(geom):
        pts = line_pts(ln)
        o.append(f'<polyline points="{P(pts)}" fill="none" stroke="#fff" stroke-width="{w + 0.7}"/>')
        o.append(f'<polyline points="{P(pts)}" fill="none" stroke="{RED}" stroke-width="{w}" stroke-dasharray="{dash}"/>')
for k in (509, 510, 511):
    dashed(loc[k], '2.2,1.1')
dashed(loc[431], '0.9,1.0', 0.6)
for g in lac:
    dashed(g, '0.35,1.0', 0.75)


# ---------- labels
def town(nm, la, lo, side='e', size=2.9, italic=False):
    x, y = pr(la, lo)
    o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="0.95" fill="{INK}" stroke="#fff" stroke-width="0.3"/>')
    dx, dy, anc = {'e': (1.9, 1.0, 'start'), 'w': (-1.9, 1.0, 'end'), 'n': (0, -2.0, 'middle'), 's': (0, 4.0, 'middle')}[side]
    text(o, x + dx, y + dy, nm, size, anc, 'Newsreader', 400, INK, italic=italic)
TOWNS = [  # GeoNames ids: Srinagar 1255634, Leh 1264976, Kargil 1267776, Jammu 1269321 (India extract);
           # Gilgit 1178338, Skardu 1164709, Muzaffarabad 1169607 (Pakistan extract); Islamabad from Natural Earth
    ('Srinagar', 34.08565, 74.80555, 'e'), ('Leh', 34.16504, 77.58402, 's'), ('Kargil', 34.55765, 76.12622, 'e'),
    ('Jammu', 32.73528, 74.86167, 'e'), ('Gilgit', 35.91869, 74.31245, 'e'), ('Skardu', 35.29787, 75.63372, 'e'),
    ('Muzaffarabad', 34.37002, 73.47082, 'n')]
for nm, la, lo, sd in TOWNS:
    town(nm, la, lo, sd)
town('Islamabad', 33.69, 73.0551, 'e', 2.7, True)
def peak(nm, la, lo, side='e'):
    x, y = pr(la, lo); s = 1.5
    o.append(f'<path d="M{x-s:.2f},{y+s*0.72:.2f} L{x:.2f},{y-s:.2f} L{x+s:.2f},{y+s*0.72:.2f} Z" fill="{INK}" stroke="#fff" stroke-width="0.3"/>')
    text(o, x + (2.2 if side == 'e' else -2.2), y + 0.9, nm, 2.7, 'start' if side == 'e' else 'end', 'Newsreader', 400, INK, italic=True)
peak('K2', 35.88091, 76.51334, 'w')                  # GeoNames 1114951
peak('Nanga Parbat', 35.23731, 74.58914, 'e')        # GeoNames 1169384

def lab(la, lo, s, size=2.6, fam='Oswald', weight=500, fill=SOFT, ls=0.6, anchor='middle', rotate=None, italic=False, hw=0.8):
    x, y = pr(la, lo); text(o, x, y, s, size, anchor, fam, weight, fill, italic, ls, rotate, True, hw)
def notes(la, lo, lines, anchor='start', fill=RED, size=2.65, first_bold=False):
    x, y = pr(la, lo)
    for i, s in enumerate(lines):
        bold = first_bold and s.isupper()
        text(o, x, y + i * size * 1.28, s, size, anchor, 'Oswald' if bold else 'Newsreader', 500 if bold else 400, fill,
             italic=not bold, ls=0.4 if bold else 0, hw=0.8)

lab(33.25, 73.3, 'PAKISTAN', 3.6, ls=1.6, fill=PALE)
lab(36.35, 79.55, 'CHINA', 3.6, ls=1.6, fill=PALE)
lab(33.62, 77.85, 'LADAKH', 2.8, ls=0.9)
lab(33.55, 75.35, 'KASHMIR', 2.8, ls=0.9)
lab(35.15, 79.45, 'AKSAI CHIN', 2.8, ls=0.9, fill=INK)
lab(34.0, 76.45, 'Indus', 2.7, 'Newsreader', 400, SOFT, 0, rotate=-22, italic=True)

notes(36.55, 73.05, ['HELD BY PAKISTAN,', 'claimed by India'], first_bold=True)
notes(35.62, 79.12, ['HELD BY CHINA,', 'claimed by India'], first_bold=True)
notes(36.22, 76.62, ['HELD BY CHINA,', 'claimed by India'], first_bold=True)
notes(35.5, 77.1, ['SIACHEN', 'GLACIER', 'held by India,', 'claimed by', 'Pakistan'], fill=INK, size=2.5, first_bold=True)

# the line's labels
lab(33.98, 74.13, 'LINE OF CONTROL', 2.5, rotate=-58, fill=RED, ls=0.5)
lab(34.67, 75.3, 'LINE OF CONTROL', 2.5, rotate=-4, fill=RED, ls=0.5)
lab(34.25, 79.06, 'LINE OF ACTUAL CONTROL', 2.5, rotate=-72, fill=RED, ls=0.5)

# Chalunka, where the 1949 description stops
cx, cy = pr(34.82016, 76.94212)
o.append(f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="1.0" fill="{RED}" stroke="#fff" stroke-width="0.3"/>')
text(o, cx + 1.9, cy + 1.0, 'Chalunka', 2.9, 'start', 'Newsreader', 600, RED)
notes(34.6, 77.05, ['The 1949 agreement names', 'places to here, then says', '“thence north to the glaciers”'], fill=RED, size=2.55)

# scale and grid numbers
sx, sy = 4.0, H - 6.0
for i in range(4):
    o.append(f'<rect x="{sx + i*50*KM:.2f}" y="{sy:.2f}" width="{50*KM:.2f}" height="1.1" fill="{INK if i % 2 == 0 else "#fff"}" stroke="{INK}" stroke-width="0.22"/>')
for i in range(0, 5):
    text(o, sx + i*50*KM, sy - 1.0, str(i * 50), 2.1, 'middle', 'Oswald', 400, INK, hw=0.6)
text(o, sx + 200*KM + 1.6, sy + 1.1, 'KM', 2.1, 'start', 'Oswald', 400, INK, ls=0.4)
for lat in range(33, 38):
    x, y = pr(lat, LON1); text(o, W - 1.2, y - 0.7, f'{lat}°N', 2.1, 'end', 'Oswald', 400, SOFT, hw=0.6)
for lon in range(74, 81):
    x, y = pr(LAT0, lon)
    text(o, x + 0.8, H - 1.4, f'{lon}°E', 2.1, 'start', 'Oswald', 400, SOFT, hw=0.6)
o.append('</g>')
o.append(f'<rect x="0.25" y="0.25" width="{W-0.5:.2f}" height="{H-0.5:.2f}" fill="none" stroke="{INK}" stroke-width="0.35"/>')
finish(o, OUT, 'p09_north')

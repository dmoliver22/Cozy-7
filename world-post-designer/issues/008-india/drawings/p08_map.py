"""Issue 008 page 8: the map of India, 312 x 414 mm, on one page.

Projection: Lambert conformal conic, standard parallels 12 and 30 N, origin 22 N, central meridian 82.5 E, at 1:10,000,000
(one millimetre to 10 km).
Data:
- India's outline as India claims it, the neighbours as India's view draws them, the Line of Control (Natural Earth land
  boundary lines 509-511, with 431 continuing it across the Siachen Glacier) and the Line of Actual Control in Ladakh (record 24),
  and the areas held by Pakistan (disputed areas 24, 57) and by China (1, 23): Natural Earth 5.1.1, admin-0 India point of view,
  as written to GeoJSON in research_notes/V5-law-and-map-check.md §3c. Lines 432, 139 and 441 are not drawn: the hatching shows
  who holds each area. Junagadh, Demchok, Barahoti, Kalapani and Sir Creek are too small to show at this scale.
- Height bands: GeoNames heights (CC BY 4.0) gridded and contoured at 300, 1,000, 2,000 and 4,000 m (geoprep/india_relief.py).
  They show the shape of the land, not exact heights.
- Rivers: Natural Earth 1:10m (public domain).
- Every position in India: GeoNames (CC BY 4.0), the India extract (ids in GN below); Everest and Kathmandu from the Nepal
  extract; other foreign cities from Natural Earth's populated places.
Run: python3 p08_map.py out.svg   (render with render.mjs at 312 x 414). PLACES (JSON, env) overrides the numbered places.
"""
import json, math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from common import start, finish, text as _text, P, INK, RED, SOFT, PALE, SAND, CRUMB, CLAY, GRAVEL, PINK

OUT = sys.argv[1]
SCR = '/tmp/claude-0/s/504754327388/scratchpad'
V5 = f'{SCR}/issue008/dl-V5/map'
GEO = f'{SCR}/issue008/geo'
NE = f'{SCR}/geo'
W, H, o = start('312x414')
del o[2]


def text(o, x, y, s, size=2.4, anchor='start', fam='Newsreader', weight=400, fill=INK, italic=False, ls=0, rotate=None, halo=None, hw=0.6):
    if halo is None: halo = italic
    _text(o, x, y, s, size, anchor, fam, weight, fill, italic, ls, rotate, halo, hw)


# ---------- projection
R = 6371.0
p1, p2, p0, l0 = map(math.radians, (12.0, 30.0, 22.0, 82.5))
n = math.log(math.cos(p1) / math.cos(p2)) / math.log(math.tan(math.pi/4 + p2/2) / math.tan(math.pi/4 + p1/2))
F = math.cos(p1) * math.tan(math.pi/4 + p1/2) ** n / n
rho0 = R * F / math.tan(math.pi/4 + p0/2) ** n
def lcc(lat, lon):
    rho = R * F / math.tan(math.pi/4 + math.radians(lat)/2) ** n
    t = n * (math.radians(lon) - l0)
    return rho * math.sin(t), rho0 - rho * math.cos(t)
K = 1 / 10.0                                  # mm per km
CX, TOP, Y_N = 153.5, 31.0, 1694.8           # India's northern tip sits at y = TOP
def pr(lat, lon):
    x, y = lcc(lat, lon); return CX + x * K, TOP + (Y_N - y) * K


# ---------- helpers
def jload(p): return json.load(open(p, encoding='utf-8'))
def geoms(p):
    d = jload(p)
    return [f['geometry'] for f in d['features']] if 'features' in d else [d['geometry']]
def geom_polys(g):
    if g['type'] == 'Polygon': return [g['coordinates']]
    if g['type'] == 'MultiPolygon': return g['coordinates']
    if g['type'] == 'GeometryCollection': return [p for gg in g['geometries'] for p in geom_polys(gg)]
    return []
def ring_d(ring, minstep=0.2):
    pts, last = [], None
    for lo, la in ring:
        x, y = pr(la, lo)
        if last is None or abs(x - last[0]) + abs(y - last[1]) >= minstep:
            pts.append((x, y)); last = (x, y)
    if len(pts) < 3: return ''
    return 'M' + ' L'.join(f'{a:.2f},{b:.2f}' for a, b in pts) + ' Z'
def geom_d(g, minstep=0.2, holes=True):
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
def label(x, y, s, size, fam='Oswald', weight=400, fill=SOFT, italic=False, ls=0, anchor='middle', rotate=None, halo=None, hw=0.6):
    text(o, x, y, s, size, anchor, fam, weight, fill, italic, ls, rotate, halo, hw)

india = geoms(f'{V5}/india_claimed.geojson')
neigh = jload(f'{V5}/neighbours.geojson')['features']
held_pk = geoms(f'{V5}/administered_by_pakistan_claimed_by_india.geojson')
held_cn = geoms(f'{V5}/administered_by_china_claimed_by_india.geojson')
loc = geoms(f'{V5}/line_of_control.geojson')
lac = geoms(f'{V5}/line_of_actual_control.geojson')
india_d = ' '.join(geom_d(g, holes=False) for g in india)
neigh_d = ' '.join(geom_d(f['geometry'], holes=False) for f in neigh)
o.append('<defs>')
o.append(f'<clipPath id="india"><path d="{india_d}"/></clipPath>')
o.append(f'<clipPath id="land"><path d="{india_d} {neigh_d}"/></clipPath>')
o.append(f'<clipPath id="frame"><rect x="0" y="0" width="{W}" height="{H}"/></clipPath>')
o.append('<pattern id="dots" width="1.1" height="1.1" patternUnits="userSpaceOnUse"><circle cx="0.55" cy="0.55" r="0.17" fill="#6b665c"/></pattern>')
o.append(f'<pattern id="hpk" width="1.3" height="1.3" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line x1="0.65" y1="0" x2="0.65" y2="1.3" stroke="{RED}" stroke-width="0.24"/></pattern>')
o.append(f'<pattern id="hcn" width="1.3" height="1.3" patternUnits="userSpaceOnUse" patternTransform="rotate(-45)"><line x1="0.65" y1="0" x2="0.65" y2="1.3" stroke="{RED}" stroke-width="0.24"/></pattern>')
o.append('</defs>')
o.append('<g clip-path="url(#frame)">')

# ---------- the graticule: every five degrees, under the land
for lat in range(0, 45, 5):
    pts = [pr(lat, lo / 4) for lo in range(55 * 4, 106 * 4)]
    o.append(f'<polyline points="{P(pts)}" fill="none" stroke="{GRAVEL}" stroke-width="0.14"/>')
for lon in range(60, 105, 5):
    pts = [pr(la / 10, lon) for la in range(0, 450)]
    o.append(f'<polyline points="{P(pts)}" fill="none" stroke="{GRAVEL}" stroke-width="0.14"/>')

# ---------- land: the neighbours pale, India in sand, its heights in bands
o.append(f'<path d="{neigh_d}" fill="{CRUMB}" stroke="none"/>')
o.append(f'<path d="{india_d}" fill="{SAND}" stroke="none"/>')
rel = {f['properties']['above']: f['geometry'] for f in jload(f'{GEO}/relief.geojson')['features']}
BANDS = [(300, CLAY), (1000, GRAVEL), (2000, PALE), (4000, PALE)]
o.append('<g clip-path="url(#india)">')
for e, col in BANDS:
    o.append(f'<path d="{geom_d(rel[e], 0.25)}" fill="{col}" fill-rule="evenodd" stroke="none"/>')
o.append(f'<path d="{geom_d(rel[4000], 0.25)}" fill="url(#dots)" fill-rule="evenodd" stroke="none"/>')
o.append('</g>')
# the areas India claims and others hold: hatched in red, the land showing through
o.append(f'<path d="{" ".join(geom_d(g, holes=False) for g in held_pk)}" fill="url(#hpk)" stroke="none"/>')
o.append(f'<path d="{" ".join(geom_d(g, holes=False) for g in held_cn)}" fill="url(#hcn)" stroke="none"/>')
# rivers, on the land only
rivers = jload(f'{NE}/ne_10m_rivers_lake_centerlines.geojson')['features']
BIG = ('Ganges', 'Brahmaputra', 'Indus', 'Dihang', 'Yarlung')
RIV = BIG + ('Yamuna', 'Godävari', 'Krishna', 'Narmada', 'Mahäna Nadï', 'Cauvery', 'Sutlej', 'Chenab', 'Jhelum', 'Chambal',
             'Ghäghara', 'Tapi', 'Son', 'Gandak', 'Tista', 'Bhima', 'Tungabhadra', 'Ravi', 'Beas', 'Betwa', 'Penner', 'Mahi',
             'Wainganga', 'Indravati', 'Kolidam', 'Luhit', 'Banas', 'Brahmani', 'Sapt')
o.append('<g clip-path="url(#land)">')
for f in rivers:
    nm = f['properties'].get('name')
    if nm in RIV and f['geometry']:
        wdt = 0.5 if nm in BIG else 0.3
        for ln in lines_of(f['geometry']):
            o.append(f'<polyline points="{P(line_pts(ln))}" fill="none" stroke="{SOFT}" stroke-width="{wdt}" stroke-linejoin="round"/>')
o.append('</g>')
# coasts and borders
for f in neigh:
    o.append(f'<path d="{geom_d(f["geometry"], 0.3, holes=False)}" fill="none" stroke="{PALE}" stroke-width="0.3"/>')
o.append(f'<path d="{india_d}" fill="none" stroke="{INK}" stroke-width="0.42"/>')
# the Line of Control and the Line of Actual Control
for g in loc:
    for ln in lines_of(g):
        pts = line_pts(ln)
        o.append(f'<polyline points="{P(pts)}" fill="none" stroke="#fff" stroke-width="1.0"/>')
        o.append(f'<polyline points="{P(pts)}" fill="none" stroke="{RED}" stroke-width="0.5" stroke-dasharray="1.4,0.8"/>')
for g in lac:
    for ln in lines_of(g):
        pts = line_pts(ln)
        o.append(f'<polyline points="{P(pts)}" fill="none" stroke="#fff" stroke-width="1.0"/>')
        o.append(f'<polyline points="{P(pts)}" fill="none" stroke="{RED}" stroke-width="0.5" stroke-dasharray="0.3,0.8"/>')


# ---------- positions
GN = {  # GeoNames: India extract unless marked; (lat, lon)
    'New Delhi': (28.62137, 77.2148), 'Mumbai': (19.07283, 72.88261), 'Kolkata': (22.56263, 88.36304),
    'Chennai': (13.08784, 80.27847), 'Bengaluru': (12.97194, 77.59369), 'Hyderabad': (17.38405, 78.45636),
    'Ahmedabad': (23.02579, 72.58727), 'Pune': (18.51957, 73.85535), 'Jaipur': (26.91962, 75.78781),
    'Lucknow': (26.83928, 80.92313), 'Patna': (25.59408, 85.13563), 'Bhopal': (23.25469, 77.40289),
    'Nagpur': (21.14631, 79.08491), 'Srinagar': (34.08565, 74.80555), 'Leh': (34.16504, 77.58402),
    'Guwahati': (26.1844, 91.7458), 'Thiruvananthapuram': (8.4855, 76.94924), 'Kanniyakumari': (8.09008, 77.53841),
    'Dehradun': (30.32443, 78.03392), 'Gwalior': (26.22983, 78.17337), 'Adalaj': (23.16453, 72.58107),
    'Patan': (23.8507, 72.12963), 'Cherrapunjee': (25.30089, 91.69619), 'Kumbakonam': (10.96209, 79.39124),
    'Lonar': (19.98533, 76.52046), 'Mysuru': (12.29791, 76.63925), 'Seringapatam': (12.42263, 76.68535),
    'Agra': (27.18333, 78.01667), 'Fatehpur Sikri': (27.0937, 77.66003), 'Kalyan': (19.2437, 73.13554),
    'Mussoorie': (30.45498, 78.07068), 'Shillong': (25.56892, 91.88313), 'Darjiling': (27.03333, 88.26667),
    'Varanasi': (25.31668, 83.01041), 'Port Blair': (11.66613, 92.74635), 'Bhubaneswar': (20.27241, 85.83385),
    'Kochi': (9.93988, 76.26022), 'Visakhapatnam': (17.68009, 83.20161), 'Itanagar': (27.08694, 93.60987),
    'Imphal': (24.80805, 93.9442), 'Jammu': (32.73528, 74.86167), 'Shimla': (31.10442, 77.16662),
    'Raipur': (21.23333, 81.63333), 'Ranchi': (23.34316, 85.3094), 'Madurai': (9.919, 78.11953),
    'Jodhpur': (26.26841, 73.00594), 'Amritsar': (31.62234, 74.87534), 'Indore': (22.71792, 75.8333),
    'Prayagraj': (25.44478, 81.84322), 'Kanpur': (26.46523, 80.34975), 'Almora': (29.59713, 79.65911),
    'Milam': (30.43547, 80.15036), 'Panjim': (15.49574, 73.82624), 'Surat': (21.19594, 72.83023),
    'Mount Everest': (27.98791, 86.92529), 'Kathmandu': (27.70169, 85.3206),  # Nepal extract
    'Thanjavur': (10.78523, 79.13909), 'Bahraich': (27.57429, 81.59474), 'Kangra': (32.09135, 76.26267),
    'Kozhikode': (11.24802, 75.7804), 'Serampore': (22.75278, 88.34222),  # GeoNames 1256422, Shrirampur
}
ppl = jload(f'{NE}/ne_10m_populated_places.geojson')['features']
def ne_city(name, country):
    for f in ppl:
        p = f['properties']
        if p.get('NAME') == name and p.get('ADM0NAME') == country:
            lo, la = f['geometry']['coordinates'][:2]; return la, lo
    raise KeyError(name)
FOREIGN = {nm: ne_city(nm, c) for nm, c in (('Lahore', 'Pakistan'), ('Karachi', 'Pakistan'), ('Islamabad', 'Pakistan'),
           ('Dhaka', 'Bangladesh'), ('Khulna', 'Bangladesh'), ('Lhasa', 'China'), ('Colombo', 'Sri Lanka'),
           ('Thimphu', 'Bhutan'), ('Kabul', 'Afghanistan'), ('Yangon', 'Myanmar'))}
FOREIGN['Kathmandu'] = GN['Kathmandu']


# ---------- seas, neighbours, regions, rivers
def spaced(s): return s.replace(' ', '\u2003')
for s, la, lo, sz in (('ARABIAN', 18.0, 69.9, 4.6), ('SEA', 17.35, 69.75, 4.6), ('BAY OF BENGAL', 15.6, 88.0, 4.6), ('INDIAN OCEAN', 5.2, 72.6, 4.6)):
    x, y = pr(la, lo); label(x, y, spaced(s), sz, 'Oswald', 400, PALE, ls=1.8)
for c, la, lo, sz in (('PAKISTAN', 28.9, 69.3, 3.6), ('AFGHANISTAN', 33.6, 64.2, 3.2), ('CHINA', 33.0, 88.0, 4.2),
                      ('NEPAL', 28.65, 83.1, 3.0), ('BHUTAN', 27.75, 90.5, 2.4), ('BANGLADESH', 24.3, 90.0, 2.8),
                      ('MYANMAR', 21.5, 95.2, 3.2), ('SRI LANKA', 7.35, 80.75, 2.6)):
    x, y = pr(la, lo); label(x, y, c, sz, 'Oswald', 400, PALE, ls=1.2, halo=False)
x, y = pr(31.55, 78.35); label(x, y, spaced('THE HIMALAYA'), 3.6, 'Oswald', 500, SOFT, ls=1.4, rotate=-30, halo=True, hw=0.9)
x, y = pr(18.2, 77.0); label(x, y, 'DECCAN', 4.0, 'Oswald', 500, SOFT, ls=2.2, halo=True, hw=0.9)
x, y = pr(27.0, 71.2); label(x, y, 'THAR DESERT', 3.0, 'Oswald', 400, SOFT, ls=1.0, halo=True, hw=0.8)
x, y = pr(13.8, 74.95); label(x, y, 'WESTERN GHATS', 2.5, 'Oswald', 400, SOFT, ls=0.8, rotate=-73, halo=True, hw=0.8)
x, y = pr(26.45, 82.35); label(x, y, 'GANGES PLAIN', 2.6, 'Oswald', 400, SOFT, ls=1.0, rotate=-22, halo=True, hw=0.8)
for nm, la, lo, rot, big in (('Ganges', 25.05, 86.6, 15, True), ('Brahmaputra', 26.55, 93.3, -20, True), ('Indus', 26.9, 68.4, -62, True),
                              ('Yamuna', 26.2, 80.1, 18, False), ('Narmada', 22.45, 75.6, 10, False), ('Godavari', 18.7, 80.3, 38, False),
                              ('Krishna', 16.4, 77.6, 10, False), ('Kaveri', 11.25, 78.15, 28, False), ('Mahanadi', 21.0, 84.0, 20, False),
                              ('Sutlej', 30.7, 75.5, -40, False)):
    x, y = pr(la, lo); text(o, x, y, nm, 2.7 if big else 2.25, 'middle', 'Newsreader', 400, SOFT, italic=True, rotate=rot)


# ---------- towns for finding your way (unnumbered)
def town(nm, la, lo, side, size=2.6, italic=False, shown=None):
    x, y = pr(la, lo)
    o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="0.75" fill="{INK}" stroke="#fff" stroke-width="0.25"/>')
    dx, dy, anc = {'e': (1.6, 0.95, 'start'), 'w': (-1.6, 0.95, 'end'), 'n': (0, -1.7, 'middle'), 's': (0, 3.5, 'middle')}[side]
    text(o, x + dx, y + dy, shown or nm, size, anc, 'Newsreader', 400, INK, italic=italic, halo=True, hw=0.6)
TOWNS = [('Mumbai', 'w', 'Mumbai (Bombay)'), ('Bengaluru', 'e', None), ('Hyderabad', 'e', None), ('Pune', 'e', None),
         ('Jaipur', 'w', None), ('Lucknow', 'e', None), ('Bhopal', 'w', None), ('Nagpur', 'e', None), ('Srinagar', 'w', None),
         ('Leh', 'e', None), ('Guwahati', 's', None), ('Thiruvananthapuram', 'w', None), ('Kochi', 'w', None),
         ('Visakhapatnam', 'w', None), ('Itanagar', 'n', None), ('Imphal', 'e', None), ('Jammu', 'e', None),
         ('Raipur', 'e', None), ('Ranchi', 'w', None), ('Madurai', 'e', None), ('Jodhpur', 'w', None), ('Amritsar', 'e', None),
         ('Indore', 'w', None), ('Kanpur', 'w', None), ('Port Blair', 'w', None), ('Bhubaneswar', 'w', None),
         ('Varanasi', 's', None), ('Surat', 'w', None), ('Panjim', 'w', 'Panaji')]
SKIP = set(json.loads(os.environ.get('SKIP', '[]')))
for nm, side, shown in TOWNS:
    if nm not in SKIP: town(nm, *GN[nm], side, shown=shown)
for nm, side in (('Lahore', 'w'), ('Karachi', 'e'), ('Islamabad', 'w'), ('Dhaka', 'e'), ('Colombo', 'e'), ('Thimphu', 'n'),
                 ('Kabul', 'e'), ('Yangon', 'e'), ('Kathmandu', 's'), ('Lhasa', 'e')):
    if nm not in SKIP: town(nm, *FOREIGN[nm], side, 2.4, italic=True)
# the capital
cx, cy = pr(*GN['New Delhi'])
o.append(f'<rect x="{cx-1.45:.2f}" y="{cy-1.45:.2f}" width="2.9" height="2.9" fill="{INK}" stroke="#fff" stroke-width="0.35"/>')
# the highest mountain
def peak(nm, la, lo, side='e', sub=None):
    x, y = pr(la, lo); s = 1.3
    o.append(f'<path d="M{x-s:.2f},{y+s*0.72:.2f} L{x:.2f},{y-s:.2f} L{x+s:.2f},{y+s*0.72:.2f} Z" fill="{INK}" stroke="#fff" stroke-width="0.3"/>')
    if side == 'n':
        text(o, x, y - 2.4, nm, 2.4, 'middle', 'Newsreader', 400, INK, italic=True, halo=True)
        return
    anc = 'start' if side == 'e' else 'end'; dx = 1.9 if side == 'e' else -1.9
    text(o, x + dx, y + 0.6, nm, 2.4, anc, 'Newsreader', 400, INK, italic=True, halo=True)
    if sub: text(o, x + dx, y + 3.3, sub, 2.1, anc, 'Newsreader', 400, SOFT, italic=True, halo=True)
PEAKS = json.loads(os.environ['PEAKS']) if os.environ.get('PEAKS') else [['Peak XV (Everest)', 'Mount Everest', 'n', None]]
for nm, key, side, sub in PEAKS:
    peak(nm, *GN[key], side, sub)

# labels for the north
def note(la, lo, lines, anchor='middle', fill=INK, size=2.25):
    x, y = pr(la, lo)
    for i, s in enumerate(lines):
        text(o, x, y + i * size * 1.25, s, size, anchor, 'Newsreader', 400, fill, italic=True, halo=True, hw=0.7)
note(36.3, 73.0, ['held by Pakistan,', 'claimed by India'], fill=RED)
note(35.05, 80.6, ['held by China,', 'claimed by India'], 'start', fill=RED)
x, y = pr(35.42, 76.95); text(o, x - 1.0, y - 1.6, 'Siachen Glacier', 2.1, 'end', 'Newsreader', 400, INK, italic=True, halo=True)
x, y = pr(28.0, 94.0); label(x, y, 'ARUNACHAL PRADESH', 2.2, 'Oswald', 400, SOFT, ls=0.5, halo=True, hw=0.7)
note(27.62, 94.0, ['claimed by China'], fill=SOFT, size=2.1)
x, y = pr(33.25, 77.1); label(x, y, 'LADAKH', 2.2, 'Oswald', 400, SOFT, ls=0.5, halo=True, hw=0.7)

# ---------- the monsoon: two arrows from the sea
def arrow(la, lo, ang, L=26.0, wdt=5.0):
    x, y = pr(la, lo); a = math.radians(ang)
    ux, uy = math.cos(a), -math.sin(a); vx, vy = -uy, ux
    hl = 7.0
    p = [(x - vx * wdt / 2, y - vy * wdt / 2), (x + ux * (L - hl) - vx * wdt / 2, y + uy * (L - hl) - vy * wdt / 2),
         (x + ux * (L - hl) - vx * wdt, y + uy * (L - hl) - vy * wdt), (x + ux * L, y + uy * L),
         (x + ux * (L - hl) + vx * wdt, y + uy * (L - hl) + vy * wdt), (x + ux * (L - hl) + vx * wdt / 2, y + uy * (L - hl) + vy * wdt / 2),
         (x + vx * wdt / 2, y + vy * wdt / 2)]
    o.append(f'<path d="M{P(p).replace(" ", " L")} Z" fill="#fff" stroke="{SOFT}" stroke-width="0.35" stroke-dasharray="1.2,0.7"/>')
arrow(12.3, 69.2, 38)
arrow(12.8, 84.2, 62)
x, y = pr(12.3, 69.2)
for i, s in enumerate(('THE MONSOON', 'The south-west wind brings', 'about three-quarters of', 'India’s rain, June to September')):
    if i == 0: text(o, 5.0, y + 6.5, s, 2.5, 'start', 'Oswald', 500, SOFT, ls=0.6)
    else: text(o, 5.0, y + 6.6 + i * 3.0, s, 2.3, 'start', 'Newsreader', 400, SOFT, italic=True)


# ---------- the numbered places
def marker(x, y, num, r=2.3, fs=2.7):
    o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r}" fill="{RED}" stroke="#fff" stroke-width="0.45"/>')
    text(o, x, y + fs * 0.36, str(num), fs, 'middle', 'Oswald', 600, '#fff', halo=False)
OFF = {'e': (4.4, 0), 'w': (-4.4, 0), 'n': (0, -4.4), 's': (0, 4.4), 'ne': (3.3, -3.3), 'nw': (-3.3, -3.3),
       'se': (3.3, 3.3), 'sw': (-3.3, 3.3)}
def site(num, name, page, x, y, side='e', dx=0, dy=0, tside=None, r=2.3, fs=2.7, ns=3.0, ps=2.25, flags=''):
    if 'region' in flags:
        mx_, my_ = x, y
    else:
        if 'nodot' not in flags:
            o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="0.9" fill="{RED}" stroke="#fff" stroke-width="0.2"/>')
        mx_, my_ = x + OFF[side][0] + dx, y + OFF[side][1] + dy
        o.append(f'<line x1="{x:.2f}" y1="{y:.2f}" x2="{mx_:.2f}" y2="{my_:.2f}" stroke="{RED}" stroke-width="0.3"/>')
    marker(mx_, my_, num, r, fs)
    ts = tside or ('w' if side in ('w', 'nw', 'sw') else 'e')
    if ts in ('e', 'w'):
        right = ts == 'e'; tx = mx_ + ((r + 0.9) if right else -(r + 0.9)); anc = 'start' if right else 'end'
        text(o, tx, my_ + 0.2, name, ns, anc, 'Fraunces', 600, INK, halo=True, hw=0.7)
        if page: text(o, tx, my_ + 0.2 + ps * 1.4, page, ps, anc, 'Newsreader', 400, SOFT, italic=True, halo=True, hw=0.6)
    else:
        ty = my_ - (r + 1.1) if ts == 'n' else my_ + r + 3.6
        if ts == 'n':
            text(o, mx_, ty - (ps * 1.3 if page else 0), name, ns, 'middle', 'Fraunces', 600, INK, halo=True, hw=0.7)
            if page: text(o, mx_, ty, page, ps, 'middle', 'Newsreader', 400, SOFT, italic=True, halo=True, hw=0.6)
        else:
            text(o, mx_, ty, name, ns, 'middle', 'Fraunces', 600, INK, halo=True, hw=0.7)
            if page: text(o, mx_, ty + ps * 1.35, page, ps, 'middle', 'Newsreader', 400, SOFT, italic=True, halo=True, hw=0.6)
ALL = dict(GN); ALL.update(FOREIGN)
PLACES = json.loads(os.environ['PLACES']) if os.environ.get('PLACES') else []
for pl in PLACES:
    num, name, page, key, side, dx, dy, ts = pl[:8]
    flags = pl[8] if len(pl) > 8 else ''
    ll = tuple(map(float, key[1:].split(','))) if key.startswith('@') else ALL[key]
    site(num, name, page, *pr(*ll), side, dx, dy, ts, flags=flags)


# ---------- the title, the key and the scale
text(o, 4.0, 13.0, 'INDIA', 11.0, 'start', 'Oswald', 600, INK, ls=2.0)
text(o, 4.2, 19.6, 'Every place in this issue, numbered in', 2.7, 'start', 'Newsreader', 400, SOFT, italic=True)
text(o, 4.2, 23.0, 'the order of the pages. The list is opposite.', 2.7, 'start', 'Newsreader', 400, SOFT, italic=True)
KX, KY, KW, KH = 150.0, 352.0, 112.0, 57.5
KX, KY, KW, KH = [float(v) for v in os.environ.get('KEYBOX', f'{KX},{KY},{KW},{KH}').split(',')]
o.append(f'<rect x="{KX:.2f}" y="{KY:.2f}" width="{KW:.2f}" height="{KH:.2f}" fill="#fff" stroke="{INK}" stroke-width="0.35"/>')
text(o, KX + 3, KY + 5.6, 'HOW TO READ THE MAP', 2.8, 'start', 'Oswald', 500, INK, ls=0.8)
def krow(i, draw, s1, s2=None):
    y = KY + 11.2 + i * 7.6; x = KX + 7.5
    draw(x, y)
    text(o, x + 6, y + (0.9 if not s2 else -0.4), s1, 2.3, 'start', 'Newsreader', 400, INK)
    if s2: text(o, x + 6, y + 2.3, s2, 2.3, 'start', 'Newsreader', 400, INK)
krow(0, lambda x, y: marker(x, y, 3, 2.0, 2.4), 'a place in this issue: the list', 'is on page 9')
krow(1, lambda x, y: (o.append(f'<rect x="{x-4.4:.2f}" y="{y-1.2:.2f}" width="2.4" height="2.4" fill="{INK}"/>'),
                      o.append(f'<circle cx="{x+1.8:.2f}" cy="{y:.2f}" r="0.75" fill="{INK}"/>')), 'the capital; a town')
krow(2, lambda x, y: o.append(f'<line x1="{x-4:.2f}" y1="{y:.2f}" x2="{x+3:.2f}" y2="{y:.2f}" stroke="{INK}" stroke-width="0.45"/>'),
     'India’s frontier, as', 'India claims it')
krow(3, lambda x, y: o.append(f'<line x1="{x-4:.2f}" y1="{y:.2f}" x2="{x+3:.2f}" y2="{y:.2f}" stroke="{RED}" stroke-width="0.5" stroke-dasharray="1.4,0.8"/>'),
     'Line of Control: India', 'and Pakistan')
krow(4, lambda x, y: o.append(f'<line x1="{x-4:.2f}" y1="{y:.2f}" x2="{x+3:.2f}" y2="{y:.2f}" stroke="{RED}" stroke-width="0.5" stroke-dasharray="0.3,0.8"/>'),
     'Line of Actual Control:', 'India and China')
krow(5, lambda x, y: o.append(f'<rect x="{x-4:.2f}" y="{y-1.8:.2f}" width="7" height="3.6" fill="url(#hpk)" stroke="{PALE}" stroke-width="0.2"/>'),
     'claimed by India, held by', 'Pakistan or China (page 9)')
o.append(f'<line x1="{KX+50:.2f}" y1="{KY+8:.2f}" x2="{KX+50:.2f}" y2="{KY+KH-3:.2f}" stroke="{PALE}" stroke-width="0.25"/>')
c2 = KX + 53
hy = KY + 11.0
text(o, c2, hy - 3.0, 'HEIGHT', 2.2, 'start', 'Oswald', 500, INK, ls=0.5)
for i, (lab, col, dots) in enumerate((('0', SAND, False), ('300', CLAY, False), ('1,000', GRAVEL, False), ('2,000', PALE, False), ('4,000 m', PALE, True))):
    bx = c2 + i * 11.6
    o.append(f'<rect x="{bx:.2f}" y="{hy - 1.6:.2f}" width="11" height="4" fill="{col}" stroke="{PALE}" stroke-width="0.2"/>')
    if dots: o.append(f'<rect x="{bx:.2f}" y="{hy - 1.6:.2f}" width="11" height="4" fill="url(#dots)"/>')
    text(o, bx, hy + 5.3, lab, 2.0, 'start', 'Oswald', 400, INK)
for i, s in enumerate(('The bands are drawn from the heights of', 'named places: the shape of the land, not', 'exact heights.')):
    text(o, c2, hy + 9.6 + i * 2.7, s, 2.05, 'start', 'Newsreader', 400, SOFT, italic=True)
sx0, sy0 = c2 + 1, KY + 32.5
seg = 100 * K
for i in range(5):
    o.append(f'<rect x="{sx0 + i*seg:.2f}" y="{sy0:.2f}" width="{seg:.2f}" height="1.1" fill="{INK if i % 2 == 0 else "#fff"}" stroke="{INK}" stroke-width="0.22"/>')
for i in range(0, 6):
    text(o, sx0 + i*seg, sy0 - 1.0, str(i * 100), 1.9, 'middle', 'Oswald', 400, INK)
text(o, sx0 + 5*seg + 1.6, sy0 + 1.1, 'KM', 1.9, 'start', 'Oswald', 400, INK, ls=0.5)
text(o, c2, KY + 39.2, 'One millimetre is 10 km: 1:10,000,000.', 2.2, 'start', 'Newsreader', 400, INK, italic=True)
for i, s in enumerate(('Lambert conformal conic projection, true to', 'scale along 12° and 30° north; lines every', 'five degrees. Frontiers and lines: Natural', 'Earth (2022). No lines are drawn at sea.')):
    text(o, c2, KY + 44.4 + i * 2.65, s, 2.0, 'start', 'Newsreader', 400, SOFT, italic=True)

# graticule numbers
for lat in (10, 15, 20, 25, 30, 35):
    x, y = pr(lat, 100.0)
    if 0 < y < H - 2: text(o, W - 1.0, y - 0.8, f'{lat}°N', 2.0, 'end', 'Oswald', 400, SOFT, halo=True)
for lon in (70, 75, 80, 85, 90, 95):
    x, y = pr(5.2, lon)
    if 110 < x < W - 4: text(o, x + 0.8, H - 1.6, f'{lon}°E', 2.0, 'start', 'Oswald', 400, SOFT)
o.append('</g>')

if os.environ.get('GUIDES'):
    for gx, gy, gw, gh in [tuple(map(float, b.split(','))) for b in os.environ['GUIDES'].split(';') if b.count(',') == 3]:
        o.append(f'<rect x="{gx}" y="{gy}" width="{gw}" height="{gh}" fill="#fff" fill-opacity="0.85" stroke="{RED}" stroke-width="0.4" stroke-dasharray="2 1"/>')
finish(o, OUT, 'p08_map')

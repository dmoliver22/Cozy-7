"""Issue 008 pages 8-9: the centre-spread map of India, drawn as one picture 624 x 418 mm and cut in two at x = 312, which is
the meridian 84 E at 22 N (no numbered place lies within a degree of it). The strip right of x = 470 is left white for
page 9's boxes (the north, the clock, the rains) and the key. Rebuilt after the independent review: the places'
one-line hooks and small drawings sit in the seas, so the map carries the issue instead of pointing to a list.

Projection: Lambert conformal conic, standard parallels 12 and 30 N, origin 22 N, central meridian 82.5 E, at 1:8,500,000.
Data, unchanged from the single-page map of the first edition (its header is kept in p08_map.py):
- India's outline as India claims it, the neighbours, the Line of Control and the Line of Actual Control, the areas held by
  Pakistan and by China: Natural Earth 5.1.1, admin-0 India point of view (research_notes/V5-law-and-map-check.md §3c).
- Height bands: GeoNames heights (CC BY 4.0), geoprep/india_relief.py. Rivers: Natural Earth 1:10m (public domain).
- Every position in India: GeoNames (CC BY 4.0); foreign cities: Natural Earth populated places.
The hooks repeat what the pages say; each was checked against the page it names (30 Dec 2026). The small drawings are
pictograms, not to scale. Run: python3 wall_map.py out.svg (render with render.mjs at 624 x 426).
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
W, H, o = start('624x426')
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
K = 1 / 8.5                                   # mm per km
CX, TOP, Y_N = 294.0, 12.0, 1694.8           # 84 E at 22 N falls on the fold, x = 312; India's northern tip at y = TOP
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
neigh = jload(f'{V5}_wide/neighbours.geojson')['features']   # the same file, clipped wider (scripts V5_wide.py)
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
for lat in range(0, 50, 5):
    pts = [pr(lat, lo / 4) for lo in range(40 * 4, 120 * 4)]
    o.append(f'<polyline points="{P(pts)}" fill="none" stroke="{GRAVEL}" stroke-width="0.14"/>')
for lon in range(50, 115, 5):
    pts = [pr(la / 10, lon) for la in range(-50, 500)]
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
def draw_rivers(col, scale):
    for f in rivers:
        nm = f['properties'].get('name')
        if nm in RIV and f['geometry']:
            wdt = (0.5 if nm in BIG else 0.3) * scale
            for ln in lines_of(f['geometry']):
                o.append(f'<polyline points="{P(line_pts(ln))}" fill="none" stroke="{col}" stroke-width="{wdt:.2f}" stroke-linejoin="round"/>')
o.append('<g clip-path="url(#land)">')          # beyond India: pale and thin, so a river is not taken for a frontier
draw_rivers(PALE, 0.8)
o.append('</g>')
o.append('<g clip-path="url(#india)">')
draw_rivers(SOFT, 1.0)
o.append('</g>')
# coasts and borders
for f in neigh:
    o.append(f'<path d="{geom_d(f["geometry"], 0.3, holes=False)}" fill="none" stroke="{PALE}" stroke-width="0.3"/>')
o.append(f'<path d="{india_d}" fill="none" stroke="{INK}" stroke-width="0.42"/>')
# the Line of Control and the Line of Actual Control
for g in loc:
    for ln in lines_of(g):
        pts = line_pts(ln)
        beyond = max(la for lo, la, *_ in ln) > 35.3        # Natural Earth's "indeterminant frontier", north of Chalunka
        o.append(f'<polyline points="{P(pts)}" fill="none" stroke="#fff" stroke-width="1.0"/>')
        o.append(f'<polyline points="{P(pts)}" fill="none" stroke="{RED}" stroke-width="0.5" stroke-dasharray="{"0.7,1.1" if beyond else "1.4,0.8"}"/>')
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


# ---------- the strip for page 9's boxes: white, with a hairline
STRIP = 470.0
o.append(f'<rect x="{STRIP:.2f}" y="-1" width="{W - STRIP + 1:.2f}" height="{H + 2:.2f}" fill="#fff"/>')
o.append(f'<line x1="{STRIP:.2f}" y1="0" x2="{STRIP:.2f}" y2="{H:.2f}" stroke="{PALE}" stroke-width="0.3"/>')

# ---------- seas, neighbours, regions, rivers
def spaced(s): return s.replace(' ', '\u2003')
for s_, la, lo, sz in (('ARABIAN SEA', 20.6, 63.6, 5.2), ('BAY OF BENGAL', 18.7, 89.0, 4.6), ('INDIAN OCEAN', 3.6, 66.0, 5.2)):
    x, y = pr(la, lo); label(x, y, spaced(s_), sz, 'Oswald', 400, PALE, ls=1.8)
for c, la, lo, sz in (('PAKISTAN', 28.9, 68.6, 4.0), ('AFGHANISTAN', 33.0, 64.6, 3.4), ('IRAN', 29.0, 58.5, 3.4),
                      ('NEPAL', 28.95, 82.55, 3.0), ('BHUTAN', 27.75, 90.5, 2.4),
                      ('BANGLADESH', 24.6, 89.65, 2.4), ('MYANMAR', 21.0, 94.9, 3.4), ('SRI LANKA', 7.75, 80.72, 2.2)):
    x, y = pr(la, lo); label(x, y, c, sz, 'Oswald', 400, PALE, ls=1.2, halo=False)
for x, y, sz in ((281.0, 64.0, 4.0), (428.0, 97.0, 4.6)): label(x, y, 'CHINA', sz, 'Oswald', 400, PALE, ls=1.2, halo=False)   # one on each page
x, y = pr(31.22, 77.5); label(x, y, 'THE HIMALAYA', 3.1, 'Oswald', 500, SOFT, ls=0.6, rotate=-29, halo=True, hw=0.9)
for x, y, t in ((175.0, 376.5, 'LAKSHADWEEP'), (173.0, 413.0, 'MALDIVES')): label(x, y, t, 2.2, 'Oswald', 400, SOFT if t[0] == 'L' else PALE, ls=0.6, halo=False)
x, y = pr(9.6, 93.35)
for k, t in enumerate(('ANDAMAN', 'AND NICOBAR', 'ISLANDS')): label(x, y + 3.0 * k, t, 2.2, 'Oswald', 400, SOFT, ls=0.5, anchor='start', halo=False)
x, y = pr(18.2, 77.0); label(x, y, 'DECCAN', 4.6, 'Oswald', 500, SOFT, ls=2.6, halo=True, hw=0.9)
x, y = pr(27.0, 71.2); label(x, y, 'THAR DESERT', 3.4, 'Oswald', 400, SOFT, ls=1.0, halo=True, hw=0.8)
x, y = pr(23.75, 69.9); label(x, y, 'KUTCH', 2.6, 'Oswald', 400, SOFT, ls=0.8, halo=True, hw=0.7)
x, y = pr(14.1, 75.45); label(x, y, 'WESTERN GHATS', 2.8, 'Oswald', 400, SOFT, ls=0.8, rotate=-73, halo=True, hw=0.8)
x, y = pr(26.1, 81.6); label(x, y, 'GANGES PLAIN', 2.9, 'Oswald', 400, SOFT, ls=1.0, rotate=-20, halo=True, hw=0.8)
for nm, la, lo, rot, big in (('Ganges', 25.05, 86.6, 15, True), ('Brahmaputra', 26.80, 94.65, -24, True), ('Indus', 26.9, 68.4, -62, True),
                              ('Narmada', 22.52, 78.6, -8, False), ('Godavari', 18.7, 80.3, 38, False),
                              ('Krishna', 16.4, 77.6, 10, False), ('Kaveri', 11.25, 78.15, 28, False), ('Mahanadi', 20.95, 82.7, 20, False),
                              ('Sutlej', 30.7, 75.5, -40, False)):
    x, y = pr(la, lo); text(o, x, y, nm, 3.0 if big else 2.5, 'middle', 'Newsreader', 400, SOFT, italic=True, rotate=rot)


# ---------- towns for finding your way (unnumbered)
def town(nm, la, lo, side, size=2.8, italic=False, shown=None):
    x, y = pr(la, lo)
    o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="0.8" fill="{INK}" stroke="#fff" stroke-width="0.25"/>')
    dx, dy, anc = {'e': (1.7, 1.0, 'start'), 'w': (-1.7, 1.0, 'end'), 'n': (0, -1.8, 'middle'), 's': (0, 3.7, 'middle')}[side]
    text(o, x + dx, y + dy, shown or nm, size, anc, 'Newsreader', 400, INK, italic=italic, halo=True, hw=0.6)
TOWNS = [('Bengaluru', 'e', None), ('Hyderabad', 'e', None), ('Lucknow', 'e', None), ('Bhopal', 'w', None), ('Nagpur', 'e', None),
         ('Srinagar', 'e', None), ('Leh', 'e', None), ('Guwahati', 's', None), ('Thiruvananthapuram', 'w', None),
         ('Itanagar', 'n', None), ('Imphal', 'w', None), ('Jammu', 'e', None), ('Raipur', 'w', None), ('Ranchi', 'e', None),
         ('Madurai', 'w', None), ('Jodhpur', 'w', None), ('Amritsar', 'e', None), ('Indore', 'w', None), ('Kanpur', 'skip', None),
         ('Port Blair', 'e', None), ('Bhubaneswar', 'w', None), ('Ahmedabad', 'e', None), ('Jaipur', 'w', None), ('Agra', 'e', None),
         ('Panjim', 'w', 'Panaji'), ('Kochi', 'w', None), ('Shillong', 'e', None), ('Kanniyakumari', 's', 'Kanyakumari')]
SKIP = set(json.loads(os.environ.get('SKIP', '[]')))
for nm, side, shown in TOWNS:
    if nm not in SKIP and side != 'skip': town(nm, *GN[nm], side, shown=shown)
for nm, side in (('Karachi', 'w'), ('Islamabad', 'w'), ('Colombo', 'e'), ('Thimphu', 'n'), ('Kathmandu', 's')):
    if nm not in SKIP: town(nm, *FOREIGN[nm], side, 2.6, italic=True)
cx, cy = pr(*GN['New Delhi'])
o.append(f'<rect x="{cx-1.6:.2f}" y="{cy-1.6:.2f}" width="3.2" height="3.2" fill="{INK}" stroke="#fff" stroke-width="0.35"/>')
def peak(la, lo):
    x, y = pr(la, lo); s_ = 1.5
    o.append(f'<path d="M{x-s_:.2f},{y+s_*0.72:.2f} L{x:.2f},{y-s_:.2f} L{x+s_:.2f},{y+s_*0.72:.2f} Z" fill="{INK}" stroke="#fff" stroke-width="0.3"/>')
peak(*GN['Mount Everest'])

# labels for the north
def note(la, lo, lines, anchor='middle', fill=INK, size=2.5):
    x, y = pr(la, lo)
    for i, s_ in enumerate(lines):
        text(o, x, y + i * size * 1.25, s_, size, anchor, 'Newsreader', 400, fill, italic=True, halo=True, hw=0.7)
note(35.9, 72.0, ['held by Pakistan,', 'claimed by India'], 'end', fill=RED)
note(35.1, 80.7, ['held by China,', 'claimed by India'], 'start', fill=RED)
x, y = pr(35.42, 77.1)                         # the glacier lies east of the Line of Control, inside the ground India holds
o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="0.75" fill="{INK}" stroke="#fff" stroke-width="0.25"/><polyline points="{x:.2f},{y:.2f} {x + 8:.2f},{y - 15:.2f} {x + 10:.2f},{y - 15:.2f}" fill="none" stroke="{INK}" stroke-width="0.25"/>')
for k, t in enumerate(('Siachen Glacier: held by India,', 'claimed by Pakistan')): text(o, x + 11, y - 15 + k * 3.1, t, 2.5, 'start', 'Newsreader', 400, INK, italic=True, halo=False)
x, y = pr(28.05, 94.5); label(x, y, 'ARUNACHAL PRADESH', 2.4, 'Oswald', 400, SOFT, ls=0.3, halo=True, hw=0.7)
note(27.7, 94.5, ['claimed by China'], fill=SOFT, size=2.3)
x, y = pr(33.25, 77.1); label(x, y, 'LADAKH', 2.5, 'Oswald', 400, SOFT, ls=0.5, halo=True, hw=0.7)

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
    return x, y
MON = json.loads(os.environ.get('MONSOON', '[[11.6, 71.2, 40, 30], [8.4, 86.9, 58, 26]]'))
for k, (la, lo, ang, L) in enumerate(MON):
    ax, ay = arrow(la, lo, ang, L)
    if k == 0:
        text(o, ax - 2, ay + 7.5, 'THE MONSOON WIND', 2.5, 'start', 'Oswald', 500, SOFT, ls=0.6)
        text(o, ax - 2, ay + 10.9, 'June to September: the rains, page 9', 2.4, 'start', 'Newsreader', 400, SOFT, italic=True)


# ---------- the numbered places: a red disc and the name; the hook is in the seas
def marker(x, y, num, r=2.5, fs=2.9):
    o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r}" fill="{RED}" stroke="#fff" stroke-width="0.45"/>')
    text(o, x, y + fs * 0.36, str(num), fs, 'middle', 'Oswald', 600, '#fff', halo=False)
OFF = {'e': (4.6, 0), 'w': (-4.6, 0), 'n': (0, -4.6), 's': (0, 4.6), 'ne': (3.4, -3.4), 'nw': (-3.4, -3.4),
       'se': (3.4, 3.4), 'sw': (-3.4, 3.4)}
def site(num, name, x, y, side='e', dx=0, dy=0, tside=None, flags=''):
    if 'region' in flags:
        mx_, my_ = x, y
    else:
        o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="0.95" fill="{RED}" stroke="#fff" stroke-width="0.2"/>')
        mx_, my_ = x + OFF[side][0] + dx, y + OFF[side][1] + dy
        o.append(f'<line x1="{x:.2f}" y1="{y:.2f}" x2="{mx_:.2f}" y2="{my_:.2f}" stroke="{RED}" stroke-width="0.3"/>')
    marker(mx_, my_, num)
    ts = tside or ('w' if side in ('w', 'nw', 'sw') else 'e')
    if ts in ('e', 'w'):
        right = ts == 'e'; tx = mx_ + (3.4 if right else -3.4); anc = 'start' if right else 'end'
        text(o, tx, my_ + 1.15, name, 3.2, anc, 'Fraunces', 600, INK, halo=True, hw=0.8)
    else:
        ty = my_ - 3.6 if ts == 'n' else my_ + 6.2
        text(o, mx_, ty, name, 3.2, 'middle', 'Fraunces', 600, INK, halo=True, hw=0.8)
ALL = dict(GN); ALL.update(FOREIGN)
SPOTS = json.loads(os.environ['SPOTS'])          # num -> [name on the map, key, side, dx, dy, text side, flags]
for num, (name, key, side, dx, dy, ts, flags) in sorted(SPOTS.items(), key=lambda kv: int(kv[0])):
    ll = tuple(map(float, key[1:].split(','))) if key.startswith('@') else ALL[key]
    site(int(num), name, *pr(*ll), side, dx, dy, ts, flags)


# ---------- the small drawings (pictograms, not to scale)
TAGX = {'bridge': 19.5, 'pillar': 12, 'fifty': 12, 'cup': 13.5, 'cube': 12}
def tag(x, y, num):
    marker(x, y, num, 2.2, 2.6)
def ic_pillar(x, y):        # the iron pillar: a plain shaft, a bell capital
    o.append(f'<rect x="{x-1.0:.2f}" y="{y-14:.2f}" width="2.0" height="14" fill="{INK}"/>')
    o.append(f'<path d="M{x-2.2:.2f},{y-14:.2f} Q{x:.2f},{y-18:.2f} {x+2.2:.2f},{y-14:.2f} Z" fill="{INK}"/>')
    o.append(f'<rect x="{x-1.6:.2f}" y="{y-16.7:.2f}" width="3.2" height="1.0" fill="{INK}"/>')
    o.append(f'<line x1="{x-8:.2f}" y1="{y:.2f}" x2="{x+8:.2f}" y2="{y:.2f}" stroke="{SOFT}" stroke-width="0.4"/>')
    o.append(f'<rect x="{x+4.2:.2f}" y="{y-5.6:.2f}" width="0.9" height="5.6" fill="{SOFT}"/><circle cx="{x+4.65:.2f}" cy="{y-6.4:.2f}" r="0.7" fill="{SOFT}"/>')
def ic_rocket(x, y):        # Tipu's rocket: an iron tube on a bamboo stick, its path bouncing along the ground
    o.append(f'<line x1="{x-15:.2f}" y1="{y:.2f}" x2="{x+15:.2f}" y2="{y:.2f}" stroke="{SOFT}" stroke-width="0.4"/>')
    o.append(f'<path d="M{x-15:.2f},{y-9:.2f} Q{x-10:.2f},{y-6:.2f} {x-7:.2f},{y:.2f} Q{x-3.5:.2f},{y-7:.2f} {x:.2f},{y:.2f} '
             f'Q{x+2.5:.2f},{y-4.5:.2f} {x+5:.2f},{y:.2f}" fill="none" stroke="{RED}" stroke-width="0.4" stroke-dasharray="0.6,0.7"/>')
    a = math.radians(22); hx, hy = x + 12.5, y - 6.0
    tx, ty = hx - 4.0 * math.cos(a), hy + 4.0 * math.sin(a)
    sx, sy = tx - 9.0 * math.cos(a), ty + 9.0 * math.sin(a)
    o.append(f'<line x1="{tx:.2f}" y1="{ty:.2f}" x2="{sx:.2f}" y2="{sy:.2f}" stroke="{SOFT}" stroke-width="0.6"/>')
    o.append(f'<line x1="{hx:.2f}" y1="{hy:.2f}" x2="{tx:.2f}" y2="{ty:.2f}" stroke="{INK}" stroke-width="1.7"/>')
def ic_step(x, y):          # a stepwell, cut in half
    pts = [(x - 11, y - 14)]
    cx_, cy_ = x - 11, y - 14
    for k in range(5):
        cx_ += 1.3; pts.append((cx_, cy_)); cy_ += 2.4; pts.append((cx_, cy_)); cx_ += 1.3; pts.append((cx_, cy_))
    pts += [(cx_, y), (x + 10, y), (x + 10, y - 14)]
    o.append(f'<polygon points="{P(pts)}" fill="{SAND}" stroke="{INK}" stroke-width="0.4"/>')
    for k in range(3):
        px = x - 2 + k * 4
        o.append(f'<line x1="{px:.2f}" y1="{y - 14:.2f}" x2="{px:.2f}" y2="{y - 1.5:.2f}" stroke="{SOFT}" stroke-width="0.5"/>')
    o.append(f'<rect x="{cx_:.2f}" y="{y - 3.0:.2f}" width="{x + 10 - cx_:.2f}" height="3.0" fill="{GRAVEL}"/>')
    o.append(f'<line x1="{x - 13:.2f}" y1="{y - 14:.2f}" x2="{x + 12:.2f}" y2="{y - 14:.2f}" stroke="{SOFT}" stroke-width="0.35"/>')
def ic_fifty(x, y):         # 50 with its ring
    text(o, x - 2.6, y, '5', 13, 'middle', 'Oswald', 600, INK, halo=False)
    o.append(f'<circle cx="{x + 4.2:.2f}" cy="{y - 3.0:.2f}" r="2.3" fill="none" stroke="{RED}" stroke-width="1.0"/>')
def ic_board(x, y):         # a cross-shaped chaupar board
    c = 2.2
    for (gx, gy) in [(i, j) for i in range(-4, 4) for j in range(-4, 4) if (-1 <= i <= 0) or (-1 <= j <= 0)]:
        o.append(f'<rect x="{x + gx*c:.2f}" y="{y - 9 + gy*c:.2f}" width="{c:.2f}" height="{c:.2f}" fill="{PINK if (gx + gy) % 2 else SAND}" stroke="{SOFT}" stroke-width="0.18"/>')
    for (bx, by, col) in ((-0.5, -2.5, RED), (0.5, 2.6, INK), (2.6, -0.5, SOFT)):
        o.append(f'<circle cx="{x + bx*c:.2f}" cy="{y - 9 + by*c:.2f}" r="0.8" fill="{col}"/>')
def ic_rosary(x, y):        # the rosary of a hundred beads
    for k in range(40):
        a = 2 * math.pi * k / 40
        col = RED if k % 10 == 0 else SOFT
        o.append(f'<circle cx="{x + 8*math.sin(a):.2f}" cy="{y - 10 - 8*math.cos(a):.2f}" r="{0.75 if k % 10 else 1.05}" fill="{col}"/>')
    o.append(f'<line x1="{x:.2f}" y1="{y - 2:.2f}" x2="{x:.2f}" y2="{y + 2.5:.2f}" stroke="{SOFT}" stroke-width="0.6"/>')
def ic_peak(x, y):          # the highest mountain
    o.append(f'<path d="M{x-12:.2f},{y:.2f} L{x-3:.2f},{y-15:.2f} L{x+1:.2f},{y-9:.2f} L{x+4:.2f},{y-12:.2f} L{x+12:.2f},{y:.2f} Z" fill="{GRAVEL}" stroke="{SOFT}" stroke-width="0.35"/>')
    o.append(f'<path d="M{x-5.4:.2f},{y-11:.2f} L{x-3:.2f},{y-15:.2f} L{x-0.6:.2f},{y-11.4:.2f} L{x-2.2:.2f},{y-12.2:.2f} L{x-3.6:.2f},{y-10.6:.2f} Z" fill="#fff" stroke="{SOFT}" stroke-width="0.25"/>')
    o.append(f'<line x1="{x-3:.2f}" y1="{y-15:.2f}" x2="{x-14:.2f}" y2="{y-4:.2f}" stroke="{RED}" stroke-width="0.3" stroke-dasharray="0.8,0.6"/>')
def ic_bridge(x, y):        # a living root bridge between two trees
    for tx in (x - 10, x + 10):
        o.append(f'<ellipse cx="{tx:.2f}" cy="{y - 14:.2f}" rx="4" ry="2.8" fill="{GRAVEL}" stroke="{SOFT}" stroke-width="0.25"/>')
        o.append(f'<rect x="{tx - 0.8:.2f}" y="{y - 12:.2f}" width="1.6" height="9" fill="{SOFT}"/>')
    o.append(f'<path d="M{x-9:.2f},{y-9:.2f} Q{x:.2f},{y-5:.2f} {x+9:.2f},{y-9:.2f}" fill="none" stroke="{INK}" stroke-width="0.6"/>')
    o.append(f'<path d="M{x-9:.2f},{y-6:.2f} Q{x:.2f},{y-2:.2f} {x+9:.2f},{y-6:.2f}" fill="none" stroke="{INK}" stroke-width="0.9"/>')
    for k in range(-3, 4):
        o.append(f'<line x1="{x + k*2.2:.2f}" y1="{y - 7.0 + abs(k)*0.25:.2f}" x2="{x + k*2.2:.2f}" y2="{y - 4.2 + abs(k)*0.25:.2f}" stroke="{RED}" stroke-width="0.3"/>')
    o.append(f'<path d="M{x-14:.2f},{y-3:.2f} L{x-7:.2f},{y-3:.2f} L{x-5:.2f},{y:.2f} L{x+5:.2f},{y:.2f} L{x+7:.2f},{y-3:.2f} L{x+14:.2f},{y-3:.2f}" fill="none" stroke="{SOFT}" stroke-width="0.35"/>')
def ic_cup(x, y):           # a cup of tea
    o.append(f'<path d="M{x-6:.2f},{y-9:.2f} L{x+6:.2f},{y-9:.2f} Q{x+5.4:.2f},{y-2:.2f} {x:.2f},{y-2:.2f} Q{x-5.4:.2f},{y-2:.2f} {x-6:.2f},{y-9:.2f} Z" fill="#fff" stroke="{INK}" stroke-width="0.45"/>')
    o.append(f'<path d="M{x+5.8:.2f},{y-7.6:.2f} q 3.2,0.2 2.4,2.6 q -0.6,1.4 -3.2,1.2" fill="none" stroke="{INK}" stroke-width="0.45"/>')
    o.append(f'<ellipse cx="{x:.2f}" cy="{y-1.2:.2f}" rx="9" ry="1.3" fill="#fff" stroke="{INK}" stroke-width="0.4"/>')
    o.append(f'<ellipse cx="{x:.2f}" cy="{y-9:.2f}" rx="6" ry="1.0" fill="{GRAVEL}" stroke="{INK}" stroke-width="0.35"/>')
    for k in (-2, 0.5, 3):
        o.append(f'<path d="M{x+k:.2f},{y-11:.2f} q -1.2,-1.6 0,-3 q 1.2,-1.4 0,-3" fill="none" stroke="{PALE}" stroke-width="0.35"/>')
def ic_cube(x, y):          # 1729: a cube of little cubes
    s_ = 6.5; c30 = math.cos(math.radians(30)) * s_; h = s_ / 2
    top = [(x, y - 16), (x + c30, y - 16 + h), (x, y - 16 + 2*h), (x - c30, y - 16 + h)]
    left = [(x - c30, y - 16 + h), (x, y - 16 + 2*h), (x, y - 16 + 2*h + s_), (x - c30, y - 16 + h + s_)]
    right = [(x, y - 16 + 2*h), (x + c30, y - 16 + h), (x + c30, y - 16 + h + s_), (x, y - 16 + 2*h + s_)]
    for poly, col in ((top, '#fff'), (left, SAND), (right, CLAY)):
        o.append(f'<polygon points="{P(poly)}" fill="{col}" stroke="{INK}" stroke-width="0.35"/>')
    for k in range(1, 4):
        f = k / 4
        o.append(f'<line x1="{x - c30 + c30*f:.2f}" y1="{y - 16 + h + h*f:.2f}" x2="{x - c30 + c30*f:.2f}" y2="{y - 16 + h + h*f + s_:.2f}" stroke="{PALE}" stroke-width="0.15"/>')
        o.append(f'<line x1="{x + c30*f:.2f}" y1="{y - 16 + 2*h - h*f:.2f}" x2="{x + c30*f:.2f}" y2="{y - 16 + 2*h - h*f + s_:.2f}" stroke="{PALE}" stroke-width="0.15"/>')
        o.append(f'<line x1="{x - c30:.2f}" y1="{y - 16 + h + s_*f:.2f}" x2="{x:.2f}" y2="{y - 16 + 2*h + s_*f:.2f}" stroke="{PALE}" stroke-width="0.15"/>')
        o.append(f'<line x1="{x:.2f}" y1="{y - 16 + 2*h + s_*f:.2f}" x2="{x + c30:.2f}" y2="{y - 16 + h + s_*f:.2f}" stroke="{PALE}" stroke-width="0.15"/>')
ICONS = {'pillar': ic_pillar, 'rocket': ic_rocket, 'step': ic_step, 'fifty': ic_fifty, 'board': ic_board, 'rosary': ic_rosary,
         'peak': ic_peak, 'bridge': ic_bridge, 'cup': ic_cup, 'cube': ic_cube}


# ---------- the hooks, in panels on the sea: number, place, pages, and one line from its story
HOOKS = json.loads(os.environ['HOOKS'])           # num -> [place, pages, hook]
PANELS = json.loads(os.environ['PANELS'])         # [x, y, w, cols, title, [nums], [[icon, num, dx], ...], panel?]
def hook(x, y, w, num):
    place, pages, line = HOOKS[str(num)]
    marker(x + 2.5, y - 1.0, num)
    for fillc, extra in (('#fff', ' stroke="#fff" stroke-width="0.8"'), (None, '')):
        o.append(f'<text x="{x + 6.4:.2f}" y="{y:.2f}"{extra}><tspan font-family="Fraunces" font-weight="600" font-size="3.2" fill="{fillc or INK}">{place}</tspan>'
                 f'<tspan dx="1.8" font-family="Oswald" font-weight="400" font-size="2.6" letter-spacing="0.3" fill="{fillc or RED}">{pages}</tspan></text>')
    lim = int((w - 6.4) / 1.2)
    def wrap(lim):
        lines, cur = [], ''
        for wd in line.split(' '):
            if len(cur) + len(wd) + 1 > lim and cur: lines.append(cur); cur = wd
            else: cur = (cur + ' ' + wd).strip()
        return lines + [cur]
    lines = wrap(lim)
    if len(lines) > 1:                       # balance the lines, so no word is left alone
        n = len(lines); t = lim
        while t > 10 and len(wrap(t - 1)) == n: t -= 1
        lines = wrap(t)
    for k, ln in enumerate(lines):
        text(o, x + 6.4, y + 3.6 + k * 3.25, ln, 2.65, 'start', 'Newsreader', 400, INK, italic=True, halo=True, hw=0.6)
    return 3.6 + len(lines) * 3.25 + 2.6
for px, py, pw, cols, title, nums, icons, panel in PANELS:
    per = math.ceil(len(nums) / cols); cw = (pw - (cols - 1) * 5) / cols
    heights = []
    yy0 = py + (7.5 if title else 3.5)
    if panel:
        # measure first, then draw the panel behind
        pass
    col_h = []
    mark = len(o)
    for c in range(cols):
        yy = yy0 + 3.2
        for num in nums[c * per:(c + 1) * per]:
            yy += hook(px + c * (cw + 5), yy, cw, num)
        col_h.append(yy)
    bottom = max(col_h)
    if icons:
        iy = bottom + 20
        for ic, num, dx, cap, *sc in icons:
            if sc: o.append(f'<g transform="translate({px + dx:.2f} {iy:.2f}) scale({sc[0]}) translate({-px - dx:.2f} {-iy:.2f})">')
            ICONS[ic](px + dx, iy)
            if sc: o.append('</g>')
            tag(px + dx - TAGX.get(ic, 16), iy - 16, num)
            text(o, px + dx, iy + 5.2, cap, 2.4, 'middle', 'Newsreader', 400, SOFT, italic=True, halo=True)
        bottom = iy + 7
    if not panel:                            # white under the list, so no grid line runs through the words
        o.insert(mark, f'<rect x="{px - 3:.2f}" y="{py - 1:.2f}" width="{pw + 4:.2f}" height="{bottom - py + 1:.2f}" fill="#fff"/>')
    if panel:
        o.insert(mark, f'<rect x="{px - 3:.2f}" y="{py - 1:.2f}" width="{pw + 6:.2f}" height="{bottom - py + 2:.2f}" fill="#fff" fill-opacity="0.92" stroke="{PALE}" stroke-width="0.3"/>')
    if title:
        text(o, px, py + 4.2, title, 2.7, 'start', 'Oswald', 500, SOFT, ls=0.8, halo=True)
        o.append(f'<line x1="{px:.2f}" y1="{py + 5.6:.2f}" x2="{px + pw:.2f}" y2="{py + 5.6:.2f}" stroke="{RED}" stroke-width="0.35"/>')
    print('panel', title, 'bottom', round(bottom, 1), file=sys.stderr)


# ---------- the title, the key and the scale
text(o, 6.0, 30.0, 'INDIA', 30.0, 'start', 'Oswald', 600, INK, ls=3.0, halo=True, hw=1.2)
o.append(f'<rect x="6.0" y="34.2" width="56" height="8.6" fill="{CRUMB}"/>')   # plain ground, so no frontier runs through the words
for k, s_ in enumerate(('The places in this issue, with a line from', 'each story and the pages to turn to.')):
    text(o, 6.6, 37.5 + k * 3.8, s_, 3.0, 'start', 'Newsreader', 400, SOFT, italic=True, halo=True)
KX, KY, KW, KH = [float(v) for v in os.environ.get('KEYBOX', '6,352,144,62').split(',')]
o.append(f'<rect x="{KX:.2f}" y="{KY:.2f}" width="{KW:.2f}" height="{KH:.2f}" fill="#fff" stroke="{INK}" stroke-width="0.35"/>')
text(o, KX + 3, KY + 5.6, 'HOW TO READ THE MAP', 2.8, 'start', 'Oswald', 500, INK, ls=0.8)
def krow(i, draw, s1, s2=None):
    y = KY + 10.8 + i * 7.0; x = KX + 7.5
    draw(x, y)
    text(o, x + 6, y + (0.9 if not s2 else -0.4), s1, 2.4, 'start', 'Newsreader', 400, INK)
    if s2: text(o, x + 6, y + 2.4, s2, 2.4, 'start', 'Newsreader', 400, INK)
krow(0, lambda x, y: marker(x, y, 3, 2.1, 2.5), 'a place in this issue: its line', 'and pages are in the lists')
krow(1, lambda x, y: (o.append(f'<rect x="{x-4.4:.2f}" y="{y-1.2:.2f}" width="2.4" height="2.4" fill="{INK}"/>'),
                      o.append(f'<circle cx="{x+1.8:.2f}" cy="{y:.2f}" r="0.75" fill="{INK}"/>')), 'the capital; a town')
krow(2, lambda x, y: o.append(f'<line x1="{x-4:.2f}" y1="{y:.2f}" x2="{x+3:.2f}" y2="{y:.2f}" stroke="{INK}" stroke-width="0.45"/>'),
     'India’s frontier, as', 'India claims it')
krow(3, lambda x, y: o.append(f'<line x1="{x-4:.2f}" y1="{y:.2f}" x2="{x+3:.2f}" y2="{y:.2f}" stroke="{RED}" stroke-width="0.5" stroke-dasharray="1.4,0.8"/>'),
     'Line of Control: India', 'and Pakistan')
krow(4, lambda x, y: o.append(f'<line x1="{x-4:.2f}" y1="{y:.2f}" x2="{x+3:.2f}" y2="{y:.2f}" stroke="{RED}" stroke-width="0.5" stroke-dasharray="0.7,1.1"/>'),
     'beyond Chalunka, where', 'the agreed words give out')
krow(5, lambda x, y: o.append(f'<line x1="{x-4:.2f}" y1="{y:.2f}" x2="{x+3:.2f}" y2="{y:.2f}" stroke="{RED}" stroke-width="0.5" stroke-dasharray="0.3,0.8"/>'),
     'Line of Actual Control:', 'India and China')
krow(6, lambda x, y: o.append(f'<rect x="{x-4:.2f}" y="{y-1.8:.2f}" width="7" height="3.6" fill="url(#hpk)" stroke="{PALE}" stroke-width="0.2"/>'),
     'claimed by India, held by', 'Pakistan or China')
o.append(f'<line x1="{KX+52:.2f}" y1="{KY+8:.2f}" x2="{KX+52:.2f}" y2="{KY+KH-3:.2f}" stroke="{PALE}" stroke-width="0.25"/>')
c2 = KX + 55
hy = KY + 11.0
text(o, c2, hy - 3.0, 'HEIGHT', 2.3, 'start', 'Oswald', 500, INK, ls=0.5)
for i, (lab, col, dots) in enumerate((('0', SAND, False), ('300', CLAY, False), ('1,000', GRAVEL, False), ('2,000', PALE, False), ('4,000 m', PALE, True))):
    bx = c2 + i * 16.5
    o.append(f'<rect x="{bx:.2f}" y="{hy - 1.6:.2f}" width="15.8" height="4" fill="{col}" stroke="{PALE}" stroke-width="0.2"/>')
    if dots: o.append(f'<rect x="{bx:.2f}" y="{hy - 1.6:.2f}" width="15.8" height="4" fill="url(#dots)"/>')
    text(o, bx, hy + 5.4, lab, 2.2, 'start', 'Oswald', 400, INK)
for i, s_ in enumerate(('The bands are drawn from the heights of named places:', 'the shape of the land, not exact heights.')):
    text(o, c2, hy + 9.8 + i * 2.8, s_, 2.2, 'start', 'Newsreader', 400, SOFT, italic=True)
sx0, sy0 = c2 + 1, KY + 32.5
seg = 100 * K
for i in range(5):
    o.append(f'<rect x="{sx0 + i*seg:.2f}" y="{sy0:.2f}" width="{seg:.2f}" height="1.1" fill="{INK if i % 2 == 0 else "#fff"}" stroke="{INK}" stroke-width="0.22"/>')
for i in range(0, 6):
    text(o, sx0 + i*seg, sy0 - 1.0, str(i * 100), 2.0, 'middle', 'Oswald', 400, INK)
text(o, sx0 + 5*seg + 1.6, sy0 + 1.1, 'KM', 2.0, 'start', 'Oswald', 400, INK, ls=0.5)
text(o, c2, KY + 39.6, 'One millimetre is 8.5 km: 1:8,500,000.', 2.4, 'start', 'Newsreader', 400, INK, italic=True)
for i, s_ in enumerate(('Lambert conformal conic projection, true to scale along', '12° and 30° north; lines every five degrees. No lines', 'are drawn at sea. Map: The World Post. Frontiers, lines,', 'rivers: Natural Earth (2022). Places and heights:', 'GeoNames (CC BY 4.0).')):
    text(o, c2, KY + 43.6 + i * 2.75, s_, 2.15, 'start', 'Newsreader', 400, SOFT, italic=True)

# graticule numbers, down the left edge and along the foot
for lat in (10, 15, 20, 25, 30, 35):
    x, y = pr(lat, 58.0)
    if 50 < y < H - 2: text(o, 1.0, y - 0.8, f'{lat}°N', 2.2, 'start', 'Oswald', 400, SOFT, halo=True)
for lon in (75, 80, 90, 95):
    x, y = pr(3.6, lon)
    if 160 < x < 470: text(o, x + 0.8, H - 1.6, f'{lon}°E', 2.2, 'start', 'Oswald', 400, SOFT, halo=True)
o.append('</g>')

if os.environ.get('GUIDES'):
    for gx, gy, gw, gh in [tuple(map(float, b.split(','))) for b in os.environ['GUIDES'].split(';') if b.count(',') == 3]:
        o.append(f'<rect x="{gx}" y="{gy}" width="{gw}" height="{gh}" fill="#fff" fill-opacity="0.85" stroke="{RED}" stroke-width="0.4" stroke-dasharray="2 1"/>')
if os.environ.get('FOLD'):
    o.append(f'<line x1="312" y1="0" x2="312" y2="{H}" stroke="{RED}" stroke-width="0.3" stroke-dasharray="3 2"/>')
finish(o, OUT, 'wall_map')

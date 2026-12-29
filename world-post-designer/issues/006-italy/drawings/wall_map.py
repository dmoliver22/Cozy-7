"""Pages 8-9: the centre-spread map of Italy, drawn as one picture 624 x 420 mm and cut in two at the fold (x = 312).

Projection: Lambert conformal conic, standard parallels 38 and 46 N, origin 41.5 N, central meridian 13.1 E, at
1:3,250,000 (one millimetre to 3.25 km). The fold is the central meridian, 13.1 E: it crosses Friuli, the open Adriatic,
the empty middle of the Apennines from Fano to Monte Circeo, the Tyrrhenian Sea and the west of Sicily, and no numbered place in
the issue lies within 5 mm of it.

Data:
- Coast: the OSM-derived 250 m land polygons (data (c) OpenStreetMap contributors, ODbL), split into Italy and the rest
  along Natural Earth's borders (drawings/geoprep: clip_box.py, italy_land.py; italy_islands.py restores Capri and Panarea).
- Borders, regions, lakes, rivers, the towns used only for finding your way: Natural Earth 1:10m (public domain).
- Every position: GeoNames (CC BY 4.0), the Italy, San Marino and Vatican extracts read 29 Dec 2026, except the cities
  that Natural Earth's populated places give. The Tisenjoch, where Otzi lay, is not in GeoNames: it lies between the
  Finail peak (Punta di Finale, 46.7799 N 10.8315 E) and the Niederjoch (46.7727 N 10.8544 E), and is drawn between them.
- Volcanoes: the Civil Protection Department's list (rischi.protezionecivile.gov.it, volcanoes of Italy, read for V2):
  active, Etna and Stromboli; dormant, the Colli Albani, the Phlegraean Fields, Ischia, Vesuvius, Salina, Lipari, Vulcano,
  Ferdinandea and Pantelleria. Positions: GeoNames (VLC, or the island for the island volcanoes; Ferdinandea is GeoNames'
  "Graham Island" shoal).
Run: python3 wall_map.py out.svg   (render with render.mjs at 624 x 420)
"""
import json, math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from common import start, finish, text as _text, P, INK, RED, SOFT, PALE, SAND, CRUMB, CLAY, GRAVEL, PINK

OUT = sys.argv[1]
SCR = '/tmp/claude-0/s/504754327388/scratchpad'
GEO = os.environ.get('GEO', f'{SCR}/issue006/geo')
NE = os.environ.get('NE', f'{SCR}/geo')
W, H, o = start('624x420')
del o[2]                                     # no frame: each half sits inside its page's margins
FOLD = 312.0

def text(o, x, y, s, size=2.4, anchor='start', fam='Newsreader', weight=400, fill=INK, italic=False, ls=0, rotate=None, halo=None, hw=0.6):
    _text(o, x, y, s, size, anchor, fam, weight, fill, italic, ls, rotate)
    if halo is None: halo = italic
    if halo: o[-1] = o[-1].replace('<text ', f'<text stroke="#fff" stroke-width="{hw}" paint-order="stroke" ', 1)


# ---------- projection
R = 6371.0
p1, p2, p0, l0 = map(math.radians, (38.0, 46.0, 41.5, 13.1))
n = math.log(math.cos(p1) / math.cos(p2)) / math.log(math.tan(math.pi/4 + p2/2) / math.tan(math.pi/4 + p1/2))
F = math.cos(p1) * math.tan(math.pi/4 + p1/2) ** n / n
rho0 = R * F / math.tan(math.pi/4 + p0/2) ** n
def lcc(lat, lon):
    rho = R * F / math.tan(math.pi/4 + math.radians(lat)/2) ** n
    t = n * (math.radians(lon) - l0)
    return rho * math.sin(t), rho0 - rho * math.cos(t)
K = 1 / 3.25                                  # mm per km
TOP = 9.0; YN = lcc(47.09, 12.2)[1]           # Italy's northern tip, the Vetta d'Italia, 9 mm from the top
def pr(lat, lon):
    x, y = lcc(lat, lon); return FOLD + x * K, TOP + (YN - y) * K
def at(lat, lon, dx=0, dy=0):
    x, y = pr(lat, lon); return x + dx, y + dy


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
    return [g['coordinates']] if g['type'] == 'Polygon' else g['coordinates']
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

all_land = geom_of(f'{GEO}/spread_land.geojson')
italy = geom_of(f'{GEO}/italy_land2.geojson')       # with Capri and Panarea, which the border split missed
land_d = geom_d(all_land, holes=False)           # lakes come from Natural Earth, so the land's holes are dropped
italy_d = geom_d(italy, holes=False)
o.append('<defs>')
o.append(f'<clipPath id="land"><path d="{land_d}"/></clipPath>')
o.append(f'<clipPath id="italy"><path d="{italy_d}"/></clipPath>')
o.append('</defs>')


# ---------- the graticule: every degree, under the land
for lat in range(34, 50):
    pts = [pr(lat, lo / 4) for lo in range(-4 * 4, 29 * 4)]
    o.append(f'<polyline points="{P(pts)}" fill="none" stroke="{GRAVEL}" stroke-width="0.14"/>')
for lon in range(-2, 29):
    pts = [pr(la / 10, lon) for la in range(320, 500)]
    o.append(f'<polyline points="{P(pts)}" fill="none" stroke="{GRAVEL}" stroke-width="0.14"/>')


# ---------- land: the neighbours pale, Italy in clay
o.append(f'<path d="{land_d}" fill="{CRUMB}" stroke="none"/>')
o.append(f'<path d="{italy_d}" fill="{SAND}" stroke="none"/>')
# the neighbours' borders (Natural Earth outlines, clipped to the land so the coast is the OSM coast)
ne0 = jload(f'{NE}/ne_10m_admin_0_countries.geojson')['features']
NEIGH = ['France', 'Switzerland', 'Austria', 'Germany', 'Liechtenstein', 'Slovenia', 'Croatia', 'Bosnia and Herzegovina',
         'Montenegro', 'Albania', 'Greece', 'North Macedonia', 'Republic of Serbia', 'Kosovo', 'Hungary', 'Bulgaria',
         'Tunisia', 'Algeria', 'Libya', 'Malta', 'Spain', 'Monaco', 'Andorra', 'Czechia', 'Slovakia', 'Romania']
bd = ' '.join(geom_d(f['geometry'], 0.3, holes=False) for f in ne0 if f['properties']['ADMIN'] in NEIGH)
o.append(f'<g clip-path="url(#land)"><path d="{bd}" fill="none" stroke="{PALE}" stroke-width="0.3"/></g>')
# Italy's regions
regs = jload(f'{GEO}/regions.geojson')['features']
rd = ' '.join(geom_d(f['geometry'], 0.3, holes=False) for f in regs)
o.append(f'<g clip-path="url(#italy)"><path d="{rd}" fill="none" stroke="{GRAVEL}" stroke-width="0.25"/></g>')
# lakes
lakes = jload(f'{NE}/ne_10m_lakes.geojson')['features']
lk = []
for f in lakes:
    g = f['geometry']
    pts = [p for poly in geom_polys(g) for ring in poly for p in ring]
    if any(-2 < p[0] < 28 and 33 < p[1] < 49.5 for p in pts): lk.append(geom_d(g, 0.2))
o.append(f'<path d="{" ".join(lk)}" fill="#fff" stroke="{SOFT}" stroke-width="0.18"/>')
# rivers: the Po, the Tiber, the Adige
rivers = jload(f'{NE}/ne_10m_rivers_lake_centerlines.geojson')['features']
for f in rivers:
    if f['properties'].get('name') in ('Po', 'Tevere', 'Adige') and f['geometry']:
        g = f['geometry']; lines = [g['coordinates']] if g['type'] == 'LineString' else g['coordinates']
        for ln in lines:
            o.append(f'<polyline points="{P(line_pts(ln))}" fill="none" stroke="{SOFT}" stroke-width="0.24"/>')
# San Marino (the Vatican is too small to draw at this scale: it is the capital's dot)
encl = jload(f'{GEO}/enclaves.geojson')['features']
for f in encl:
    if f['properties']['name'] == 'San Marino':
        o.append(f'<path d="{geom_d(f["geometry"], 0.05)}" fill="{CRUMB}" stroke="{INK}" stroke-width="0.2"/>')
# coasts and Italy's border
o.append(f'<path d="{land_d}" fill="none" stroke="{SOFT}" stroke-width="0.22"/>')
o.append(f'<path d="{italy_d}" fill="none" stroke="{INK}" stroke-width="0.3"/>')


# ---------- positions (decimal degrees; sources in the header and research_notes/verify-map.md)
GN = {
    'Pompeii': (40.75, 14.48333), 'Herculaneum': (40.80569, 14.34799), 'Stabiae': (40.70356, 14.49923),
    'Misenum': (40.78333, 14.08333), 'Pozzuoli': (40.82615, 14.12054), 'Capri': (40.55073, 14.24263),
    'Naples': (40.842, 14.243), 'Rome': (41.898, 12.481), 'Florence': (43.78, 11.25), 'Pisa': (43.72, 10.4),
    'Siena': (43.317, 11.35), 'Venice': (45.439, 12.335), 'Padua': (45.40797, 11.88586), 'Milan': (45.472, 9.203),
    'Turin': (45.072, 7.668), 'Genoa': (44.41, 8.93), 'Bologna': (44.5, 11.34), 'Como': (45.81, 9.08),
    'Reggio Emilia': (44.69825, 10.63125), "Campione d'Italia": (45.96808, 8.97103), 'San Marino': (43.93667, 12.44639),
    'Catania': (37.5, 15.08), 'Nicolosi': (37.62148, 15.02785), 'Messina': (38.2, 15.55), 'Palermo': (38.127, 13.348),
    'Bolzano': (46.500429, 11.360019), 'Tisenjoch': ((46.7799 + 46.7727) / 2, (10.8315 + 10.8544) / 2),
    'Solferino': (45.37236, 10.56648), 'Castiglione delle Stiviere': (45.3902, 10.48619), 'Dubrovnik': (42.660948, 18.091392),
    'Cagliari': (39.222, 9.104), 'Bari': (41.114, 16.873), 'Trieste': (45.65, 13.8), 'Reggio Calabria': (38.115, 15.641),
    'Ancona': (43.6, 13.5), 'Pescara': (42.455, 14.219), 'Taranto': (40.508, 17.23), 'Lampedusa': (35.50142, 12.60964),
}
VOLC_ACTIVE = {'Etna': (37.75029, 14.99466), 'Stromboli': (38.79119, 15.214)}
VOLC_DORMANT = {'Colli Albani': (41.72957, 12.70273), 'Phlegraean Fields': (40.82758, 14.1394), 'Ischia': (40.73039, 13.89561),
                'Vesuvius': (40.82261, 14.4292), 'Salina': (38.56667, 14.83333), 'Lipari': (38.48333, 14.93333),
                'Vulcano': (38.39332, 14.97453), 'Ferdinandea': (37.14266, 12.88126), 'Pantelleria': (36.78333, 12.0)}


# ---------- names of the seas
def sea(lat, lon, s, size=4.2, ls=1.8, rotate=None):
    x, y = pr(lat, lon); label(x, y, s, size, 'Oswald', 400, PALE, ls=ls, rotate=rotate)
sea(43.55, 8.65, 'LIGURIAN SEA', 3.6, 1.4)
sea(40.15, 11.2, 'TYRRHENIAN SEA', 4.4, 2.0)
sea(43.05, 15.2, 'ADRIATIC SEA', 4.4, 2.0, rotate=-36)
sea(36.55, 17.75, 'IONIAN SEA', 4.4, 2.0)
sea(37.85, 6.9, 'MEDITERRANEAN SEA', 4.4, 2.0)
sea(36.95, 11.35, 'STRAIT OF SICILY', 2.6, 1.0)


# ---------- the neighbours' names
def country(lat, lon, s, size=3.0, ls=1.2, rotate=None):
    x, y = pr(lat, lon); label(x, y, s, size, 'Oswald', 400, PALE, ls=ls, rotate=rotate)
# (the boxes on the pages cover the rest: Hungary, most of Greece, Spain's islands)
for c in (('FRANCE', 44.9, 5.6), ('SWITZERLAND', 46.75, 7.7), ('AUSTRIA', 47.12, 14.6), ('SLOVENIA', 46.12, 14.75),
          ('CROATIA', 45.35, 15.9), ('BOSNIA AND', 44.12, 17.62), ('HERZEGOVINA', 44.0, 17.62), ('MONTENEGRO', 42.85, 19.25),
          ('ALBANIA', 41.0, 20.05), ('GREECE', 40.35, 22.0), ('TUNISIA', 35.25, 9.3), ('ALGERIA', 35.55, 6.6),
          ('SERBIA', 43.75, 20.9), ('NORTH MACEDONIA', 41.65, 21.65)):
    country(c[1], c[2], c[0])
x, y = pr(42.1, 9.05); label(x, y, 'CORSICA', 2.4, 'Oswald', 400, SOFT, ls=0.8)
label(x, y + 2.8, '(FRANCE)', 2.0, 'Oswald', 400, PALE, ls=0.6)
x, y = pr(35.88, 14.43); label(x, y + 4.2, 'MALTA', 2.2, 'Oswald', 400, PALE, ls=0.8)


# ---------- the Alps, the Apennines, the rivers, the big islands
x, y = pr(46.1, 9.75); label(x, y, 'A  L  P  S', 3.4, 'Oswald', 400, SOFT, ls=1.2, rotate=-6)
x, y = pr(44.13, 11.0); label(x, y, 'A P E N N I N E S', 2.8, 'Oswald', 400, SOFT, ls=0.9, rotate=-20)
x, y = pr(45.12, 9.65); text(o, x, y, 'Po', 2.6, 'middle', 'Newsreader', 400, SOFT, italic=True)
x, y = pr(42.38, 12.27); text(o, x, y, 'Tiber', 2.4, 'middle', 'Newsreader', 400, SOFT, italic=True, rotate=-60)
x, y = pr(46.14, 11.13); text(o, x - 1.4, y, 'Adige', 2.2, 'end', 'Newsreader', 400, SOFT, italic=True)
x, y = pr(40.05, 9.0); label(x, y, 'SARDINIA', 3.0, 'Oswald', 400, SOFT, ls=1.2)
x, y = pr(37.42, 14.05); label(x, y, 'SICILY', 3.0, 'Oswald', 400, SOFT, ls=1.2)


# ---------- Italy's regions (the islands are named above)
for nm, la, lo, anc in (('PIEDMONT', 44.72, 7.95, 'middle'), ('AOSTA VALLEY', 45.77, 7.42, 'middle'), ('LOMBARDY', 45.72, 9.95, 'middle'),
                        ('TRENTINO-', 46.27, 11.62, 'middle'), ('SOUTH TYROL', 46.17, 11.62, 'middle'), ('VENETO', 45.78, 12.05, 'middle'),
                        ('FRIULI', 46.31, 13.5, 'start'), ('VENEZIA GIULIA', 46.21, 13.5, 'start'), ('LIGURIA', 44.16, 8.02, 'middle'),
                        ('EMILIA-ROMAGNA', 44.78, 11.5, 'middle'), ('TUSCANY', 43.42, 10.8, 'middle'), ('UMBRIA', 42.75, 12.52, 'start'),
                        ('MARCHE', 43.22, 13.3, 'start'), ('LAZIO', 41.58, 13.32, 'start'), ('ABRUZZO', 42.18, 13.85, 'middle'),
                        ('MOLISE', 41.62, 14.55, 'middle'), ('CAMPANIA', 41.22, 14.75, 'middle'), ('APULIA', 41.25, 16.15, 'middle'),
                        ('BASILICATA', 40.52, 16.1, 'middle'), ('CALABRIA', 39.05, 16.42, 'middle')):
    x, y = pr(la, lo); label(x, y, nm, 2.0, 'Oswald', 400, SOFT, ls=0.6, anchor=anc, rotate=(-28 if nm == 'LIGURIA' else None))


# ---------- volcanoes: the Civil Protection Department's list
def tri(x, y, s=1.35, active=True):
    fill, stroke = (RED, '#fff') if active else ('#fff', RED)
    o.append(f'<path d="M{x-s:.2f},{y+s*0.72:.2f} L{x:.2f},{y-s:.2f} L{x+s:.2f},{y+s*0.72:.2f} Z" fill="{fill}" stroke="{stroke}" stroke-width="{0.3 if active else 0.4}"/>')
for nm, (la, lo) in VOLC_ACTIVE.items(): tri(*pr(la, lo))
for nm, (la, lo) in VOLC_DORMANT.items(): tri(*pr(la, lo), active=False)
def vname(nm, dx, dy, anchor='start', s=None, size=2.3):
    la, lo = VOLC_ACTIVE.get(nm) or VOLC_DORMANT[nm]
    x, y = pr(la, lo)
    text(o, x + dx, y + dy, s or nm, size, anchor, 'Newsreader', 400, INK, italic=True)
vname('Etna', -2.0, -1.2, 'end')
vname('Stromboli', 2.0, 1.0)
vname('Vulcano', 2.0, 2.2, size=2.0)
vname('Lipari', 2.0, 1.4, size=2.0)
vname('Salina', -1.8, 0.2, 'end', size=2.0)
vname('Pantelleria', 0, 4.6, 'middle')
vname('Ferdinandea', -2.0, 0.9, 'end', 'Ferdinandea')
x, y = pr(*VOLC_DORMANT['Ferdinandea']); text(o, x - 2.0, y + 3.6, 'a shoal, under the sea', 2.0, 'end', 'Newsreader', 400, SOFT, italic=True)
vname('Colli Albani', -1.9, 1.0, 'end', size=2.1)


# ---------- towns for finding your way (unnumbered)
def town(nm, la, lo, side, size=2.7, cap=False):
    x, y = pr(la, lo)
    if cap: o.append(f'<rect x="{x-1.25:.2f}" y="{y-1.25:.2f}" width="2.5" height="2.5" fill="{INK}" stroke="#fff" stroke-width="0.3"/>')
    else: o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="0.75" fill="{INK}" stroke="#fff" stroke-width="0.25"/>')
    dx, dy, anc = {'e': (1.7, 1.0, 'start'), 'w': (-1.7, 1.0, 'end'), 'n': (0, -1.8, 'middle'), 's': (0, 3.6, 'middle')}[side]
    text(o, x + dx, y + dy, nm, size, anc, 'Newsreader', 400, INK, halo=True, hw=0.6)
for t in (('Milan', 'e'), ('Turin', 'w'), ('Genoa', 's'), ('Bologna', 'e'), ('Trieste', 'e'), ('Ancona', 'e'), ('Pescara', 'e'),
          ('Bari', 'e'), ('Taranto', 'n'), ('Palermo', 'e'), ('Cagliari', 'e'), ('Messina', 'e'), ('Reggio Calabria', 'w')):
    town(t[0], *GN[t[0]], t[1])
for nm, la, lo, side in (('Marseille', 43.291925, 5.373064, 'e'), ('Nice', 43.716964, 7.263078, 'w'), ('Ajaccio', 41.927065, 8.728294, 'w'),
                         ('Tunis', 36.802778, 10.179678, 'w'), ('Valletta', 35.899733, 14.514711, 'e'), ('Ljubljana', 46.055288, 14.514969, 'e'),
                         ('Zagreb', 45.800007, 15.999995, 'e'), ('Sarajevo', 43.850022, 18.383002, 'e'), ('Podgorica', 42.465973, 19.266307, 'e'),
                         ('Tirana', 41.327541, 19.818883, 'e'), ('Innsbruck', 47.280407, 11.409991, 'e')):
    town(nm, la, lo, side, 2.4)
x, y = pr(*GN['Lampedusa']); text(o, x + 2.0, y + 1.0, 'Lampedusa', 2.3, 'start', 'Newsreader', 400, INK, italic=True)


# ---------- the numbered places
def marker(x, y, num, r=2.3, fs=2.7):
    o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r}" fill="{RED}" stroke="#fff" stroke-width="0.45"/>')
    text(o, x, y + fs * 0.36, str(num), fs, 'middle', 'Oswald', 600, '#fff')
OFF = {'e': (4.4, 0), 'w': (-4.4, 0), 'n': (0, -4.4), 's': (0, 4.4), 'ne': (3.3, -3.3), 'nw': (-3.3, -3.3),
       'se': (3.3, 3.3), 'sw': (-3.3, 3.3)}
def site(num, name, page, x, y, side='e', dx=0, dy=0, tside=None, dot=True, r=2.3, fs=2.7, ns=3.1, ps=2.3):
    if dot: o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="0.9" fill="{RED}" stroke="#fff" stroke-width="0.2"/>')
    k = r / 2.3
    mx_, my_ = x + OFF[side][0] * k + dx, y + OFF[side][1] * k + dy
    if dx or dy or side in ('n', 's', 'ne', 'nw', 'se', 'sw'):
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
cx, cy = pr(*GN['Rome'])
o.append(f'<rect x="{cx-1.3:.2f}" y="{cy-1.3:.2f}" width="2.6" height="2.6" fill="{INK}" stroke="#fff" stroke-width="0.3"/>')

# (number, name, pages, place, side, dx, dy, text side). Numbers follow the pages; the page references were rechecked
# against pages 10 to 16 as written. The Bay of Naples (1 to 4, 17, 18) is drawn in the inset.
PLACES = [
    (5, 'San Marino', 'page 3', 'San Marino', 'nw', 0, -1, 'w'),
    (6, 'Rome', 'pages 3, 5, 12, 13', 'Rome', 'nw', -1, -1, 'w'),
    (7, 'Venice', 'pages 3, 5, 9', 'Venice', 'n', 2, -3, 'w'),
    (8, 'Reggio Emilia', 'page 3', 'Reggio Emilia', 'sw', -1, 1, 'w'),
    (9, 'Campione d’Italia', 'page 3', "Campione d'Italia", 'w', -1, 0, None),
    (10, 'Florence', 'pages 3, 5, 14', 'Florence', 's', 0, 0.5, 'w'),
    (11, 'Dubrovnik', 'page 3', 'Dubrovnik', 'se', 1, 2, 'e'),
    (12, 'Catania', 'page 4', 'Catania', 'e', 1, 1, None),
    (13, 'Nicolosi', 'page 4', 'Nicolosi', 'ne', 4, -2, 'e'),
    (14, 'Padua', 'pages 5, 16', 'Padua', 'sw', -2, 2, 'w'),
    (15, 'Siena', 'page 5', 'Siena', 'sw', -1, 1, 'w'),
    (16, 'Pisa', 'pages 6, 15', 'Pisa', 'w', -1, 0, None),
    (19, 'Tisenjoch', 'page 10', 'Tisenjoch', 'w', -1, 0, None),
    (20, 'Bolzano', 'page 10', 'Bolzano', 'e', 0, 0, None),
    (21, 'Solferino', 'page 11', 'Solferino', 'ne', 1, -1, 'e'),
]
for num, name, page, key, side, dx, dy, ts in PLACES:
    site(num, name, page, *pr(*GN[key]), side, dx, dy, ts)
# Castiglione delle Stiviere, where the wounded of Solferino were carried, shares Solferino's marker
x, y = pr(*GN['Castiglione delle Stiviere']); o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="0.9" fill="{RED}" stroke="#fff" stroke-width="0.2"/>')
text(o, x - 1.6, y + 2.6, 'Castiglione', 2.2, 'end', 'Newsreader', 400, INK, italic=True)


# ---------- the Bay of Naples, enlarged, in the open Ionian Sea
from shapely.geometry import shape as _shape, box as _box
BX, BY, BW, BH = 424.0, 289.0, 78.0, 48.5                     # the inset's box on the map
LO0, LA1 = 13.845, 40.905; KB = 3 * K                             # its corner and its scale, mm per km
KXB = 111.32 * math.cos(math.radians(40.72)); KYB = 110.57
def pb(lat, lon): return BX + 1.5 + (lon - LO0) * KXB * KB, BY + 7.0 + (LA1 - lat) * KYB * KB
# the bay's outline on the main map, and two thin lines to the inset
bx0, by0 = pr(40.915, 13.83); bx1, by1 = pr(40.52, 14.58)
o.append(f'<rect x="{bx0:.2f}" y="{by0:.2f}" width="{bx1-bx0:.2f}" height="{by1-by0:.2f}" fill="none" stroke="{INK}" stroke-width="0.25"/>')
o.append(f'<line x1="{bx1:.2f}" y1="{by0:.2f}" x2="{BX+BW:.2f}" y2="{BY:.2f}" stroke="{SOFT}" stroke-width="0.2"/>')
o.append(f'<line x1="{bx0:.2f}" y1="{by1:.2f}" x2="{BX:.2f}" y2="{BY+BH:.2f}" stroke="{SOFT}" stroke-width="0.2"/>')
o.append(f'<rect x="{BX:.2f}" y="{BY:.2f}" width="{BW:.2f}" height="{BH:.2f}" fill="#fff" stroke="{INK}" stroke-width="0.35"/>')
o.append(f'<clipPath id="bay"><rect x="{BX:.2f}" y="{BY+6:.2f}" width="{BW:.2f}" height="{BH-6:.2f}"/></clipPath>')
bay_geom = _shape(all_land).intersection(_box(13.6, 40.3, 14.9, 41.1))
bay_land = []
for poly in getattr(bay_geom, 'geoms', [bay_geom]):
    pts = [pb(la, lo) for lo, la in poly.exterior.coords]
    if len(pts) > 2: bay_land.append('M' + ' L'.join(f'{a:.2f},{b:.2f}' for a, b in pts) + ' Z')
o.append(f'<g clip-path="url(#bay)"><path d="{" ".join(bay_land)}" fill="{SAND}" stroke="{INK}" stroke-width="0.25"/></g>')
text(o, BX + 2.5, BY + 4.6, 'THE BAY OF NAPLES', 2.8, 'start', 'Oswald', 500, INK, ls=0.7)
text(o, BX + BW - 2.5, BY + 4.6, 'three times larger', 2.2, 'end', 'Newsreader', 400, SOFT, italic=True)
def tri_b(la, lo, active=False):
    tri(*pb(la, lo), 1.2, active)
for nm in ('Vesuvius', 'Phlegraean Fields', 'Ischia'): tri_b(*VOLC_DORMANT[nm])
x, y = pb(*VOLC_DORMANT['Vesuvius']); text(o, x + 1.6, y - 1.2, 'Vesuvius', 2.3, 'start', 'Newsreader', 400, INK, italic=True)
x, y = pb(*VOLC_DORMANT['Ischia']); text(o, x, y + 4.0, 'Ischia', 2.1, 'middle', 'Newsreader', 400, INK, italic=True)
x, y = pb(*VOLC_DORMANT['Phlegraean Fields']); text(o, x - 1.0, y - 2.0, 'Phlegraean Fields', 2.0, 'end', 'Newsreader', 400, INK, italic=True)
x, y = pb(*GN['Capri']); text(o, x, y + 3.4, 'Capri', 2.1, 'middle', 'Newsreader', 400, INK, italic=True)
# the markers stand in the bay, each on a short line to its place; the pages are in the list on page 8
BAY = [  # number, name, place, marker position in the inset, label side
    (1, 'Pompeii', 'Pompeii', (484.0, 309.5), 'e'),
    (2, 'Naples', 'Naples', (456.5, 298.8), 'e'),
    (3, 'Misenum', 'Misenum', (440.0, 318.5), 's'),
    (4, 'Stabiae', 'Stabiae', (484.0, 318.5), 'e'),
    (17, 'Herculaneum', 'Herculaneum', (466.5, 313.5), 's'),
    (18, 'Pozzuoli', 'Pozzuoli', (451.0, 314.5), 's'),
]
for num, name, key, (mx_, my_), ts in BAY:
    x, y = pb(*GN[key])
    o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="0.8" fill="{RED}" stroke="#fff" stroke-width="0.2"/>')
    o.append(f'<line x1="{x:.2f}" y1="{y:.2f}" x2="{mx_:.2f}" y2="{my_:.2f}" stroke="{RED}" stroke-width="0.3"/>')
    marker(mx_, my_, num, 2.0, 2.4)
    if ts == 'e': text(o, mx_ + 2.9, my_ + 1.0, name, 2.8, 'start', 'Fraunces', 600, INK, halo=True, hw=0.7)
    else: text(o, mx_, my_ + 5.6, name, 2.8, 'middle', 'Fraunces', 600, INK, halo=True, hw=0.7)
# its scale: 10 km
sx, sy = BX + BW - 12.5, BY + BH - 2.6
o.append(f'<line x1="{sx:.2f}" y1="{sy:.2f}" x2="{sx + 10*KB:.2f}" y2="{sy:.2f}" stroke="{INK}" stroke-width="0.4"/>')
text(o, sx + 5 * KB, sy - 1.0, '10 km', 1.9, 'middle', 'Oswald', 400, INK)


# ---------- graticule numbers: longitudes along the foot, latitudes down the right-hand edge between the boxes
def lat_at_y(lon, y):
    lo_, hi_ = 25.0, 55.0
    for _ in range(50):
        mid = (lo_ + hi_) / 2
        if pr(mid, lon)[1] > y: lo_ = mid
        else: hi_ = mid
    return (lo_ + hi_) / 2
for lon in range(4, 23):
    x, _ = pr(lat_at_y(lon, 417.5), lon)
    if 106 < x < 512 and abs(x - FOLD) > 6:
        text(o, x + 0.8, 417.6, f'{lon}°E', 2.0, 'start', 'Oswald', 400, SOFT)
def lon_at_x(lat, x):
    lo_, hi_ = 0.0, 40.0
    for _ in range(50):
        mid = (lo_ + hi_) / 2
        if pr(lat, mid)[0] < x: lo_ = mid
        else: hi_ = mid
    return (lo_ + hi_) / 2
for lat in range(34, 49):
    _, y = pr(lat, lon_at_x(lat, 621.5))
    if 106 < y < 220:
        text(o, 621.4, y - 0.8, f'{lat}°N', 2.0, 'end', 'Oswald', 400, SOFT)


# ---------- the key and the scale (bottom left, page 8)
KX, KY, KW, KH = 4.0, 334.0, 98.0, 82.0
o.append(f'<rect x="{KX:.2f}" y="{KY:.2f}" width="{KW:.2f}" height="{KH:.2f}" fill="#fff" stroke="{INK}" stroke-width="0.35"/>')
text(o, KX + 4, KY + 6.4, 'HOW TO READ THE MAP', 3.0, 'start', 'Oswald', 500, INK, ls=0.8)
def krow(i, draw, s1, s2=None):
    y = KY + 13.0 + i * 7.0; x = KX + 9
    draw(x, y)
    text(o, x + 7, y + (1.0 if not s2 else -0.3), s1, 2.6, 'start', 'Newsreader', 400, INK)
    if s2: text(o, x + 7, y + 2.6, s2, 2.6, 'start', 'Newsreader', 400, INK)
krow(0, lambda x, y: marker(x, y, 8), 'a place in this issue, numbered as in the', 'list above')
krow(1, lambda x, y: (o.append(f'<rect x="{x-5:.2f}" y="{y-1.3:.2f}" width="2.6" height="2.6" fill="{INK}"/>'),
                      o.append(f'<circle cx="{x+2:.2f}" cy="{y:.2f}" r="0.8" fill="{INK}"/>')), 'the capital; another town, to find your way')
krow(2, lambda x, y: tri(x, y, 1.6), 'an active volcano: Etna and Stromboli', None)
krow(3, lambda x, y: tri(x, y, 1.6, active=False), 'a dormant volcano. Both are the Civil', 'Protection Department’s terms')
krow(4, lambda x, y: (o.append(f'<line x1="{x-4:.2f}" y1="{y-1:.2f}" x2="{x+4:.2f}" y2="{y-1:.2f}" stroke="{INK}" stroke-width="0.4"/>'),
                      o.append(f'<line x1="{x-4:.2f}" y1="{y+1.2:.2f}" x2="{x+4:.2f}" y2="{y+1.2:.2f}" stroke="{GRAVEL}" stroke-width="0.4"/>')),
     'Italy’s coast and border; the borders of', 'its twenty regions')
krow(5, lambda x, y: o.append(f'<rect x="{x-4:.2f}" y="{y-2.2:.2f}" width="8" height="4.4" fill="{CRUMB}" stroke="{PALE}" stroke-width="0.3"/>'),
     'other countries')
sx0, sy0 = KX + 6, KY + 57
seg = 25 * K
for i in range(4):
    o.append(f'<rect x="{sx0 + i*seg:.2f}" y="{sy0:.2f}" width="{seg:.2f}" height="1.2" fill="{INK if i % 2 == 0 else "#fff"}" stroke="{INK}" stroke-width="0.22"/>')
for i in range(0, 5):
    text(o, sx0 + i*seg, sy0 - 1.1, str(i * 25), 2.1, 'middle', 'Oswald', 400, INK)
text(o, sx0 + 4*seg + 2, sy0 + 1.1, 'KM', 2.1, 'start', 'Oswald', 400, INK, ls=0.5)
text(o, KX + 4, KY + 64.5, 'One millimetre on this map is 3.25 kilometres on', 2.4, 'start', 'Newsreader', 400, INK, italic=True)
text(o, KX + 4, KY + 67.7, 'the ground: a scale of 1:3,250,000.', 2.4, 'start', 'Newsreader', 400, INK, italic=True)
text(o, KX + 4, KY + KH - 9.4, 'Lambert conformal conic projection, true', 2.1, 'start', 'Newsreader', 400, SOFT, italic=True)
text(o, KX + 4, KY + KH - 6.6, 'to scale along 38° and 46° north. The lines', 2.1, 'start', 'Newsreader', 400, SOFT, italic=True)
text(o, KX + 4, KY + KH - 3.8, 'of latitude and longitude are one degree apart.', 2.1, 'start', 'Newsreader', 400, SOFT, italic=True)


# ---------- guides for the page blocks (proofs only)
if os.environ.get('GUIDES'):
    o.append(f'<line x1="{FOLD}" y1="0" x2="{FOLD}" y2="{H}" stroke="{RED}" stroke-width="0.3" stroke-dasharray="2 1"/>')
    for gx, gy, gw, gh in [tuple(map(float, b.split(','))) for b in os.environ['GUIDES'].split(';') if b.count(',') == 3]:
        o.append(f'<rect x="{gx}" y="{gy}" width="{gw}" height="{gh}" fill="#fff" fill-opacity="0.85" stroke="{RED}" stroke-width="0.4" stroke-dasharray="2 1"/>')

finish(o, OUT, 'wall_map')

"""Page 12: how Italy voted on 2 June 1946, by constituency (collegio): the republic's share of the votes for either side.
Figures: the Court of Cassation's table of 10 June 1946 with the missing sections of Allegato 13 added, read from the page
images of the Gazzetta Ufficiale n. 134, 20 June 1946, pp. 1450-1452 (research_notes/verify-G; ref1946.json here). The Court's
last corrections of 18 June (a few dozen votes) were not given by constituency.
Shapes: geoprep/collegi_1946.py (Natural Earth provinces, public domain; coast from OpenStreetMap, ODbL).
Venezia Giulia (collegio XII) and the province of Bolzano did not vote: the decree that called the vote, 16 March 1946 n. 99,
left them out (Gazzetta Ufficiale n. 69, 23 March 1946).
Run: python3 p12_vote.py out.svg   (GEO = folder holding collegi1946.geojson)"""
import sys, os, json, math
sys.path.insert(0, os.path.dirname(__file__))
from common import INK, RED, SOFT, PALE, SAND, CRUMB, CLAY, GRAVEL, PINK, start, text, P, finish

GEO = os.environ.get('GEO', '/tmp/claude-0/s/504754327388/scratchpad/issue006/geo')
W, H, o = start('155.33x200')
del o[2]
LON0, LAT1, K = 6.45, 47.20, 16.55
KX = math.cos(math.radians(41.9))
def pr(lat, lon): return ((lon - LON0) * KX * K + 3.0, (LAT1 - lat) * K + 3.0)

data = {r['collegio']: r for r in json.load(open(os.path.join(os.path.dirname(__file__), 'ref1946.json'), encoding='utf-8'))}
feats = json.load(open(f'{GEO}/collegi1946.geojson', encoding='utf-8'))['features']

def polys(g):
    return [g['coordinates']] if g['type'] == 'Polygon' else g['coordinates']
def path_d(g):
    d = []
    for poly in polys(g):
        for ring in poly:
            pts = [pr(la, lo) for lo, la in ring]
            d.append('M' + ' L'.join(f'{x:.2f},{y:.2f}' for x, y in pts) + ' Z')
    return ' '.join(d)

o.append('<defs><pattern id="hatch" width="1.3" height="1.3" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
         f'<rect width="1.3" height="1.3" fill="{PINK}"/><line x1="0.3" y1="0" x2="0.3" y2="1.3" stroke="{RED}" stroke-width="0.62"/></pattern></defs>')
CLASSES = [  # (lowest share, fill, label colour, key text)
    (70, RED, '#fff', 'Republic, 70 per cent or more'),
    (60, 'url(#hatch)', INK, 'Republic, 60 to 70'),
    (50, PINK, INK, 'Republic, 50 to 60'),
    (40, GRAVEL, INK, 'Monarchy, 50 to 60'),
    (30, PALE, INK, 'Monarchy, 60 to 70'),
    (0, SOFT, '#fff', 'Monarchy, 70 or more'),
]
def cls(pct):
    for c in CLASSES:
        if pct >= c[0]: return c
shares = {}
for f in feats:
    k = f['properties']['collegio']
    g = f['geometry']
    if k in ('XII', 'BZ'):
        o.append(f'<path d="{path_d(g)}" fill="#fff" stroke="{SOFT}" stroke-width="0.25" stroke-dasharray="0.8 0.6" fill-rule="evenodd"/>')
        continue
    r = data[k]; pct = 100 * r['rep'] / (r['rep'] + r['mon']); shares[k] = pct
    o.append(f'<path d="{path_d(g)}" fill="{cls(pct)[1]}" stroke="#fff" stroke-width="0.35" fill-rule="evenodd"/>')

# the share in each constituency: placed by hand at a point inside it
LAB = {
    'I': (45.40, 8.05), 'II': (44.62, 8.20), 'III': (44.42, 8.95), 'IV': (45.30, 9.20), 'V': (45.95, 9.40), 'VI': (45.72, 10.05),
    'VII': (45.17, 10.45), 'VIII': (46.08, 11.05), 'IX': (45.42, 11.45), 'X': (45.62, 12.33), 'XI': (46.22, 12.75),
    'XIII': (44.48, 11.75), 'XIV': (44.68, 10.30), 'XV': (43.85, 11.20), 'XVI': (43.62, 10.50), 'XVII': (43.10, 11.30),
    'XVIII': (43.35, 13.20), 'XIX': (42.85, 12.55), 'XX': (41.62, 13.05), 'XXI': (42.25, 13.90), 'XXII': (41.45, 14.65),
    'XXIII': (41.22, 14.05), 'XXIV': (40.45, 15.38), 'XXV': (41.25, 15.95), 'XXVI': (40.40, 17.75), 'XXVII': (40.55, 16.20),
    'XXVIII': (39.15, 16.40), 'XXIX': (37.55, 14.75), 'XXX': (37.75, 13.25), 'XXXI': (40.05, 9.05), 'XXXII': (45.73, 7.35),
}
for k, (la, lo) in LAB.items():
    x, y = pr(la, lo); c = cls(shares[k])
    halo = None if c[2] == '#fff' else (PINK if c[1] in (PINK, 'url(#hatch)') else c[1])
    text(o, x, y + 1.1, f'{shares[k]:.1f}', size=3.0, anchor='middle', fam='Oswald', weight=600, fill=c[2], halo=halo, hw=1.2)

# the places that did not vote
x, y = pr(47.02, 10.35); text(o, x, y, 'BOLZANO', size=2.2, anchor='end', fam='Oswald', weight=500, fill=SOFT, ls=0.2)
text(o, x, y + 2.6, 'did not vote', size=2.2, anchor='end', italic=True, fill=SOFT)
x, y = pr(45.95, 13.75); text(o, x + 1.5, y - 3.2, 'VENEZIA GIULIA', size=2.2, anchor='start', fam='Oswald', weight=500, fill=SOFT, ls=0.2)
text(o, x + 1.5, y - 0.6, 'did not vote', size=2.2, anchor='start', italic=True, fill=SOFT)

# a few cities, for finding your way
CITIES = [('Turin', 45.0703, 7.6869, 'end', -1.3, 2.6), ('Milan', 45.4643, 9.1895, 'start', 1.3, -1.0), ('Rome', 41.8919, 12.5113, 'end', -1.3, 2.4),
          ('Naples', 40.8522, 14.2681, 'end', -1.3, 2.6), ('Palermo', 38.1157, 13.3615, 'end', -1.3, -1.0)]
for name, la, lo, anc, dx, dy in CITIES:
    x, y = pr(la, lo)
    o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="0.6" fill="#fff" stroke="{INK}" stroke-width="0.3"/>')
    text(o, x + dx, y + dy, name, size=2.4, anchor=anc, italic=True, fill=INK, halo='#fff', hw=1.0)

# title, key
text(o, W - 3.0, 9.0, 'HOW ITALY VOTED', size=4.6, anchor='end', fam='Oswald', weight=600, ls=0.3)
text(o, W - 3.0, 13.4, '2 June 1946, by constituency. The figure', size=2.6, anchor='end', italic=True, fill=SOFT)
text(o, W - 3.0, 16.6, 'in each is the republic’s share, per cent', size=2.6, anchor='end', italic=True, fill=SOFT)
KX0, KY0 = 4.0, H - 40.0
text(o, KX0, KY0, 'THE WINNER, AND BY HOW MUCH', size=2.5, fam='Oswald', weight=600, ls=0.3)
for i, (lo, fill, lc, label) in enumerate(CLASSES):
    yy = KY0 + 3.0 + i * 4.4
    o.append(f'<rect x="{KX0}" y="{yy:.2f}" width="7" height="3.2" fill="{fill}" stroke="{SOFT if fill in (PINK, GRAVEL) else "none"}" stroke-width="0.2"/>')
    text(o, KX0 + 9.0, yy + 2.5, label, size=2.6)
yy = KY0 + 3.0 + 6 * 4.4
o.append(f'<rect x="{KX0}" y="{yy:.2f}" width="7" height="3.2" fill="#fff" stroke="{SOFT}" stroke-width="0.25" stroke-dasharray="0.8 0.6"/>')
text(o, KX0 + 9.0, yy + 2.5, 'Did not vote', size=2.6)
finish(o, sys.argv[1], 'p12 vote')

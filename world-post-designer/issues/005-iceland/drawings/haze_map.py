"""Page 4: the haze of 1783 arriving across Europe and beyond: the day the dry fog was first noted, by place.

Dates from Katrin Kleemann, A Mist Connection: An Environmental History of the Laki Eruption of 1783 and Its
Legacy (De Gruyter, 2023; CC BY 4.0), the list of first mentions under Figure 28 (pp. 310-311) and p. 115
(the Faroes on 10 June; Aleppo on 30 June; Baghdad and the Altai on 1 July). Her map itself is not reused.
Buda (two dates in her list), Moscow (old or new style uncertain) and Padua (no room) are left out; Lisbon is
given both of her dates (26 June, or 22 June after Demarée & Ogilvie 2001).
Land: Natural Earth 1:10m countries (public domain). Equirectangular, scaled for 50 degrees north.
"""
import json, math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from common import start, finish, text, P, INK, RED, SOFT, PALE, SAND, CRUMB

CLAY = '#e6dcc6'; GRAVEL = '#d3cbbb'
NE = os.environ.get('NE', '/tmp/claude-0/s/504754327388/scratchpad/geo/ne_10m_admin_0_countries.geojson')
W, H, o = start('154x92')
o.pop(2)
LON0, LON1, LAT0, LAT1 = -27.0, 63.0, 32.0, 67.2
KX = W / ((LON1 - LON0) * math.cos(math.radians(50)))
KY = H / (LAT1 - LAT0)
SC = min(KX, KY)
def pj(lon, lat): return ((lon - LON0) * math.cos(math.radians(50)) * SC, (LAT1 - lat) * SC)

o.append(f'<defs><clipPath id="c"><rect x="0" y="0" width="{W:.2f}" height="{H:.2f}"/></clipPath></defs><g clip-path="url(#c)">')
o.append(f'<rect x="0" y="0" width="{W:.2f}" height="{H:.2f}" fill="#ffffff"/>')
for lat in range(35, 70, 5):
    y = pj(0, lat)[1]
    o.append(f'<line x1="0" y1="{y:.2f}" x2="{W:.2f}" y2="{y:.2f}" stroke="{SAND}" stroke-width="0.3"/>')
for lon in range(-20, 70, 10):
    x = pj(lon, 50)[0]
    o.append(f'<line x1="{x:.2f}" y1="0" x2="{x:.2f}" y2="{H:.2f}" stroke="{SAND}" stroke-width="0.3"/>')
g = json.load(open(NE))
for f in g['features']:
    geom = f['geometry']
    polys = geom['coordinates'] if geom['type'] == 'MultiPolygon' else [geom['coordinates']]
    for poly in polys:
        ring = poly[0]
        if not any(LON0 - 5 < x < LON1 + 5 and LAT0 - 5 < y < LAT1 + 5 for x, y in ring): continue
        pts, last = [], None
        for x, y in ring:
            p = pj(x, y); q = (round(p[0], 1), round(p[1], 1))
            if q != last: pts.append(q); last = q
        if len(pts) < 3: continue
        fill = CLAY if f['properties'].get('ADMIN') == 'Iceland' else SAND
        o.append(f'<polygon points="{" ".join(f"{a},{b}" for a, b in pts)}" fill="{fill}" stroke="{PALE}" stroke-width="0.18"/>')

def halo(x, y, s, size, anchor='start', fam='Newsreader', weight=400, fill=INK, italic=False, ls=0):
    st = ' font-style="italic"' if italic else ''
    o.append(f'<text x="{x:.2f}" y="{y:.2f}" text-anchor="{anchor}" font-size="{size}" font-family="{fam}" font-weight="{weight}" '
             f'fill="{fill}" letter-spacing="{ls}" stroke="#ffffff" stroke-width="0.6" paint-order="stroke"{st}>{s}</text>')
def place(name, lat, lon, day, dx=1.4, dy=0.8, anchor='start'):
    x, y = pj(lon, lat)
    o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="0.95" fill="{RED}" stroke="#ffffff" stroke-width="0.35"/>')
    st = 'stroke="#ffffff" stroke-width="0.6" paint-order="stroke"'
    o.append(f'<text x="{x + dx:.2f}" y="{y + dy:.2f}" text-anchor="{anchor}" font-size="2.15" {st}>'
             f'<tspan font-family="Newsreader">{name} </tspan><tspan font-family="Oswald" font-weight="600" fill="{RED}">{day}</tspan></text>')

# Laki
lx, ly = pj(-18.23, 64.07)
o.append(f'<path d="' + ' '.join(('M' if i == 0 else 'L') + f' {lx + math.cos(math.radians(-90 + i * 36)) * (2.0 if i % 2 == 0 else 0.85):.2f} {ly + math.sin(math.radians(-90 + i * 36)) * (2.0 if i % 2 == 0 else 0.85):.2f}' for i in range(10)) + f' Z" fill="{RED}" stroke="#ffffff" stroke-width="0.3"/>')
halo(lx - 2.4, ly + 4.6, 'LAKI, 8 JUNE', 2.2, anchor='middle', fam='Oswald', weight=600, fill=RED, ls=0.3)

place('Faroe Islands', 62.0, -6.8, '10', dx=1.4, dy=0.8)
place('Edinburgh', 55.95, -3.2, '15', dx=-1.4, dy=-0.6, anchor='end')
place('Selborne', 51.10, -0.94, '23', dx=-1.4, dy=0.9, anchor='end')
place('Dijon', 47.32, 5.04, '14', dx=-1.4, dy=0.9, anchor='end')
place('Lisbon', 38.72, -9.14, '22 or 26', dx=-1.4, dy=0.8, anchor='end')
place('Bern', 46.95, 7.45, '18', dx=-0.2, dy=3.2, anchor='middle')
place('Munich', 48.14, 11.58, '17', dx=1.3, dy=0.9)
place('Prague', 50.08, 14.42, '16', dx=1.3, dy=0.8)
place('Berlin', 52.52, 13.40, '19', dx=1.3, dy=0.4)
place('Gdańsk', 54.35, 18.65, '19', dx=1.3, dy=0.2)
place('Oslo', 59.91, 10.75, '22', dx=1.3, dy=0.8)
place('Rome', 41.90, 12.50, '16', dx=1.3, dy=0.9)
place('Aleppo', 36.20, 37.15, '30', dx=1.3, dy=0.9)
place('Baghdad', 33.31, 44.37, '1 July', dx=1.3, dy=0.9)

# the Altai, far to the east, off the map
ax, ay = W - 1.5, pj(0, 50.0)[1]
o.append(f'<path d="M {ax - 10:.2f} {ay:.2f} L {ax:.2f} {ay:.2f} M {ax - 1.6:.2f} {ay - 1.1:.2f} L {ax:.2f} {ay:.2f} L {ax - 1.6:.2f} {ay + 1.1:.2f}" fill="none" stroke="{RED}" stroke-width="0.4"/>')
halo(ax, ay - 2.0, 'the Altai mountains, 1 July:', 2.05, anchor='end', italic=True)
halo(ax, ay + 3.6, 'about 7,000 km from Iceland', 2.05, anchor='end', italic=True)

# title, in the open Atlantic
text(o, 3, 27.5, 'THE HAZE', size=4.4, fam='Oswald', weight=600, ls=0.4)
text(o, 3, 32.6, 'ARRIVES', size=4.4, fam='Oswald', weight=600, ls=0.4)
for i, s in enumerate(['The day a dry fog', 'was first noted', 'in each place,', 'June 1783. Red', 'numbers are days', 'of June.']):
    text(o, 3, 37.6 + i * 3.3, s, size=2.45, italic=True)
o.append('</g>')
finish(o, sys.argv[1] if len(sys.argv) > 1 else 'haze_map.svg', 'haze_map')

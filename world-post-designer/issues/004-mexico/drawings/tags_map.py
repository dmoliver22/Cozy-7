"""Page 10: where the three tagged monarchs recaptured in Mexico had been tagged.
Source, read directly: F. A. & N. R. Urquhart, J. Lepid. Soc. 30(3): 157-158 (1976): tagged at Nevada, Missouri, 9 September 1974,
and at Fredericksburg, Texas, 8 October 1974, both recaptured in January 1975; tagged at Chaska, Minnesota, 6 September 1975,
recaptured in January 1976. The colonies: about 120 km west of Mexico City (Brower, J. Lepid. Soc. 49(4), 1995, p. 331).
Coastlines, borders and lakes: Natural Earth 1:10m (public domain), read from $GEO (default: the scratch geo folder).
Town positions are to about a tenth of a degree; at this scale that is under half a millimetre.
python3 tags_map.py out.svg   (SIZE=101.33x92 by default, millimetres)"""
import sys, os, json, math
from common import INK, RED, SOFT, PALE, SAND, CRUMB, start, text, P, finish

W, H, o = start('101.33x92')
LAB = 'Oswald'
GEO = os.environ.get('GEO', '/tmp/claude-0/s/504754327388/scratchpad/geo')
TOP = 9.3                                   # below the title bar
LAT0, LAT1 = 15.2, 49.0                     # top and bottom of the view
k = (H - TOP) / (LAT1 - LAT0)               # mm per degree of latitude
c = math.cos(math.radians(32))
LONC = -95.0                                # centre meridian
def xy(lat, lon):
    return W / 2 + (lon - LONC) * c * k, TOP + (LAT1 - lat) * k
def inview(ring):
    xs = [xy(la, lo)[0] for lo, la in ring[::5]]; ys = [xy(la, lo)[1] for lo, la in ring[::5]]
    return max(xs) > -5 and min(xs) < W + 5 and max(ys) > TOP - 5 and min(ys) < H + 5
def path(rings):
    d = []
    for ring in rings:
        if len(ring) < 4 or not inview(ring): continue
        pts, last = [], None
        for lo, la in ring:
            p = xy(la, lo)
            if last is None or abs(p[0] - last[0]) + abs(p[1] - last[1]) > 0.25:
                pts.append(p); last = p
        if len(pts) > 2:
            d.append('M' + ' L'.join(f'{x:.2f},{y:.2f}' for x, y in pts) + ' Z')
    return ' '.join(d)
def rings_of(geom):
    if geom['type'] == 'Polygon': return geom['coordinates']
    return [r for poly in geom['coordinates'] for r in poly]

o.append(f'<defs><clipPath id="v"><rect x="0.3" y="{TOP:.2f}" width="{W - 0.6:.2f}" height="{H - TOP - 0.3:.2f}"/></clipPath></defs>')
o.append('<g clip-path="url(#v)">')
countries = json.load(open(os.path.join(GEO, 'ne_10m_admin_0_countries.geojson')))
for f in countries['features']:
    if f['properties']['ADM0_A3'] not in ('USA', 'CAN', 'MEX', 'GTM', 'BLZ', 'HND', 'SLV', 'CUB', 'BHS', 'NIC'): continue
    d = path(rings_of(f['geometry']))
    fill = SAND if f['properties']['ADM0_A3'] != 'MEX' else '#e6dcc6'
    if d: o.append(f'<path d="{d}" fill="{fill}" stroke="{INK}" stroke-width="0.25" fill-rule="evenodd"/>')
lakes = json.load(open(os.path.join(GEO, 'ne_10m_lakes.geojson')))
for f in lakes['features']:
    sr = f['properties'].get('scalerank')
    if sr is None or sr > 2: continue
    d = path(rings_of(f['geometry']))
    if d: o.append(f'<path d="{d}" fill="#fff" stroke="{INK}" stroke-width="0.2"/>')
o.append('</g>')

def label(x, y, s, size, halo=0.9, **kw):
    """Text with a white halo, so lines and coasts behind it do not cut through the letters."""
    n = len(o); text(o, x, y, s, size, **kw)
    o[n] = o[n].replace('<text ', f'<text stroke="#fff" stroke-width="{halo}" paint-order="stroke" ', 1)
def dot(lat, lon, r=1.0, fill=INK):
    x, y = xy(lat, lon); o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r}" fill="{fill}" stroke="#fff" stroke-width="0.35"/>'); return x, y

COL = (19.55, -100.25)                      # the colonies, west of Mexico City
cx, cy = xy(*COL)
towns = [
    ((44.79, -93.60), ['Chaska, Minnesota', 'tagged 6 September 1975', 'found January 1976'], (3.0, -1.4), 'start'),
    ((37.84, -94.35), ['Nevada, Missouri', 'tagged 9 September 1974', 'found January 1975'], (3.0, -1.4), 'start'),
    ((30.27, -98.87), ['Fredericksburg, Texas', 'tagged 8 October 1974', 'found January 1975'], (-2.6, -4.6), 'end'),
]
for (lat, lon), lab, (dx, dy), anc in towns:
    x, y = xy(lat, lon)
    o.append(f'<line x1="{x:.2f}" y1="{y:.2f}" x2="{cx:.2f}" y2="{cy:.2f}" stroke="{RED}" stroke-width="0.5" stroke-dasharray="1.6 0.9"/>')
for (lat, lon), lab, (dx, dy), anc in towns:
    x, y = dot(lat, lon, 1.15, RED)
    label(x + dx, y + dy, lab[0], 2.8, anchor=anc, weight=600)
    label(x + dx, y + dy + 3.2, lab[1], 2.5, anchor=anc, fill=SOFT, italic=True)
    label(x + dx, y + dy + 6.1, lab[2], 2.5, anchor=anc, fill=RED, italic=True)
# Toronto, where the Urquharts worked; Mexico City
tx, ty = dot(43.70, -79.42, 0.8, INK)
label(tx + 1.6, ty + 3.6, 'Toronto', 2.5, italic=True)
mx, my = dot(19.43, -99.13, 0.8, INK)
label(mx + 1.8, my + 1.0, 'Mexico City', 2.5, italic=True)
# the colonies
o.append(f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="2.3" fill="{RED}" stroke="#fff" stroke-width="0.5"/>')
label(cx - 3.2, cy - 2.6, 'THE MOUNTAINS', 2.6, anchor='end', fam=LAB, weight=600, fill=RED, ls=0.15)
label(cx - 3.2, cy + 0.6, 'where the', 2.5, anchor='end', italic=True, fill=RED)
label(cx - 3.2, cy + 3.4, 'colonies winter', 2.5, anchor='end', italic=True, fill=RED)
# sea names, quietly
text(o, xy(25.2, -90.2)[0], xy(25.2, -90.2)[1], 'Gulf of Mexico', 2.5, anchor='middle', italic=True, fill=SOFT)
text(o, W - 4, xy(30.5, -75)[1], 'Atlantic', 2.5, anchor='end', italic=True, fill=SOFT)
text(o, xy(23.0, -114.0)[0], xy(23.0, -114.0)[1], 'Pacific', 2.5, anchor='middle', italic=True, fill=SOFT)
# scale bar: 500 km
sx0, sy0 = 66.0, H - 5.0
km = 500 / 111.2 * c * k
o.append(f'<line x1="{sx0:.2f}" y1="{sy0:.2f}" x2="{sx0 + km:.2f}" y2="{sy0:.2f}" stroke="{INK}" stroke-width="0.45"/>')
for xx in (sx0, sx0 + km):
    o.append(f'<line x1="{xx:.2f}" y1="{sy0 - 1:.2f}" x2="{xx:.2f}" y2="{sy0 + 1:.2f}" stroke="{INK}" stroke-width="0.45"/>')
text(o, sx0 + km + 1.5, sy0 + 0.9, '500 km', 2.4)
# title bar last, over the clip edge
o.append(f'<rect x="0.3" y="0.3" width="{W-0.6:.2f}" height="9" fill="{INK}"/>')
text(o, 4, 6.6, 'THREE TAGGED BUTTERFLIES', 3.4, fam=LAB, weight=600, ls=0.25, fill='#fff')

out = sys.argv[1] if len(sys.argv) > 1 else 'tags_map.svg'
finish(o, out, 'tags_map')

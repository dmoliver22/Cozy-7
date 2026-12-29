"""Issue 007 page 10: the north coast, from the Gulf of Guayaquil to Pacasmayo, with the two currents as the sources
describe them. Carranza (Boletín I, 1891): the cold "río océanico" reaches the latitude of Paita, then turns west; the
warm counter-current runs north to south from the Gulf of Guayaquil, close to the shore; in 1891 it carried caimans and
tree trunks from Tumbes to the beaches of Pacasmayo. Carrillo (Boletín II, 1892, p. 84): palm leaves, bananas and oranges
carried "hasta la latitud de Sechura y Pacasmayo". The arrows are schematic.
Land: geoprep (OSM-derived land, ODbL, split along Natural Earth's borders). Places: GeoNames (CC BY 4.0); Guayaquil:
Natural Earth. Scale about 1:5,500,000.
Run: PYTHONPATH=. python3 -P p10_coast.py out.svg  (render at 48.67 x 156; needs shapely)"""
import json, math, os, sys
from common import INK, RED, SOFT, PALE, SAND, CRUMB, start, text, finish, P
GEO = os.environ.get('GEO', '/tmp/claude-0/s/504754327388/scratchpad/issue007/geo2')
W, H, o = start('48.67x156')
del o[2]
LAT0, LON0 = -4.9, -80.74
K = 1 / 5.5                                   # mm per km
X0, Y0 = W / 2, 72.0
def pr(lat, lon):
    return (X0 + (lon - LON0) * math.cos(math.radians(LAT0)) * 111.32 * K, Y0 - (lat - LAT0) * 110.57 * K)
def jload(p): return json.load(open(p, encoding='utf-8'))
def geom(p):
    d = jload(p); return d['geometry'] if 'geometry' in d else d['features'][0]['geometry']
def polys(g):
    return [g['coordinates']] if g['type'] == 'Polygon' else g['coordinates']
def d_of(g):
    out = []
    for poly in polys(g):
        ring = poly[0]
        if not any(-8.5 < la < -1.5 and -82.5 < lo < -78 for lo, la in ring[::25]): continue
        pts = [pr(la, lo) for lo, la in ring]
        out.append('M' + ' L'.join(f'{a:.2f},{b:.2f}' for a, b in pts) + ' Z')
    return ' '.join(out)
pe, rest = d_of(geom(f'{GEO}/peru_closed.geojson')), d_of(geom(f'{GEO}/rest_closed.geojson'))
o.append(f'<clipPath id="frame"><rect x="0" y="9" width="{W:.2f}" height="{H-9:.2f}"/></clipPath>')
o.append('<defs><marker id="as" viewBox="0 0 6 6" refX="4" refY="3" markerWidth="4" markerHeight="4" orient="auto">'
         f'<path d="M0,0 L6,3 L0,6 Z" fill="{SOFT}"/></marker>'
         '<marker id="ar" viewBox="0 0 6 6" refX="4" refY="3" markerWidth="4" markerHeight="4" orient="auto">'
         f'<path d="M0,0 L6,3 L0,6 Z" fill="{RED}"/></marker></defs>')
o.append('<g clip-path="url(#frame)">')
o.append(f'<path d="{rest}" fill="{CRUMB}" stroke="{SOFT}" stroke-width="0.22"/>')
o.append(f'<path d="{pe}" fill="{SAND}" stroke="{INK}" stroke-width="0.3"/>')
# the currents, drawn at fixed distances off the real coast (projected land buffered in millimetres)
from shapely.geometry import shape, LineString, box
from shapely.ops import transform, unary_union
land = unary_union([shape(geom(f'{GEO}/peru_closed.geojson')), shape(geom(f'{GEO}/rest_closed.geojson'))])
land = land.intersection(box(-83, -9, -78, -1.5))
landm = transform(lambda x, y, z=None: pr(y, x), land).buffer(0)
def offshore(dmm, lat_a, lat_b):
    ring = landm.buffer(dmm, join_style=1).buffer(-0.6 * dmm).buffer(0.6 * dmm)
    ring = max(getattr(ring, 'geoms', [ring]), key=lambda g: g.area).exterior
    ya, yb = pr(lat_a, -80)[1], pr(lat_b, -80)[1]
    pts = [(x, y) for x, y in ring.coords if ya <= y <= yb and x < pr(-80 + 0 * y, -79.3)[0]]
    # keep the westernmost point of each 1 mm band, north to south
    rows = {}
    for x, y in pts:
        k = round(y)
        if k not in rows or x < rows[k][0]: rows[k] = (x, y)
    return [rows[k] for k in sorted(rows)]
def smooth(pts, n=3):
    out = []
    for i in range(len(pts)):
        seg = pts[max(0, i - n): i + n + 1]
        out.append((sum(p[0] for p in seg) / len(seg), sum(p[1] for p in seg) / len(seg)))
    return out
warmp = smooth(offshore(2.6, -3.15, -7.25))
coldp = smooth(offshore(9.0, -5.05, -7.25), 4)
cx, cy = coldp[0]
head = [(47.0 - 1.0 * k, 157.0 - 3.0 * k) for k in range(0, 7)]
cold = smooth(head + list(reversed(coldp))[3:] + [(cx - 2.5, cy - 2.2), (max(cx - 6.0, 2.2), cy - 3.2)], 3)
o.append(f'<polyline points="{P(cold)}" fill="none" stroke="{SOFT}" stroke-width="1.2" stroke-linejoin="round" marker-end="url(#as)"/>')
o.append(f'<polyline points="{P(warmp)}" fill="none" stroke="#fff" stroke-width="1.7" stroke-linejoin="round"/>')
o.append(f'<polyline points="{P(warmp)}" fill="none" stroke="{RED}" stroke-width="0.9" stroke-linejoin="round" stroke-dasharray="2.2,1" marker-end="url(#ar)"/>')
o.append('</g>')
# places
def town(nm, la, lo, side='e', it=False):
    x, y = pr(la, lo)
    o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="0.7" fill="{INK}" stroke="#fff" stroke-width="0.25"/>')
    dx, anc = (1.5, 'start') if side == 'e' else (-1.5, 'end')
    text(o, x + dx, y + 0.9, nm, size=2.4, anchor=anc, italic=it, halo=True)
town('Guayaquil', -2.218, -79.922, 'w', True)
town('Tumbes', -3.55592, -80.44258, 'e')
town('Paita', -5.08917, -81.11444, 'e')
town('Sechura', -5.55694, -80.82222, 'e')
town('Pacasmayo', -7.40056, -79.57139, 'w')
x, y = pr(-3.05, -80.0); text(o, x - 0.5, y, 'Gulf of', size=2.2, italic=True, fill=SOFT, anchor='middle', halo=True)
text(o, x - 0.5, y + 2.6, 'Guayaquil', size=2.2, italic=True, fill=SOFT, anchor='middle', halo=True)
text(o, 47.5, 13.2, 'ECUADOR', size=2.3, fam='Oswald', weight=400, fill=PALE, ls=1.0, anchor='end')
text(o, 46, 70.0, 'PERU', size=2.8, fam='Oswald', weight=500, fill=SOFT, ls=1.2, anchor='end')
# labels for the currents
x, y = 10.5, 117.0; text(o, x, y, 'THE COLD', size=2.4, fam='Oswald', weight=600, fill=SOFT, ls=0.3, anchor='middle')
text(o, x, y + 3.0, 'CURRENT', size=2.4, fam='Oswald', weight=600, fill=SOFT, ls=0.3, anchor='middle')
text(o, x, y + 6.0, 'turns west', size=2.2, italic=True, fill=SOFT, anchor='middle')
text(o, x, y + 8.7, 'at Paita', size=2.2, italic=True, fill=SOFT, anchor='middle')
x, y = 1.0, 34.0; text(o, x, y, 'THE NIÑO', size=2.4, fam='Oswald', weight=600, fill=RED, ls=0.3, anchor='start')
text(o, x, y + 2.8, 'after Christmas', size=2.2, italic=True, fill=RED, anchor='start')
# what it carried
x, y = 36.0, 100.0; text(o, x, y, 'palm and banana', size=2.2, italic=True, fill=INK, anchor='middle', halo=True)
text(o, x, y + 2.7, 'leaves, oranges', size=2.2, italic=True, fill=INK, anchor='middle', halo=True)
text(o, x, y + 5.4, '(Carrillo, 1892)', size=2.0, italic=True, fill=SOFT, anchor='middle', halo=True)
x, y = 1.0, 135.0; text(o, x, y + 3.0, '1891: caimans and tree', size=2.2, italic=True, fill=INK, halo=True)
text(o, x, y + 5.7, 'trunks from Tumbes,', size=2.2, italic=True, fill=INK, halo=True)
text(o, x, y + 8.4, 'washed up at Pacasmayo', size=2.2, italic=True, fill=INK, halo=True)
text(o, x, y + 11.1, '(Carranza)', size=2.0, italic=True, fill=SOFT, halo=True)
# title and scale
text(o, 0, 3.6, 'THE NORTH COAST', size=2.9, fam='Oswald', weight=600, ls=0.4)
text(o, 0, 7.4, 'The two currents, as Lima heard of them', size=2.1, italic=True, fill=SOFT)
sx, sy = 28.0, 153.5
o.append(f'<line x1="{sx}" y1="{sy}" x2="{sx + 50 * K:.2f}" y2="{sy}" stroke="{INK}" stroke-width="0.4"/>')
text(o, sx + 50 * K + 1.2, sy + 0.8, '50 km', size=2.0, fam='Oswald', weight=400)
finish(o, sys.argv[1], 'p10_coast')

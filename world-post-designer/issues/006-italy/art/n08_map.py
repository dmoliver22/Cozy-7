"""Pages 8 and 9: Italy in ink on cream, twelve crowns, and lines from each crown to its words. Coast: Natural Earth 1:10m (public domain). Places: GeoNames (CC BY 4.0).
Only Italy is drawn. Spread in mm, panel x 10-654, y 18-465. python3 -P art/n08_map.py <ne_10m_admin_0_countries.geojson> images poster"""
import sys, json, math
from shapely.geometry import shape
GEO, OUT, POST = sys.argv[1:4]
LAT, LON, X0, Y0 = 34.2, 25.4, 138, 59.5
XY = lambda lat, lon: (X0 + (lon - 6.6) * LON, Y0 + (47.1 - lat) * LAT)
geom = [shape(f['geometry']) for f in json.load(open(GEO))['features'] if f['properties'].get('ADM0_A3') == 'ITA'][0].simplify(.004)
path = ''.join('M' + 'L'.join('%.2f %.2f' % XY(la, lo) for lo, la in r.coords) + 'Z' for p in geom.geoms if p.area > .0004 for r in (p.exterior, *p.interiors))
STOPS = json.load(open(f'{POST}/n08-stops.json'))
def crown(x, y, asleep):
    b = 'M-4.2 3.1L-5 -2.6L-2.3 .2L0 -4.2L2.3 .2L5 -2.6L4.2 3.1Z'; t = f'translate({x:.2f} {y:.2f})' + (' rotate(-66)' if asleep else ''); c = '#B5121B' if asleep else '#faf4e6'
    balls = ''.join(f'<circle cx="{a}" cy="{e}" r="1"/>' for a, e in ((-5, -3), (0, -4.7), (5, -3)))
    return f'<g transform="{t}"><g fill="#141211" stroke="#141211" stroke-width="1.5" stroke-linejoin="round"><path d="{b}"/>{balls}</g><g fill="{c}"><path d="{b}"/>{balls}</g><path d="M-3.6 1.6H3.6" stroke="{'#faf4e6' if asleep else '#B5121B'}" stroke-width=".8"/></g>'
def layer(off):
    s = f'<path d="{path}" fill="#141211" fill-rule="evenodd" stroke="#141211" stroke-width=".25"/>'
    for q in STOPS:
        x, y = XY(q['lat'], q['lon'])
        if abs(q['dx']) + abs(q['dy']) > 1: s += f'<path d="M{x:.2f} {y:.2f}L{x + q["dx"]:.2f} {y + q["dy"]:.2f}" stroke="#141211" stroke-width="1.6"/><path d="M{x:.2f} {y:.2f}L{x + q["dx"]:.2f} {y + q["dy"]:.2f}" stroke="{"#B5121B" if q.get("asleep") else "#faf4e6"}" stroke-width=".7"/><circle cx="{x:.2f}" cy="{y:.2f}" r="1.5" fill="#141211"/><circle cx="{x:.2f}" cy="{y:.2f}" r="1" fill="#faf4e6"/>'
    for q in STOPS:
        x, y = XY(q['lat'], q['lon']); s += crown(x + q['dx'], y + q['dy'], q.get('asleep'))
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{off} 18 322 447" width="322mm" height="447mm"><defs><clipPath id="c"><rect x="{off}" y="18" width="322" height="447"/></clipPath></defs><g clip-path="url(#c)">{s}</g></svg>'
open(f'{OUT}/n08-italy.svg', 'w').write(layer(10)); open(f'{OUT}/n09-italy.svg', 'w').write(layer(332))
for q in STOPS: print(q['n'], q['name'], [round(c, 1) for c in XY(q['lat'], q['lon'])])

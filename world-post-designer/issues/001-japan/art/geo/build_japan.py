"""Coasts and lakes round Japan from Natural Earth 1:10m (public domain), clipped and rounded. python3 -P build_japan.py <folder of I_ne_ken.py> <geojson dir> <out.json>"""
import sys, json
sys.path.insert(0, sys.argv[1])
from I_ne_ken import load
from shapely.geometry import shape, box
from shapely.validation import make_valid
B = box(119, 22, 158, 56); gj, out = sys.argv[2:4]
def polys(g):
    if g.is_empty: return []
    if g.geom_type == 'Polygon': return [g]
    return [p for q in getattr(g, 'geoms', []) for p in polys(q)]
P = [p for r, g in load('ne_10m_land') if g.intersects(B) for p in polys(make_valid(g).intersection(B))]
P += [p for f in json.load(open(gj + '/ne_10m_minor_islands.geojson'))['features'] if shape(f['geometry']).intersects(B) for p in polys(make_valid(shape(f['geometry'])).intersection(B))]
R = lambda r: [[round(x, 4), round(y, 4)] for x, y in r.coords]
lakes = [R(p.exterior) for r, g in load('ne_10m_lakes') if g.intersects(box(128, 30, 146, 46)) for p in polys(g)]
json.dump({'land': [R(p.exterior) for p in P], 'lakes': lakes}, open(out, 'w'), separators=(',', ':')); print(len(P), 'islands', len(lakes), 'lakes')

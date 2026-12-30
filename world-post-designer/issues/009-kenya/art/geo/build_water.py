"""Issue 009: lakes and rivers near Kenya cut out of Natural Earth 1:10m (public domain) into water.geojson.
Run with python3 -P (needs shapely and the loader written for the map research). Args: outfile"""
import sys, json
sys.path.insert(0, '/tmp/claude-0/s/504754327388/scratchpad/issue009/scripts')
from I_ne_ken import load
from shapely.geometry import box, mapping
B = box(30.5, -6.5, 45.5, 7.0); F = []
for nm, kind in (('ne_10m_lakes', 'lake'), ('ne_10m_rivers_lake_centerlines', 'river')):
    for r, g in load(nm):
        if g.intersects(B):
            c = (g.buffer(0) if kind == 'lake' else g).intersection(B)
            if c.is_empty: continue
            n = r.get('name') or r.get('NAME') or ''
            F.append({'type': 'Feature', 'properties': {'kind': kind, 'name': n}, 'geometry': mapping(c)}); print(kind, repr(n), [round(v, 2) for v in c.bounds])
json.dump({'type': 'FeatureCollection', 'features': F}, open(sys.argv[1], 'w'))

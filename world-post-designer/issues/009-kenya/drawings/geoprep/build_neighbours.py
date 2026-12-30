"""Issue 009: the countries round Kenya, cut wide enough for the two-page map (28-49 E, 8 S-8 N), from Natural Earth 1:10m.
Kenya itself comes from kenya.geojson. Run with python3 -P. Args: outfile"""
import sys, json
sys.path.insert(0, '/tmp/claude-0/s/504754327388/scratchpad/issue009/scripts')
from I_ne_ken import load
from shapely.geometry import box, mapping
B = box(28, -8, 49, 8); F = []
for r, g in load('ne_10m_admin_0_countries'):
    if r['ADMIN'] != 'Kenya' and g.intersects(B): F.append({'type': 'Feature', 'properties': {'name': r['ADMIN']}, 'geometry': mapping(g.buffer(0).intersection(B))}); print(r['ADMIN'])
json.dump({'type': 'FeatureCollection', 'features': F}, open(sys.argv[1], 'w'))

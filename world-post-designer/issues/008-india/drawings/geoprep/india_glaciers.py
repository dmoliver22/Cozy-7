"""Issue 008 page 9: Natural Earth 10m glaciated areas (public domain), clipped to 71.5-82 E, 31.5-38 N for the enlargement of
the far north. Args: shp_reader.py ne_10m_glaciated_areas out.geojson   (run with python3 -I)"""
import sys, json, importlib.util
spec = importlib.util.spec_from_file_location('shp', sys.argv[1]); shp = importlib.util.module_from_spec(spec); spec.loader.exec_module(shp)
src, out = sys.argv[2], sys.argv[3]
_, shapes = shp.read_shp(src + '.shp')
feats = []
for s in shapes:
    if not s or s['type'] != 'poly': continue
    x0, y0, x1, y1 = s['bbox']
    if x1 < 71.5 or x0 > 82.0 or y1 < 31.5 or y0 > 38.0: continue
    feats.append({'type': 'Feature', 'properties': {}, 'geometry': {'type': 'MultiLineString', 'coordinates': [[list(p) for p in r] for r in s['parts']]}})
json.dump({'type': 'FeatureCollection', 'features': feats}, open(out, 'w'))
print(len(feats))

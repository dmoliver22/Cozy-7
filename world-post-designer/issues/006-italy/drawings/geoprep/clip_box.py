"""Clip a world land GeoJSON to a lon/lat box with shapely.clip_by_rect (fast; tolerant of invalid input), then repair
the small result. Args: in.geojson out.geojson lon0 lat0 lon1 lat1 [min_area_km2]"""
import json, sys
import shapely
from shapely.geometry import shape, box, mapping, MultiPolygon, Polygon
src, out, lo0, la0, lo1, la1 = sys.argv[1], sys.argv[2], *map(float, sys.argv[3:7])
mina = float(sys.argv[7]) if len(sys.argv) > 7 else 0.0
d = json.load(open(src, encoding='utf-8'))
feats = d['features'] if d.get('type') == 'FeatureCollection' else (d['geometries'] if d.get('type') == 'GeometryCollection' else [d])
B = box(lo0, la0, lo1, la1); keep = []
def parts(g):
    if isinstance(g, Polygon): return [g]
    return [p for q in getattr(g, 'geoms', []) for p in parts(q)]
for f in feats:
    g = shape(f['geometry'] if 'geometry' in f else f)
    for poly in parts(g):
        if not poly.bounds or poly.bounds[2] < lo0 or poly.bounds[0] > lo1 or poly.bounds[3] < la0 or poly.bounds[1] > la1: continue
        c = shapely.clip_by_rect(poly, lo0, la0, lo1, la1)
        if c.is_empty: continue
        if not c.is_valid: c = c.buffer(0)
        for p in parts(c):
            if p.area * 111 * 111 * 0.75 >= mina: keep.append(p)
mp = MultiPolygon(keep)
json.dump({'type': 'Feature', 'geometry': mapping(mp), 'properties': {'source': src.split('/')[-1], 'box': [lo0, la0, lo1, la1]}}, open(out, 'w'))
print(len(keep), 'polygons', sum(len(p.exterior.coords) for p in keep), 'points')

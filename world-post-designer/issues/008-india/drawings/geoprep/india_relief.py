"""Issue 008 pages 8-9: height bands for the map of India from GeoNames (CC BY 4.0). Every named point carries its SRTM3/GTOPO30
height ('dem'). Points from the India and Pakistan extracts are gridded (inverse distance, 10 nearest), smoothed, contoured at the
band edges and clipped to India's outline as India claims it (Natural Earth 5.1.1, India point of view; see V5 §3c). Specks under
0.01 square degrees are dropped. The bands give the shape of the land, not exact heights.
Args: IN.txt PK.txt india_claimed.geojson out.geojson      (run with python3 -P)"""
import json, sys
import numpy as np
from scipy.spatial import cKDTree
from scipy.ndimage import gaussian_filter
from skimage.measure import find_contours
from shapely.geometry import shape, mapping, Polygon
from shapely.ops import unary_union
in_txt, pk_txt, land_f, out = sys.argv[1:5]
pts, h = [], []
for f in (in_txt, pk_txt):
    for l in open(f, encoding='utf-8'):
        r = l.rstrip('\n').split('\t')
        if len(r) < 17 or r[16] in ('', '-9999'): continue
        pts.append((float(r[5]), float(r[4]))); h.append(float(r[16]))
pts, h = np.array(pts), np.array(h)
print('points', len(pts))
d = json.load(open(land_f)); g = d['features'][0]['geometry'] if 'features' in d else d['geometry']
india = shape(g).buffer(0)
x0, y0, x1, y1 = india.bounds
STEP = 0.04
xs = np.arange(x0 - 0.2, x1 + 0.2, STEP); ys = np.arange(y0 - 0.2, y1 + 0.2, STEP)
gx, gy = np.meshgrid(xs, ys)
C = np.cos(np.radians(22))
tree = cKDTree(pts * [C, 1])
dist, idx = tree.query(np.c_[gx.ravel() * C, gy.ravel()], k=10)
w = 1 / np.maximum(dist, 0.006) ** 2
grid = gaussian_filter(((w * h[idx]).sum(1) / w.sum(1)).reshape(gx.shape), 1.3)
def polys(g):
    return list(g.geoms) if hasattr(g, 'geoms') else [g]
def tidy(g, amin=0.01, hmin=0.01):
    keep = []
    for p in polys(g):
        if p.geom_type != 'Polygon' or p.area < amin: continue
        keep.append(Polygon(p.exterior, [r for r in p.interiors if Polygon(r).area >= hmin]))
    return unary_union(keep) if keep else Polygon()
EDGES = [300, 1000, 2000, 4000]
feats = []
pad = np.pad(grid, 1, constant_values=-1000)
for e in EDGES:
    rings = []
    for c in find_contours(pad, e):
        if len(c) < 4: continue
        p = Polygon([(x0 - 0.2 + (j - 1) * STEP, y0 - 0.2 + (i - 1) * STEP) for i, j in c]).buffer(0)
        if p.area > 0: rings.append(p)
    above = None
    for p in sorted(rings, key=lambda p: -p.area):
        above = p if above is None else above.symmetric_difference(p)
    above = tidy((above or Polygon()).buffer(0).intersection(india).simplify(0.01))
    feats.append({'type': 'Feature', 'geometry': mapping(above), 'properties': {'above': e}})
    print(e, 'share', round(above.area / india.area, 3), 'parts', len(polys(above)))
json.dump({'type': 'FeatureCollection', 'features': feats}, open(out, 'w'))
for nm, lon, lat in (('Delhi', 77.21, 28.65), ('Leh', 77.58, 34.16), ('Gilgit', 74.31, 35.92), ('Aksai Chin', 79.5, 35.2),
                     ('Bangalore', 77.59, 12.97), ('Shimla', 77.17, 31.10), ('Ooty', 76.70, 11.41), ('Kolkata', 88.36, 22.57)):
    i, j = int(round((lat - (y0 - 0.2)) / STEP)), int(round((lon - (x0 - 0.2)) / STEP))
    print(nm, int(grid[i, j]))

"""Height bands for the Peru map from GeoNames (CC BY 4.0): every named point carries its SRTM3/GTOPO30 height ('dem').
Grid the points (inverse-distance, 10 nearest), smooth, contour at the band edges, clip to Peru's land.
Args: PE.txt peru_land.geojson out.geojson"""
import json, sys
import numpy as np
from scipy.spatial import cKDTree
from scipy.ndimage import gaussian_filter
from skimage.measure import find_contours
from shapely.geometry import shape, mapping, Polygon
from shapely.ops import unary_union
pe_txt, land_f, out = sys.argv[1:4]
pts, h = [], []
for l in open(pe_txt, encoding='utf-8'):
    r = l.rstrip('\n').split('\t')
    if r[16] in ('', '-9999'): continue
    pts.append((float(r[5]), float(r[4]))); h.append(float(r[16]))
pts, h = np.array(pts), np.array(h)
peru = shape(json.load(open(land_f))['geometry'])
x0, y0, x1, y1 = peru.bounds
STEP = 0.02
xs = np.arange(x0 - 0.1, x1 + 0.1, STEP); ys = np.arange(y0 - 0.1, y1 + 0.1, STEP)
gx, gy = np.meshgrid(xs, ys)
tree = cKDTree(pts * [np.cos(np.radians(9.5)), 1])
q = np.c_[gx.ravel() * np.cos(np.radians(9.5)), gy.ravel()]
dist, idx = tree.query(q, k=10)
w = 1 / np.maximum(dist, 0.004) ** 2
grid = (w * h[idx]).sum(1) / w.sum(1)
grid = gaussian_filter(grid.reshape(gx.shape), 1.2)
EDGES = [500, 1500, 3000, 4500]
feats = []
pad = np.pad(grid, 1, constant_values=-1000)
for e in EDGES:
    polys = []
    for c in find_contours(pad, e):
        if len(c) < 4: continue
        ring = [(x0 - 0.1 + (j - 1) * STEP, y0 - 0.1 + (i - 1) * STEP) for i, j in c]
        p = Polygon(ring).buffer(0)
        if p.area > 0: polys.append(p)
    # find_contours rings enclose either highs or lows: keep what is above e by the even-odd rule
    above = None
    for p in sorted(polys, key=lambda p: -p.area):
        above = p if above is None else above.symmetric_difference(p)
    above = (above or Polygon()).buffer(0).intersection(peru).simplify(0.004)
    feats.append({'type': 'Feature', 'geometry': mapping(above), 'properties': {'above': e}})
    print(e, 'area share', round(above.area / peru.area, 3))
json.dump({'type': 'FeatureCollection', 'features': feats}, open(out, 'w'))
for name, lon, lat in (('Lima', -77.03, -12.05), ('Cusco', -71.97, -13.53), ('Puno', -70.02, -15.84), ('Iquitos', -73.25, -3.75), ('Arequipa', -71.54, -16.40), ('Huaraz', -77.53, -9.53)):
    i, j = int(round((lat - (y0 - 0.1)) / STEP)), int(round((lon - (x0 - 0.1)) / STEP))
    print(name, int(grid[i, j]))

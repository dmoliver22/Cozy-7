"""Issue 007 pages 8-9: tidy the map layers and compute the cross-section.
- Peru's land with river channels under ~2 km closed (the rivers are drawn as lines from Natural Earth instead).
- The height bands from peru_relief.py without specks: parts and holes smaller than 0.004 square degrees dropped.
- The section: heights along the Central Highway and railway from Callao over the Ticlio pass to La Oroya, then on through
  Tarma and La Merced to the Ucayali at Atalaya. Each point is the inverse-distance mean (power 2, 12 nearest) of GeoNames
  heights ('dem', SRTM3/GTOPO30, CC BY 4.0), then smoothed over 3 km along the line.
Args: PE.txt geo_dir out_dir      (run with python3 -P; reads the geojson written by peru_land.py and peru_relief.py)"""
import json, math, sys
import numpy as np
from scipy.spatial import cKDTree
from shapely.geometry import shape, mapping, Polygon, MultiPolygon
from shapely.ops import unary_union
pe_txt, geo, out = sys.argv[1:4]
def load(p):
    d = json.load(open(p, encoding='utf-8'))
    return d
def polys(g):
    return list(g.geoms) if hasattr(g, 'geoms') else [g]
def tidy(g, amin=0.004, hmin=0.004):
    keep = []
    for p in polys(g):
        if p.geom_type != 'Polygon' or p.area < amin: continue
        keep.append(Polygon(p.exterior, [r for r in p.interiors if Polygon(r).area >= hmin]))
    return unary_union(keep) if keep else Polygon()

peru = shape(load(f'{geo}/peru_land.geojson')['geometry'])
closed = peru.buffer(0.012).buffer(-0.012).buffer(0)
closed = tidy(closed, 0.0005, 0.02)          # keep the lakes' holes big enough to matter (Titicaca is drawn from Natural Earth)
json.dump({'type': 'Feature', 'geometry': mapping(closed), 'properties': {}}, open(f'{out}/peru_closed.geojson', 'w'))
rest = shape(load(f'{geo}/rest_land.geojson')['geometry'])
rest_c = tidy(rest.buffer(0.012).buffer(-0.012).buffer(0), 0.0005, 0.02)
json.dump({'type': 'Feature', 'geometry': mapping(rest_c), 'properties': {}}, open(f'{out}/rest_closed.geojson', 'w'))
rel = load(f'{geo}/relief.geojson')['features']
feats = []
for f in rel:
    g = tidy(shape(f['geometry']).buffer(0)).intersection(closed).simplify(0.003)
    g = tidy(g, 0.004, 0.004)
    feats.append({'type': 'Feature', 'geometry': mapping(g), 'properties': f['properties']})
    print('band', f['properties']['above'], 'parts', len(polys(g)), 'share of land', round(g.area / closed.area, 3))
json.dump({'type': 'FeatureCollection', 'features': feats}, open(f'{out}/relief_clean.geojson', 'w'))

# ---- the section
pts, h = [], []
for l in open(pe_txt, encoding='utf-8'):
    r = l.rstrip('\n').split('\t')
    if r[16] in ('', '-9999'): continue
    pts.append((float(r[5]), float(r[4]))); h.append(float(r[16]))
pts, h = np.array(pts), np.array(h)
C = math.cos(math.radians(11.5))
tree = cKDTree(pts * [C, 1])
WAY = [('Callao', -12.05162, -77.13452), ('Lima', -12.04318, -77.02824), ('Chosica', -11.94306, -76.70944),
       ('Matucana', -11.85, -76.4), ('Ticlio', -11.6, -76.20111), ('La Oroya', -11.51893, -75.89935),
       ('Tarma', -11.41899, -75.68992), ('La Merced', -11.06146, -75.33505), ('Puerto Bermúdez', -10.29809, -74.93496),
       ('Atalaya', -10.73067, -73.75867)]
def km(a, b):
    return math.hypot((b[2] - a[2]) * 111.32 * math.cos(math.radians((a[1] + b[1]) / 2)), (b[1] - a[1]) * 110.57)
samples, marks, d0 = [], [], 0.0
for i in range(len(WAY) - 1):
    a, b = WAY[i], WAY[i + 1]; L = km(a, b)
    marks.append((a[0], round(d0, 1)))
    n = max(1, int(L))
    for k in range(n):
        t = k / n
        samples.append((d0 + t * L, a[1] + t * (b[1] - a[1]), a[2] + t * (b[2] - a[2])))
    d0 += L
marks.append((WAY[-1][0], round(d0, 1))); samples.append((d0, WAY[-1][1], WAY[-1][2]))
q = np.array([[lo * C, la] for _, la, lo in samples])
dist, idx = tree.query(q, k=12)
w = 1 / np.maximum(dist, 0.003) ** 2
z = (w * h[idx]).sum(1) / w.sum(1)
zs = np.convolve(np.pad(z, 1, mode='edge'), np.ones(3) / 3, mode='valid')
zs[0] = 5.0                                   # Callao, on the shore (GeoNames: 5 m)
prof = [(round(s[0], 2), round(float(v))) for s, v in zip(samples, zs)]
json.dump({'profile': prof, 'marks': marks, 'way': WAY}, open(f'{out}/section.json', 'w'), ensure_ascii=False)
print('length km', round(d0), 'max', max(v for _, v in prof), 'at', [d for d, v in prof if v == max(v for _, v in prof)][:1])
for nm, d in marks:
    print(nm, d, min(prof, key=lambda p: abs(p[0] - d))[1])

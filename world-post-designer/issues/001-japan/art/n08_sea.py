"""The sea round Japan as raked gravel: lines that follow the coast, wider apart as they go out. Slow part, so it is saved: python3 -P n08_sea.py -> geo/sea.json"""
import json, math, os
from multiprocessing import Pool
from shapely.geometry import Polygon, box
from shapely.ops import unary_union
from n08_proj import pr, W, H, HERE
D = json.load(open(HERE + '/geo/japan.json')); FR = box(-24, -24, W + 24, H + 24); L = []
for c in D['land']:
    q = Polygon([pr(la, lo) for lo, la in c]).buffer(0)
    if q.intersects(FR) and q.area > .5: L.append(q.intersection(FR).simplify(.09))
land = unary_union(L); far = land.simplify(.3); lakes = [Polygon([pr(la, lo) for lo, la in c]).buffer(0).simplify(.08) for c in D['lakes']]
def d(g):
    out = []
    for p in ([g] if g.geom_type == 'Polygon' else [q for q in g.geoms if q.geom_type == 'Polygon']):
        for r in [p.exterior, *p.interiors]: out.append('M' + 'L'.join(f'{x:.2f},{y:.2f}' for x, y in r.coords[:-1]) + 'Z')
    return ''.join(out)
dist = [1.5]; step = 1.5
while len(dist) < 24: step *= 1.075; dist.append(dist[-1] + step)
def one(k): return d((land if k < 3 else far).buffer(dist[k], quad_segs=6 if k < 3 else 14).intersection(FR).simplify(.06))
if __name__ == '__main__':
    with Pool(4) as p: rings = p.map(one, range(len(dist)), chunksize=1)
    json.dump({'land': d(land), 'lakes': [d(q) for q in lakes], 'rings': rings}, open(HERE + '/geo/sea.json', 'w')); print(len(rings), 'lines, last', round(dist[-1]), 'mm out')

"""Land, rivers and lakes for the map of China without borders, from Natural Earth 1:10m (public domain). python3 -P art/geo/build_asia.py art/geo/asia.json"""
import sys, json
sys.path.insert(0, '/tmp/claude-0/s/504754327388/scratchpad/issue009/scripts')
from I_ne_ken import load
from shapely.geometry import box, mapping
FR = box(50, 8, 165, 66)
def parts(g, k): return [p for p in (g.geoms if hasattr(g, 'geoms') else [g]) if p.geom_type == k]
land = []
for r, g in load('ne_10m_land'):
    if g.intersects(FR):
        for p in parts(g.buffer(0).intersection(FR), 'Polygon'):
            if p.area > .012: land.append([[round(x, 3), round(y, 3)] for x, y in p.simplify(.012).exterior.coords])
riv = []
for r, g in load('ne_10m_rivers_lake_centerlines'):
    if g is not None and g.intersects(FR) and r.get('scalerank', 9) <= 6:
        for p in parts(g.intersection(FR), 'LineString'): riv.append({'n': r.get('name') or '', 'en': r.get('name_en') or '', 'r': r['scalerank'], 'c': [[round(x, 3), round(y, 3)] for x, y in p.simplify(.01).coords]})
lake = []
for r, g in load('ne_10m_lakes'):
    if g.intersects(FR) and r.get('scalerank', 9) <= 4:
        for p in parts(g.buffer(0), 'Polygon'): lake.append({'n': r.get('name') or '', 'c': [[round(x, 3), round(y, 3)] for x, y in p.simplify(.01).exterior.coords]})
json.dump({'land': land, 'rivers': riv, 'lakes': lake}, open(sys.argv[1], 'w'), separators=(',', ':'), ensure_ascii=False)
print(len(land), len(riv), len(lake)); print(sorted({(x['n'], x['r']) for x in riv if 73 < x['c'][0][0] < 125 and 20 < x['c'][0][1] < 54})); print(sorted({x['n'] for x in lake}))

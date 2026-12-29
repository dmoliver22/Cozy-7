"""Split the 250 m land (OSM-derived) into Italy and the rest, using Natural Earth 1:10m borders for the land borders.
Italy = land within 0.06 deg of NE Italy, minus NE's neighbours (France, Switzerland, Austria, Slovenia, San Marino,
Vatican, Croatia, Tunisia, Malta, Monaco). Also writes the 20 regions clipped to Italy's land.
Args: land.geojson ne_admin0.geojson ne_admin1.geojson outdir"""
import json, sys
from shapely.geometry import shape, mapping
from shapely.ops import unary_union
land_f, ne0, ne1, out = sys.argv[1:5]
land = shape(json.load(open(land_f))['geometry']).buffer(0)
A0 = json.load(open(ne0, encoding='utf-8'))['features']
def country(name): return unary_union([shape(f['geometry']) for f in A0 if f['properties']['ADMIN'] == name]).buffer(0)
it = country('Italy')
nb = unary_union([country(n) for n in ('France', 'Switzerland', 'Austria', 'Slovenia', 'San Marino', 'Vatican',
                                        'Croatia', 'Tunisia', 'Malta', 'Monaco')])
italy = land.intersection(it.buffer(0.06)).difference(nb).buffer(0)
rest = land.difference(italy).buffer(0)
sm, va = country('San Marino'), country('Vatican')
json.dump({'type': 'Feature', 'geometry': mapping(italy), 'properties': {}}, open(f'{out}/italy_land.geojson', 'w'))
json.dump({'type': 'Feature', 'geometry': mapping(rest), 'properties': {}}, open(f'{out}/rest_land.geojson', 'w'))
json.dump({'type': 'FeatureCollection', 'features': [{'type': 'Feature', 'geometry': mapping(g), 'properties': {'name': n}}
           for n, g in (('San Marino', sm), ('Vatican', va))]}, open(f'{out}/enclaves.geojson', 'w'))
A1 = json.load(open(ne1, encoding='utf-8'))['features']
regs = {}
for f in A1:
    p = f['properties']
    if p.get('admin') != 'Italy': continue
    r = p.get('region') or p.get('name')
    regs.setdefault(r, []).append(shape(f['geometry']).buffer(0))
feats = []
for r, gs in regs.items():
    g = unary_union(gs).buffer(0)
    feats.append({'type': 'Feature', 'geometry': mapping(g), 'properties': {'region': r}})
json.dump({'type': 'FeatureCollection', 'features': feats}, open(f'{out}/regions.geojson', 'w'))
print('italy area deg2', round(italy.area, 3), 'rest', round(rest.area, 3), 'regions', len(feats), sorted(regs))

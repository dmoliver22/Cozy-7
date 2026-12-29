"""Clip the 250 m land (OSM-derived, geo-maps, ODbL data) to a box round Peru, split Peru from its neighbours using
Natural Earth 1:10m borders, and write Peru's 25 regions (Natural Earth admin-1) clipped to Peru's land.
Args: map.geo.json ne_admin0.geojson ne_admin1.geojson outdir"""
import json, sys
from shapely.geometry import shape, mapping, box
from shapely.ops import unary_union, clip_by_rect
land_f, ne0, ne1, out = sys.argv[1:5]
BOX = box(-84.0, -20.5, -66.0, 2.5)
d = json.load(open(land_f, encoding='utf-8'))
geoms = [{'geometry': g} for g in d['geometries']] if 'geometries' in d else (d['features'] if 'features' in d else [d])
parts = []
from shapely.geometry import Polygon
for f in geoms:
    gj = f['geometry']
    polys = gj['coordinates'] if gj['type'] == 'MultiPolygon' else [gj['coordinates']]
    for pc in polys:
        xs = [c[0] for c in pc[0]]; ys = [c[1] for c in pc[0]]
        if max(xs) < -84 or min(xs) > -66 or max(ys) < -20.5 or min(ys) > 2.5: continue
        g = clip_by_rect(Polygon(pc[0], pc[1:]), -84.0, -20.5, -66.0, 2.5)
        if not g.is_empty: parts.append(g if g.is_valid else g.buffer(0))
land = unary_union(parts).buffer(0)
A0 = json.load(open(ne0, encoding='utf-8'))['features']
def country(name): return clip_by_rect(unary_union([shape(f['geometry']) for f in A0 if f['properties']['ADMIN'] == name]).buffer(0), -84.0, -20.5, -66.0, 2.5)
pe = country('Peru')
nbn = ('Ecuador', 'Colombia', 'Brazil', 'Bolivia', 'Chile')
nb = unary_union([country(n) for n in nbn])
peru = land.intersection(pe.buffer(0.05)).difference(nb).buffer(0)
rest = land.difference(peru).buffer(0)
json.dump({'type': 'Feature', 'geometry': mapping(peru), 'properties': {}}, open(f'{out}/peru_land.geojson', 'w'))
json.dump({'type': 'Feature', 'geometry': mapping(rest), 'properties': {}}, open(f'{out}/rest_land.geojson', 'w'))
json.dump({'type': 'FeatureCollection', 'features': [{'type': 'Feature', 'geometry': mapping(country(n).intersection(BOX)), 'properties': {'name': n}} for n in nbn]},
          open(f'{out}/neighbours.geojson', 'w'))
A1 = json.load(open(ne1, encoding='utf-8'))['features']
feats = []
for f in A1:
    p = f['properties']
    if p.get('admin') != 'Peru': continue
    g = shape(f['geometry']).buffer(0).intersection(peru.buffer(0.02))
    feats.append({'type': 'Feature', 'geometry': mapping(g), 'properties': {'name': p.get('name'), 'region': p.get('region'), 'type': p.get('type_en')}})
json.dump({'type': 'FeatureCollection', 'features': feats}, open(f'{out}/regions.geojson', 'w'))
print('peru area deg2', round(peru.area, 2), 'bounds', [round(v, 2) for v in peru.bounds], 'regions', len(feats), sorted(x['properties']['name'] for x in feats))

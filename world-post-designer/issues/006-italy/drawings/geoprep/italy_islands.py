"""Add to Italy's land the small islands the Natural Earth border split missed (Capri and others): every polygon of the
spread's land whose centre lies within 0.2 deg of Natural Earth's Italy and not within 0.05 deg of a neighbour.
Args: spread_land.geojson italy_land.geojson ne_admin0.geojson out.geojson"""
import json, sys
from shapely.geometry import shape, mapping, MultiPolygon
from shapely.ops import unary_union
sp, it, ne0, out = sys.argv[1:5]
land = shape(json.load(open(sp))['geometry']); italy = shape(json.load(open(it))['geometry'])
A0 = json.load(open(ne0, encoding='utf-8'))['features']
def country(n): return unary_union([shape(f['geometry']) for f in A0 if f['properties']['ADMIN'] == n]).buffer(0)
ne_it = country('Italy').simplify(0.01).buffer(0.2)
nb = unary_union([country(n) for n in ('France', 'Switzerland', 'Austria', 'Slovenia', 'Croatia', 'Tunisia', 'Malta', 'Monaco',
                                        'Montenegro', 'Albania', 'Greece', 'Algeria', 'Libya', 'Spain')]).simplify(0.01).buffer(0.05)
from shapely.prepared import prep
IT, NEI, NB = prep(italy), prep(ne_it), prep(nb)
add = []
for p in land.geoms:
    c = p.representative_point()
    if NEI.contains(c) and not NB.contains(c) and not IT.intersects(p):
        add.append(p)
print(len(add), 'islands added:', sorted((round(p.centroid.y, 2), round(p.centroid.x, 2), round(p.area * 111 * 85, 1)) for p in add if p.area * 111 * 85 > 3))
g = unary_union([italy] + add)
json.dump({'type': 'Feature', 'geometry': mapping(g), 'properties': {}}, open(out, 'w'))

"""The 1946 referendum constituencies (collegi), built from today's provinces (Natural Earth 1:10m admin-1, public domain).
Each province of today is put in the 1946 constituency its territory belonged to (provinces made since 1946 go with the
province they came from: Biella and Verbano-Cusio-Ossola with Vercelli and Novara, Lodi and Monza with Milan, Lecco with
Como, Pordenone with Udine, Rimini with Forli, Prato with Florence, Fermo with Ascoli Piceno, Isernia with Campobasso,
Barletta-Andria-Trani with Bari and Foggia, Crotone and Vibo Valentia with Catanzaro, the new Sardinian provinces with the
three old ones). Edges are therefore approximate. Bolzano is kept apart: the decree that called the vote (16 March 1946,
n. 99) left it out, with Venezia Giulia (Trieste, Gorizia).
The coast comes from the issue's detailed land outline (OpenStreetMap, ODbL): each constituency is grown by 3 km, cut back
where it meets another, and clipped to the land.
Run with python3 -P (needs shapely): collegi_1946.py NE_ADMIN1 ITALY_LAND OUT"""
import sys, json
from shapely.geometry import shape, mapping, Polygon
from shapely.ops import unary_union

ne, land_p, out = sys.argv[1:4]
C = {
    'I': ['Turin', 'Novara', 'Vercelli', 'Biella', 'Verbano-Cusio-Ossola'],
    'II': ['Cuneo', 'Alessandria', 'Asti'],
    'III': ['Genova', 'Imperia', 'La Spezia', 'Savona'],
    'IV': ['Milano', 'Pavia', 'Lodi', 'Monza e Brianza'],
    'V': ['Como', 'Sondrio', 'Varese', 'Lecco'],
    'VI': ['Brescia', 'Bergamo'],
    'VII': ['Mantova', 'Cremona'],
    'VIII': ['Trento'],
    'IX': ['Verona', 'Padova', 'Vicenza', 'Rovigo'],
    'X': ['Venezia', 'Treviso'],
    'XI': ['Udine', 'Belluno', 'Pordenone'],
    'XIII': ['Bologna', 'Ferrara', 'Ravenna', 'Forlì-Cesena', 'Rimini'],
    'XIV': ['Parma', 'Modena', 'Piacenza', 'Reggio Emilia'],
    'XV': ['Firenze', 'Pistoia', 'Prato'],
    'XVI': ['Pisa', 'Livorno', 'Lucca', 'Massa-Carrara'],
    'XVII': ['Siena', 'Arezzo', 'Grosseto'],
    'XVIII': ['Ancona', 'Pesaro e Urbino', 'Macerata', 'Ascoli Piceno', 'Fermo'],
    'XIX': ['Perugia', 'Terni', 'Rieti'],
    'XX': ['Roma', 'Viterbo', 'Latina', 'Frosinone'],
    'XXI': ["L'Aquila", 'Pescara', 'Chieti', 'Teramo'],
    'XXII': ['Benevento', 'Campobasso', 'Isernia'],
    'XXIII': ['Napoli', 'Caserta'],
    'XXIV': ['Salerno', 'Avellino'],
    'XXV': ['Bari', 'Foggia', 'Barletta-Andria Trani'],
    'XXVI': ['Lecce', 'Brindisi', 'Taranto'],
    'XXVII': ['Potenza', 'Matera'],
    'XXVIII': ['Catanzaro', 'Cosenza', 'Reggio Calabria', 'Crotene', 'Vibo Valentia'],
    'XXIX': ['Catania', 'Messina', 'Siracusa', 'Ragusa', 'Enna'],
    'XXX': ['Palermo', 'Trapani', 'Agrigento', 'Caltanissetta'],
    'XXXI': ['Cagliari', 'Sassari', 'Nuoro', 'Carbonia-Iglesias', 'Medio Campidano', 'Ogliastra', 'Olbia-Tempio', 'Oristrano'],
    'XXXII': ['Aoste'],
    'BZ': ['Bozen'],
    'XII': ['Trieste', 'Gorizia'],
}
prov = {f['properties']['name']: shape(f['geometry']) for f in json.load(open(ne, encoding='utf-8'))['features']
        if f['properties'].get('admin') == 'Italy'}
used = [p for v in C.values() for p in v]
missing = sorted(set(prov) - set(used)); unknown = sorted(set(used) - set(prov))
assert not missing and not unknown, (missing, unknown)
d = json.load(open(land_p, encoding='utf-8'))
land = shape(d['geometry'] if 'geometry' in d else d['features'][0]['geometry']).buffer(0)
base = {k: unary_union([prov[p].buffer(0) for p in v]).buffer(0) for k, v in C.items()}
G = 0.03                                   # about 3 km in degrees, enough to reach the detailed coast
feats = []
for k, g in base.items():
    others = unary_union([h for j, h in base.items() if j != k])
    piece = g.buffer(G).difference(others).intersection(land).buffer(0)
    # keep only the big lakes as holes (Garda, Maggiore, Como, Trasimeno ...); the land outline's small holes are dropped
    parts = list(piece.geoms) if piece.geom_type == 'MultiPolygon' else [piece]
    piece = unary_union([Polygon(q.exterior, [r for r in q.interiors if Polygon(r).area > 0.010]) for q in parts if q.area > 0.0004])
    feats.append({'type': 'Feature', 'properties': {'collegio': k}, 'geometry': mapping(piece.simplify(0.003, preserve_topology=True))})
json.dump({'type': 'FeatureCollection', 'features': feats}, open(out, 'w'))
print(len(feats), 'constituencies written')

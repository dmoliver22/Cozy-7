"""Pages 8 and 9: Iceland from space in snow (NASA Aqua/MODIS, 28 January 2004, no copyright), the sea laid in as ink, the ring road drawn on it in red with the gap of 1974.
Coast used only to cut the sea out: Natural Earth 1:10m (public domain). The road is drawn in outline from its known places. Spread in mm; the panel is x 10-654, y 18-465.
python3 -P art/n08_map.py <gibs jpg> <ne_10m_admin_0_countries.geojson> images poster"""
import sys, json, math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from shapely.geometry import shape, LineString
Image.MAX_IMAGE_PIXELS = None
SRC, GEO, OUT, POST = sys.argv[1:5]
DPI = 200; K = DPI / 25.4; W, H = 644, 447                               # picture in mm, origin at (10,18)
LAT, LON = 84.5, 84.5 * math.cos(math.radians(65))                       # mm for a degree
XY = lambda lat, lon: (332 + (lon + 19.02) * LON, 121 + (66.56 - lat) * LAT)
im = Image.open(SRC).convert('RGB'); w, h = im.size
pw, ph = round(W * K), round(H * K)
def inv(X, Y):                                                          # page mm to picture px
    lon = (X - 332) / LON - 19.02; lat = 66.56 - (Y - 121) / LAT; return (lon + 25.5) / 13 * w, (67.2 - lat) / 4.4 * h
x0, y0 = inv(10, 18); x1, y1 = inv(10 + W, 18 + H)
im = im.transform((pw, ph), Image.EXTENT, (x0, y0, x1, y1), Image.BICUBIC, fillcolor=(20, 18, 17))
g = np.asarray(im.convert('L')).astype(float) / 255
b = np.asarray(im.convert('L').filter(ImageFilter.GaussianBlur(9))).astype(float) / 255
g = np.clip(g + .75 * (g - b), 0, 1)                                     # bring the relief of the snow forward
lo, hi = .30, .97; t = np.clip((g - lo) / (hi - lo), 0, 1) ** 1.35
geom = [shape(f['geometry']) for f in json.load(open(GEO))['features'] if f['properties'].get('ADM0_A3') == 'ISL'][0]
m = Image.new('L', (pw, ph), 0); dr = ImageDraw.Draw(m)
for p in getattr(geom, 'geoms', [geom]):
    q = p.buffer(.012); dr.polygon([((XY(la, lo_)[0] - 10) * K, (XY(la, lo_)[1] - 18) * K) for lo_, la in q.exterior.coords], fill=255)
mask = np.asarray(m.filter(ImageFilter.GaussianBlur(4))).astype(float) / 255
mask *= np.clip((g - .16) / .16, 0, 1) * .92 + .08                      # the fjords the coastline is too coarse for stay sea
INK, CREAM, WH = np.array([20, 18, 17.]), np.array([196, 188, 172.]), np.array([255, 255, 255.])
MID = np.array([92, 87, 80.])
def ramp(v):
    v = v[..., None]; return np.where(v < .33, MID + (CREAM - MID) * v / .33, CREAM + (WH - CREAM) * (v - .33) / .67)
land = ramp(t); a = np.clip(mask, 0, 1)[..., None]; out = INK * (1 - a) + land * a
full = Image.fromarray(np.clip(out, 0, 255).astype('uint8'))
cut = round(322 * K); full.crop((0, 0, cut, ph)).save(f'{OUT}/n08-left.jpg', quality=90, dpi=(DPI, DPI)); full.crop((cut, 0, pw, ph)).save(f'{OUT}/n09-right.jpg', quality=90, dpi=(DPI, DPI))
# ---------- the road
ROAD = [(63.970, -17.60), (63.86, -17.76), (63.80, -17.98), (63.785, -18.08), (63.70, -18.28), (63.645, -18.50), (63.56, -18.72), (63.47, -18.78), (63.42, -19.00), (63.46, -19.20), (63.525, -19.50), (63.55, -19.80), (63.64, -19.98), (63.75, -20.23), (63.835, -20.40), (63.90, -20.80), (63.935, -21.00), (63.995, -21.18), (64.05, -21.40), (64.11, -21.75), (64.135, -21.86),
        (64.19, -21.72), (64.28, -21.82), (64.335, -21.72), (64.36, -21.50), (64.385, -21.37), (64.40, -21.62), (64.46, -21.80), (64.58, -21.72), (64.70, -21.62), (64.77, -21.52), (64.87, -21.28), (65.02, -21.08), (65.15, -21.07), (65.23, -20.98), (65.33, -20.90), (65.42, -20.72), (65.45, -20.52), (65.55, -20.40), (65.655, -20.28), (65.60, -20.08), (65.52, -19.85), (65.53, -19.62), (65.55, -19.45), (65.45, -19.28), (65.46, -18.95), (65.50, -18.65), (65.61, -18.45), (65.74, -18.25), (65.685, -18.09), (65.77, -17.98), (65.72, -17.72), (65.685, -17.54), (65.70, -17.30), (65.62, -17.10), (65.645, -16.85), (65.63, -16.50), (65.64, -16.12), (65.50, -16.02), (65.374, -15.88), (65.33, -15.45), (65.30, -15.10), (65.42, -14.85), (65.265, -14.40), (65.10, -14.52), (64.95, -14.60), (64.83, -14.42), (64.79, -14.02), (64.70, -14.10), (64.775, -14.45), (64.655, -14.29), (64.57, -14.52), (64.45, -14.50), (64.40, -14.60), (64.38, -14.80), (64.30, -15.05), (64.27, -15.50), (64.22, -15.75), (64.10, -16.02), (64.045, -16.18), (63.98, -16.43), (63.885, -16.62), (63.95, -16.88), (64.010, -16.99)]
def smooth(p, n=3):
    for _ in range(n): p = [p[0]] + [q for a, b in zip(p, p[1:]) for q in ((a[0] * .75 + b[0] * .25, a[1] * .75 + b[1] * .25), (a[0] * .25 + b[0] * .75, a[1] * .25 + b[1] * .75))] + [p[-1]]
    return p
R = smooth([XY(*q) for q in ROAD], 3); S = {'nups': XY(*ROAD[0]), 'skaf': XY(*ROAD[-1])}
STOPS = [('Drífandi', 63.562, -19.70), ('Heimaey', 63.435, -20.28), ('Brattholt', 64.31, -20.17), ('Saurbær', 64.40, -21.60), ('Borgarfjörður', 64.545, -22.00), ('Bægisá', 65.655, -18.40), ('Urðir', 65.867, -18.70), ('Möðrudalur', 65.367, -15.883), ('Djúpivogur', 64.656, -14.285)]
TOWNS = {'Reykjavík': (64.147, -21.94), 'Akureyri': (65.684, -18.09), 'Egilsstaðir': (65.265, -14.40), 'Grímsey': (66.545, -18.00)}
P = [XY(la, lo_) for _, la, lo_ in STOPS]
MOVE = {1: (1.5, -10), 2: (-11, -3), 3: (0, -8), 4: (-14.5, 2.5), 5: (-3, -7), 6: (-3, 13), 7: (6, -6.5), 8: (6.5, -8), 9: (7, 5)}
RAD = 4.3
def layer(off):
    pts = 'M' + 'L'.join('%.2f %.2f' % (x - off, y - 18) for x, y in R); s = f'<path d="{pts}" fill="none" stroke="#ffffff" stroke-width="3.6" stroke-linejoin="round"/><path d="{pts}" fill="none" stroke="#B5121B" stroke-width="2.2" stroke-linejoin="round"/>'
    (ax, ay), (bx, by) = S['nups'], S['skaf']; s += ''.join(f'<path d="M{ax-off:.2f} {ay-18:.2f}L{bx-off:.2f} {by-18:.2f}" stroke="{c}" stroke-width="{w_}" stroke-dasharray="2.6 1.9" stroke-dashoffset="-3.4"/>' for c, w_ in (('#141211', 1.5),))   # the thirty kilometres without a road
    for x, y in S.values(): s += f'<circle cx="{x-off:.2f}" cy="{y-18:.2f}" r="2.9" fill="#ffffff"/><circle cx="{x-off:.2f}" cy="{y-18:.2f}" r="2.1" fill="#B5121B"/>'
    for x, y in [XY(*q) for q in TOWNS.values()]: s += f'<circle cx="{x-off:.2f}" cy="{y-18:.2f}" r="2.3" fill="#ffffff"/><circle cx="{x-off:.2f}" cy="{y-18:.2f}" r="1.5" fill="#141211"/>'
    for i, (x, y) in enumerate(P, 1):
        dx, dy = MOVE.get(i, (0, 0)); s += f'<path d="M{x-off:.2f} {y-18:.2f}L{x+dx-off:.2f} {y+dy-18:.2f}" stroke="#ffffff" stroke-width="2"/><path d="M{x-off:.2f} {y-18:.2f}L{x+dx-off:.2f} {y+dy-18:.2f}" stroke="#141211" stroke-width="1"/><circle cx="{x-off:.2f}" cy="{y-18:.2f}" r="1.9" fill="#ffffff"/><circle cx="{x-off:.2f}" cy="{y-18:.2f}" r="1.25" fill="#141211"/><circle cx="{x+dx-off:.2f}" cy="{y+dy-18:.2f}" r="{RAD+.9}" fill="#ffffff"/><circle cx="{x+dx-off:.2f}" cy="{y+dy-18:.2f}" r="{RAD}" fill="#141211"/>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 322 447" width="322mm" height="447mm"><defs><clipPath id="c"><rect width="322" height="447"/></clipPath></defs><g clip-path="url(#c)">{s}</g></svg>'
open(f'{OUT}/n08-road.svg', 'w').write(layer(10)); open(f'{OUT}/n09-road.svg', 'w').write(layer(332))
json_ = {'stops': [[round(x + MOVE.get(i, (0, 0))[0], 2), round(y + MOVE.get(i, (0, 0))[1], 2)] for i, (x, y) in enumerate(P, 1)], 'nups': S['nups'], 'skaf': S['skaf'], 'towns': {k: [round(c, 2) for c in XY(*v)] for k, v in TOWNS.items()}}
open(f'{POST}/n08-places.mjs', 'w').write('// made by art/n08_map.py: where the numbers stand on the spread, in mm\nexport default ' + json.dumps(json_, ensure_ascii=False) + ';\n'); print(json_)

"""Issue 007 page 12: NASA ISS055-E-71030 (14 May 2018) of Lake Titicaca, cut to a round window and turned north-up.
The turn was found by matching the photo's water against Natural Earth's outline of the lake (best overlap 0.81 at
45.5 degrees: north was at the upper left). The circle is the full height of the frame, about 160 km across; the scale
bar comes from the same match (about 22.8 px per km at full size). Puno: the match puts GeoNames' point some 7 km
north of the town, so the dot is set on the town as the photo shows it. PERU and BOLIVIA placed by
testing points against Natural Earth's borders. Colours of the photo untouched.
Run: PYTHONPATH=. python3 -P p12_window.py photo.jpg ne_10m_lakes.geojson ne_10m_admin_0_countries.geojson out.svg"""
import base64, io, json, math, sys
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage
from shapely.geometry import shape, Point
from common import INK, RED, SOFT, start, text, finish
photo, lakesf, admf, out = sys.argv[1:5]
img = Image.open(photo).convert('RGB'); W0, H0 = img.size; F = 4
a = np.asarray(img.resize((W0 // F, H0 // F))).astype(int)
water = (a[..., 2] > a[..., 0] + 18) & (a[..., 2] < 235)
lab, n = ndimage.label(water); sizes = ndimage.sum(water, lab, range(1, n + 1))
mask = ndimage.binary_fill_holes(lab == (1 + int(np.argmax(sizes))))
lake = next(f['geometry'] for f in json.load(open(lakesf))['features'] if 'Titicaca' in (f['properties'].get('name') or ''))
rings = [p[0] for p in (lake['coordinates'] if lake['type'] == 'MultiPolygon' else [lake['coordinates']])]
lat0 = -15.9; kx = math.cos(math.radians(lat0)) * 111.32; ky = 110.57; lon0, latc = -69.6, -15.9
def grid(lo, la): return ((lo - lon0) * kx + 200, -(la - latc) * ky + 150)
G = Image.new('L', (400, 300), 0); d = ImageDraw.Draw(G)
for ring in rings: d.polygon([grid(lo, la) for lo, la in ring], fill=255)
gy, gx = np.nonzero(np.asarray(G) > 0); iy, ix = np.nonzero(mask)
gcx, gcy, icx, icy = gx.mean(), gy.mean(), ix.mean(), iy.mean()
scale = math.sqrt(len(ix) / len(gx))
def iou(t):
    c, s = math.cos(t), math.sin(t); X, Y = (gx - gcx) * scale, (gy - gcy) * scale
    u = np.round(icx + c * X - s * Y).astype(int); v = np.round(icy + s * X + c * Y).astype(int)
    ok = (u >= 0) & (v >= 0) & (u < mask.shape[1]) & (v < mask.shape[0]); inter = mask[v[ok], u[ok]].sum() * scale * scale
    return inter / (len(gx) * scale * scale + mask.sum() - inter)
best, TH = max((iou(math.radians(t / 2)), t / 2) for t in range(720))
th = math.radians(TH); PXKM = scale * F
print('overlap %.3f, turn %.1f, %.2f px/km' % (best, TH, PXKM))
def to_full(lo, la):
    X, Y = (np.array(grid(lo, la)) - (gcx, gcy)) * scale
    return ((icx + math.cos(th) * X - math.sin(th) * Y) * F, (icy + math.sin(th) * X + math.cos(th) * Y) * F)
# the square and the turn that puts north up
D = H0; CX = 2600; x0 = CX - D // 2
sq = img.crop((x0, 0, x0 + D, D))
PHI = 360 - TH                       # clockwise turn that cancels the photo's
sq = sq.rotate(-PHI, resample=Image.BICUBIC)
OUT = 2441; sq = sq.resize((OUT, OUT), Image.LANCZOS)
m = Image.new('L', (OUT * 4, OUT * 4), 0); ImageDraw.Draw(m).ellipse((0, 0, OUT * 4 - 1, OUT * 4 - 1), fill=255)
sq.putalpha(m.resize((OUT, OUT), Image.LANCZOS))
buf = io.BytesIO(); sq.save(buf, 'PNG'); b64 = base64.b64encode(buf.getvalue()).decode()
SZ = 206.67; K = SZ / D                # mm per full-res px of the square
def to_mm(lo, la):
    fx, fy = to_full(lo, la); dx, dy = fx - (x0 + D / 2), fy - D / 2
    p = math.radians(PHI); rx = math.cos(p) * dx - math.sin(p) * dy; ry = math.sin(p) * dx + math.cos(p) * dy
    return SZ / 2 + rx * K, SZ / 2 + ry * K
def mm_to_lonlat(x, y):              # inverse, for the border test
    dx, dy = (x - SZ / 2) / K, (y - SZ / 2) / K; p = -math.radians(PHI)
    fx = math.cos(p) * dx - math.sin(p) * dy + x0 + D / 2; fy = math.sin(p) * dx + math.cos(p) * dy + D / 2
    X, Y = fx / F - icx, fy / F - icy; c, s = math.cos(-th), math.sin(-th)
    gxx = (c * X - s * Y) / scale + gcx; gyy = (s * X + c * Y) / scale + gcy
    return (gxx - 200) / kx + lon0, -(gyy - 150) / ky + latc
adm = {f['properties']['ADM0_A3']: shape(f['geometry']) for f in json.load(open(admf))['features'] if f['properties']['ADM0_A3'] in ('PER', 'BOL')}
for nm, (x, y) in (('PERU', (52, 40)), ('BOLIVIA', (160, 160)), ('PERU?', (40, 150)), ('BOL?', (175, 60))):
    lo, la = mm_to_lonlat(x, y); inside = [k for k, g in adm.items() if g.contains(Point(lo, la))]
    print(nm, (x, y), '-> %.3f %.3f' % (la, lo), inside)
W, H, o = start('%.2fx%.2f' % (SZ, SZ)); del o[2]
o.append(f'<image x="0" y="0" width="{SZ}" height="{SZ}" href="data:image/png;base64,{b64}"/>')
o.append(f'<circle cx="{SZ/2}" cy="{SZ/2}" r="{SZ/2 - 0.2}" fill="none" stroke="{INK}" stroke-width="0.4"/>')
px, py = to_mm(-70.0153, -15.8422)     # Puno, GeoNames: lands about 7 km north of the city in the photo
print('Puno from the match', round(px, 1), round(py, 1))
px, py = 16.5, 109.6                     # so the dot goes on the grey town at the head of the inner bay, as seen
o.append(f'<circle cx="{px:.2f}" cy="{py:.2f}" r="0.9" fill="{RED}" stroke="#fff" stroke-width="0.35"/>')
text(o, px + 2.0, py + 1.2, 'Puno', size=3.6, anchor='start', fill=INK, halo=True)
print('Puno at', round(px, 1), round(py, 1))
for nm, (x, y) in (('PERU', (48, 150)), ('BOLIVIA', (175, 60))):
    text(o, x, y, nm, size=4.2, fam='Oswald', weight=500, fill='#fff', ls=1.6, anchor='middle')
# north arrow and scale, in the white corner at lower right
ax, ay = 196, 178
o.append(f'<path d="M{ax},{ay} l-2.4,6.5 l2.4,-1.6 l2.4,1.6 Z" fill="{INK}"/>')
text(o, ax, ay - 1.4, 'N', size=3.2, fam='Oswald', weight=600, anchor='middle')
kmmm = PXKM * K                      # mm per km
sx, sy = 206.0 - 20 * kmmm, 200.5
o.append(f'<line x1="{sx:.2f}" y1="{sy}" x2="206" y2="{sy}" stroke="{INK}" stroke-width="0.6"/>')
for xx in (sx, 206): o.append(f'<line x1="{xx:.2f}" y1="{sy - 1.2}" x2="{xx:.2f}" y2="{sy}" stroke="{INK}" stroke-width="0.4"/>')
text(o, 206, sy + 4.2, '20 km', size=3.0, fam='Oswald', weight=400, anchor='end')
print('scale bar %.1f mm; circle %.0f km across' % (20 * kmmm, SZ / kmmm))
finish(o, out, 'p12_window')

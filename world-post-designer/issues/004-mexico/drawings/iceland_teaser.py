"""Page 16: next month's country. Iceland from Natural Earth (public domain), 1:10m coast and minor islands, with the places
Issue 005 promises: Heimaey (1973), Surtsey (1963), Þingvellir (from about 930), Reykjavík (24 October 1975) and Laki (1783).
Coordinates: Natural Earth populated places (Reykjavík); Heimaey and Surtsey from the Natural Earth island polygons;
Þingvellir 64.256 N 21.130 W and Laki 64.06 N 18.23 W (the craters, Lakagígar), standard gazetteer values.
Run: python3 iceland_teaser.py <geo dir> out.svg   (render with render.mjs at the SIZE given, default 206.67 x 116 mm)."""
import json, math, sys
from common import start, finish, text, P, INK, RED, SOFT, PALE, SAND

G = sys.argv[1]; OUT = sys.argv[2]
W, H, o = start('206.67x116')
del o[2]                                    # no frame: the page's own rules frame it

# ---------- Lambert conformal conic, standard parallels 64 and 66 N, central meridian 19 W
R = 6371.0; p1, p2, p0, l0 = map(math.radians, (64, 66, 65, -19.0))
n = math.log(math.cos(p1) / math.cos(p2)) / math.log(math.tan(math.pi/4 + p2/2) / math.tan(math.pi/4 + p1/2))
F = math.cos(p1) * math.tan(math.pi/4 + p1/2) ** n / n
rho0 = R * F / math.tan(math.pi/4 + p0/2) ** n
def lcc(lat, lon):
    la, lo = math.radians(lat), math.radians(lon)
    rho = R * F / math.tan(math.pi/4 + la/2) ** n
    return rho * math.sin(n * (lo - l0)), rho0 - rho * math.cos(n * (lo - l0))

countries = json.load(open(f'{G}/ne_10m_admin_0_countries.geojson', encoding='utf-8'))['features']
ice = [f for f in countries if f['properties']['ADMIN'] == 'Iceland'][0]['geometry']['coordinates']
minor = []
for f in json.load(open(f'{G}/ne_10m_minor_islands.geojson', encoding='utf-8'))['features']:
    g = f['geometry']; polys = g['coordinates'] if g['type'] == 'MultiPolygon' else [g['coordinates']]
    minor += [p for p in polys if all(-25 < a < -13 and 63 < b < 67 for a, b in p[0])]

# fit: the land plus Surtsey, with room on the left for nothing and on the right for the title block
xs, ys = [], []
for poly in ice:
    for lo, la in poly[0]:
        x, y = lcc(la, lo); xs.append(x); ys.append(y)
x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
ys.append(lcc(63.30, -20.60)[1]); y0 = min(ys)
MT, MB, ML = 8.0, 16.0, 4.0
K = (H - MT - MB) / (y1 - y0)
OX = ML - x0 * K; OY = MT + y1 * K
def pr(lat, lon):
    x, y = lcc(lat, lon); return OX + x * K, OY - y * K
km = K                                       # mm per km
print('map width', round((x1 - x0) * K, 1), 'mm; 100 km =', round(100 * km, 1), 'mm')

def ring_path(ring):
    return 'M' + ' L'.join(f'{a:.2f},{b:.2f}' for a, b in (pr(la, lo) for lo, la in ring)) + ' Z'

# the Arctic Circle (no other graticule: the labels need the sea)
AC = 66.563
pts = [pr(AC, lo / 4) for lo in range(-26 * 4, -12 * 4 + 1)]
o.append(f'<polyline points="{P(pts)}" fill="none" stroke="{SOFT}" stroke-width="0.35" stroke-dasharray="2.2 1.2"/>')
ax, ay = pr(AC, -15.2)
text(o, ax, ay - 1.3, 'THE ARCTIC CIRCLE', 2.3, 'middle', 'Oswald', 500, SOFT, ls=0.25)

# the land
for poly in ice:
    o.append(f'<path d="{ring_path(poly[0])}" fill="{SAND}" stroke="{INK}" stroke-width="0.3"/>')
for poly in minor:
    o.append(f'<path d="{ring_path(poly[0])}" fill="{SAND}" stroke="{INK}" stroke-width="0.25"/>')

# places. A ring round an island (so the island still shows), a dot on the mainland; labels placed by hand in clear sea or land.
def place(lat, lon, name, year, note, lx, ly, anchor, lead=None, ring=False):
    x, y = pr(lat, lon)
    if lead:
        ex, ey = lead
        d = math.hypot(ex - x, ey - y); r0 = 2.1 if ring else 1.4
        o.append(f'<line x1="{x + (ex - x) * r0 / d:.2f}" y1="{y + (ey - y) * r0 / d:.2f}" x2="{ex:.2f}" y2="{ey:.2f}" stroke="{INK}" stroke-width="0.22"/>')
    if ring:
        o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="1.9" fill="none" stroke="{RED}" stroke-width="0.45"/>')
    else:
        o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="1.25" fill="{RED}" stroke="#fff" stroke-width="0.35"/>')
    text(o, lx, ly, f'{name} <tspan fill="{RED}">{year}</tspan>', 3.6, anchor, 'Fraunces', 600, INK)
    text(o, lx, ly + 3.7, note, 2.75, anchor, 'Newsreader', 400, SOFT, italic=True)
    return x, y

hx, hy = pr(63.44, -20.27); sx_, sy_ = pr(63.30, -20.60); tx_, ty_ = pr(64.256, -21.130)
rx, ry = pr(64.150, -21.950); kx, ky = pr(64.06, -18.23)
place(63.44, -20.27, 'Heimaey', '1973', 'the town that fought the lava with the sea', hx + 7, hy + 6.5, 'start', (hx + 6, hy + 3.2), ring=True)
place(63.30, -20.60, 'Surtsey', '1963', 'an island born out of the sea', sx_ - 6, sy_ + 2.2, 'end', (sx_ - 5, sy_ + 1), ring=True)
place(64.256, -21.130, 'Þingvellir', '930', 'the parliament that met in the open', tx_ + 3, ty_ - 13, 'start', (tx_ + 4.5, ty_ - 6.8))
place(64.150, -21.950, 'Reykjavík', '1975', 'the women’s day off', 2.5, 64.5, 'start', (12, 69.4))
place(64.06, -18.23, 'Laki', '1783', 'the fissure that fogged Europe', kx - 7, ky - 10.5, 'start', (kx - 1.5, ky - 5.2))

# title block, top right in the sea
tx = W - 3
text(o, tx, 10, 'ISSUE 005 · 1 MAY 2027', 2.9, 'end', 'Oswald', 500, RED, ls=0.5)
text(o, tx, 22, 'Iceland', 13, 'end', 'Fraunces', 600, INK)
text(o, tx, 27.8, 'Ice on top, fire underneath,', 3.0, 'end', 'Newsreader', 400, SOFT, italic=True)
text(o, tx, 31.7, 'and the stories in between', 3.0, 'end', 'Newsreader', 400, SOFT, italic=True)

# scale bar, under the title
sx, sy = W - 3 - 8 - 100 * km, 39
L = 100 * km
o.append(f'<line x1="{sx:.2f}" y1="{sy:.2f}" x2="{sx + L:.2f}" y2="{sy:.2f}" stroke="{INK}" stroke-width="0.4"/>')
for t in (0, 0.5, 1):
    o.append(f'<line x1="{sx + L * t:.2f}" y1="{sy - 1:.2f}" x2="{sx + L * t:.2f}" y2="{sy:.2f}" stroke="{INK}" stroke-width="0.3"/>')
text(o, sx, sy + 3.2, '0', 2.3, 'middle', 'Oswald', 400, SOFT)
text(o, sx + L, sy + 3.2, '100 KM', 2.3, 'middle', 'Oswald', 400, SOFT, ls=0.2)

# locator: the North Atlantic, Iceland in red
IX0, IY0, IW, IH = W - 3 - 58, H - 3 - 50, 58, 50
q1, q2, q0, m0 = map(math.radians, (55, 68, 62, -15.0))
nn = math.log(math.cos(q1) / math.cos(q2)) / math.log(math.tan(math.pi/4 + q2/2) / math.tan(math.pi/4 + q1/2))
FF = math.cos(q1) * math.tan(math.pi/4 + q1/2) ** nn / nn
rr0 = R * FF / math.tan(math.pi/4 + q0/2) ** nn
def lcc2(lat, lon):
    la, lo = math.radians(lat), math.radians(lon)
    rho = R * FF / math.tan(math.pi/4 + la/2) ** nn
    return rho * math.sin(nn * (lo - m0)), rr0 - rho * math.cos(nn * (lo - m0))
k2 = IW / (lcc2(63, 18)[0] - lcc2(63, -44)[0])
cx2, cy2 = lcc2(63.5, -13.0)
def pr2(lat, lon):
    x, y = lcc2(lat, lon); return IX0 + IW / 2 + (x - cx2) * k2, IY0 + IH / 2 - (y - cy2) * k2
o.append(f'<clipPath id="loc"><rect x="{IX0}" y="{IY0}" width="{IW}" height="{IH}"/></clipPath>')
o.append(f'<rect x="{IX0}" y="{IY0}" width="{IW}" height="{IH}" fill="#fff" stroke="{INK}" stroke-width="0.3"/>')
o.append('<g clip-path="url(#loc)">')
pts = [pr2(AC, lo) for lo in range(-60, 31)]
o.append(f'<polyline points="{P(pts)}" fill="none" stroke="{SOFT}" stroke-width="0.25" stroke-dasharray="1.4 0.9"/>')
NAMES = {'Greenland', 'Iceland', 'Norway', 'Sweden', 'Finland', 'United Kingdom', 'Ireland', 'Faroe Islands', 'Denmark',
         'Canada', 'Russia', 'Netherlands', 'Germany', 'France', 'Belgium', 'Svalbard'}
for f in countries:
    if f['properties']['ADMIN'] not in NAMES: continue
    g = f['geometry']; polys = g['coordinates'] if g['type'] == 'MultiPolygon' else [g['coordinates']]
    red = f['properties']['ADMIN'] == 'Iceland'
    for poly in polys:
        ring = poly[0]
        if len(ring) < 12 and not red: continue
        if not any(-75 < a < 40 and 45 < b < 85 for a, b in ring): continue
        d = 'M' + ' L'.join(f'{a:.2f},{b:.2f}' for a, b in (pr2(la, lo) for lo, la in ring[::2] + [ring[-1]])) + ' Z'
        o.append(f'<path d="{d}" fill="{RED if red else SAND}" stroke="{RED if red else SOFT}" stroke-width="{0.15 if red else 0.12}"/>')
o.append('</g>')
for lat, lon, s_, anc in ((69.6, -40.5, 'GREENLAND', 'start'), (66.2, 10.2, 'NORWAY', 'end'), (54.3, -11.0, 'IRELAND', 'end'),
                          (55.6, -1.0, 'BRITAIN', 'start')):
    x, y = pr2(lat, lon); text(o, x, y, s_, 2.0, anc, 'Oswald', 500, SOFT, ls=0.2)
x, y = pr2(64.9, -14.0); text(o, x + 2.5, y + 4.6, 'ICELAND', 2.3, 'start', 'Oswald', 600, RED, ls=0.25)

finish(o, OUT, 'iceland_teaser')

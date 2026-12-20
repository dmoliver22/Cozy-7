"""Pages 8-9: the centre-spread map of Mexico, drawn as one picture 624 x 420 mm and cut in two at the fold (x = 312).
Coastlines, borders, states and lakes: Natural Earth 1:10m (public domain). Projection: Lambert conformal conic, standard
parallels 17.5 and 29.5 N, central meridian 102 W, the projection INEGI uses for national maps. Scale 0.18 mm to the km.
The fold falls on about 101 W, between Lake Patzcuaro and the monarch mountains, so no story's place is cut.
Place coordinates: research_notes/regulars-shorts-table-almanac-prices-map.md Part E and Natural Earth populated places.
Approximate (good to a few km, which is under a millimetre on the main map): Cerro Gordo (on the old road between Plan del
Rio and Xalapa), Lake Patzcuaro, Xochimilco, Chalco, Anenecuilco, Cuautla, El Rosario, Sierra Chincua, Paso de la Amada;
Nepantla is placed at Tepetlixpa, the seat of its municipality, about 3 km away. Cerro Pelon 19.388 N 100.269 W (travel
gazetteer). The 1985 epicentre 18.190 N 102.533 W (USGS event page). Site M0077 21.45 N 89.95 W (IODP Expedition 364).
The crater circle: centre 21.41 N 89.53 W, 176 km across, as fitted on page 13. Chaska, Minnesota 44.79 N 93.60 W.
Run: python3 wall_map.py <geo dir> out.svg  (render with render.mjs at 624 x 420)."""
import json, math, sys
from common import start, finish, text, P, INK, RED, SOFT, PALE, SAND, CRUMB

G = sys.argv[1]; OUT = sys.argv[2]
W, H, o = start('624x420')
del o[2]                                     # no frame: each half sits inside its page's margins
CLAY = '#e6dcc6'; GRAVEL = '#d3cbbb'
FOLD = 312.0
_text = text
def text(o, x, y, s, size=2.4, anchor='start', fam='Newsreader', weight=400, fill=INK, italic=False, ls=0, rotate=None, halo=None):
    _text(o, x, y, s, size, anchor, fam, weight, fill, italic, ls, rotate)
    if halo is None: halo = fam == 'Fraunces' or (italic and fam == 'Newsreader')
    if halo: o[-1] = o[-1].replace('<text ', '<text stroke="#fff" stroke-width="0.55" paint-order="stroke" ', 1)


# ---------- projections
def make_lcc(p1d, p2d, p0d, l0d):
    R = 6371.0; p1, p2, p0, l0 = map(math.radians, (p1d, p2d, p0d, l0d))
    n = math.log(math.cos(p1) / math.cos(p2)) / math.log(math.tan(math.pi/4 + p2/2) / math.tan(math.pi/4 + p1/2))
    F = math.cos(p1) * math.tan(math.pi/4 + p1/2) ** n / n
    rho0 = R * F / math.tan(math.pi/4 + p0/2) ** n
    def f(lat, lon):
        la, lo = math.radians(lat), math.radians(lon)
        rho = R * F / math.tan(math.pi/4 + la/2) ** n
        return rho * math.sin(n * (lo - l0)), rho0 - rho * math.cos(n * (lo - l0))
    return f

lcc = make_lcc(17.5, 29.5, 12, -102.0)
K = 0.18
def pr(lat, lon):
    x, y = lcc(lat, lon); return 8 + (x + 1586) * K, 20 + (2358 - y) * K


# ---------- data
def polys_of(geom):
    if geom['type'] == 'Polygon': return [geom['coordinates']]
    if geom['type'] == 'MultiPolygon': return geom['coordinates']
    return []
countries = json.load(open(f'{G}/ne_10m_admin_0_countries.geojson', encoding='utf-8'))['features']
def country(name): return [f for f in countries if f['properties']['ADMIN'] == name][0]['geometry']
states = [f for f in json.load(open(f'{G}/ne_10m_admin_1_states_provinces.geojson', encoding='utf-8'))['features']
          if f['properties'].get('admin') == 'Mexico']
lakes = [f for f in json.load(open(f'{G}/ne_10m_lakes.geojson', encoding='utf-8'))['features']]

def ring_d(ring, proj, minstep=0.25, box=None):
    pts, last = [], None
    for lo, la in ring:
        if box and not (box[0] - 8 < lo < box[2] + 8 and box[1] - 8 < la < box[3] + 8): continue
        x, y = proj(la, lo)
        if last is None or abs(x - last[0]) + abs(y - last[1]) >= minstep:
            pts.append((x, y)); last = (x, y)
    if len(pts) < 3: return ''
    return 'M' + ' L'.join(f'{a:.2f},{b:.2f}' for a, b in pts) + ' Z'

def in_view(ring, box):
    return any(box[0] < lo < box[2] and box[1] < la < box[3] for lo, la in ring)

VIEW = (-121, 12.5, -83, 34.5)


# ---------- the graticule, the Tropic of Cancer and the sea
for lat in range(15, 35, 5):
    pts = [pr(lat, lo / 2) for lo in range(-242, -164)]
    o.append(f'<polyline points="{P(pts)}" fill="none" stroke="{GRAVEL}" stroke-width="0.18"/>')
for lon in range(-120, -80, 5):
    pts = [pr(la / 2, lon) for la in range(24, 72)]
    o.append(f'<polyline points="{P(pts)}" fill="none" stroke="{GRAVEL}" stroke-width="0.18"/>')
TC = 23.44
pts = [pr(TC, lo / 2) for lo in range(-242, -164)]
o.append(f'<polyline points="{P(pts)}" fill="none" stroke="{SOFT}" stroke-width="0.3" stroke-dasharray="2.4 1.4"/>')


# ---------- neighbours, then Mexico, its states, its lakes
for name in ('United States of America', 'Guatemala', 'Belize', 'Honduras', 'El Salvador', 'Cuba', 'Nicaragua'):
    for poly in polys_of(country(name)):
        if in_view(poly[0], VIEW):
            d = ring_d(poly[0], pr, 0.3, VIEW)
            if d: o.append(f'<path d="{d}" fill="{CRUMB}" stroke="{PALE}" stroke-width="0.3"/>')
mx = polys_of(country('Mexico'))
for poly in mx:
    d = ring_d(poly[0], pr, 0.2)
    if d: o.append(f'<path d="{d}" fill="{SAND}" stroke="none"/>')
for st in states:
    for poly in polys_of(st['geometry']):
        d = ring_d(poly[0], pr, 0.3)
        if d: o.append(f'<path d="{d}" fill="none" stroke="{GRAVEL}" stroke-width="0.3"/>')
for lk in lakes:
    for poly in polys_of(lk['geometry']):
        if in_view(poly[0], (-118, 14, -86, 32.8)):
            d = ring_d(poly[0], pr, 0.2)
            if d: o.append(f'<path d="{d}" fill="#fff" stroke="{PALE}" stroke-width="0.25"/>')
for poly in mx:
    d = ring_d(poly[0], pr, 0.2)
    if d: o.append(f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="0.4"/>')


# ---------- names of seas, countries and the country itself
def label(x, y, s, size, fam='Newsreader', weight=400, fill=SOFT, italic=False, ls=0, anchor='middle', rotate=None):
    text(o, x, y, s, size, anchor, fam, weight, fill, italic, ls, rotate)
def at(lat, lon, dx=0, dy=0):
    x, y = pr(lat, lon); return x + dx, y + dy

label(*at(16.6, -106.2), 'PACIFIC OCEAN', 5.0, 'Oswald', 400, PALE, ls=2.2)
label(455.0, 238.0, 'GULF OF MEXICO', 5.0, 'Oswald', 400, PALE, ls=2.2)
x, y = at(27.4, -111.25); label(x, y, 'GULF OF CALIFORNIA', 3.2, 'Oswald', 400, PALE, ls=1.2, rotate=52)
label(*at(18.9, -85.9), 'CARIBBEAN SEA', 3.2, 'Oswald', 400, PALE, ls=1.4)
label(*at(33.6, -104.5), 'UNITED STATES', 4.4, 'Oswald', 400, PALE, ls=2.6)
label(*at(15.75, -91.0), 'GUATEMALA', 2.8, 'Oswald', 400, PALE, ls=1.0)
label(*at(26.6, -104.7), 'M  E  X  I  C  O', 13.0, 'Fraunces', 600, GRAVEL, ls=4)
x, y = at(TC, -107.0); label(x, y - 1.2, 'TROPIC OF CANCER', 2.3, 'Oswald', 400, SOFT, ls=0.6, rotate=-6)

# states named in the stories
for nm, la, lo in (('SINALOA', 25.75, -107.95), ('MICHOACÁN', 18.75, -102.0), ('YUCATÁN', 20.15, -88.55),
                   ('CHIAPAS', 16.45, -92.75), ('VERACRUZ', 20.9, -97.75), ('BAJA CALIFORNIA SUR', 25.8, -111.6),
                   ('MORELOS', 18.45, -99.05)):
    rot = 58 if nm == 'BAJA CALIFORNIA SUR' else (-55 if nm == 'VERACRUZ' else None)
    if nm != 'MORELOS': label(*at(la, lo), nm, 2.4, 'Oswald', 400, SOFT, ls=0.9, rotate=rot)


# ---------- towns for finding your way (unnumbered)
towns = [('Tijuana', 32.502, -117.082, 'e'), ('Ciudad Juárez', 31.692, -106.492, 's'), ('Hermosillo', 29.099, -110.954, 'w'),
         ('Chihuahua', 28.647, -106.087, 'e'), ('Monterrey', 25.672, -100.332, 'e'), ('Culiacán', 24.832, -107.382, 'w'),
         ('Mazatlán', 23.221, -106.42, 'w'), ('La Paz', 24.14, -110.32, 'e'), ('Guadalajara', 20.672, -103.332, 'n'),
         ('Tampico', 22.3, -97.87, 'e'), ('Acapulco', 16.85, -99.916, 'e'),
         ('Oaxaca', 17.083, -96.67, 'e'), ('Villahermosa', 18.0, -92.9, 'n'), ('Campeche', 19.83, -90.5, 'w'),
         ('Cancún', 21.17, -86.83, 'w'), ('Tuxtla Gutiérrez', 16.75, -93.15, 's'), ('Durango', 24.031, -104.67, 'e'),
         ('Mérida', 20.969, -89.619, 'w'), ('Querétaro', 20.578, -100.387, 'e')]
def town(nm, la, lo, side):
    x, y = pr(la, lo)
    o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="0.75" fill="{INK}"/>')
    dx, dy, anc = {'e': (1.7, 1.0, 'start'), 'w': (-1.7, 1.0, 'end'), 'n': (0, -1.8, 'middle'), 's': (0, 3.6, 'middle')}[side]
    text(o, x + dx, y + dy, nm, 2.7, anc, 'Newsreader', 400, INK)
for t in towns: town(*t)

# the capital (inside the box that the inset enlarges)
cx, cy = pr(19.4328, -99.1331)
o.append(f'<rect x="{cx-1.4:.2f}" y="{cy-1.4:.2f}" width="2.8" height="2.8" fill="{INK}"/>')
text(o, cx + 2.4, cy + 1.0, 'Mexico City', 2.9, 'start', 'Fraunces', 600, INK)


# ---------- volcanoes
def volcano(la, lo, nm=None, side='e', size=2.7):
    x, y = pr(la, lo)
    o.append(f'<path d="M{x-1.6:.2f},{y+1.1:.2f} L{x:.2f},{y-1.6:.2f} L{x+1.6:.2f},{y+1.1:.2f} Z" fill="{INK}"/>')
    if nm:
        dx, dy, anc = {'e': (2.4, 1.0, 'start'), 'w': (-2.4, 1.0, 'end'), 's': (0, 4.4, 'middle')}[side]
        text(o, x + dx, y + dy, nm, size, anc, 'Newsreader', 400, INK, italic=True)
volcano(19.03, -97.27, 'Pico de Orizaba, the highest peak', 's', 2.5)


# ---------- the box that the inset enlarges
VBOX = (-99.40, 18.52, -98.02, 19.62)      # lon0, lat0, lon1, lat1
corners = [pr(VBOX[1], VBOX[0]), pr(VBOX[3], VBOX[0]), pr(VBOX[3], VBOX[2]), pr(VBOX[1], VBOX[2])]
o.append(f'<polygon points="{P(corners)}" fill="none" stroke="{INK}" stroke-width="0.35" stroke-dasharray="1.2 0.8"/>')


# ---------- the numbered places of the main map
def marker(x, y, num, r=2.25, fs=2.7):
    o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r}" fill="{RED}" stroke="#fff" stroke-width="0.45"/>')
    text(o, x, y + fs * 0.36, str(num), fs, 'middle', 'Oswald', 600, '#fff')

def site(la, lo, num, name, page, side='e', dx=0, dy=0, dot=True, lead=False):
    """A dot at the place, the number beside it (or on a short leader), the name and the page."""
    x, y = pr(la, lo)
    if dot: o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="0.85" fill="{RED}"/>')
    off = {'e': (4.2, 0), 'w': (-4.2, 0), 'n': (0, -4.2), 's': (0, 4.2), 'ne': (3.2, -3.2), 'nw': (-3.2, -3.2),
           'se': (3.2, 3.2), 'sw': (-3.2, 3.2)}[side]
    mx_, my_ = x + off[0] + dx, y + off[1] + dy
    if lead or dx or dy:
        o.append(f'<line x1="{x:.2f}" y1="{y:.2f}" x2="{mx_:.2f}" y2="{my_:.2f}" stroke="{RED}" stroke-width="0.3"/>')
    marker(mx_, my_, num)
    if name:
        right = side in ('e', 'ne', 'se') or (side in ('n', 's') and dx >= 0)
        tx = mx_ + (3.1 if right else -3.1); anc = 'start' if right else 'end'
        text(o, tx, my_ + 0.4, name, 3.0, anc, 'Fraunces', 600, INK)
        text(o, tx, my_ + 3.6, page, 2.3, anc, 'Newsreader', 400, SOFT, italic=True)
    return mx_, my_

# 1, 2 · Parícutin and Uruapan
volcano(19.4931, -102.2511)
site(19.4931, -102.2511, 1, 'Parícutin', 'pages 1 and 2', 'nw', dot=False)
site(19.42, -102.07, 2, 'Uruapan', 'pages 2 and 3', 'sw')
# 21 · Lake Pátzcuaro
px_, py_ = pr(19.615, -101.64)
o.append(f'<ellipse cx="{px_:.2f}" cy="{py_:.2f}" rx="1.0" ry="1.7" transform="rotate(-20 {px_:.2f} {py_:.2f})" fill="#fff" stroke="{INK}" stroke-width="0.3"/>')
site(19.615, -101.64, 21, 'Lake Pátzcuaro', 'page 14', 'n', dx=-3, dy=-13.5, dot=False)
lx2, ly2 = pr(20.2, -103.0)
text(o, lx2, ly2 + 5.2, 'Lake Chapala', 2.3, 'middle', 'Newsreader', 400, SOFT, italic=True)
# 16 · the monarch mountains (Cerro Pelón, El Rosario, Sierra Chincua)
for la, lo in ((19.388, -100.269), (19.59, -100.27), (19.67, -100.30)):
    xx, yy = pr(la, lo); o.append(f'<circle cx="{xx:.2f}" cy="{yy:.2f}" r="0.7" fill="{RED}"/>')
site(19.67, -100.30, 16, 'The monarch mountains', 'page 10', 'n', dx=2, dy=-5, dot=False)
# 22 · Aguascalientes
site(21.881, -102.292, 22, 'Aguascalientes', 'page 14', 'w')
# 3, 4 · Veracruz and Cerro Gordo
site(19.177, -96.16, 3, 'Veracruz', 'page 3', 'e')
site(19.45, -96.65, 4, 'Cerro Gordo', 'page 3', 'n', dy=-2)
# 13 · El Manatí
site(17.6224, -94.6416, 13, 'El Manatí', 'page 7', 'n', dx=4, dy=-3)
# 14 · Paso de la Amada
site(14.86, -92.45, 14, 'Paso de la Amada', 'page 7', 'w', dx=-2, dy=2)
# 15 · Sinaloa: ulama
xx, yy = at(24.2, -107.0)
marker(xx, yy, 15); text(o, xx + 3.1, yy + 0.4, 'Ulama, still played', 3.0, 'start', 'Fraunces', 600, INK)
text(o, xx + 3.1, yy + 3.6, 'page 7', 2.3, 'start', 'Newsreader', 400, SOFT, italic=True)
# 17, 18 · the lagoons
site(27.75, -114.08, 17, 'Laguna Ojo de Liebre', 'page 11', 'e', dx=2)
site(26.90, -113.2167, 18, 'Laguna San Ignacio', 'page 11', 'e', dx=2, dy=2)
# 11 · 19 September 1985
ex, ey = pr(18.190, -102.533)
for r in (1.6, 3.2, 4.8):
    o.append(f'<circle cx="{ex:.2f}" cy="{ey:.2f}" r="{r}" fill="none" stroke="{RED}" stroke-width="0.3"/>')
o.append(f'<circle cx="{ex:.2f}" cy="{ey:.2f}" r="0.8" fill="{RED}"/>')
mx2, my2 = ex - 11, ey + 6
o.append(f'<line x1="{ex - 3.6:.2f}" y1="{ey + 2.6:.2f}" x2="{mx2 + 1.6:.2f}" y2="{my2 - 1.6:.2f}" stroke="{RED}" stroke-width="0.3"/>')
marker(mx2, my2, 11)
text(o, mx2 - 3.1, my2 + 0.4, 'The earthquake of 1985', 3.0, 'end', 'Fraunces', 600, INK)
text(o, mx2 - 3.1, my2 + 3.6, 'began off this coast · page 5', 2.3, 'end', 'Newsreader', 400, SOFT, italic=True)
# 20 · Chicxulub: the crater, the drill site, Progreso, Mérida
ccx, ccy = pr(21.41, -89.53)
rr = 88 * K
o.append(f'<circle cx="{ccx:.2f}" cy="{ccy:.2f}" r="{rr:.2f}" fill="none" stroke="{RED}" stroke-width="0.5" stroke-dasharray="1.8 1.0"/>')
bx, by = pr(21.45, -89.95); o.append(f'<circle cx="{bx:.2f}" cy="{by:.2f}" r="0.7" fill="{RED}"/>')
site(21.293, -89.606, 20, 'Chicxulub', 'the buried crater · page 13', 'n', dx=6, dy=-14, dot=False)


# ---------- the long journeys, where they cross the main map
# the monarchs: the straight line from Chaska, Minnesota to the mountains, as on page 10 (real routes are not known)
mxp, myp = pr(19.6064, -100.2417)
ch = pr(44.79, -93.60)
t = (0 - myp) / (ch[1] - myp)               # where the line leaves the top of the drawing
sx, sy = mxp + (ch[0] - mxp) * t, 0
o.append(f'<line x1="{sx:.2f}" y1="{sy:.2f}" x2="{mxp + (sx - mxp) * 0.06:.2f}" y2="{myp + (sy - myp) * 0.06:.2f}" stroke="{RED}" stroke-width="0.55" stroke-dasharray="2.6 1.4"/>')
# the gray whales: down the Pacific coast of Baja California to the lagoons (drawn offshore, not a surveyed track)
wh = [(33.6, -119.6), (32.4, -118.4), (30.8, -117.1), (29.4, -116.2), (28.0, -115.8), (27.25, -115.15), (26.9, -114.0)]
pts = [pr(a, b) for a, b in wh]
o.append(f'<polyline points="{P(pts)}" fill="none" stroke="{INK}" stroke-width="0.55" stroke-dasharray="2.6 1.4"/>')
ax_, ay_ = pts[-1]; bx_, by_ = pts[-2]; ang = math.atan2(ay_ - by_, ax_ - bx_)
o.append(f'<path d="M{ax_:.2f},{ay_:.2f} L{ax_ - 3*math.cos(ang - 0.4):.2f},{ay_ - 3*math.sin(ang - 0.4):.2f} '
         f'L{ax_ - 3*math.cos(ang + 0.4):.2f},{ay_ - 3*math.sin(ang + 0.4):.2f} Z" fill="{INK}"/>')
for i, (s_, c_, z_) in enumerate((('Gray whales', INK, 2.8), ('from the Arctic,', INK, 2.8), ('each winter', INK, 2.8), ('page 11', SOFT, 2.3))):
    text(o, 4, 112 + i * 3.3, s_, z_, 'start', 'Newsreader', 400, c_, italic=True)


# ---------- the monarchs' line on the main map: a label along it, below the panel that covers its top
lx, ly = mxp + (sx - mxp) * 0.42, myp + (sy - myp) * 0.42
angle = math.degrees(math.atan2(sy - myp, sx - mxp))
text(o, lx + 2.2, ly, 'one tagged monarch, from Chaska, Minnesota · page 10', 2.5, 'middle', 'Newsreader', 400, RED, italic=True, rotate=angle + 180)
bx0, by0 = corners[2]
text(o, bx0 + 1.5, by0 - 1.2, 'enlarged in the panel', 2.2, 'start', 'Newsreader', 400, SOFT, italic=True)
text(o, bx0 + 1.5, by0 + 1.8, 'at the top right', 2.2, 'start', 'Newsreader', 400, SOFT, italic=True)


def panel(x0, y0, w, h, title, sub):
    o.append(f'<rect x="{x0:.2f}" y="{y0:.2f}" width="{w:.2f}" height="{h:.2f}" fill="#fff" stroke="{INK}" stroke-width="0.35"/>')
    text(o, x0 + 4, y0 + 6.2, title, 3.0, 'start', 'Oswald', 500, INK, ls=0.8)
    text(o, x0 + 4, y0 + 9.9, sub, 2.4, 'start', 'Newsreader', 400, SOFT, italic=True)
CLIPS = []
def clip(x0, y0, w, h):
    cid = f'c{len(CLIPS)}'; CLIPS.append(cid)
    o.append(f'<clipPath id="{cid}"><rect x="{x0:.2f}" y="{y0:.2f}" width="{w:.2f}" height="{h:.2f}"/></clipPath>')
    o.append(f'<g clip-path="url(#{cid})">')


# ---------- panel 1: the Valley of Mexico and the volcanoes (top right)
PX, PY, PW, PH = 478.0, 6.0, 140.0, 120.0
panel(PX, PY, PW, PH, 'THE VALLEY OF MEXICO AND THE VOLCANOES', 'the dashed box on the big map, enlarged')
ax0, ay0, aw, ah = PX + 3, PY + 13, PW - 6, PH - 16
xs_, ys_ = zip(*[lcc(la, lo) for la, lo in ((VBOX[1], VBOX[0]), (VBOX[3], VBOX[0]), (VBOX[3], VBOX[2]), (VBOX[1], VBOX[2]))])
KI = min(aw / (max(xs_) - min(xs_)), ah / (max(ys_) - min(ys_)))
cxk, cyk = (max(xs_) + min(xs_)) / 2, (max(ys_) + min(ys_)) / 2
def pv(lat, lon):
    x, y = lcc(lat, lon); return ax0 + aw / 2 + (x - cxk) * KI, ay0 + ah / 2 - (y - cyk) * KI
clip(ax0, ay0, aw, ah)
o.append(f'<rect x="{ax0:.2f}" y="{ay0:.2f}" width="{aw:.2f}" height="{ah:.2f}" fill="{SAND}"/>')
VB2 = (VBOX[0] - 0.5, VBOX[1] - 0.5, VBOX[2] + 0.5, VBOX[3] + 0.5)
for st in states:
    for poly in polys_of(st['geometry']):
        if in_view(poly[0], VB2):
            d = ring_d(poly[0], pv, 0.25)
            if d: o.append(f'<path d="{d}" fill="none" stroke="{GRAVEL}" stroke-width="0.45"/>')
for nm, la, lo in (('MEXICO CITY', 19.53, -99.27), ('STATE OF MEXICO', 19.58, -98.82), ('MORELOS', 18.70, -99.30),
                   ('PUEBLA', 18.75, -98.20), ('TLAXCALA', 19.50, -98.12)):
    text(o, *pv(la, lo), nm, 2.2, 'middle', 'Oswald', 400, SOFT, ls=0.7)
o.append('</g>')
def vsite(la, lo, num, name, note, side='e', dx=0, dy=0):
    x, y = pv(la, lo)
    o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="0.9" fill="{RED}"/>')
    off = {'e': (4.4, 0), 'w': (-4.4, 0), 'n': (0, -4.4), 's': (0, 4.4)}[side]
    mx_, my_ = x + off[0] + dx, y + off[1] + dy
    o.append(f'<line x1="{x:.2f}" y1="{y:.2f}" x2="{mx_:.2f}" y2="{my_:.2f}" stroke="{RED}" stroke-width="0.3"/>')
    marker(mx_, my_, num)
    right = side == 'e' or (side in ('n', 's') and dx >= 0)
    tx = mx_ + (3.1 if right else -3.1); anc = 'start' if right else 'end'
    text(o, tx, my_ + 0.4, name, 2.9, anc, 'Fraunces', 600, INK)
    if note: text(o, tx, my_ + 3.5, note, 2.2, anc, 'Newsreader', 400, SOFT, italic=True)
def vvolcano(la, lo, nm, side='e'):
    x, y = pv(la, lo)
    o.append(f'<path d="M{x-2.4:.2f},{y+1.7:.2f} L{x:.2f},{y-2.4:.2f} L{x+2.4:.2f},{y+1.7:.2f} Z" fill="{INK}"/>')
    dx, anc = (3.2, 'start') if side == 'e' else (-3.2, 'end')
    text(o, x + dx, y + 1.0, nm, 2.6, anc, 'Newsreader', 400, INK, italic=True)
vvolcano(19.1789, -98.6417, 'Iztaccíhuatl', 'w')
vvolcano(19.0222, -98.6278, '', 'e')
zx, zy = pv(19.4328, -99.1331)
o.append(f'<rect x="{zx-1.3:.2f}" y="{zy-1.3:.2f}" width="2.6" height="2.6" fill="{INK}"/>')
x_, y_ = pv(18.9186, -99.2342); o.append(f'<circle cx="{x_:.2f}" cy="{y_:.2f}" r="0.75" fill="{INK}"/>')
text(o, x_ - 1.6, y_ + 1.0, 'Cuernavaca', 2.6, 'end', 'Newsreader', 400, INK)
vsite(19.4328, -99.1331, 8, 'Mexico City', 'the Zócalo · pages 3–5, 12, 14', 'n', dx=4, dy=-3)
for la, lo in ((19.26, -99.10), (19.26, -98.90)):
    x_, y_ = pv(la, lo); o.append(f'<circle cx="{x_:.2f}" cy="{y_:.2f}" r="0.9" fill="{RED}"/>')
vsite(19.26, -99.10, 6, 'Xochimilco and Chalco', 'page 3', 's', dx=-2, dy=1)
vsite(19.0222, -98.6278, 5, 'Popocatépetl', 'pages 3, 15', 's', dx=-3, dy=3)
vsite(19.00, -98.82, 19, 'Nepantla', 'page 12', 'w', dx=-1, dy=-5)
vsite(19.0575, -98.3019, 7, 'Cholula', 'page 3', 's', dx=-3, dy=5)
vsite(19.033, -98.204, 10, 'Puebla', 'pages 3, 5, 12', 'e', dy=4)
vsite(19.1619, -98.4064, 12, 'Huejotzingo', 'page 6', 'n', dx=5, dy=-3)
vsite(19.32, -98.23, 9, 'Tlaxcala', 'pages 4, 14', 'e')
for la, lo in ((18.81, -98.95), (18.77, -98.98)):
    x_, y_ = pv(la, lo); o.append(f'<circle cx="{x_:.2f}" cy="{y_:.2f}" r="0.9" fill="{RED}"/>')
vsite(18.81, -98.95, 24, 'Anenecuilco and Cuautla', 'page 16', 'e', dy=-2)
vsite(18.6221, -98.9928, 23, 'Chinameca', 'pages 14, 16', 'e')
sb = 20 * KI; sbx, sby = PX + PW - 8 - sb, PY + PH - 6
o.append(f'<rect x="{sbx:.2f}" y="{sby:.2f}" width="{sb:.2f}" height="1.0" fill="{INK}"/>')
text(o, sbx + sb / 2, sby - 1.0, '20 KM', 2.2, 'middle', 'Oswald', 400, INK, ls=0.4)


# ---------- panel 2: the long journeys, on a map of North America (top right, beside panel 1)
QX, QY, QW, QH = 332.0, 6.0, 140.0, 120.0
panel(QX, QY, QW, QH, 'THE LONG JOURNEYS', 'the monarchs and the gray whales come back to Mexico')
bx0, by0, bw, bh = QX + 3, QY + 13, QW - 6, QH - 16
nal = make_lcc(20, 60, 45, -112)
keys = [(71.0, -169), (66.0, -172), (52.0, -173), (22.5, -110.5), (14.4, -92.2), (21.6, -86.5), (49.0, -83.0), (71.0, -120)]
kx, ky = zip(*[nal(a, b) for a, b in keys])
KN = min(bw / (max(kx) - min(kx)), bh / (max(ky) - min(ky)))
ncx, ncy = (max(kx) + min(kx)) / 2, (max(ky) + min(ky)) / 2
def pn(lat, lon):
    x, y = nal(lat, lon); return bx0 + bw / 2 + (x - ncx) * KN, by0 + bh / 2 - (y - ncy) * KN
clip(bx0, by0, bw, bh)
NV = (-180, 8, -50, 80)
for name in ('United States of America', 'Canada', 'Russia', 'Guatemala', 'Belize', 'Honduras', 'El Salvador', 'Nicaragua', 'Cuba', 'Mexico'):
    for poly in polys_of(country(name)):
        ring = [(lo, la) for lo, la in poly[0] if lo < -40]
        if len(ring) > 3 and in_view(ring, NV):
            d = ring_d(ring, pn, 0.35)
            if d:
                fill, stroke, sw = (SAND, INK, 0.3) if name == 'Mexico' else (CRUMB, PALE, 0.25)
                o.append(f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
o.append('</g>')
def nlabel(la, lo, s, size=2.3, fill=SOFT, anchor='middle', fam='Oswald', italic=False, ls=0.6):
    text(o, *pn(la, lo), s, size, anchor, fam, 400, fill, italic, ls)
nlabel(60.5, -112, 'CANADA'); nlabel(39.5, -100, 'UNITED STATES'); nlabel(66.5, -153, 'ALASKA', 2.0)
nlabel(23.5, -103, 'MEXICO', 2.3, INK); nlabel(70.8, -164, 'THE ARCTIC', 2.2, INK)
nlabel(36.0, -137, 'PACIFIC OCEAN', 2.2, PALE, ls=1.0)
# the gray whales: Arctic feeding grounds to the Baja California lagoons, offshore and approximate
wroute = [(69.0, -167.0), (66.6, -168.6), (64.2, -167.8), (60.0, -167.0), (55.6, -165.2), (54.2, -164.0), (55.4, -158.0),
          (57.5, -152.0), (59.0, -146.0), (58.4, -139.5), (55.0, -134.5), (51.2, -129.8), (47.5, -125.4), (43.0, -125.0),
          (39.0, -124.4), (35.5, -121.9), (32.8, -118.4), (30.0, -116.6), (27.8, -115.4), (26.95, -114.0)]
pts = [pn(a, b) for a, b in wroute]
o.append(f'<polyline points="{P(pts)}" fill="none" stroke="{INK}" stroke-width="0.5" stroke-dasharray="1.8 1.0"/>')
def arrow(pts, col):
    (ax_, ay_), (bx_, by_) = pts[-1], pts[-2]; an = math.atan2(ay_ - by_, ax_ - bx_)
    o.append(f'<path d="M{ax_:.2f},{ay_:.2f} L{ax_ - 2.4*math.cos(an - 0.45):.2f},{ay_ - 2.4*math.sin(an - 0.45):.2f} '
             f'L{ax_ - 2.4*math.cos(an + 0.45):.2f},{ay_ - 2.4*math.sin(an + 0.45):.2f} Z" fill="{col}"/>')
arrow(pts, INK)
# the monarch: Chaska to the mountains, drawn straight as on page 10
c0 = pn(44.79, -93.60); c1 = pn(19.6064, -100.2417)
o.append(f'<line x1="{c0[0]:.2f}" y1="{c0[1]:.2f}" x2="{c1[0]:.2f}" y2="{c1[1]:.2f}" stroke="{RED}" stroke-width="0.6" stroke-dasharray="1.8 1.0"/>')
arrow([c0, c1], RED)
o.append(f'<circle cx="{c0[0]:.2f}" cy="{c0[1]:.2f}" r="0.9" fill="{RED}"/>')
text(o, c0[0] + 1.8, c0[1] - 1.0, 'Chaska, Minnesota', 2.5, 'start', 'Newsreader', 400, INK)
text(o, c0[0] + 1.8, c0[1] + 2.0, 'a monarch tagged here in 1975', 2.2, 'start', 'Newsreader', 400, RED, italic=True)
text(o, c0[0] + 1.8, c0[1] + 4.7, 'was found in Mexico · page 10', 2.2, 'start', 'Newsreader', 400, RED, italic=True)
wx, wy = pn(66.0, -168.9)
text(o, wx - 2.5, wy + 1, 'gray whales feed', 2.2, 'end', 'Newsreader', 400, INK, italic=True)
text(o, wx - 2.5, wy + 3.7, 'here in summer', 2.2, 'end', 'Newsreader', 400, INK, italic=True)
lx_, ly_ = pn(31.0, -128.5)
text(o, lx_, ly_, 'and swim to Baja', 2.2, 'end', 'Newsreader', 400, INK, italic=True)
text(o, lx_, ly_ + 2.7, 'California for the', 2.2, 'end', 'Newsreader', 400, INK, italic=True)
text(o, lx_, ly_ + 5.4, 'winter · page 11', 2.2, 'end', 'Newsreader', 400, INK, italic=True)
text(o, QX + QW - 4, QY + QH - 3.2, 'Routes drawn straight or approximate', 2.1, 'end', 'Newsreader', 400, SOFT, italic=True)


# ---------- the key, with the scale (bottom right)
KX, KY, KW, KH = 520.0, 326.0, 98.0, 88.0
o.append(f'<rect x="{KX:.2f}" y="{KY:.2f}" width="{KW:.2f}" height="{KH:.2f}" fill="#fff" stroke="{INK}" stroke-width="0.35"/>')
text(o, KX + 4, KY + 6.2, 'HOW TO READ THE MAP', 3.0, 'start', 'Oswald', 500, INK, ls=0.8)
rows = []
def krow(i, draw, s):
    y = KY + 12.5 + i * 6.4; x = KX + 9
    draw(x, y); text(o, x + 7, y + 1.0, s, 2.6, 'start', 'Newsreader', 400, INK)
krow(0, lambda x, y: marker(x, y, 8), 'a place in this issue, numbered as in the list')
krow(1, lambda x, y: o.append(f'<path d="M{x-1.8:.2f},{y+1.3:.2f} L{x:.2f},{y-1.8:.2f} L{x+1.8:.2f},{y+1.3:.2f} Z" fill="{INK}"/>'), 'a volcano')
krow(2, lambda x, y: o.append(f'<rect x="{x-1.3:.2f}" y="{y-1.3:.2f}" width="2.6" height="2.6" fill="{INK}"/>'), 'Mexico City, the capital')
krow(3, lambda x, y: o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="0.75" fill="{INK}"/>'), 'another town, to find your way')
krow(4, lambda x, y: o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="2.4" fill="none" stroke="{RED}" stroke-width="0.5" stroke-dasharray="1.2 0.7"/>'), 'the rim of the buried Chicxulub crater')
krow(5, lambda x, y: o.append(f'<line x1="{x-4:.2f}" y1="{y:.2f}" x2="{x+4:.2f}" y2="{y:.2f}" stroke="{RED}" stroke-width="0.55" stroke-dasharray="1.8 1.0"/>'), 'one tagged monarch’s journey, drawn straight')
krow(6, lambda x, y: o.append(f'<line x1="{x-4:.2f}" y1="{y:.2f}" x2="{x+4:.2f}" y2="{y:.2f}" stroke="{INK}" stroke-width="0.55" stroke-dasharray="1.8 1.0"/>'), 'the gray whales’ journey, approximate')
krow(7, lambda x, y: o.append(f'<line x1="{x-4:.2f}" y1="{y:.2f}" x2="{x+4:.2f}" y2="{y:.2f}" stroke="{GRAVEL}" stroke-width="0.6"/>'), 'a state boundary')
sx0, sy0 = KX + 6, KY + 71
seg = 100 * K
for i in range(5):
    o.append(f'<rect x="{sx0 + i*seg:.2f}" y="{sy0:.2f}" width="{seg:.2f}" height="1.2" fill="{INK if i % 2 == 0 else "#fff"}" stroke="{INK}" stroke-width="0.22"/>')
for i in range(6):
    text(o, sx0 + i*seg, sy0 - 1.1, str(i * 100), 2.1, 'middle', 'Oswald', 400, INK)
text(o, sx0 + 5*seg + 2, sy0 + 1.1, 'KM', 2.1, 'start', 'Oswald', 400, INK, ls=0.5)
text(o, KX + 4, KY + KH - 7.2, 'Lambert conformal conic projection.', 2.2, 'start', 'Newsreader', 400, SOFT, italic=True)
text(o, KX + 4, KY + KH - 4.2, 'Coastlines and borders: Natural Earth.', 2.2, 'start', 'Newsreader', 400, SOFT, italic=True)

print('fold check: Patzcuaro x', round(pr(19.58, -101.65)[0], 1), 'monarchs x', round(mxp, 1), 'Mexico City', [round(v, 1) for v in pr(19.4328, -99.1331)])
finish(o, OUT, 'wall_map')

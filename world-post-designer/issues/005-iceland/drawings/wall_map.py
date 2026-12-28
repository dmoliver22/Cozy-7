"""Pages 8-9: the centre-spread map of Iceland, drawn as one picture 624 x 420 mm and cut in two at the fold (x = 312).

Projection: Lambert conformal conic with the parameters of ISN93, the grid of Iceland's National Land Survey (standard
parallels 64 15' and 65 45' N, origin 65 N, central meridian 19 W). Scale 1 mm to the km, 1:1,000,000 on the printed
page. The fold is the central meridian, 19 W, between Glaumbaer and Akureyri in the north and Hekla and Katla in the south.

Data:
- Coast and lakes: the OSM-derived 250 m land polygons (data (c) OpenStreetMap contributors, ODbL), clipped to Iceland.
- Ice: our trace of the NASA Terra MODIS image of 22 August 2014 (public domain). Drangajokull was under cloud that day
  and under snow on the June 2010 image, so it is marked by name only, at the 1949 gazetteer's point.
- Volcanoes: the Icelandic Met Office's list of 33 (en.vedur.is/media/textaskrar/volcanoes.txt). The red band is the
  plate boundary drawn roughly through the volcanic zones that list names; the key says "roughly".
- Laki: the crater row as registered on page 4 (laki_map.py), checked against the MODIS image.
- Thjorsa: Natural Earth 1:10m rivers (public domain).
- Every numbered place: research_notes/verify-map.md (the 1949 US gazetteer, Met Office stations and volcano list).
The Arctic Circle: 66 33' 51" N, the mean for mid-2027 (verify-regulars.md section 2).
Run: python3 wall_map.py out.svg   (render with render.mjs at 624 x 420)
"""
import json, math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from common import start, finish, text as _text, P, INK, RED, SOFT, PALE, SAND, CRUMB

OUT = sys.argv[1]
SCR = '/tmp/claude-0/s/504754327388/scratchpad'
COAST = os.environ.get('COAST', f'{SCR}/issue005/geo/iceland_250m.geojson')
ICE = os.environ.get('ICE', f'{SCR}/issue005/geo/glaciers_120.geojson')
VOLC = os.environ.get('VOLC', f'{SCR}/issue005/r11/imo/volcanoes.txt')
NE = os.environ.get('NE', f'{SCR}/geo')
CLAY = '#e6dcc6'; GRAVEL = '#d3cbbb'; PINK = '#f2d7d3'
W, H, o = start('624x420')
del o[2]                                     # no frame: each half sits inside its page's margins
FOLD = 312.0

def text(o, x, y, s, size=2.4, anchor='start', fam='Newsreader', weight=400, fill=INK, italic=False, ls=0, rotate=None, halo=None, hw=0.6):
    _text(o, x, y, s, size, anchor, fam, weight, fill, italic, ls, rotate)
    if halo is None: halo = italic
    if halo: o[-1] = o[-1].replace('<text ', f'<text stroke="#fff" stroke-width="{hw}" paint-order="stroke" ', 1)


# ---------- projection: ISN93 Lambert conformal conic
R = 6371.0
p1, p2, p0, l0 = map(math.radians, (64.25, 65.75, 65.0, -19.0))
n = math.log(math.cos(p1) / math.cos(p2)) / math.log(math.tan(math.pi/4 + p2/2) / math.tan(math.pi/4 + p1/2))
F = math.cos(p1) * math.tan(math.pi/4 + p1/2) ** n / n
rho0 = R * F / math.tan(math.pi/4 + p0/2) ** n
def lcc(lat, lon):
    rho = R * F / math.tan(math.pi/4 + math.radians(lat)/2) ** n
    t = n * (math.radians(lon) - l0)
    return rho * math.sin(t), rho0 - rho * math.cos(t)
K = 1.0; TOP = 16.0; YMAX = 176.0
def pr(lat, lon):
    x, y = lcc(lat, lon); return FOLD + x * K, TOP + (YMAX - y) * K
def at(lat, lon, dx=0, dy=0):
    x, y = pr(lat, lon); return x + dx, y + dy


# ---------- helpers
def ring_d(ring, minstep=0.22):
    pts, last = [], None
    for lo, la in ring:
        x, y = pr(la, lo)
        if last is None or abs(x - last[0]) + abs(y - last[1]) >= minstep:
            pts.append((x, y)); last = (x, y)
    if len(pts) < 3: return ''
    return 'M' + ' L'.join(f'{a:.2f},{b:.2f}' for a, b in pts) + ' Z'
def catmull(pts, k=8):
    out = []
    for i in range(len(pts) - 1):
        p0_ = pts[max(i - 1, 0)]; p1_ = pts[i]; p2_ = pts[i + 1]; p3_ = pts[min(i + 2, len(pts) - 1)]
        for s in range(k):
            t = s / k; t2 = t * t; t3 = t2 * t
            out.append(tuple(0.5 * ((2 * p1_[j]) + (-p0_[j] + p2_[j]) * t + (2*p0_[j] - 5*p1_[j] + 4*p2_[j] - p3_[j]) * t2
                                    + (-p0_[j] + 3*p1_[j] - 3*p2_[j] + p3_[j]) * t3) for j in (0, 1)))
    out.append(pts[-1]); return out
def label(x, y, s, size, fam='Oswald', weight=400, fill=SOFT, italic=False, ls=0, anchor='middle', rotate=None, halo=None):
    text(o, x, y, s, size, anchor, fam, weight, fill, italic, ls, rotate, halo)

coast = json.load(open(COAST))['geometry']['coordinates']
def ring_km2(ring):
    pts = [lcc(la, lo) for lo, la in ring]
    return abs(sum(pts[i][0] * pts[i - 1][1] - pts[i - 1][0] * pts[i][1] for i in range(len(pts)))) / 2
land_d, lake_d, isl_d = '', '', ''
for poly in coast:
    d = ring_d(poly[0])
    if d: land_d += d + ' '
    for hole in poly[1:]:
        if ring_km2(hole) >= 4.0:                      # lakes of 4 km2 and more; smaller ponds are left out
            dh = ring_d(hole, 0.2)
            if dh: lake_d += dh + ' '
ice = json.load(open(ICE))['features']
ice_d = ' '.join(ring_d(f['geometry']['coordinates'][0], 0.2) for f in ice)
volcs = [(f['properties']['volcano_name'], f['geometry']['coordinates'][1], f['geometry']['coordinates'][0])
         for f in json.load(open(VOLC, encoding='utf-8'))['features']]
V = {nm: (la, lo) for nm, la, lo in volcs}

o.append('<defs>')
o.append(f'<clipPath id="land"><path d="{land_d}"/></clipPath>')
o.append(f'<pattern id="ice" width="1.8" height="1.8" patternUnits="userSpaceOnUse" patternTransform="rotate(-30)">'
         f'<line x1="0" y1="0.9" x2="0.8" y2="0.9" stroke="{GRAVEL}" stroke-width="0.18"/></pattern>')
o.append('</defs>')


# ---------- the graticule (each degree of latitude, every other degree of longitude); 19 W runs down the fold
for lat in range(63, 68):
    pts = [pr(lat, lo / 4) for lo in range(-27 * 4, -10 * 4)]
    o.append(f'<polyline points="{P(pts)}" fill="none" stroke="{GRAVEL}" stroke-width="0.16"/>')
for lon in range(-25, -11, 2):
    pts = [pr(la / 10, lon) for la in range(620, 675)]
    o.append(f'<polyline points="{P(pts)}" fill="none" stroke="{GRAVEL}" stroke-width="0.16"/>')
for lat in range(63, 67):
    # the label sits on the parallel at the left edge of the map
    lo = -24.0
    while pr(lat, lo)[0] > 2.5: lo -= 0.02
    x, y = pr(lat, lo)
    if 30 < y < H - 4: text(o, 2.5, y - 0.9, f'{lat}°N', 2.1, 'start', 'Oswald', 400, PALE, ls=0.3)
for lat in range(63, 67):
    lo = -14.0
    while pr(lat, lo)[0] < W - 2.5: lo += 0.02
    x, y = pr(lat, lo)
    if 100 < y < 300: text(o, W - 2.5, y - 0.9, f'{lat}°N', 2.1, 'end', 'Oswald', 400, PALE, ls=0.3)
for lon in range(-25, -11, 2):
    la = 62.6
    while pr(la, lon)[1] < H - 2.5: la -= 0.01
    x, y = pr(la, lon)
    if 6 < x < W - 6 and not (300 < x < 324): text(o, x, H - 2.5, f'{-lon}°W', 2.1, 'middle', 'Oswald', 400, PALE, ls=0.3)


# ---------- the plate boundary at sea, roughly: the Reykjanes Ridge to the south-west, and to the north the zone
# of faults from Öxarfjörður past Grímsey towards the Kolbeinsey Ridge
def dashed(pts_ll, col=RED, w=0.55, dash='2.2 1.4'):
    pts = catmull([pr(*p) for p in pts_ll])
    o.append(f'<polyline points="{P(pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-dasharray="{dash}"/>')
    return pts
ridge_sw = dashed([(62.75, -25.15), (63.2, -24.05), (63.733, -23.0), (63.80, -22.72)])
ridge_n = dashed([(66.12, -16.95), (66.22, -17.45), (66.36, -18.0), (66.55, -18.45), (66.95, -18.85)])


# ---------- land; the band; the ice; lakes; the coast
o.append(f'<path d="{land_d}" fill="{SAND}" stroke="none"/>')
zones = {
    'reykjanes': ['Reykjanes - Svartsengi', 'Fagradalsfjall', 'Krýsuvík', 'Brennisteinsfjöll', 'Hengill'],
    'western': ['Hengill', 'Hrómundartindur', 'Prestahnúkur', 'Langjökull', '@lj'],
    'eastern': ['Vestmannaeyjar', 'Katla', 'Torfajökull', '@laki', 'Grimsvötn', 'Bárðarbunga'],
    'northern': ['Bárðarbunga', 'Kverkfjöll', 'Askja', 'Fremrinámar', 'Krafla', 'Þeistareykir', '@coast'],
}
extra = {'@laki': (64.02, -18.25), '@coast': (66.12, -16.95), '@lj': (64.95, -19.55)}
band_w = {'reykjanes': 13, 'western': 19, 'eastern': 23, 'northern': 27}
o.append('<g clip-path="url(#land)" opacity="1">')
for z, names in zones.items():
    pts = catmull([pr(*(extra[nm] if nm.startswith('@') else V[nm])) for nm in names])
    o.append(f'<polyline points="{P(pts)}" fill="none" stroke="{PINK}" stroke-width="{band_w[z]}" stroke-linecap="round" stroke-linejoin="round"/>')
o.append('</g>')
o.append(f'<path d="{ice_d}" fill="#fff" stroke="none"/>')
o.append(f'<path d="{ice_d}" fill="url(#ice)" stroke="{PALE}" stroke-width="0.3"/>')
o.append(f'<path d="{lake_d}" fill="#fff" stroke="{INK}" stroke-width="0.2"/>')
o.append(f'<path d="{land_d}" fill="none" stroke="{INK}" stroke-width="0.3"/>')


# ---------- Þjórsá (Natural Earth rivers)
rivers = json.load(open(f'{NE}/ne_10m_rivers_lake_centerlines.geojson', encoding='utf-8'))['features']
thj = []
for f in rivers:
    if f['properties'].get('name') == 'Thjórsá' and f['geometry']:
        g = f['geometry']; lines = [g['coordinates']] if g['type'] == 'LineString' else g['coordinates']
        for ln in lines:
            pts = [pr(la, lo) for lo, la in ln]; thj += pts
            o.append(f'<polyline points="{P(pts)}" fill="none" stroke="{SOFT}" stroke-width="0.45"/>')


# ---------- Laki's crater row, as registered on page 4
lk = [pr(63.929, -18.447), pr(64.114, -18.088)]
o.append(f'<line x1="{lk[0][0]:.2f}" y1="{lk[0][1]:.2f}" x2="{lk[1][0]:.2f}" y2="{lk[1][1]:.2f}" stroke="{RED}" stroke-width="1.1" stroke-dasharray="1.3 0.55" stroke-linecap="butt"/>')


# ---------- the Arctic Circle, mid-2027
AC = 66 + 33/60 + 51/3600
ac_pts = [pr(AC, lo / 4) for lo in range(-27 * 4, -10 * 4)]
o.append(f'<polyline points="{P(ac_pts)}" fill="none" stroke="{INK}" stroke-width="0.4" stroke-dasharray="2.6 1.2"/>')


# ---------- volcanoes: all 33 volcanic systems on the Met Office's list
def tri(x, y, s=1.3, fill=INK):
    o.append(f'<path d="M{x-s:.2f},{y+s*0.72:.2f} L{x:.2f},{y-s:.2f} L{x+s:.2f},{y+s*0.72:.2f} Z" fill="{fill}" stroke="#fff" stroke-width="0.3"/>')
for nm, la, lo in volcs:
    tri(*pr(la, lo))


# ---------- names of the seas, the country, the ice, the plates
label(212.0, 404.0, 'NORTH ATLANTIC OCEAN', 5.0, 'Oswald', 400, PALE, ls=2.2)
label(37.0, 101.0, 'DENMARK STRAIT', 4.2, 'Oswald', 400, PALE, ls=1.8)
label(590.0, 117.0, 'NORWEGIAN SEA', 4.2, 'Oswald', 400, PALE, ls=1.8)
label(229.0, 181.0, 'I  C  E  L  A  N  D', 11.0, 'Fraunces', 600, GRAVEL, ls=3)
for nm, la, lo, size in (('VATNAJÖKULL', 64.42, -16.9, 4.4), ('LANGJÖKULL', 64.66, -20.1, 2.6)):
    label(*at(la, lo), nm, size, 'Oswald', 400, SOFT, ls=1.2 if size > 3 else 0.7, halo=True)
# Hofsjökull and Mýrdalsjökull straddle the fold: each name is set wholly on one page, clear of the cut
_, y = at(64.82, -18.82); label(FOLD + 3.0, y, 'HOFSJÖKULL', 2.6, 'Oswald', 400, SOFT, ls=0.7, anchor='start', halo=True)
_, y = at(63.66, -19.1); label(FOLD - 2.5, y, 'MÝRDALSJÖKULL', 2.4, 'Oswald', 400, SOFT, ls=0.5, anchor='end', halo=True)
x, y = at(66.16, -22.25); label(x, y, 'DRANGAJÖKULL', 2.4, 'Oswald', 400, SOFT, ls=0.7, halo=True)
text(o, x, y + 3.0, 'ice cap, not drawn', 2.0, 'middle', 'Newsreader', 400, SOFT, italic=True)
x, y = at(63.72, -19.62); text(o, x - 2.0, y + 3.6, 'Eyjafjallajökull', 2.3, 'end', 'Newsreader', 400, INK, italic=True)
x, y = at(64.815, -23.75); text(o, x, y + 4.0, 'Snæfellsjökull', 2.3, 'middle', 'Newsreader', 400, INK, italic=True)
# the plates
def plate_arrow(x, y, dx, lab, anchor):
    x2 = x + dx
    o.append(f'<line x1="{x:.2f}" y1="{y:.2f}" x2="{x2:.2f}" y2="{y:.2f}" stroke="{RED}" stroke-width="0.9"/>')
    sgn = 1 if dx > 0 else -1
    o.append(f'<path d="M{x2 + sgn*3.2:.2f},{y:.2f} L{x2:.2f},{y-1.8:.2f} L{x2:.2f},{y+1.8:.2f} Z" fill="{RED}"/>')
    tx = x2 + sgn * 5.0
    text(o, tx, y + 1.2, lab, 3.0, anchor, 'Oswald', 500, RED, ls=1.0, halo=True, hw=0.8)
ax, ay = 236.0, 205.0; plate_arrow(ax, ay, -14, 'NORTH AMERICAN PLATE', 'end')
bx, by = 440.0, 180.0; plate_arrow(bx, by, 14, 'EURASIAN PLATE', 'start')
text(o, ax - 19.0, ay + 4.8, 'The plates pull apart by a little', 2.4, 'end', 'Newsreader', 400, INK, italic=True)
text(o, ax - 19.0, ay + 7.7, 'under 2 cm a year', 2.4, 'end', 'Newsreader', 400, INK, italic=True)
# 19 mm a year (NHESS 2021) from the landnám tephra of about 871 to 2027: 1,156 years x 19 mm = 22 m (our sum)
text(o, bx + 19.0, by + 4.8, 'At that rate they have moved about', 2.4, 'start', 'Newsreader', 400, INK, italic=True)
text(o, bx + 19.0, by + 7.7, '22 metres apart since the first', 2.4, 'start', 'Newsreader', 400, INK, italic=True)
text(o, bx + 19.0, by + 10.6, 'settlers came, in the 870s', 2.4, 'start', 'Newsreader', 400, INK, italic=True)
# the Arctic Circle
x, y = at(AC, -21.0)
text(o, x, y - 1.4, 'ARCTIC CIRCLE', 2.5, 'middle', 'Oswald', 400, INK, ls=0.9, rotate=-3.2)
# Þjórsá
x, y = at(64.17, -19.32); text(o, x, y, 'Þjórsá', 2.3, 'middle', 'Newsreader', 400, SOFT, italic=True, rotate=-38)
# Laki


# ---------- volcanoes named (the numbered ones are named in their labels)
def vname(nm, dx, dy, anchor='start', s=None, la_lo=None):
    x, y = pr(*(la_lo or V[nm]))
    text(o, x + dx, y + dy, s or nm, 2.3, anchor, 'Newsreader', 400, INK, italic=True)
vname('Katla', -2.0, 1.0, 'end')   # west of its triangle, so the name stays on page 8
vname('Grimsvötn', 2.0, 1.0, s='Grímsvötn')
vname('Bárðarbunga', -2.0, 1.0, 'end')
vname('Krafla', 2.0, 1.0)
vname('Fagradalsfjall', -1.6, -2.0, 'end')
x, y = pr(64.017, -16.683)
text(o, x + 2.2, y + 1.0, 'Öræfajökull', 2.3, 'start', 'Newsreader', 400, INK, italic=True, hw=1.0)
text(o, x + 2.2, y + 3.9, 'Hvannadalshnúkur, 2,110 m,', 2.2, 'start', 'Newsreader', 400, INK, italic=True, hw=1.0)
text(o, x + 2.2, y + 6.6, 'the highest point', 2.2, 'start', 'Newsreader', 400, INK, italic=True, hw=1.0)


# ---------- towns for finding your way (unnumbered)
def town(nm, la, lo, side):
    x, y = pr(la, lo)
    o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="0.8" fill="{INK}" stroke="#fff" stroke-width="0.25"/>')
    dx, dy, anc = {'e': (1.8, 1.0, 'start'), 'w': (-1.8, 1.0, 'end'), 'n': (0, -1.9, 'middle'), 's': (0, 3.7, 'middle')}[side]
    text(o, x + dx, y + dy, nm, 2.8, anc, 'Newsreader', 400, INK, halo=True, hw=0.6)
for t in (('Akureyri', 65.667, -18.1, 'w'), ('Ísafjörður', 66.083, -23.15, 'w'), ('Húsavík', 66.042, -17.328, 'e'),
          ('Höfn', 64.269, -15.214, 'e'), ('Egilsstaðir', 65.283, -14.403, 'w')):
    town(*t)


# ---------- the numbered places
def marker(x, y, num, r=2.3, fs=2.7):
    o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r}" fill="{RED}" stroke="#fff" stroke-width="0.45"/>')
    text(o, x, y + fs * 0.36, str(num), fs, 'middle', 'Oswald', 600, '#fff')
OFF = {'e': (4.4, 0), 'w': (-4.4, 0), 'n': (0, -4.4), 's': (0, 4.4), 'ne': (3.3, -3.3), 'nw': (-3.3, -3.3),
       'se': (3.3, 3.3), 'sw': (-3.3, 3.3)}
def site(num, name, page, la, lo, side='e', dx=0, dy=0, tside=None, dot=True):
    x, y = pr(la, lo)
    if dot: o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="0.9" fill="{RED}" stroke="#fff" stroke-width="0.2"/>')
    mx_, my_ = x + OFF[side][0] + dx, y + OFF[side][1] + dy
    if dx or dy or side in ('n', 's', 'ne', 'nw', 'se', 'sw'):
        o.append(f'<line x1="{x:.2f}" y1="{y:.2f}" x2="{mx_:.2f}" y2="{my_:.2f}" stroke="{RED}" stroke-width="0.3"/>')
    marker(mx_, my_, num)
    ts = tside or ('w' if side in ('w', 'nw', 'sw') else 'e')
    if ts in ('e', 'w'):
        right = ts == 'e'; tx = mx_ + (3.2 if right else -3.2); anc = 'start' if right else 'end'
        text(o, tx, my_ + 0.2, name, 3.1, anc, 'Fraunces', 600, INK, halo=True, hw=0.7)
        text(o, tx, my_ + 3.4, page, 2.3, anc, 'Newsreader', 400, SOFT, italic=True, halo=True, hw=0.6)
    else:
        ty = my_ - 3.4 if ts == 'n' else my_ + 6.0
        text(o, mx_, ty - (3.0 if ts == 'n' else 0), name, 3.1, 'middle', 'Fraunces', 600, INK, halo=True, hw=0.7)
        text(o, mx_, ty + (0.2 if ts == 'n' else 3.2), page, 2.3, 'middle', 'Newsreader', 400, SOFT, italic=True, halo=True, hw=0.6)

# the capital: a square under its marker
cx, cy = pr(64.15, -21.95)
o.append(f'<rect x="{cx-1.3:.2f}" y="{cy-1.3:.2f}" width="2.6" height="2.6" fill="{INK}" stroke="#fff" stroke-width="0.3"/>')

PLACES = [
    (1, 'Heimaey', 'pages 1, 2, 10, 13, 16', 63.433, -20.283, 'e', 0, 0, None),
    (2, 'Þorlákshöfn', 'page 1', 63.86, -21.38, 's', 0, 2, None),
    (3, 'Grindavík', 'page 2', 63.844, -22.417, 's', 0, 3, 'e'),
    (4, 'Keflavík', 'pages 2, 11, 13', 64.017, -22.567, 'w', 0, 0, None),
    (5, 'Geysir', 'pages 3, 14', 64.317, -20.300, 'e', 0, 0, None),
    (6, 'Askja', 'page 3', 65.050, -16.783, 'e', 0, 0, None),
    (7, 'Reyðarfjörður', 'page 3', 65.017, -14.0, 'e', 2, 0, None),
    (8, 'Reykjavík', 'pages 3, 6, 7, 10–14, 16', 64.15, -21.95, 'n', 0, -1, 'w'),
    (9, 'Hekla', 'pages 3, 4, 14', 63.992, -19.667, 'w', 0, 0, None),
    (10, 'Laki’s craters', 'pages 4, 14', 64.02, -18.27, 'nw', -2, -2, 'w'),
    (11, 'Kirkjubæjarklaustur', 'page 4', 63.783, -18.067, 's', 0, 2, 'e'),
    (12, 'Reykjanes', 'pages 4, 5', 63.80, -22.70, 'w', 0, 0, None),
    (13, 'Surtsey', 'pages 2, 5', 63.299, -20.6, 'w', 0, 0, None),
    (14, 'Þingvellir', 'page 6', 64.25, -21.117, 'e', 0, 0, None),
    (15, 'Flatey', 'pages 7, 10', 65.372, -22.929, 'w', 0, 0, None),
    (16, 'Skálholt', 'page 7', 64.117, -20.533, 's', 0, 0, 'e'),
    (17, 'Reykholt', 'page 7', 64.667, -21.3, 'e', 0, 0, None),
    (18, 'Papey', 'page 10', 64.6, -14.183, 'e', 1, 0, None),
    (19, 'Brjánslækur', 'page 10', 65.517, -23.2, 's', 0, 0, 'e'),
    (20, 'Ingólfshöfði', 'page 10', 63.8, -16.65, 's', 0, 0, 'e'),
    (21, 'Hjörleifshöfði', 'page 10', 63.42, -18.76, 's', 0, 0, 'e'),
    (22, 'Hellnar', 'page 10', 64.75, -23.65, 's', 0, 1.0, 'e'),
    (23, 'Glaumbær', 'page 10', 65.617, -19.517, 'w', 0, 0, None),
    (24, 'Bessastaðir', 'page 11', 64.1, -22.0, 'w', 0, 0, None),
    (25, 'Eldey', 'page 13', 63.733, -22.933, 's', 0, 0.5, 'e'),
    (26, 'Grímsey', 'page 14', 66.55, -18.0, 'e', 0, 0, None),
]
for pl in PLACES: site(*pl)


# ---------- the key and the scale (bottom right, page 9)
KX, KY, KW, KH = 530.0, 314.0, 86.0, 98.0
o.append(f'<rect x="{KX:.2f}" y="{KY:.2f}" width="{KW:.2f}" height="{KH:.2f}" fill="#fff" stroke="{INK}" stroke-width="0.35"/>')
text(o, KX + 4, KY + 6.4, 'HOW TO READ THE MAP', 3.0, 'start', 'Oswald', 500, INK, ls=0.8)
def krow(i, draw, s1, s2=None):
    y = KY + 13.0 + i * 7.2; x = KX + 9
    draw(x, y)
    text(o, x + 7, y + (1.0 if not s2 else -0.3), s1, 2.6, 'start', 'Newsreader', 400, INK)
    if s2: text(o, x + 7, y + 2.6, s2, 2.6, 'start', 'Newsreader', 400, INK)
krow(0, lambda x, y: marker(x, y, 8), 'a place in this issue, numbered as in the', 'list on page 8')
krow(1, lambda x, y: (o.append(f'<rect x="{x-5:.2f}" y="{y-1.3:.2f}" width="2.6" height="2.6" fill="{INK}"/>'),
                      o.append(f'<circle cx="{x+2:.2f}" cy="{y:.2f}" r="0.8" fill="{INK}"/>')), 'the capital; another town, to find your way')
krow(2, lambda x, y: tri(x, y, 1.6), 'a volcanic system: all 33 on the Icelandic', 'Met Office’s list')
krow(3, lambda x, y: o.append(f'<rect x="{x-4:.2f}" y="{y-2.2:.2f}" width="8" height="4.4" fill="url(#ice)" stroke="{PALE}" stroke-width="0.3"/>'),
     'ice, as photographed from space in', 'August 2014')
krow(4, lambda x, y: (o.append(f'<rect x="{x-4:.2f}" y="{y-2.2:.2f}" width="8" height="4.4" fill="{PINK}"/>')),
     'where the two plates pull apart, drawn', 'roughly through the volcanic zones')
krow(5, lambda x, y: o.append(f'<line x1="{x-4:.2f}" y1="{y:.2f}" x2="{x+4:.2f}" y2="{y:.2f}" stroke="{RED}" stroke-width="0.55" stroke-dasharray="2.2 1.4"/>'),
     'the same boundary under the sea, roughly')
krow(6, lambda x, y: o.append(f'<line x1="{x-4:.2f}" y1="{y:.2f}" x2="{x+4:.2f}" y2="{y:.2f}" stroke="{INK}" stroke-width="0.4" stroke-dasharray="2.6 1.2"/>'),
     'the Arctic Circle in 2027; it moves north', 'about 15 metres a year')
sx0, sy0 = KX + 6, KY + 71
seg = 10 * K
for i in range(5):
    o.append(f'<rect x="{sx0 + i*seg:.2f}" y="{sy0:.2f}" width="{seg:.2f}" height="1.2" fill="{INK if i % 2 == 0 else "#fff"}" stroke="{INK}" stroke-width="0.22"/>')
for i in range(0, 6):
    text(o, sx0 + i*seg, sy0 - 1.1, str(i * 10), 2.1, 'middle', 'Oswald', 400, INK)
text(o, sx0 + 5*seg + 2, sy0 + 1.1, 'KM', 2.1, 'start', 'Oswald', 400, INK, ls=0.5)
text(o, KX + 4, KY + 79, 'One millimetre on this map is one kilometre', 2.4, 'start', 'Newsreader', 400, INK, italic=True)
text(o, KX + 4, KY + 82.2, 'on the ground: a scale of 1:1,000,000.', 2.4, 'start', 'Newsreader', 400, INK, italic=True)
text(o, KX + 4, KY + KH - 6.6, 'Lambert conformal conic projection, as used', 2.1, 'start', 'Newsreader', 400, SOFT, italic=True)
text(o, KX + 4, KY + KH - 3.8, 'by Iceland’s National Land Survey.', 2.1, 'start', 'Newsreader', 400, SOFT, italic=True)


# ---------- where Iceland is: a locator of the North Atlantic (top left, page 8)
LX, LY, LW, LH = 3.0, 3.0, 76.0, 72.0
o.append(f'<rect x="{LX:.2f}" y="{LY:.2f}" width="{LW:.2f}" height="{LH:.2f}" fill="#fff" stroke="{INK}" stroke-width="0.35"/>')
text(o, LX + 3.5, LY + 6.2, 'WHERE ICELAND IS', 3.0, 'start', 'Oswald', 500, INK, ls=0.8)
text(o, LX + 3.5, LY + 9.6, 'the shortest crossings, coast to coast', 2.2, 'start', 'Newsreader', 400, SOFT, italic=True)
def make_lcc(s1, s2, la0, lo0):
    a1, a2, a0, b0 = map(math.radians, (s1, s2, la0, lo0))
    nn = math.log(math.cos(a1) / math.cos(a2)) / math.log(math.tan(math.pi/4 + a2/2) / math.tan(math.pi/4 + a1/2))
    FF = math.cos(a1) * math.tan(math.pi/4 + a1/2) ** nn / nn; r0 = FF / math.tan(math.pi/4 + a0/2) ** nn
    def f(lat, lon):
        r = FF / math.tan(math.pi/4 + math.radians(lat)/2) ** nn; t = nn * (math.radians(lon) - b0)
        return r * math.sin(t), r0 - r * math.cos(t)
    return f
nal = make_lcc(58, 68, 63, -16)
bx0, by0, bw, bh = LX + 2, LY + 12, LW - 4, LH - 14
corners = [nal(a, b) for a, b in ((53.0, -44.0), (53.0, 12.0), (71.5, -44.0), (71.5, 12.0), (67.0, -15.0))]
cxs, cys = zip(*corners)
# fit the view on the box: Greenland's east coast to Norway, the Shetlands to the Arctic Circle and beyond
x_lo, x_hi = nal(64.0, -33.0)[0], nal(64.0, 8.5)[0]
y_lo, y_hi = nal(58.2, -12.0)[1], nal(70.6, -12.0)[1]
KL = min(bw / (x_hi - x_lo), bh / (y_hi - y_lo))
def pl(lat, lon):
    x, y = nal(lat, lon); return bx0 + bw / 2 + (x - (x_lo + x_hi) / 2) * KL, by0 + bh / 2 - (y - (y_lo + y_hi) / 2) * KL
o.append(f'<clipPath id="loc"><rect x="{bx0:.2f}" y="{by0:.2f}" width="{bw:.2f}" height="{bh:.2f}"/></clipPath>')
o.append('<g clip-path="url(#loc)">')
ne = json.load(open(f'{NE}/ne_10m_admin_0_countries.geojson', encoding='utf-8'))['features']
def nepolys(name):
    g = [f for f in ne if f['properties']['ADMIN'] == name][0]['geometry']
    return [g['coordinates']] if g['type'] == 'Polygon' else g['coordinates']
def ring_l(ring):
    pts, last = [], None
    for lo, la in ring:
        if not (-75 < lo < 40 and 45 < la < 85): continue
        x, y = pl(la, lo)
        if last is None or abs(x - last[0]) + abs(y - last[1]) >= 0.2: pts.append((x, y)); last = (x, y)
    return ('M' + ' L'.join(f'{a:.2f},{b:.2f}' for a, b in pts) + ' Z') if len(pts) > 2 else ''
for name in ('Greenland', 'Canada', 'Norway', 'Sweden', 'Finland', 'United Kingdom', 'Ireland', 'Denmark', 'Faroe Islands', 'Iceland'):
    d = ' '.join(ring_l(pg[0]) for pg in nepolys(name))
    fill, stroke, sw = (SAND, INK, 0.3) if name == 'Iceland' else (CRUMB, PALE, 0.25)
    o.append(f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
# the Arctic Circle
pts = [pl(AC, lo) for lo in range(-60, 40)]
o.append(f'<polyline points="{P(pts)}" fill="none" stroke="{INK}" stroke-width="0.25" stroke-dasharray="1.4 0.8"/>')
# the crossings: from the nearest point of Iceland's coast to the nearest point of each neighbour (our calculation from
# the 250 m coast and Natural Earth 1:10m); Greenland's figure is the National Land Survey's
cross = [((66.436, -23.099), (68.659, -26.417), '287 km', 'w'), ((64.586, -14.171), (62.107, -7.644), 'about 430 km', 'e'),
         ((64.848, -13.772), (60.557, -1.527), 'about 780 km', 'e'), ((65.064, -13.507), (62.191, 5.085), 'about 970 km', 'e')]
for a, b, lab, side in cross:
    p0, p1 = pl(*a), pl(*b)
    o.append(f'<line x1="{p0[0]:.2f}" y1="{p0[1]:.2f}" x2="{p1[0]:.2f}" y2="{p1[1]:.2f}" stroke="{RED}" stroke-width="0.4" stroke-dasharray="0.9 0.6"/>')
    o.append(f'<circle cx="{p1[0]:.2f}" cy="{p1[1]:.2f}" r="0.5" fill="{RED}"/>')
o.append('</g>')
def ll(lat, lon, s, size=2.1, fill=SOFT, anchor='middle', fam='Oswald', italic=False, ls=0.5, w=400):
    x, y = pl(lat, lon); text(o, x, y, s, size, anchor, fam, w, fill, italic, ls)
ll(68.9, -29.6, 'GREENLAND', 2.1, SOFT, 'middle')
text(o, *pl(68.25, -29.6), '287 km', 2.1, 'middle', 'Newsreader', 400, RED, True)
ll(62.85, -18.6, 'ICELAND', 2.2, INK, w=500)
x, y = pl(62.0, -7.0); text(o, x - 1.2, y + 3.2, 'FAROES', 1.9, 'end', 'Oswald', 400, SOFT, ls=0.4)
text(o, x - 1.2, y + 5.8, 'about 430 km', 2.0, 'end', 'Newsreader', 400, RED, True)
x, y = pl(60.4, -1.3); text(o, x - 1.4, y + 2.4, 'SHETLAND', 1.9, 'end', 'Oswald', 400, SOFT, ls=0.4)
text(o, x - 1.4, y + 5.0, 'about 780 km', 2.0, 'end', 'Newsreader', 400, RED, True)
x, y = pl(63.2, 5.6); text(o, x - 1.6, y - 3.4, 'NORWAY', 1.9, 'end', 'Oswald', 400, SOFT, ls=0.4)
text(o, x - 1.6, y - 0.8, 'about 970 km', 2.0, 'end', 'Newsreader', 400, RED, True)
x, y = pl(AC, -26.0); text(o, x, y - 0.8, 'ARCTIC CIRCLE', 1.7, 'middle', 'Oswald', 400, SOFT, ls=0.4)


# ---------- guides for the page blocks (proofs only)
if os.environ.get('GUIDES'):
    for gx, gy, gw, gh in ((2, 232, 98, 186), (522, 2, 98, 92)):
        o.append(f'<rect x="{gx}" y="{gy}" width="{gw}" height="{gh}" fill="#fff" fill-opacity="0.85" stroke="{RED}" stroke-width="0.4" stroke-dasharray="2 1"/>')

finish(o, OUT, 'wall_map')

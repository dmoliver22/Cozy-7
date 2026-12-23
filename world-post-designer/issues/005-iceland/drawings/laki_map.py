"""Page 4: the Laki lava of 1783, and where its front stood on each date, from the priest's diary.

Redrawn in our own style from the facts mapped in T. Thordarson, S. Self, N. Óskarsson & T. Hulsebosch,
"Sulfur, chlorine, and fluorine degassing ... of the 1783-1784 AD Laki (Skaftár Fires) eruption in Iceland",
Bulletin of Volcanology 58 (1996), Fig. 1, whose dated flow fronts are "reconstructed according to descriptions
given by Reverend Jón Steingrímsson (1783, 1788)". The outlines (laki_data.json) were taken from that figure's
lava and front areas and are in its pixel space (19.2 px a kilometre, north up).
Placed on the ground through Kirkjubæjarklaustur, put on the river about 2 km below the lava's eastern tip, as
Jón describes; the coast and Vatnajökull are drawn from real data in that frame: the coast from the OSM-derived
250 m coastline (© OpenStreetMap contributors, ODbL), the ice edge from our trace of a NASA MODIS image.
Approximate to a kilometre or two: a picture of the story, not a survey.
"""
import json, math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from common import start, finish, text, P, INK, RED, SOFT, PALE, SAND, CRUMB

CLAY = '#e6dcc6'; GRAVEL = '#d3cbbb'
GEO = os.environ.get('GEO', '/tmp/claude-0/s/504754327388/scratchpad/issue005/geo')
W, H, o = start('154x196')
o.pop(2)
D = json.load(open(os.path.join(HERE, 'laki_data.json')))

X0, Y0 = 106.0, 22.0                     # top-left of the drawing, in figure pixels
K = W / (1062.0 - X0)                    # mm a pixel
PXKM = 19.2                              # figure pixels a kilometre (its 5 km bar)
KLA = (742.0, 816.0)                     # Kirkjubæjarklaustur, figure pixels
KLA_LL = (-18.052, 63.789)
def t(x, y): return ((x - X0) * K, (y - Y0) * K)
def T(pts): return [t(x, y) for x, y in pts]
def ll(lon, lat):
    x = KLA[0] + (lon - KLA_LL[0]) * 111.32 * math.cos(math.radians(lat)) * PXKM
    y = KLA[1] + (KLA_LL[1] - lat) * 111.2 * PXKM
    return t(x, y)
def chaikin(pts, n=2, closed=True):
    for _ in range(n):
        q = []
        m = len(pts) if closed else len(pts) - 1
        for i in range(m):
            (x1, y1), (x2, y2) = pts[i], pts[(i + 1) % len(pts)]
            q += [(0.75 * x1 + 0.25 * x2, 0.75 * y1 + 0.25 * y2), (0.25 * x1 + 0.75 * x2, 0.25 * y1 + 0.75 * y2)]
        if not closed: q = [pts[0]] + q + [pts[-1]]
        pts = q
    return pts
def path(rings, n=2):
    d = ''
    for r in rings:
        pts = chaikin(T(r), n)
        d += 'M ' + ' L '.join(f'{x:.2f} {y:.2f}' for x, y in pts) + ' Z '
    return d

o.append('<defs>')
o.append(f'<clipPath id="frame"><rect x="0" y="0" width="{W:.2f}" height="{H:.2f}"/></clipPath>')
o.append(f'<pattern id="lava" width="1.6" height="1.6" patternUnits="userSpaceOnUse"><rect width="1.6" height="1.6" fill="{SOFT}"/>'
         f'<circle cx="0.4" cy="0.5" r="0.16" fill="{PALE}"/><circle cx="1.2" cy="1.3" r="0.12" fill="{PALE}"/></pattern>')
o.append(f'<pattern id="ice" width="2.4" height="2.4" patternUnits="userSpaceOnUse" patternTransform="rotate(-30)"><rect width="2.4" height="2.4" fill="#ffffff"/>'
         f'<line x1="0" y1="1.2" x2="1.1" y2="1.2" stroke="{GRAVEL}" stroke-width="0.22"/></pattern>')
o.append('</defs>')
o.append('<g clip-path="url(#frame)">')

# ---------- sea, land, ice ----------
o.append(f'<rect x="0" y="0" width="{W:.2f}" height="{H:.2f}" fill="#ffffff"/>')
for i in range(0, int(H / 2.2) + 1):
    y = 1.1 + i * 2.2
    o.append(f'<line x1="0" y1="{y:.2f}" x2="{W:.2f}" y2="{y:.2f}" stroke="{SAND}" stroke-width="0.35"/>')
g = json.load(open(os.path.join(GEO, 'iceland_250m.geojson')))
for poly in g['geometry']['coordinates']:
    ring = poly[0]
    if len(ring) < 12 or not any(-19.2 < x < -17.0 and 63.3 < y < 64.5 for x, y in ring): continue
    o.append(f'<polygon points="{P([ll(x, y) for x, y in ring])}" fill="{SAND}" stroke="{SOFT}" stroke-width="0.3"/>')
# the ice edge as the same figure draws it (the 1990s edge), so that the lava meets it as it should
ice = [(775, 10), (770, 32), (760, 50), (748, 70), (743, 90), (748, 110), (752, 130), (760, 150), (775, 168), (795, 180),
       (820, 195), (845, 205), (870, 212), (895, 216), (920, 214), (945, 205), (970, 192), (995, 175), (1020, 155),
       (1045, 135), (1075, 118), (1075, 10)]
o.append(f'<path d="M ' + ' L '.join(f'{x:.2f} {y:.2f}' for x, y in chaikin(T(ice), 2)) + f' Z" fill="url(#ice)" stroke="{PALE}" stroke-width="0.4"/>')

# ---------- rivers (figure pixels, traced) ----------
rivers = [
    [(700, 833), (720, 826), (745, 822), (770, 821), (795, 825), (818, 830), (835, 840), (850, 850), (868, 868), (885, 885),
     (905, 905), (925, 918), (950, 932), (972, 958), (990, 990), (1008, 1020), (1022, 1045)],                 # Skaftá, lowland
    [(686, 713), (705, 728), (725, 745), (742, 768), (765, 772), (795, 778), (818, 790), (838, 812), (850, 828)],   # tributary
    [(985, 735), (985, 770), (990, 803), (996, 825), (1002, 848), (1008, 872), (1014, 900), (1022, 930), (1035, 965)],  # Hverfisfljót
    [(300, 990), (318, 997), (328, 1012), (338, 1035), (345, 1052)],
]
for r in rivers:
    o.append(f'<polyline points="{P(chaikin(T(r), 2, False))}" fill="none" stroke="{SOFT}" stroke-width="0.4"/>')

# ---------- the lava of 1783-84, and the dated fronts ----------
o.append(f'<path d="{path(D["lava"])}" fill="url(#lava)" fill-rule="evenodd" stroke="{INK}" stroke-width="0.25"/>')
for k, rings in D.items():
    if not k.startswith('front_'): continue
    o.append(f'<path d="{path(rings, 2)}" fill="{RED}" stroke="#ffffff" stroke-width="0.25"/>')

# ---------- the crater row: through the figure's two "Laki fissures" pointers, 27 km long ----------
(ax, ay), (bx, by) = (480, 390), (600, 250)
mx, my = (ax + bx) / 2, (ay + by) / 2
ux, uy = (bx - ax), (by - ay); L = math.hypot(ux, uy); ux, uy = ux / L, uy / L
half = 13.5 * PXKM
sw = (mx - ux * half, my - uy * half); ne = (mx + ux * half, my + uy * half)
gap = 0.6 * PXKM
segs = [(sw, (mx - ux * gap, my - uy * gap)), ((mx + ux * gap + 12, my + uy * gap - 6), (ne[0] + 12, ne[1] - 6))]
for (p, q) in segs:
    (x1, y1), (x2, y2) = t(*p), t(*q)
    o.append(f'<line x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" stroke="#ffffff" stroke-width="1.6"/>')
    o.append(f'<line x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" stroke="{RED}" stroke-width="0.95" stroke-dasharray="1.6 0.7" stroke-linecap="butt"/>')
lx, ly = t(mx + 14, my + 10)
o.append(f'<path d="M {lx-2.2:.2f} {ly+1.2:.2f} Q {lx:.2f} {ly-1.8:.2f} {lx+2.2:.2f} {ly+1.2:.2f} Z" fill="{GRAVEL}" stroke="{INK}" stroke-width="0.25"/>')

# ---------- places ----------
kx, ky = t(*KLA)
sx, sy = t(716, 824)
o.append(f'<path d="M {sx-1.1:.2f} {sy+0.8:.2f} L {sx:.2f} {sy-1.2:.2f} L {sx+1.1:.2f} {sy+0.8:.2f} Z" fill="{INK}"/>')
# where the lava stopped, 20 July
px_, py_ = t(703, 832)
o.append(f'<line x1="{px_ - 0.3:.2f}" y1="{py_ - 2.2:.2f}" x2="{px_ + 0.9:.2f}" y2="{py_ + 2.0:.2f}" stroke="{INK}" stroke-width="0.8" stroke-linecap="butt"/>')
# the church
o.append(f'<rect x="{kx-1.15:.2f}" y="{ky-0.7:.2f}" width="2.3" height="1.6" fill="#ffffff" stroke="{INK}" stroke-width="0.3"/>')
o.append(f'<path d="M {kx-1.35:.2f} {ky-0.6:.2f} L {kx:.2f} {ky-1.9:.2f} L {kx+1.35:.2f} {ky-0.6:.2f}" fill="{INK}" stroke="none"/>')
o.append(f'<line x1="{kx:.2f}" y1="{ky-1.9:.2f}" x2="{kx:.2f}" y2="{ky-3.2:.2f}" stroke="{INK}" stroke-width="0.25"/>')
o.append(f'<line x1="{kx-0.5:.2f}" y1="{ky-2.75:.2f}" x2="{kx+0.5:.2f}" y2="{ky-2.75:.2f}" stroke="{INK}" stroke-width="0.25"/>')

# ---------- labels ----------
def halo(x, y, s, size, anchor='start', fam='Oswald', weight=600, fill=INK, italic=False, ls=0.2, rotate=None, sw=0.7):
    st = ' font-style="italic"' if italic else ''
    tr = f' transform="rotate({rotate} {x:.2f} {y:.2f})"' if rotate is not None else ''
    o.append(f'<text x="{x:.2f}" y="{y:.2f}" text-anchor="{anchor}" font-size="{size}" font-family="{fam}" font-weight="{weight}" '
             f'fill="{fill}" letter-spacing="{ls}" stroke="#ffffff" stroke-width="{sw}" paint-order="stroke"{st}{tr}>{s}</text>')
def lab(px, py, s, size=2.2, **kw):
    x, y = t(px, py); halo(x, y, s, size, **kw)
def note(px, py, s, size=2.15, **kw):
    x, y = t(px, py); halo(x, y, s, size, fam='Newsreader', weight=400, italic=True, ls=0, **kw)
def lead(p, q, col=RED, w=0.25):
    (x1, y1), (x2, y2) = t(*p), t(*q)
    o.append(f'<line x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" stroke="{col}" stroke-width="{w}"/>')

# title block, top left
text(o, 4, 8.5, 'THE FIRE’S ADVANCE', size=5.2, fam='Oswald', weight=600, ls=0.4)
text(o, 4, 13.2, 'Where the front of the lava stood on', size=2.75, italic=True)
text(o, 4, 16.6, 'each date, June to August 1783, worked', size=2.75, italic=True)
text(o, 4, 20.0, 'out from the priest’s own account', size=2.75, italic=True)

lab(905, 110, 'VATNAJÖKULL', size=2.6, fill=SOFT, ls=0.8, anchor='middle', weight=500)
note(905, 126, 'the ice cap', size=2.0, anchor='middle', fill=SOFT)

# crater row
lab(132, 262, 'THE CRATER ROW', size=2.3, anchor='start', fill=RED, ls=0.35)
note(132, 277, '27 km long, about 140 craters,', size=2.0, anchor='start')
note(132, 290, 'opened in ten stretches from 8 June.', size=2.0, anchor='start')
lead((268, 296), (430, 440))
lab(mx + 40, my + 34, 'LAKI', size=2.0, anchor='start', ls=0.4)

# the two branches
bxw, byw = t(226, 470)
halo(bxw, byw, 'WEST, DOWN THE SKAFTÁ GORGE', 2.05, anchor='middle', rotate=-78, ls=0.35, fill=INK)
bxe, bye = t(768, 575)
halo(bxe, bye, 'EAST, DOWN THE HVERFISFLJÓT GORGE', 2.05, anchor='middle', rotate=66, ls=0.35, fill=INK)

# dates, from the figure: (label point, text, anchor, leader to)
dates = [
    ((262, 645), '18 JUNE', 'end', (318, 660)),
    ((300, 862), '12 JUNE', 'end', (360, 880)),
    ((470, 885), '14 JUNE', 'middle', (480, 930)),
    ((585, 1210), '12 JULY', 'start', (470, 1160)),
    ((690, 1003), '21 JUNE', 'start', (640, 1050)),
    ((760, 1168), '22 JUNE', 'middle', (745, 1135)),
    ((670, 955), '12 JULY', 'start', (640, 935)),
    ((790, 318), '3 AUGUST', 'start', (735, 335)),
    ((950, 548), '7 AUGUST', 'start', (905, 585)),
    ((962, 772), '9 AUGUST', 'middle', (962, 738)),
]
for (px, py), s, anc, to in dates:
    lead((px + (4 if anc == 'end' else -4 if anc == 'start' else 0), py - 8), to)
    lab(px, py, s, size=2.1, anchor=anc, fill=RED, ls=0.3)

# the stop and the church
lab(560, 790, '20 JULY: IT STOPS', size=2.3, anchor='end', fill=INK, ls=0.3)
note(560, 805, 'during the priest’s “fire mass”', size=2.0, anchor='end')
lead((563, 793), (698, 830), col=INK, w=0.25)
lab(760, 798, 'KIRKJUBÆJARKLAUSTUR', size=2.2, anchor='start', ls=0.25)
note(760, 812, 'the church', size=2.0, anchor='start')
note(722, 845, 'Systrastapi', size=1.8, anchor='start')

bxs, bys = t(1022, 1150)
halo(bxs, bys, 'NORTH ATLANTIC', 2.1, anchor='middle', rotate=-55, ls=0.6, fill=SOFT, weight=500)

# scale bar and north arrow, bottom left
sx0, sy0 = 4, H - 6
km = PXKM * K
o.append(f'<rect x="{sx0:.2f}" y="{sy0:.2f}" width="{5*km:.2f}" height="0.9" fill="{INK}"/>')
o.append(f'<rect x="{sx0+5*km:.2f}" y="{sy0:.2f}" width="{5*km:.2f}" height="0.9" fill="#ffffff" stroke="{INK}" stroke-width="0.2"/>')
for v in (0, 5, 10):
    text(o, sx0 + v * km, sy0 - 1.0, f'{v}', size=1.9, anchor='middle', fam='Oswald')
text(o, sx0 + 10 * km + 1.5, sy0 + 0.9, 'km', size=1.9, fam='Oswald')
nx, ny = sx0 + 10 * km + 9, sy0 + 1
o.append(f'<path d="M {nx:.2f} {ny-5:.2f} L {nx+1.3:.2f} {ny:.2f} L {nx:.2f} {ny-1:.2f} L {nx-1.3:.2f} {ny:.2f} Z" fill="{INK}"/>')
text(o, nx, ny - 5.8, 'N', size=2.0, anchor='middle', fam='Oswald', weight=600)

# ---------- inset: locator and key, in the open ground between the branches ----------
ix, iy = t(455, 455)
iw, ih = 38.0, 23.0
ic = json.load(open(os.path.join(GEO, 'iceland_1km.geojson')))
geom = ic['geometry'] if 'geometry' in ic else ic['features'][0]['geometry']
polys = geom['coordinates'] if geom['type'] == 'MultiPolygon' else [geom['coordinates']]
def il(lon, lat):
    return (ix + (lon + 24.6) / 11.4 * iw, iy + (66.6 - lat) / 3.3 * ih)
o.append(f'<rect x="{ix-1:.2f}" y="{iy-1:.2f}" width="{iw+2:.2f}" height="{ih+2:.2f}" fill="#ffffff" stroke="{SOFT}" stroke-width="0.2"/>')
for p in polys:
    if len(p[0]) < 8: continue
    o.append(f'<polygon points="{P([il(x, y) for x, y in p[0]])}" fill="{SAND}" stroke="{SOFT}" stroke-width="0.2"/>')
(a1, b1), (a2, b2) = il(-18.75, 64.30), il(-17.55, 63.55)
o.append(f'<rect x="{a1:.2f}" y="{b1:.2f}" width="{a2-a1:.2f}" height="{b2-b1:.2f}" fill="none" stroke="{RED}" stroke-width="0.45"/>')
rx, ry = il(-21.9, 64.14)
o.append(f'<circle cx="{rx:.2f}" cy="{ry:.2f}" r="0.45" fill="{INK}"/>')
halo(rx + 1.0, ry + 2.6, 'Reykjavík', 1.7, fam='Newsreader', weight=400, ls=0, sw=0.5)
text(o, ix + iw / 2, iy + ih + 3.4, 'ICELAND', size=1.9, anchor='middle', fam='Oswald', weight=500, ls=0.6, fill=SOFT)

kx0, ky0 = ix, iy + ih + 8
rows = [('lava', 'Lava of 1783–84'), ('front', 'The front on the date shown'), ('row', 'The crater row')]
for i, (kind, s) in enumerate(rows):
    yy = ky0 + i * 4.2
    if kind == 'lava':
        o.append(f'<rect x="{kx0:.2f}" y="{yy-2:.2f}" width="4" height="2.6" fill="url(#lava)" stroke="{INK}" stroke-width="0.2"/>')
    elif kind == 'front':
        o.append(f'<rect x="{kx0:.2f}" y="{yy-2:.2f}" width="4" height="2.6" fill="{RED}"/>')
    else:
        o.append(f'<line x1="{kx0:.2f}" y1="{yy-0.7:.2f}" x2="{kx0+4:.2f}" y2="{yy-0.7:.2f}" stroke="{RED}" stroke-width="0.95" stroke-dasharray="1.6 0.7" stroke-linecap="butt"/>')
    text(o, kx0 + 5.5, yy, s, size=2.2)
o.append('</g>')
finish(o, sys.argv[1] if len(sys.argv) > 1 else 'laki_map.svg', 'laki_map')

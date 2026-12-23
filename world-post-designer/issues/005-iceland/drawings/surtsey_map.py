"""Page 5: Surtsey at its largest (1967) and at the latest survey (2019), with the two sister islands that came and went.

Outlines: redrawn in our own style from Óskarsson, Jónsson, Hjartarson et al. (2020), "Erosion and sedimentation in
Surtsey island quantified from new DEMs", Surtsey Research 14: 63-77, Fig. 3 (the 1967 and 2019 shorelines), via
surtsey_outlines.json (extracted with scratchpad/scripts/surt_extract.py; areas 2.71 and 1.23 km2 against the published
2.66 and 1.25). Syrtlingur (0.6 km ENE, 1965) and Jólnir (0.9 km SW, 1965-66): surtsey.is; positions and sizes approximate,
drawn as circles of their greatest area (0.15 and 0.3 km2). Locator coast: © OpenStreetMap contributors (ODbL).
"""
import json, math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from common import start, finish, text, P, INK, RED, SOFT, PALE, SAND, CRUMB
GRAVEL = '#d3cbbb'; CLAY = '#e6dcc6'
GEO = os.environ.get('GEO', '/tmp/claude-0/s/504754327388/scratchpad/issue005/geo')

W, H, o = start('101.33x141')
o.pop(2)
d = json.load(open(os.path.join(HERE, 'surtsey_outlines.json')))
o67, o19 = d['y1967']['pts'], d['y2019']['pts']
xs = [p[0] for p in o67]; ys = [p[1] for p in o67]
cx, cy = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2
M = 1 / 40.0        # mm per metre: 1 mm = 40 m
OX, OY = 52.0, 64.0  # where the 1967 island's centre sits on the page
def t(x, y): return (OX + (x - cx) * M, OY + (y - cy) * M)
def chaikin(pts, n=2):
    for _ in range(n):
        q = []
        for i in range(len(pts)):
            (x1, y1), (x2, y2) = pts[i], pts[(i + 1) % len(pts)]
            q += [(0.75 * x1 + 0.25 * x2, 0.75 * y1 + 0.25 * y2), (0.25 * x1 + 0.75 * x2, 0.25 * y1 + 0.75 * y2)]
        pts = q
    return pts
def halo(x, y, s, size, anchor='start', fam='Oswald', weight=600, fill=INK, italic=False, ls=0.2, sw=0.7):
    st = ' font-style="italic"' if italic else ''
    o.append(f'<text x="{x:.2f}" y="{y:.2f}" text-anchor="{anchor}" font-size="{size}" font-family="{fam}" font-weight="{weight}" '
             f'fill="{fill}" letter-spacing="{ls}" stroke="#ffffff" stroke-width="{sw}" paint-order="stroke"{st}>{s}</text>')

o.append(f'<rect x="0" y="0" width="{W:.2f}" height="{H:.2f}" fill="#ffffff"/>')
for k in range(-30, 60):
    yy = k * 2.6
    o.append(f'<line x1="0" y1="{yy:.2f}" x2="{W:.2f}" y2="{yy + W * 0.0:.2f}" stroke="{SAND}" stroke-width="0.35"/>')

# 1967 shoreline: the island at its largest
p67 = chaikin([t(*p) for p in o67])
o.append(f'<polygon points="{P(p67)}" fill="{CRUMB}" stroke="{SOFT}" stroke-width="0.35" stroke-dasharray="1.1 0.7"/>')
# 2019 shoreline: what is left
p19 = chaikin([t(*p) for p in o19])
o.append(f'<polygon points="{P(p19)}" fill="{CLAY}" stroke="{INK}" stroke-width="0.45"/>')

# the sister islands, as circles of their greatest area, approximate
def ghost(bearing, dist_m, area_km2, name, lines, anchor, lx, ly):
    # from the 1967 centre, out to the shore along the bearing, then dist_m beyond it
    ang = math.radians(bearing)
    ux, uy = math.sin(ang), -math.cos(ang)
    # find the shore: furthest 1967 point roughly along that direction
    best = max(o67, key=lambda p: (p[0] - cx) * ux + (p[1] - cy) * uy - 0.6 * abs((p[0] - cx) * uy - (p[1] - cy) * ux))
    r = math.sqrt(area_km2 * 1e6 / math.pi)
    sx, sy = best[0] + ux * (dist_m + r), best[1] + uy * (dist_m + r)
    gx, gy = t(sx, sy)
    o.append(f'<circle cx="{gx:.2f}" cy="{gy:.2f}" r="{r * M:.2f}" fill="none" stroke="{RED}" stroke-width="0.4" stroke-dasharray="0.9 0.6"/>')
    halo(gx + lx, gy + ly, name, 2.5, anchor=anchor, fill=RED, ls=0.3)
    for i, s in enumerate(lines):
        halo(gx + lx, gy + ly + 3.2 + i * 3.0, s, 2.2, anchor=anchor, fam='Newsreader', weight=400, italic=True, ls=0, sw=0.6)
ghost(67, 600, 0.15, 'SYRTLINGUR', ['rose May 1965,', 'gone in October'], 'end', 5.0, -12.5)
ghost(225, 900, 0.30, 'JÓLNIR', ['rose at Christmas 1965,', 'gone by October 1966'], 'start', 9.5, -1.0)

# labels on the island
bx = [p[0] for p in p19]; by = [p[1] for p in p19]
mx, my = sum(bx) / len(bx), sum(by) / len(by)
halo(mx, my - 2.0, 'SURTSEY', 3.4, anchor='middle', ls=0.5)
halo(mx, my + 2.2, '2019: 1.25 km²', 2.4, anchor='middle', fam='Newsreader', weight=400, italic=True, ls=0, sw=0.6)
# the lost ground, to the south-west
sx = min(p[0] for p in p67) + 6.0
lpx, lpy = OX - 15.0, OY + 8.0
o.append(f'<circle cx="{lpx:.2f}" cy="{lpy:.2f}" r="0.5" fill="{SOFT}"/>')
o.append(f'<line x1="{lpx:.2f}" y1="{lpy:.2f}" x2="13.0" y2="{OY - 4.5:.2f}" stroke="{SOFT}" stroke-width="0.25"/>')
halo(3.0, OY - 10.0, 'LOST TO THE SEA', 2.2, anchor='start', fill=SOFT, ls=0.25)
halo(3.0, OY - 7.0, 'since 1967, mostly lava', 2.1, anchor='start', fam='Newsreader', weight=400, italic=True, fill=SOFT, ls=0, sw=0.6)

# title and key, top left
text(o, 2.5, 6.0, 'AN ISLAND SHRINKING', size=4.0, fam='Oswald', weight=600, ls=0.4)
text(o, 2.5, 10.4, 'Surtsey at its largest and today', size=2.5, italic=True)
ky = 15.5
o.append(f'<rect x="2.5" y="{ky - 2.2:.2f}" width="5" height="3" fill="{CRUMB}" stroke="{SOFT}" stroke-width="0.35" stroke-dasharray="1.1 0.7"/>')
text(o, 9.0, ky, '1967: 2.7 km², the eruption over', size=2.3)
o.append(f'<rect x="2.5" y="{ky + 2.0:.2f}" width="5" height="3" fill="{CLAY}" stroke="{INK}" stroke-width="0.45"/>')
text(o, 9.0, ky + 4.2, '2019: 1.25 km², the latest survey', size=2.3)
o.append(f'<circle cx="5.0" cy="{ky + 7.7:.2f}" r="1.5" fill="none" stroke="{RED}" stroke-width="0.4" stroke-dasharray="0.9 0.6"/>')
text(o, 9.0, ky + 8.4, 'Sister islands, places approximate', size=2.3)

# scale bar and north arrow, bottom right
sbx, sby = 4.0, 32.0
L = 500 * M
o.append(f'<rect x="{sbx:.2f}" y="{sby:.2f}" width="{L / 2:.2f}" height="1.0" fill="{INK}"/>')
o.append(f'<rect x="{sbx + L / 2:.2f}" y="{sby:.2f}" width="{L / 2:.2f}" height="1.0" fill="#ffffff" stroke="{INK}" stroke-width="0.25"/>')
for v, xx in ((0, sbx), (250, sbx + L / 2), (500, sbx + L)):
    text(o, xx, sby - 1.0, f'{v}', size=2.0, anchor='middle', fam='Oswald', weight=400)
text(o, sbx + L + 1.5, sby + 1.0, 'm', size=2.0, fam='Oswald', weight=400)
nx, ny = sbx + L + 9.0, sby + 1.0
o.append(f'<path d="M {nx:.2f} {ny - 6:.2f} L {nx + 1.3:.2f} {ny - 1:.2f} L {nx:.2f} {ny - 2:.2f} L {nx - 1.3:.2f} {ny - 1:.2f} Z" fill="{INK}"/>')
text(o, nx, ny - 6.8, 'N', size=2.0, anchor='middle', fam='Oswald', weight=600)

# locator: the south coast, Heimaey and Surtsey
lx0, ly0, lw, lh = W - 42.5, H - 32.5, 40.0, 30.0
o.append(f'<rect x="{lx0:.2f}" y="{ly0:.2f}" width="{lw:.2f}" height="{lh:.2f}" fill="#ffffff" stroke="{SOFT}" stroke-width="0.25"/>')
LON0, LON1, LAT0, LAT1 = -20.9, -19.5, 63.22, 63.66
def ll(lon, lat):
    return (lx0 + (lon - LON0) / (LON1 - LON0) * lw, ly0 + (LAT1 - lat) / (LAT1 - LAT0) * lh)
o.append(f'<clipPath id="loc"><rect x="{lx0:.2f}" y="{ly0:.2f}" width="{lw:.2f}" height="{lh:.2f}"/></clipPath><g clip-path="url(#loc)">')
g = json.load(open(os.path.join(GEO, 'iceland_250m.geojson')))
geom = g['geometry'] if 'geometry' in g else g['features'][0]['geometry']
for poly in geom['coordinates']:
    ring = poly[0]
    if not any(LON0 - 0.5 < a < LON1 + 0.5 and LAT0 - 0.3 < b < LAT1 + 0.3 for a, b in ring): continue
    if len(ring) < 4: continue
    o.append(f'<polygon points="{P([ll(a, b) for a, b in ring])}" fill="{SAND}" stroke="{SOFT}" stroke-width="0.2"/>')
o.append('</g>')
hx, hy = ll(-20.27, 63.43)
sx_, sy_ = ll(-20.605, 63.303)
o.append(f'<circle cx="{sx_:.2f}" cy="{sy_:.2f}" r="1.6" fill="none" stroke="{RED}" stroke-width="0.4"/>')
text(o, sx_ + 2.4, sy_ + 0.8, 'Surtsey', size=2.1, fill=RED, fam='Oswald', weight=600)
text(o, hx + 2.4, hy + 0.8, 'Heimaey', size=2.1, fam='Oswald', weight=500)
text(o, lx0 + lw - 1.5, ly0 + 4.0, 'ICELAND', size=2.0, anchor='end', fam='Oswald', weight=500, fill=SOFT, ls=0.5)
text(o, lx0 + lw - 1.5, ly0 + lh - 1.6, '18 km from Heimaey', size=2.0, anchor='end', italic=True, fill=SOFT)
finish(o, sys.argv[1] if len(sys.argv) > 1 else 'surtsey_map.svg', 'surtsey_map')

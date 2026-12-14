"""A soda loaf cut into four farls, and the bastible it was baked in. Default 154 x 100 mm; env SIZE=WxH.  python3 -I loaf.py out.svg"""
import sys, os, math, random; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
random.seed(7)
W, H, o = start('154x100')
t = lambda *a, **k: text(o, *a, **k)
# ---- the loaf, left: a round cake, domed, with the cross cut deep and the farls parting
cx, cy = 44.0, 55.0; rx, ry = 27.0, 12.0; wall = 10.0
o.append(f'<ellipse cx="{cx}" cy="{cy+wall+2.5:.2f}" rx="{rx+3:.2f}" ry="{ry*0.45:.2f}" fill="{SAND}" opacity="0.8"/>')      # shadow on the board
# side wall
o.append(f'<path d="M{cx-rx:.2f},{cy} A{rx},{ry} 0 0 0 {cx+rx:.2f},{cy} V{cy+wall:.2f} A{rx},{ry} 0 0 1 {cx-rx:.2f},{cy+wall:.2f} Z" fill="{SAND}" stroke="{INK}" stroke-width="0.45"/>')
# crust top, domed: the top ellipse sits a little above the wall line
o.append(f'<path d="M{cx-rx:.2f},{cy} C{cx-rx:.2f},{cy-ry*1.9:.2f} {cx+rx:.2f},{cy-ry*1.9:.2f} {cx+rx:.2f},{cy} A{rx},{ry} 0 0 1 {cx-rx:.2f},{cy} Z" fill="#efe6d2" stroke="{INK}" stroke-width="0.45"/>')
# the cross: two cuts across the top, opened by the oven, each drawn as a dark gap with crumb showing
def cut(path_pts, width):
    d = f'M{P(path_pts[:1])} C{P(path_pts[1:])}'
    o.append(f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{width+0.6:.2f}"/>')
    o.append(f'<path d="{d}" fill="none" stroke="{CRUMB}" stroke-width="{width:.2f}"/>')
cut([(cx-rx+2, cy-0.5), (cx-rx*0.4, cy-ry*1.05), (cx+rx*0.4, cy-ry*1.05), (cx+rx-2, cy-0.5)], 1.6)
cut([(cx, cy-ry*1.42), (cx+0.3, cy-ry*0.9), (cx-0.3, cy-ry*0.2), (cx, cy+ry*0.95)], 1.6)
# crust texture: a few cracks and a dusting of flour
for k in range(9):
    a = random.uniform(0.2, math.pi - 0.2); r = random.uniform(0.45, 0.85)
    x = cx + math.cos(a) * rx * r; y = cy - math.sin(a) * ry * 1.2 * r
    o.append(f'<path d="M{x:.2f},{y:.2f} l{random.uniform(-2,2):.2f},{random.uniform(0.5,1.6):.2f}" fill="none" stroke="{INK}" stroke-width="0.25"/>')
for k in range(60):
    a = random.uniform(0, 2 * math.pi); r = random.uniform(0, 1)
    x = cx + math.cos(a) * rx * 0.9 * r; y = cy - math.sin(a) * ry * 1.0 * r - ry * 0.3
    o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{random.uniform(0.12,0.3):.2f}" fill="#fff" stroke="{PALE}" stroke-width="0.12"/>')
# one farl taken out and laid in front, point towards the reader, showing its two cut faces
fx, fy, fh = 24.0, 88.0, 7.0
lc, rc = (fx - 15.0, fy - 9.0), (fx + 13.0, fy - 10.5)
def quad(a, b, c, d, fill): o.append(f'<path d="M{P([a, b, c, d])} Z" fill="{fill}" stroke="{INK}" stroke-width="0.45"/>')
o.append(f'<path d="M{lc[0]:.2f},{lc[1]+fh:.2f} Q{fx-1:.2f},{fy-22:.2f} {rc[0]:.2f},{rc[1]+fh:.2f} L{rc[0]:.2f},{rc[1]:.2f} Q{fx-1:.2f},{fy-22-fh:.2f} {lc[0]:.2f},{lc[1]:.2f} Z" fill="{SAND}" stroke="{INK}" stroke-width="0.45"/>')
o.append(f'<path d="M{lc[0]:.2f},{lc[1]:.2f} Q{fx-1:.2f},{fy-22-fh:.2f} {rc[0]:.2f},{rc[1]:.2f} L{fx:.2f},{fy:.2f} Z" fill="#efe6d2" stroke="{INK}" stroke-width="0.45"/>')
quad((fx, fy), lc, (lc[0], lc[1] + fh), (fx, fy + fh), CRUMB)
quad((fx, fy), rc, (rc[0], rc[1] + fh), (fx, fy + fh), CRUMB)
for corner in (lc, rc):      # the crumb: open, uneven holes on each cut face
    for k in range(34):
        u, v = random.uniform(0.06, 0.94), random.uniform(0.1, 0.9)
        x = fx + (corner[0] - fx) * u; y = fy + (corner[1] - fy) * u + fh * v
        o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{random.uniform(0.15,0.45):.2f}" fill="none" stroke="{PALE}" stroke-width="0.2"/>')
o.append(f'<ellipse cx="{fx-1:.2f}" cy="{fy+fh+1.5:.2f}" rx="17" ry="2.2" fill="{SAND}" opacity="0.6"/>')
# ---- the bastible, right: a lidded three-legged pot in the embers, with embers on the lid
bx, by = 118.0, 63.0            # centre of the pot, at the rim
pw, ph = 22.0, 17.0             # half width at the belly; depth below the rim
o.append(f'<ellipse cx="{bx}" cy="{by+ph+6:.2f}" rx="{pw+9:.2f}" ry="5.5" fill="{SAND}" opacity="0.9"/>')     # the bed of embers
for k in range(26):             # embers in the hearth
    a = random.uniform(0, 2 * math.pi); r = random.uniform(0.3, 1)
    x = bx + math.cos(a) * (pw + 8) * r; y = by + ph + 6 + math.sin(a) * 4.6 * r
    glow = random.random() < 0.35
    o.append(f'<path d="M{x:.2f},{y:.2f} l{random.uniform(1,2.2):.2f},{random.uniform(-0.8,0.4):.2f} l{random.uniform(-0.3,0.8):.2f},{random.uniform(0.8,1.4):.2f} l{random.uniform(-2,-1):.2f},{random.uniform(-0.2,0.5):.2f} Z" fill="{"#fff" if not glow else RED}" fill-opacity="{0.85 if glow else 1}" stroke="{INK}" stroke-width="0.3"/>')
# legs
for dx in (-pw * 0.62, 0, pw * 0.62):
    o.append(f'<path d="M{bx+dx-1.3:.2f},{by+ph-1.5:.2f} L{bx+dx-1.0:.2f},{by+ph+5.5:.2f} H{bx+dx+1.0:.2f} L{bx+dx+1.3:.2f},{by+ph-1.5:.2f} Z" fill="{INK}" stroke="{INK}" stroke-width="0.3"/>')
# body: a cauldron profile, wider than the rim, round at the bottom
body = (f'M{bx-pw*0.82:.2f},{by:.2f} C{bx-pw*1.08:.2f},{by+ph*0.1:.2f} {bx-pw*1.05:.2f},{by+ph*0.75:.2f} {bx-pw*0.6:.2f},{by+ph:.2f} '
        f'C{bx-pw*0.3:.2f},{by+ph*1.1:.2f} {bx+pw*0.3:.2f},{by+ph*1.1:.2f} {bx+pw*0.6:.2f},{by+ph:.2f} '
        f'C{bx+pw*1.05:.2f},{by+ph*0.75:.2f} {bx+pw*1.08:.2f},{by+ph*0.1:.2f} {bx+pw*0.82:.2f},{by:.2f} Z')
o.append(f'<path d="{body}" fill="{SAND}" stroke="{INK}" stroke-width="0.5"/>')
# a highlight band of hatching to make it read as black iron, without filling it black
for k in range(14):
    y = by + 2 + k * 1.1
    half = pw * (0.95 - 0.25 * (k / 14) ** 2)
    o.append(f'<line x1="{bx-half+2:.2f}" y1="{y:.2f}" x2="{bx+half-6-k*0.6:.2f}" y2="{y+0.2:.2f}" stroke="{INK}" stroke-width="0.22" opacity="0.55"/>')
# the rim and the lid: a flat lid with a raised edge, a ring handle, and a heap of embers on top
o.append(f'<ellipse cx="{bx}" cy="{by}" rx="{pw*0.86:.2f}" ry="4.2" fill="{SAND}" stroke="{INK}" stroke-width="0.5"/>')
o.append(f'<ellipse cx="{bx}" cy="{by-0.9:.2f}" rx="{pw*0.80:.2f}" ry="3.6" fill="#e9e3d3" stroke="{INK}" stroke-width="0.4"/>')
o.append(f'<path d="M{bx-2.2:.2f},{by-1.4:.2f} a2.2,1.6 0 1 1 4.4,0" fill="none" stroke="{INK}" stroke-width="0.7"/>')
for k in range(30):             # embers on the lid
    a = random.uniform(0, 2 * math.pi); r = random.uniform(0.15, 1)
    x = bx + math.cos(a) * pw * 0.68 * r; y = by - 1.2 + math.sin(a) * 2.6 * r
    if abs(x - bx) < 3 and y < by - 0.5: continue
    glow = random.random() < 0.4
    o.append(f'<path d="M{x:.2f},{y:.2f} l{random.uniform(0.9,1.8):.2f},{random.uniform(-0.6,0.3):.2f} l{random.uniform(-0.2,0.6):.2f},{random.uniform(0.6,1.1):.2f} l{random.uniform(-1.6,-0.8):.2f},{random.uniform(-0.1,0.4):.2f} Z" fill="{"#fff" if not glow else RED}" fill-opacity="{0.85 if glow else 1}" stroke="{INK}" stroke-width="0.3"/>')
# the bail handle, standing up from two lugs at the rim
o.append(f'<path d="M{bx-pw*0.84:.2f},{by+0.5:.2f} C{bx-pw*0.9:.2f},{by-20:.2f} {bx+pw*0.9:.2f},{by-20:.2f} {bx+pw*0.84:.2f},{by+0.5:.2f}" fill="none" stroke="{INK}" stroke-width="0.9"/>')
for sx in (-1, 1):
    o.append(f'<circle cx="{bx+sx*pw*0.84:.2f}" cy="{by+0.6:.2f}" r="1.1" fill="{SAND}" stroke="{INK}" stroke-width="0.4"/>')
# a bit of smoke / heat, three faint curls
for dx in (-8, 0, 8):
    o.append(f'<path d="M{bx+dx:.2f},{by-5:.2f} c-1.5,-2 1.5,-4 0,-6 c-1.2,-1.6 1,-3 0.4,-4.5" fill="none" stroke="{PALE}" stroke-width="0.3"/>')
# ---- labels
t(cx - rx, 12.0, 'SODA BREAD', 3.2, 'start', 'Oswald', 500, INK, ls=1.0)
t(cx - rx, 16.4, 'A CAKE CUT INTO FOUR FARLS', 2.4, 'start', 'Oswald', 500, RED, ls=0.6)
for i, line in enumerate(['Flour, buttermilk, bread soda and salt; no yeast and no waiting.', 'The soda and the sour milk meet, the gas lifts the dough, and the cross,',
                          'cut deep before baking, lets the heat into the middle. It also lets the', 'fairies out, people said, which costs nothing to believe.']):
    t(cx - rx, 20.6 + 2.9 * i, line, 2.0, 'start', italic=True, fill=SOFT)
o.append(f'<line x1="{cx+rx*0.55:.2f}" y1="{cy-ry*1.0:.2f}" x2="{cx+rx+3:.2f}" y2="{cy-ry-7:.2f}" stroke="{RED}" stroke-width="0.3"/>')
t(cx + rx + 4, cy - ry - 6.3, 'the cross, cut deep', 2.0, 'start', italic=True, fill=RED)
t(fx + 18, fy + 4.5, 'a farl: one quarter of the cake', 2.0, 'start', italic=True, fill=SOFT)
t(bx, 12.0, 'THE BASTIBLE', 3.2, 'middle', 'Oswald', 500, INK, ls=1.0)
t(bx, 16.4, 'THE OVEN OF THE OPEN HEARTH', 2.4, 'middle', 'Oswald', 500, RED, ls=0.6)
for i, line in enumerate(['A lidded iron pot on three legs, set in the embers; more embers', 'are heaped on the lid, so the loaf bakes from above and below.',
                          'It hung from the crane over the fire for stews, and stood in the', 'ash for bread. Every cabin had one. Many are still in use.']):
    t(bx, 20.6 + 2.9 * i, line, 2.0, 'middle', italic=True, fill=SOFT)
o.append(f'<line x1="{bx+pw*0.5:.2f}" y1="{by-3.6:.2f}" x2="{bx+pw+6:.2f}" y2="{by-12:.2f}" stroke="{RED}" stroke-width="0.3"/>')
t(bx + pw + 7, by - 12 + 0.7, 'embers on the lid', 2.0, 'start', italic=True, fill=RED)
o.append(f'<line x1="{bx-pw*0.62-1.5:.2f}" y1="{by+ph+1:.2f}" x2="{bx-pw-4:.2f}" y2="{by+ph-4:.2f}" stroke="{RED}" stroke-width="0.3"/>')
t(bx - pw - 5, by + ph - 3.3, 'three legs stand it in the ash', 2.0, 'end', italic=True, fill=RED)
t(W - 4, H - 2.8, 'Drawn for this issue. Not to scale: a bastible for a household loaf is about 30 cm across.', 1.8, 'end', italic=True, fill=PALE)
finish(o, sys.argv[1], 'loaf')

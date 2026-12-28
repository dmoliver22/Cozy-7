"""Page 6: the Leaning Tower of Pisa and the ground under it, as it stood in 1990, drawn to scale for the issue.
After J. B. Burland, M. Jamiolkowski and C. Viggiani, "The stabilisation of the Leaning Tower of Pisa", Soils and Foundations 43(5), 2003:
the cornice heights and the shape of the axis are read from their Fig. 5, the order names from Fig. 1, the soil layers from Figs. 2 and 14,
the lead, cables and drills from pp. 70-76. The radii of the shaft (7.7 m) and bell chamber (5.7 m) are proportions, not measurements.
North is on the left; the tower leans to the right (south).
Run: python3 p06_tower.py out.svg"""
import sys, os, math
sys.path.insert(0, os.path.dirname(__file__))
from common import INK, RED, SOFT, PALE, SAND, CRUMB, CLAY, GRAVEL, start, text, P, finish

W, H, o = start('101.33x427')
o[1] = f'<rect width="{W}" height="{H}" fill="#fff"/>'
frame = o.pop(2)

S, XMIN, YMAX, TOP = 3.45, -13.4, 56.0, 24.0
def D(X, Y): return (( X - XMIN) * S, TOP + (YMAX - Y) * S)
def DP(pts): return P([D(x, y) for x, y in pts])

def wrap(s, n):
    out, cur = [], ''
    for w in s.split(' '):
        if cur and len(cur) + 1 + len(w) > n: out.append(cur); cur = w
        else: cur = (cur + ' ' + w).strip()
    return out + [cur]

# ---------- the tower's frame (1990): plinth centre, tilt of the plinth
A0 = math.radians(5.5)
P0 = (0.0, -1.0)
U = (math.sin(A0), math.cos(A0))          # up the plinth normal
V = (math.cos(A0), -math.sin(A0))         # across the plinth, to the south
def PF(h, off): return (P0[0] + h * U[0] + off * V[0], P0[1] + h * U[1] + off * V[1])
# Fig. 5: offset of the axis from the normal to the plinth, at the cornices C1..C7 (h above the plinth, m)
HS = [0, 10.9, 16.6, 22.5, 28.5, 34.0, 40.0, 46.1, 47.2]
OF = [0, 0.16, 0.29, 0.51, 0.87, 0.62, 0.0, -0.82, -1.17]
# the masons laid each course level when they built it, so the courses tilt less as the tower rises
TI = [5.5, 5.5, 5.5, 5.5, 5.6, 5.3, 5.1, 5.0, 5.0]
def interp(xs, ys, x):
    if x <= xs[0]: return ys[0]
    for i in range(len(xs) - 1):
        if x <= xs[i + 1]:
            t = (x - xs[i]) / (xs[i + 1] - xs[i]); return ys[i] + t * (ys[i + 1] - ys[i])
    return ys[-1]
def C(h): return PF(h, interp(HS, OF, h))
def E(h):
    t = math.radians(interp(HS, TI, h)); return (math.cos(t), -math.sin(t))
def at(h, u):
    """the point on the course at height h, u metres across it (south positive)"""
    c, e = C(h), E(h); return (c[0] + u * e[0], c[1] + u * e[1])
def band(h1, h2, r1, r2=None):
    r2 = r1 if r2 is None else r2
    return [at(h1, -r1), at(h1, r1), at(h2, r2), at(h2, -r2)]

R = 7.7          # the shaft, to the line of the columns
RC = 8.05        # the cornices
RF = 9.8         # the foundation ring: 19.6 m across

# ---------- the ground
GX0, GX1 = XMIN - 1, XMIN + W / S + 1
def dish(X, depth, top):
    return top - depth * math.exp(-((X - 0.6) ** 2) / (2 * 8.5 ** 2))
def layer(top_fn, bot_fn, fill, n=60):
    xs = [GX0 + (GX1 - GX0) * i / n for i in range(n + 1)]
    pts = [(x, top_fn(x)) for x in xs] + [(x, bot_fn(x)) for x in reversed(xs)]
    o.append(f'<polygon points="{DP(pts)}" fill="{fill}" stroke="none"/>')
    o.append(f'<polyline points="{DP([(x, top_fn(x)) for x in xs])}" fill="none" stroke="{INK}" stroke-width="0.18"/>')
YB = -45.0
LAY = [  # (top, bottom, fill, texture)
    (lambda x: 0.0, lambda x: dish(x, 3.0, -8.0), CLAY, 'dots'),
    (lambda x: dish(x, 3.0, -8.0), lambda x: dish(x, 3.0, -10.0), SAND, 'sand'),
    (lambda x: dish(x, 3.0, -10.0), lambda x: dish(x, 1.6, -19.0), GRAVEL, 'clay'),
    (lambda x: dish(x, 1.6, -19.0), lambda x: dish(x, 1.0, -25.5), CLAY, 'clay'),
    (lambda x: dish(x, 1.0, -25.5), lambda x: dish(x, 0.8, -27.5), SAND, 'sand'),
    (lambda x: dish(x, 0.8, -27.5), lambda x: dish(x, 0.3, -43.0), GRAVEL, 'clay'),
    (lambda x: dish(x, 0.3, -43.0), lambda x: YB, SAND, 'sand'),
]
import random
random.seed(6)
o.append('<g>')
for top, bot, fill, tex in LAY:
    layer(top, bot, fill)
    # texture, kept inside the layer
    if tex == 'clay':
        y = top(0) - 1.1
        for i in range(400):
            x = GX0 + random.random() * (GX1 - GX0); yy = bot(x) + random.random() * (top(x) - bot(x))
            if top(x) - yy < 0.5 or yy - bot(x) < 0.5: continue
            a, b = D(x, yy)
            o.append(f'<line x1="{a:.2f}" y1="{b:.2f}" x2="{a + 1.4:.2f}" y2="{b:.2f}" stroke="{SOFT}" stroke-width="0.14"/>')
    else:
        k = 900 if tex == 'sand' else 700
        for i in range(k):
            x = GX0 + random.random() * (GX1 - GX0); yy = bot(x) + random.random() * (top(x) - bot(x))
            if top(x) - yy < 0.25 or yy - bot(x) < 0.25: continue
            a, b = D(x, yy)
            r = 0.16 if tex == 'sand' else 0.12
            o.append(f'<circle cx="{a:.2f}" cy="{b:.2f}" r="{r}" fill="{SOFT if tex == "sand" else PALE}"/>')
o.append('</g>')
a, b = D(GX0, YB); o.append(f'<line x1="0" y1="{b:.2f}" x2="{W}" y2="{b:.2f}" stroke="{INK}" stroke-width="0.25"/>')

# the catino: the walkway dug round the foot in 1838
CW, CF = 12.4, -2.1
o.append(f'<polygon points="{DP([(-CW, 0.05), (CW, 0.05), (CW, CF), (-CW, CF)])}" fill="#fff"/>')
for sx in (-1, 1):
    x0 = sx * CW
    o.append(f'<polygon points="{DP([(x0, 0.25), (x0 + sx * 0.5, 0.25), (x0 + sx * 0.5, CF - 0.3), (x0, CF - 0.3)])}" fill="{PALE}" stroke="{INK}" stroke-width="0.15"/>')
o.append(f'<line x1="{D(-CW, CF)[0]:.2f}" y1="{D(-CW, CF)[1]:.2f}" x2="{D(CW, CF)[0]:.2f}" y2="{D(CW, CF)[1]:.2f}" stroke="{INK}" stroke-width="0.2"/>')
# the square
o.append(f'<line x1="0" y1="{D(0, 0)[1]:.2f}" x2="{D(-CW, 0)[0]:.2f}" y2="{D(0, 0)[1]:.2f}" stroke="{INK}" stroke-width="0.3"/>')
o.append(f'<line x1="{D(CW, 0)[0]:.2f}" y1="{D(0, 0)[1]:.2f}" x2="{W}" y2="{D(0, 0)[1]:.2f}" stroke="{INK}" stroke-width="0.3"/>')
# water table, 1-2 m down
WT = -1.5
o.append(f'<line x1="0" y1="{D(0, WT)[1]:.2f}" x2="{W}" y2="{D(0, WT)[1]:.2f}" stroke="{INK}" stroke-width="0.16" stroke-dasharray="0.9 0.7"/>')
# water lying in the south end of the walkway, below the water table
o.append(f'<polygon points="{DP([(8.3, WT), (CW, WT), (CW, CF), (9.0, CF)])}" fill="{PALE}" opacity="0.55"/>')

# ---------- the drills, 1999-2001: inclined tubes under the north side
for i, (y0, xe) in enumerate([(-1.3, -8.4), (-1.9, -7.3), (-2.5, -6.2)]):
    x0 = GX0
    ye = y0 - (xe - x0) * math.tan(math.radians(20))
    a0, b0 = D(x0, y0); a1, b1 = D(xe, ye)
    o.append(f'<line x1="{a0:.2f}" y1="{b0:.2f}" x2="{a1:.2f}" y2="{b1:.2f}" stroke="{INK}" stroke-width="0.75"/>')
    o.append(f'<line x1="{a0:.2f}" y1="{b0:.2f}" x2="{a1:.2f}" y2="{b1:.2f}" stroke="{CRUMB}" stroke-width="0.35"/>')
    o.append(f'<ellipse cx="{a1 + 0.5:.2f}" cy="{b1 + 0.15:.2f}" rx="1.1" ry="0.55" fill="#fff" stroke="{INK}" stroke-width="0.15" stroke-dasharray="0.4 0.3"/>')

# ---------- the foundation and plinth
o.append(f'<polygon points="{DP(band(-3.0, 0.0, RF))}" fill="{GRAVEL}" stroke="{INK}" stroke-width="0.3"/>')
for hh in (-2.0, -1.0):
    a1, b1 = D(*at(hh, -RF)); a2, b2 = D(*at(hh, RF))
    o.append(f'<line x1="{a1:.2f}" y1="{b1:.2f}" x2="{a2:.2f}" y2="{b2:.2f}" stroke="{SOFT}" stroke-width="0.12"/>')
o.append(f'<polygon points="{DP(band(0.0, 0.45, 8.6))}" fill="{CRUMB}" stroke="{INK}" stroke-width="0.2"/>')
o.append(f'<polygon points="{DP(band(0.45, 0.9, 8.3))}" fill="{CRUMB}" stroke="{INK}" stroke-width="0.2"/>')

# ---------- the shaft
def shade(h1, h2, r):
    # roundness: darker bands at both edges
    for f0, f1, col in ((-1.0, -0.86, CLAY), (0.78, 0.9, SAND), (0.9, 1.0, CLAY)):
        o.append(f'<polygon points="{DP([at(h1, r * f0), at(h1, r * f1), at(h2, r * f1), at(h2, r * f0)])}" fill="{col}"/>')
def outline(h1, h2, r, w=0.3):
    o.append(f'<polygon points="{DP(band(h1, h2, r))}" fill="none" stroke="{INK}" stroke-width="{w}"/>')

# 1st order: wall with a blind arcade
H1 = 10.9
o.append(f'<polygon points="{DP(band(0.9, H1, R))}" fill="{CRUMB}"/>')
shade(0.9, H1, R)
for k in range(15):
    phi = math.radians(-90 + 12 + 24 * k)
    if abs(phi) >= math.radians(89): continue
    u = R * math.sin(phi)
    a1, b1 = D(*at(1.4, u)); a2, b2 = D(*at(8.6, u))
    o.append(f'<line x1="{a1:.2f}" y1="{b1:.2f}" x2="{a2:.2f}" y2="{b2:.2f}" stroke="{INK}" stroke-width="0.28"/>')
def arch(h, u1, u2, rise, n=14):
    m = (u1 + u2) / 2; w = (u2 - u1) / 2
    return [at(h + rise * math.sin(math.pi * i / n), m - w * math.cos(math.pi * i / n)) for i in range(n + 1)]
phis = [math.radians(-90 + 12 + 24 * k) for k in range(8)]
us = [R * math.sin(f) for f in phis]
for u1, u2 in zip(us, us[1:]):
    o.append(f'<polyline points="{DP(arch(8.6, u1, u2, R * math.sin(math.radians(12))))}" fill="none" stroke="{INK}" stroke-width="0.22"/>')
outline(0.9, H1, R)

# loggias: orders 2 to 7
def loggia(h1, h2):
    o.append(f'<polygon points="{DP(band(h1, h2, R - 0.2))}" fill="{CLAY}"/>')
    # inner wall, a little darker towards the edges
    for f0, f1 in ((-1, -0.8), (0.8, 1)):
        o.append(f'<polygon points="{DP([at(h1, R * f0), at(h1, R * f1), at(h2, R * f1), at(h2, R * f0)])}" fill="{GRAVEL}"/>')
    top = h2 - 1.0
    cols = [R * math.sin(math.radians(-90 + 6 + 12 * k)) for k in range(15)]
    # spandrels and arches
    rise = R * math.sin(math.radians(6)) * 0.95
    spring = top - 0.15 - rise
    pts = [at(top, -R)]
    for u1, u2 in zip(cols, cols[1:]):
        pts += arch(spring, u1, u2, rise, 10)
    pts += [at(top, R), at(h2, R), at(h2, -R)]
    o.append(f'<polygon points="{DP(pts)}" fill="{CRUMB}" stroke="{INK}" stroke-width="0.16"/>')
    for u in cols:
        wcol = 0.34 * math.cos(math.asin(max(-1, min(1, u / R)))) + 0.08
        o.append(f'<polygon points="{DP([at(h1 + 0.35, u - wcol), at(h1 + 0.35, u + wcol), at(spring, u + wcol), at(spring, u - wcol)])}" fill="{CRUMB}" stroke="{INK}" stroke-width="0.12"/>')
    # the parapet at the foot of the loggia
    o.append(f'<polygon points="{DP(band(h1, h1 + 0.35, R))}" fill="{CRUMB}" stroke="{INK}" stroke-width="0.14"/>')
    outline(h1, h2, R, 0.28)
def cornice(h, r=RC, t=0.5):
    o.append(f'<polygon points="{DP(band(h - t / 2, h + t / 2, r))}" fill="{CRUMB}" stroke="{INK}" stroke-width="0.22"/>')

CORN = [10.9, 16.6, 22.5, 28.5, 34.0, 40.0, 46.1]
for h1, h2 in zip(CORN, CORN[1:]):
    loggia(h1 + 0.25, h2 - 0.25)
for h in CORN[:-1]:
    cornice(h)
# the 7th cornice: the wide gallery under the bell chamber
o.append(f'<polygon points="{DP(band(45.85, 47.2, 8.5, 8.7))}" fill="{CRUMB}" stroke="{INK}" stroke-width="0.25"/>')
a1, b1 = D(*at(46.55, -8.55)); a2, b2 = D(*at(46.55, 8.65))
o.append(f'<line x1="{a1:.2f}" y1="{b1:.2f}" x2="{a2:.2f}" y2="{b2:.2f}" stroke="{INK}" stroke-width="0.12"/>')

# the stair opening on the south side, just above the first cornice
so = [at(11.6, 6.35), at(11.6, 7.25), at(14.3, 7.25), at(14.3, 6.35)]
o.append(f'<polygon points="{DP(so)}" fill="{INK}"/>')

# steel rings round the first gallery (the second order), where the stone on the leaning side was most squeezed
for hh in (12.2, 13.4, 14.6):
    pts = [at(hh, R * math.sin(math.radians(a))) for a in range(-88, 89, 8)]
    o.append(f'<polyline points="{DP(pts)}" fill="none" stroke="{RED}" stroke-width="0.36"/>')

# ---------- the bell chamber: set back towards the north, and built straighter
B0, B1 = (1.34, 46.1), (1.79, 53.48)
TB = math.radians(3.6)
EB = (math.cos(TB), -math.sin(TB))
RB = 5.7
def bat(t, u):
    c = (B0[0] + t * (B1[0] - B0[0]), B0[1] + t * (B1[1] - B0[1])); return (c[0] + u * EB[0], c[1] + u * EB[1])
bb = [bat(0.0, -RB), bat(0.0, RB), bat(1.0, RB), bat(1.0, -RB)]
o.append(f'<polygon points="{DP(bb)}" fill="{CRUMB}"/>')
for f0, f1, col in ((-1.0, -0.84, CLAY), (0.8, 0.9, SAND), (0.9, 1.0, CLAY)):
    o.append(f'<polygon points="{DP([bat(0.0, RB * f0), bat(0.0, RB * f1), bat(1.0, RB * f1), bat(1.0, RB * f0)])}" fill="{col}"/>')
for k in range(6):
    phi = math.radians(-75 + 30 * k)
    u = RB * math.sin(phi); w = 0.85 * math.cos(phi) + 0.15
    head = [bat(0.72 + 0.11 * math.sin(math.pi * i / 10), u - w * math.cos(math.pi * i / 10)) for i in range(11)]
    pts = [bat(0.2, u - w), bat(0.2, u + w)] + list(reversed(head))
    o.append(f'<polygon points="{DP(pts)}" fill="{GRAVEL}" stroke="{INK}" stroke-width="0.16"/>')
o.append(f'<polygon points="{DP(bb)}" fill="none" stroke="{INK}" stroke-width="0.3"/>')
# its crown and rail
cr = [bat(1.0, -RB - 0.35), bat(1.0, RB + 0.35), bat(1.07, RB + 0.35), bat(1.07, -RB - 0.35)]
o.append(f'<polygon points="{DP(cr)}" fill="{CRUMB}" stroke="{INK}" stroke-width="0.22"/>')
for k in range(13):
    u = -RB + k * (2 * RB / 12)
    a1, b1 = D(*bat(1.07, u)); a2, b2 = D(*bat(1.17, u))
    o.append(f'<line x1="{a1:.2f}" y1="{b1:.2f}" x2="{a2:.2f}" y2="{b2:.2f}" stroke="{INK}" stroke-width="0.14"/>')
a1, b1 = D(*bat(1.17, -RB)); a2, b2 = D(*bat(1.17, RB))
o.append(f'<line x1="{a1:.2f}" y1="{b1:.2f}" x2="{a2:.2f}" y2="{b2:.2f}" stroke="{INK}" stroke-width="0.2"/>')

# ---------- the lead on the north side (1993-94), on its concrete ring
o.append(f'<polygon points="{DP([(-11.0, -1.15), (-6.0, -0.75), (-6.0, -0.25), (-11.0, -0.65)])}" fill="{PALE}" stroke="{INK}" stroke-width="0.2"/>')
for row in range(4):
    for j in range(4):
        x0 = -10.8 + j * 1.2 + (0.3 if row % 2 else 0)
        if x0 + 1.05 > -6.0: continue
        y0 = -0.65 + 0.04 * (x0 + 11) + row * 0.55
        o.append(f'<polygon points="{DP([(x0, y0), (x0 + 1.1, y0 + 0.09), (x0 + 1.1, y0 + 0.6), (x0, y0 + 0.51)])}" fill="{GRAVEL}" stroke="{INK}" stroke-width="0.16"/>')

# ---------- the safety cables (1998-2001), from the third order to anchors 105 m away
for dy in (0.0, 0.7):
    p1 = at(19.6 + dy, -R); y_end = p1[1] - (p1[0] - XMIN) * (p1[1] / 105.0)
    a1, b1 = D(*p1); a2, b2 = D(XMIN, y_end)
    o.append(f'<line x1="{a1:.2f}" y1="{b1:.2f}" x2="{a2:.2f}" y2="{b2:.2f}" stroke="{INK}" stroke-width="0.25"/>')

# ---------- the lean: a vertical through the plinth's centre, and the tilt
a1, b1 = D(*P0); a2, b2 = D(P0[0], P0[1] + 17)
o.append(f'<line x1="{a1:.2f}" y1="{b1:.2f}" x2="{a2:.2f}" y2="{b2:.2f}" stroke="{RED}" stroke-width="0.3" stroke-dasharray="1.2 0.8"/>')
a3, b3 = D(*PF(17.1, 0))
o.append(f'<line x1="{a1:.2f}" y1="{b1:.2f}" x2="{a3:.2f}" y2="{b3:.2f}" stroke="{RED}" stroke-width="0.3" stroke-dasharray="1.2 0.8"/>')
rr = 7.5 * S
ang = A0
o.append(f'<path d="M{a1:.2f},{b1 - rr:.2f} A{rr:.2f},{rr:.2f} 0 0 1 {a1 + rr * math.sin(ang):.2f},{b1 - rr * math.cos(ang):.2f}" fill="none" stroke="{RED}" stroke-width="0.3"/>')
text(o, a1 + 0.6, b1 - rr - 1.4, '5½°', 3.0, 'middle', 'Oswald', 600, RED, halo=CRUMB, hw=0.8)

# a plumb line from the seventh cornice, as Cresy and Taylor measured it in 1817
pt = at(46.5, 8.7)
a1, b1 = D(*pt); a2, b2 = D(pt[0], 0.4)
o.append(f'<line x1="{a1:.2f}" y1="{b1 + 0.3:.2f}" x2="{a2:.2f}" y2="{b2:.2f}" stroke="{INK}" stroke-width="0.18"/>')
o.append(f'<polygon points="{P([(a2 - 0.7, b2 - 1.6), (a2 + 0.7, b2 - 1.6), (a2, b2)])}" fill="{INK}"/>')

# ---------- labels
H_1178 = 22.5 + (28.5 - 22.5) / 3
def stopline(h, label1, label2, y_off=0.0):
    pts = [at(h, -R - 0.3), at(h, R + 0.3)]
    o.append(f'<polyline points="{DP(pts)}" fill="none" stroke="{RED}" stroke-width="0.4" stroke-dasharray="1.0 0.6"/>')
    a, b = D(*pts[0])
    o.append(f'<line x1="2.6" y1="{b + y_off:.2f}" x2="{a - 0.4:.2f}" y2="{b:.2f}" stroke="{RED}" stroke-width="0.2"/>')
    text(o, 2.6, b + y_off - 1.2, label1, 2.45, 'start', 'Oswald', 600, RED, ls=0.2)
    text(o, 2.6, b + y_off + 2.7, label2, 1.95, 'start', italic=True, fill=INK)
stopline(H_1178, '1178 · WORK STOPS', 'a third of the way up', 0)
a, b = D(*at(H_1178, -R)); text(o, 2.6, b + 5.2, 'the 4th order', 1.95, 'start', italic=True, fill=INK)
text(o, 2.6, b + 10.0, '1272 · IT RESUMES', 2.45, 'start', 'Oswald', 600, INK, ls=0.2)
text(o, 2.6, b + 13.4, 'after nearly a century', 1.95, 'start', italic=True, fill=INK)
stopline(46.1, '1278 · STOPS AGAIN', 'at the 7th cornice', 2.5)
a, b = D(*bat(0.6, -RB))
text(o, 2.6, b - 2.2, 'c.1360–1370', 2.45, 'start', 'Oswald', 600, INK, ls=0.2)
text(o, 2.6, b + 1.0, 'the bell chamber,', 1.95, 'start', italic=True)
text(o, 2.6, b + 3.5, 'set back and built', 1.95, 'start', italic=True)
text(o, 2.6, b + 6.0, 'straighter', 1.95, 'start', italic=True)
a, b = D(*at(5.0, -R))
text(o, 2.6, b - 1.0, '1173 · BEGUN', 2.45, 'start', 'Oswald', 600, INK, ls=0.2)
# north and south
y0 = D(0, 0)[1]
text(o, 1.6, y0 - 1.2, 'NORTH', 2.2, 'start', 'Oswald', 600, INK, ls=0.4)
text(o, W - 1.6, y0 - 1.2, 'SOUTH', 2.2, 'end', 'Oswald', 600, INK, ls=0.4)
text(o, D(16.0, 0)[0] - 4.2, D(0, WT)[1] + 2.6, 'water table', 1.9, 'end', italic=True, fill=INK, halo=CLAY, hw=0.5)

# soil labels
def lab(X, Y, lines, anchor='middle', halo=None):
    a, b = D(X, Y)
    for i, (s, sz, fam, wt, it) in enumerate(lines):
        text(o, a, b + i * (sz + 0.75), s, sz, anchor, fam, wt, INK, italic=it, ls=0.2 if fam == 'Oswald' else 0, halo=halo, hw=0.7)
lab(0.8, -6.6, [('SANDY AND CLAYEY SILTS', 2.1, 'Oswald', 600, False), ('laid down by tides', 2.0, 'Newsreader', 400, True)], halo=CLAY)
lab(-0.5, -14.4, [('THE PANCONE: A SOFT, SENSITIVE CLAY', 2.3, 'Oswald', 600, False),
                  ('its top sags about 3 m under the tower', 2.15, 'Newsreader', 400, True)], halo=GRAVEL)
lab(-6.5, -22.0, [('STIFFER CLAY', 2.0, 'Oswald', 600, False)], halo=CLAY)
lab(-6.5, -26.0, [('SAND', 1.9, 'Oswald', 600, False)], halo=SAND)
lab(1.0, -35.0, [('LOWER CLAY', 2.3, 'Oswald', 600, False)], halo=GRAVEL)
lab(1.0, -44.0, [('DENSE SAND', 2.0, 'Oswald', 600, False)], halo=SAND)
lab(-9.6, -10.2, [('SAND', 1.9, 'Oswald', 600, False)], halo=SAND)

# a ruler down the right-hand edge: metres above and below the square
xr = W - 1.2
for m in range(-40, 51, 10):
    yy = D(0, m)[1]
    o.append(f'<line x1="{xr - 1.6:.2f}" y1="{yy:.2f}" x2="{xr:.2f}" y2="{yy:.2f}" stroke="{INK}" stroke-width="0.2"/>')
    if m != 0:
        text(o, xr - 2.1, yy + 0.8, f'{"+" if m > 0 else "−"}{abs(m)} m', 1.9, 'end', 'Oswald', 500, INK, halo='#fff' if m > 0 else (GRAVEL if m in (-10, -30, -40) else CLAY), hw=0.6)
o.append(f'<line x1="{xr:.2f}" y1="{D(0, 50)[1]:.2f}" x2="{xr:.2f}" y2="{D(0, -40)[1]:.2f}" stroke="{INK}" stroke-width="0.2"/>')

# numbered markers
def marker(n, X, Y):
    a, b = D(X, Y)
    o.append(f'<circle cx="{a:.2f}" cy="{b:.2f}" r="1.75" fill="{RED}" stroke="#fff" stroke-width="0.35"/>')
    text(o, a, b + 0.95, str(n), 2.6, 'middle', 'Oswald', 600, '#fff')
marker(1, 11.0, -0.95)
marker(2, -9.2, 13.6)
marker(3, -8.5, 2.6)
marker(4, -11.2, 17.0)
marker(5, -10.9, -4.7)
marker(6, 10.3, 13.0)

# ---------- title and key
text(o, 3, 7.6, 'THE TOWER AND THE GROUND UNDER IT', 3.4, 'start', 'Oswald', 600, RED, ls=0.35)
sub = ('As it stood in 1990, to scale: nearly 60 metres from the bottom of its foundation to the top, leaning '
       '5½° to the south on soft ground. North is on the left.')
y = 11.9
for line in wrap(sub, 70):
    text(o, 3, y, line, 2.3, 'start', italic=True, fill=SOFT); y += 3.0

KEY = [
    ('1838', 'A walkway, the catino, is dug round the foot. Water comes in on the south side, and the lean grows by about half a degree.'),
    ('1990s', 'Eighteen steel rings are tightened round the first gallery, where the stone on the leaning side is most squeezed.'),
    ('1993–94', 'About 700 tonnes of lead are stacked on the north side; by 1999 there are 97 ingots of some 10 tonnes each.'),
    ('1998', 'Two steel cables are tied to the third storey and anchored about 105 m away. They are never needed.'),
    ('1999–2001', 'Drills draw out 45 m³ of earth from beneath the north side, and the tower turns back half a degree.'),
    ('', 'The opening for the stair, just above the first cornice: the weakest place in the tower.'),
]
y = D(0, YB)[1] + 5.4
for i, (yr, s) in enumerate(KEY):
    a = 4.2
    o.append(f'<circle cx="{a:.2f}" cy="{y - 0.85:.2f}" r="1.75" fill="{RED}"/>')
    text(o, a, y + 0.1, str(i + 1), 2.6, 'middle', 'Oswald', 600, '#fff')
    if yr: text(o, 7.4, y, yr, 2.35, 'start', 'Oswald', 600, RED, ls=0.2)
    for j, line in enumerate(wrap(s, 66)):
        if j: y += 2.95
        text(o, 22.0, y, line, 2.25, 'start')
    y += 4.1
text(o, 3, H - 2.6, 'Drawn for The World Post after J. B. Burland, M. Jamiolkowski and C. Viggiani, Soils and Foundations, 2003', 1.85, 'start', italic=True, fill=SOFT)
o.append(frame)
print('key ends at', round(y, 1), 'of', H)
finish(o, sys.argv[1], 'tower')

"""Issue 008 · page 7: the Queen's well at Patan, then and now, side by side in section. A diagram, not to scale; no figures.
THEN (1903): Burgess & Cousens, Architectural Antiquities of Northern Gujarat (ASI 1903): "nothing ... except a huge pit, 285 feet in
length", part of the well-shaft at one end, a pillar at the other, and "still a pool of stagnant water" (ledger E §2.2).
NOW: UNESCO list entry 922 (via search, 30 Dec 2026): "divided into seven levels of stairs with sculptural panels"; "more than 500
principle sculptures and over a thousand minor ones". Excavated by the Archaeological Survey in the second half of the 20th century
(dates differ between sources: ledger E §2.2), so the drawing gives no year. Usage: p07_patan.py out.svg (SIZE=WxH in mm)."""
import sys, os
from common import *

W, H, o = start('130.67x44')
o[2] = ''
G = 12.0           # ground
B = 40.0           # bottom of the shaft
o.append(f'<defs><clipPath id="nowair"><path id="airp" d=""/></clipPath></defs>')

def earth(x0, w):
    o.append(f'<rect x="{x0:.2f}" y="{G}" width="{w:.2f}" height="{B - G + 1.2:.2f}" fill="{CLAY}"/>')
    o.append(f'<line x1="{x0:.2f}" y1="{G}" x2="{x0 + w:.2f}" y2="{G}" stroke="{SOFT}" stroke-width="0.35"/>')

def bush(cx, cy):
    for dx, dy, r in ((-1.6, 0.4, 1.5), (0, -0.6, 1.8), (1.7, 0.3, 1.5)):
        o.append(f'<circle cx="{cx + dx:.2f}" cy="{cy + dy:.2f}" r="{r}" fill="{GRAVEL}" stroke="{SOFT}" stroke-width="0.2"/>')

def ripple(x0, x1, y):
    x = x0
    while x + 3 < x1:
        o.append(f'<path d="M{x:.2f},{y:.2f} q 0.75,-0.5 1.5,0 t 1.5,0" fill="none" stroke="{SOFT}" stroke-width="0.22"/>')
        x += 3.6

# ---- THEN: 1903
x0 = 0.5; w = 60.0
earth(x0, w)
pit = [(x0 + 3, G), (x0 + 6, 14.2), (x0 + 9.5, 15.4), (x0 + 13, 17.8), (x0 + 17, 18.6), (x0 + 21, 21.4), (x0 + 26, 22.6), (x0 + 30, 25.2),
       (x0 + 35, 26.4), (x0 + 39, 28.9), (x0 + 44, 31.5), (x0 + 50, 33.0), (x0 + 50, B), (x0 + 58, B), (x0 + 58, G)]
o.append(f'<polygon points="{P(pit)}" fill="#fff" stroke="{SOFT}" stroke-width="0.3"/>')
# the pool
o.append(f'<polygon points="{P([(x0 + 44.4, 31.7), (x0 + 58, 31.7), (x0 + 58, B), (x0 + 50, B), (x0 + 50, 33.0)])}" fill="{GRAVEL}"/>')
ripple(x0 + 50.5, x0 + 57.5, 34.6)
# part of the shaft wall, carved, at the far end
for y in range(14, 33, 2):
    o.append(f'<line x1="{x0 + 55.6:.2f}" y1="{y:.2f}" x2="{x0 + 57.6:.2f}" y2="{y:.2f}" stroke="{INK}" stroke-width="0.25"/>')
o.append(f'<line x1="{x0 + 55.6:.2f}" y1="{G + 0.6}" x2="{x0 + 55.6:.2f}" y2="33" stroke="{INK}" stroke-width="0.3"/>')
# one pillar at the other end
o.append(f'<rect x="{x0 + 11.2:.2f}" y="9.6" width="1.7" height="{17.2 - 9.6:.2f}" fill="{SOFT}"/>')
o.append(f'<rect x="{x0 + 10.6:.2f}" y="9.0" width="2.9" height="0.8" fill="{SOFT}"/>')
for cx in (x0 + 4.5, x0 + 31, x0 + 52.5):
    bush(cx, G - 1.4)
text(o, x0, 4.2, '1903', 3.3, 'start', fam='Oswald', weight=700, fill=RED, ls=0.3)
text(o, x0 + 10.5, 4.2, '“nothing … except a huge pit”', 2.6, 'start', italic=True)
text(o, x0 + 50.0, 29.6, 'the pool', 2.2, 'middle', italic=True, fill=SOFT)
text(o, x0 + 14.5, 8.2, 'one pillar', 2.2, 'start', italic=True, fill=SOFT)

# ---- the arrow between
ax = 60.5 + 5.33
o.append(f'<line x1="{ax - 3:.2f}" y1="24" x2="{ax + 2.2:.2f}" y2="24" stroke="{RED}" stroke-width="0.5"/>')
o.append(f'<polygon points="{P([(ax + 3.2, 24), (ax + 1.6, 23), (ax + 1.6, 25)])}" fill="{RED}"/>')

# ---- NOW: seven levels of stairs, dug out
x0 = 70.17; w = 60.0
earth(x0, w)
prof = [(x0 + 2, G)]
x, y = x0 + 2, G
dy = (34.0 - G) / 7
for i in range(7):
    for s in range(4):
        prof.append((x, y + dy * (s + 1) / 4)); x += 1.1; prof.append((x, y + dy * (s + 1) / 4))
    y += dy
    x += 1.9
    prof.append((x, y))
xe = x
air = [(x0 + 2, G)] + prof[1:] + [(xe, B), (x0 + 58, B), (x0 + 58, G)]
o.append(f'<polygon points="{P(air)}" fill="{SAND}" stroke="{INK}" stroke-width="0.35"/>')
# carvings on the far wall: pointed niches, one row to a level
o.append(f'<clipPath id="nowclip"><polygon points="{P(air)}"/></clipPath><g clip-path="url(#nowclip)">')
for i in range(8):
    yy = G + 0.75 + i * dy
    xx = x0 + 6.4 + i * 6.3
    while xx < x0 + 56.5:
        o.append(f'<path d="M{xx:.2f},{yy + 2.0:.2f} L{xx:.2f},{yy + 0.8:.2f} L{xx + 0.75:.2f},{yy:.2f} L{xx + 1.5:.2f},{yy + 0.8:.2f} L{xx + 1.5:.2f},{yy + 2.0:.2f} Z" fill="{PALE}"/>')
        xx += 2.5
o.append('</g>')
# the water at the foot of the shaft
o.append(f'<rect x="{xe:.2f}" y="36" width="{x0 + 58 - xe:.2f}" height="{B - 36:.2f}" fill="{GRAVEL}"/>')
ripple(xe + 0.5, x0 + 57.5, 37.6)
o.append(f'<line x1="{xe:.2f}" y1="{prof[-1][1]:.2f}" x2="{xe:.2f}" y2="{B}" stroke="{INK}" stroke-width="0.35"/>')
# level numbers on the landings
xl, yl = x0 + 2, G
for i in range(7):
    xl += 4.4; yl += dy
    text(o, xl + 1.0, yl - 0.7, str(i + 1), 2.1, 'middle', fam='Oswald', weight=700, fill=RED)
    xl += 1.9
text(o, x0, 4.2, 'TODAY', 3.3, 'start', fam='Oswald', weight=700, fill=RED, ls=0.3)
text(o, x0 + 13.2, 4.2, 'seven levels of stairs, dug out', 2.6, 'start', italic=True)
text(o, x0 + 13.2, 8.0, 'of the silt, their walls carved', 2.6, 'start', italic=True)
text(o, xe - 1.2, 39.2, 'the water', 2.2, 'end', italic=True, fill=SOFT)
text(o, W - 0.3, H - 0.8, 'Diagram, not to scale', 2.1, 'end', fill=SOFT)
o.pop(o.index(f'<defs><clipPath id="nowair"><path id="airp" d=""/></clipPath></defs>'))
finish(o, sys.argv[1], 'p07_patan')

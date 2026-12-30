"""Issue 008 · page 1: two small drawings for the strip of teasers above the masthead.
WHICH=rosary: a string of a hundred beads, every tenth one large (page 11: Montgomerie's report; the pundit's rosary had 100 beads).
WHICH=1729: the taxi's number and its two pairs of cubes (page 4: Hardy, Proc. Roy. Soc. A 99, 1921): 12³ + 1³ = 10³ + 9³ = 1,729."""
import math, os, sys
from common import *
W, H, o = start('27x34')
o[2] = ''
o.append(f'<rect x="0" y="0" width="{W}" height="{H}" fill="{SAND}"/>')
if os.environ['WHICH'] == 'rosary':
    # a loose loop: 100 beads at equal steps along an egg-shaped path, and a tail of thread
    pts = []
    for i in range(2000):
        t = 2 * math.pi * i / 2000 + math.pi / 2
        pts.append((W/2 + 10.2 * math.cos(t) * (1 + 0.10 * math.sin(t)), 15.4 + 12.4 * math.sin(t)))
    L = [0]
    for a, b in zip(pts, pts[1:] + pts[:1]): L.append(L[-1] + math.hypot(b[0]-a[0], b[1]-a[1]))
    def at(s):
        for k in range(2000):
            if L[k+1] >= s: return pts[k]
        return pts[0]
    o.append(f'<polygon points="{P(pts[::10])}" fill="none" stroke="{SOFT}" stroke-width="0.25"/>')
    bx, by = at(0)
    o.append(f'<path d="M{bx:.2f},{by:.2f} q-1.2,2.4 0.2,4.6 M{bx:.2f},{by:.2f} q1.0,2.2 -0.4,4.4" fill="none" stroke="{SOFT}" stroke-width="0.3"/>')
    big = []
    for i in range(100):
        x, y = at(L[-1] * i / 100)
        if i % 10 == 0: big.append((x, y)); continue
        o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="0.36" fill="{RED}"/>')
    for x, y in big: o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="1.05" fill="{INK}"/>')
    text(o, W/2, 14.6, '100', 6.4, 'middle', fam='Oswald', weight=600)
    text(o, W/2, 18.4, 'BEADS', 2.5, 'middle', fam='Oswald', weight=600, fill=RED, ls=0.4)
else:
    text(o, W/2, 6.6, 'TAXI-CAB No.', 2.7, 'middle', fam='Oswald', weight=600, fill=RED, ls=0.35)
    text(o, W/2, 18.6, '1729', 12.4, 'middle', fam='Oswald', weight=700)
    o.append(f'<line x1="3" y1="21.6" x2="{W-3}" y2="21.6" stroke="{INK}" stroke-width="0.3"/>')
    text(o, W/2, 26.4, '= 12³ + 1³', 3.9, 'middle', fam='Oswald', weight=500)
    text(o, W/2, 31.2, '= 10³ + 9³', 3.9, 'middle', fam='Oswald', weight=500)
finish(o, sys.argv[1], 'p01_teasers')

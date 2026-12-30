"""Issue 009 page 2: the tower that was never built, to scale with a woman and a tree.
Known at source: about sixty storeys (62 in Defending the Earth, 1992, p. 45; sixty in Mutongi, Matatu, 2017, p. 209) and a
statue of the President about four storeys high (the same). No plan or picture of the tower was found, so it is drawn as a
ghost: sixty dashed floors, no style, no details; the statue is a blank block. A storey is taken as 3.5 m [our assumption], the
woman as 1.65 m, the tree (a grown Nandi flame or fig) as 12 m. Everything on the sheet is at one scale.
Usage: p02_tower.py out.svg (SIZE=48.67x408)."""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import start, finish, text, P, INK, RED, SOFT, PALE, SAND, CRUMB, CLAY, GRAVEL, PINK
W, H, o = start('48.67x408'); del o[2]
G0 = H - 15.0                                             # the ground
N = 60; FL = (G0 - 13.0) / N; M = FL / 3.5                # mm per storey, mm per metre
tx, tw = 0.4, 21.0
o.append(f'<rect x="{tx}" y="{G0 - N*FL:.2f}" width="{tw}" height="{N*FL:.2f}" fill="{SAND}"/>')
for k in range(N + 1):
    y = G0 - k * FL; ten = k % 10 == 0
    o.append(f'<line x1="{tx}" y1="{y:.2f}" x2="{tx+tw}" y2="{y:.2f}" stroke="{SOFT if ten else PALE}" stroke-width="{0.35 if ten else 0.25}" stroke-dasharray="1.1,0.9" stroke-linecap="butt"/>')
    if k < N:
        for j in range(5): o.append(f'<rect x="{tx + 1.7 + j*3.82:.2f}" y="{y - FL*0.78:.2f}" width="2.3" height="{FL*0.52:.2f}" fill="#fff" stroke="{PALE}" stroke-width="0.18"/>')
    if ten and k: text(o, tx + tw + 1.6, y + 1.2, str(k), 3.6, 'start', 'Oswald', 500, SOFT)
for x in (tx, tx + tw): o.append(f'<line x1="{x}" y1="{G0 - N*FL:.2f}" x2="{x}" y2="{G0}" stroke="{SOFT}" stroke-width="0.35" stroke-dasharray="1.1,0.9" stroke-linecap="butt"/>')
text(o, tx, G0 - N * FL - 6.6, 'ABOUT SIXTY', 3.4, 'start', 'Oswald', 700, INK, ls=0.4); text(o, tx, G0 - N * FL - 2.2, 'STOREYS', 3.4, 'start', 'Oswald', 700, INK, ls=0.4)
# the statue, a blank block on a plinth
sx = tx + tw + 2.6; sh = 4 * FL
o.append(f'<rect x="{sx}" y="{G0 - sh:.2f}" width="7.5" height="{sh:.2f}" fill="{SAND}" stroke="{SOFT}" stroke-width="0.35" stroke-dasharray="1.1,0.9"/>')
for k, s in enumerate(('a statue of', 'the President,', 'four storeys', 'high')): text(o, tx + tw + 1.6, G0 - sh - 13.4 + k * 3.5, s, 2.9, 'start', 'Newsreader', 400, SOFT, True)
# the ground, the tree and the woman, solid
o.append(f'<line x1="0" y1="{G0}" x2="{W}" y2="{G0}" stroke="{INK}" stroke-width="0.6"/>')
kx = W - 5.6; th = 12 * M
hx = kx - 6.6; wh = 1.65 * M
r = random.Random(7)
for _ in range(60):
    a, q = r.uniform(0, 2 * math.pi), math.sqrt(r.random()); o.append(f'<circle cx="{kx + 4.6*q*math.cos(a):.2f}" cy="{G0 - th*0.70 + th*0.30*q*math.sin(a):.2f}" r="{r.uniform(0.7,1.35):.2f}" fill="{INK}"/>')
for _ in range(16):
    a, q = r.uniform(math.pi, 2 * math.pi), math.sqrt(r.random()); o.append(f'<circle cx="{kx + 4.5*q*math.cos(a):.2f}" cy="{G0 - th*0.72 + th*0.27*q*math.sin(a):.2f}" r="0.55" fill="{RED}"/>')
o.append(f'<path d="M{kx-0.55},{G0} L{kx-0.35},{G0-th*0.5:.2f} H{kx+0.35} L{kx+0.55},{G0} Z" fill="{INK}"/>')
o.append(f'<circle cx="{hx}" cy="{G0 - wh + 0.42:.2f}" r="0.44" fill="{RED}"/><path d="M{hx-0.42},{G0-wh+0.95:.2f} h0.84 l0.45,{wh-0.95:.2f} h-1.74 Z" fill="{RED}"/>')
text(o, W, G0 + 4.4, 'a woman, a tree', 3.1, 'end', 'Newsreader', 700, RED, True)
for k, s in enumerate(('All to one scale. The tower’s look is not known:', 'only its height is drawn.')): text(o, 0, G0 + 8.9 + k * 3.3, s, 2.2, 'start', 'Newsreader', 400, SOFT, True)
finish(o, sys.argv[1], 'tower'); print('mm per metre', round(M, 3), 'storey mm', round(FL, 2))

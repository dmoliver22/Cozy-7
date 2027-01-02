"""Page 15: a gebeta board to play on (two rows of six holes, 44 mm wide), 48 spilled beans, and a small board with the numbers of the puzzle. Usage: python3 -P art/e15_board.py <out>"""
import sys, os, math, random; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from flat import *
RED = '#B5121B'; DARK = '#8f0e16'
rr = lambda x, y, w, h, r, f, s=None, sw=0: f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" rx="{r}" fill="{f}"' + (f' stroke="{s}" stroke-width="{sw}"' if s else '') + '/>'
W, H = 312, 110; o = [rr(.8, .8, W - 1.6, H - 1.6, 26, mix(.84), INK, 1.6)]
rng = random.Random(3)                                                # grain of the wood: a few long lines that bend round the holes
hole = lambda i, j: (31 + 50 * i, 29.5 + 51 * j)
grain = []
for k in range(13):
    y0 = 5 + k * 8.35; p = []
    for s in range(0, 105):
        x = 6 + s * 2.88; y = y0
        for i in range(6):
            for j in range(2):
                a, b = hole(i, j); d = math.hypot(x - a, y0 - b); push = 26 - d
                if push > 0: y += (1 if y0 >= b else -1) * push * .55
        p.append((x, y))
    grain.append(curve(p, .55, mix(.64)))
o.append(f'<clipPath id="wood">{rr(1.6, 1.6, W - 3.2, H - 3.2, 25.2, INK)}</clipPath><g clip-path="url(#wood)">{"".join(grain)}</g>')
for i in range(6):
    for j in range(2):
        x, y = hole(i, j)
        o += [circ(x, y, 23.4, mix(.84)), circ(x + .5, y + .9, 22.6, CREAM), circ(x, y, 22, INK), shape([(x + 18.5 * math.cos(t), y + 18.5 * math.sin(t)) for t in [math.radians(a) for a in range(20, 161, 7)]] + [(x + 20.6 * math.cos(t), y + 20.6 * math.sin(t) * .9 + 2.2) for t in [math.radians(a) for a in range(158, 21, -7)]], mix(.17))]
save('e15-board', W, H, o)

def bean(x, y, a, s=1.0, f=RED):
    c, q = math.cos(a), math.sin(a); k = lambda u, v: (x + s * (u * c - v * q), y + s * (u * q + v * c))
    P = [(-5.6, .2), (-4.9, -2.3), (-2.4, -3.5), (0, -3.7), (2.4, -3.5), (4.9, -2.3), (5.6, .2), (4.7, 2.3), (2.7, 2.5), (1.1, 1.5), (0, 1.25), (-1.1, 1.5), (-2.7, 2.5), (-4.7, 2.3)]
    return [blob([k(u + .5, v + .9) for u, v in P], DARK), blob([k(*p) for p in P], f), curve([k(-3.4, -1.9), k(-1.4, -2.6), k(.8, -2.7)], .75 * s, '#e6a3a6'), curve([k(-.9, 1.0), k(0, .75), k(.9, 1.0)], .7 * s, CREAM)]
W2, H2 = 122, 86; rng = random.Random(48); got = []
for t in range(200000):
    if len(got) == 48: break
    u = rng.random(); x, y = 8 + 107 * (1 - (1 - u) ** .8), rng.uniform(7.5, H2 - 8)
    if x < 24 + 20 * abs(y - 43) / 43 and rng.random() < .93: continue
    if all(math.hypot(x - a, (y - b)) > 11 for a, b in got): got.append((x, y))
assert len(got) == 48, len(got)
save('e15-beans', W2, H2, [s for x, y in got for s in bean(x, y, rng.uniform(0, 6.3), rng.uniform(1.02, 1.14))])

W3, H3 = 96, 36; o = [rr(.5, .5, W3 - 1, H3 - 1, 9, mix(.84), INK, 1)]
for i in range(6):
    for j in range(2): o.append(circ(10.5 + 15 * i, 10 + 16 * j, 7, INK))
save('e15-small', W3, H3, o)

# one move, before and after: the red hole is emptied to the right, round the corner; the last bean falls in the hole at the top right
W4, H4 = 200, 40; o = []
for q, X in enumerate((0, 104)):
    o.append(rr(X + .5, 4.5, W3 - 1, H3 - 1, 9, mix(.84), INK, 1))
    for i in range(6):
        for j in range(2):
            hot = (i, j) == (2, 1); new = q and ((j == 1 and i > 2) or (i, j) == (5, 0))
            o.append(circ(X + 10.5 + 15 * i, 14 + 16 * j, 7, RED if hot and not q else ('none' if hot else INK), RED if new or hot else None, 1.3 if new or hot else 0))
# the way the beans go: four hops
def hop(a, b, c): return [curve([a, c, b], .9, RED)]
def tip(x, y, t): u, v = math.cos(t), math.sin(t); return shape([(x + 1.6 * u, y + 1.6 * v), (x - 1.6 * u - 1.5 * v, y - 1.6 * v + 1.5 * u), (x - 1.6 * u + 1.5 * v, y - 1.6 * v - 1.5 * u)], RED)
for i in (2, 3, 4): x = 10.5 + 15 * i; o += hop((x + 4.5, 36), (x + 10.5, 36), (x + 7.5, 38)) + [tip(x + 11, 35.6, -.5)]
o += hop((91.5, 26.5), (91.5, 17.5), (94, 22)) + [tip(91, 17, -2)]
save('e15-move', W4, H4, o)

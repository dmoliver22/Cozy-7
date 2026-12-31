"""Page 16: the photograph of a man without a memory: collar, tie and hair, and where the face should be, nothing. 312 x 226 mm.
python3 -P art/n16_man.py images"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engrave import *
from shapely.geometry import Point, Polygon, LineString, box
from shapely.affinity import rotate, translate, scale
from shapely.ops import unary_union
OUT = sys.argv[1]; W, H = 312.0, 226.0; rnd = random.Random(44170); o = []; CX = 156.0
def mix(k): return '#%02x%02x%02x' % tuple(round(a + (b - a) * k) for a, b in zip((0x14, 0x12, 0x11), (0xfa, 0xf4, 0xe6)))
def bez(p, n=24):
    out = []
    for i in range(n + 1):
        t = i / n; q = list(p)
        while len(q) > 1: q = [((1 - t) * a[0] + t * b[0], (1 - t) * a[1] + t * b[1]) for a, b in zip(q, q[1:])]
        out.append(q[0])
    return out
def pathd(g): return ''.join(d(list(r.coords)) for a in (g.geoms if hasattr(g, 'geoms') else [g]) if hasattr(a, 'exterior') for r in [a.exterior, *a.interiors])
def solid(g, fill=INK, stroke=None, w=0): o.append(f'<path d="{pathd(g)}" fill="{fill}" fill-rule="evenodd"' + (f' stroke="{stroke}" stroke-width="{w}" stroke-linejoin="round"' if stroke else '') + '/>')
def sw(pts, w): n = len(pts); return swell(pts, [w * math.sin(math.pi * (i + .5) / n) ** .7 for i in range(n)], .06)
def both(p): return Polygon([(CX + x, y) for x, y in p] + [(CX - x, y) for x, y in p[::-1]]).buffer(0)
o.append(f'<rect width="{W}" height="{H}" fill="{INK}"/>')
# ---------- the print: a white card, a photograph on it
card = box(CX - 62, 9, CX + 62, 177); photo = box(CX - 55, 16, CX + 55, 158)
solid(translate(card, 1.6, 2.2), '#000000'); solid(card, WHITE); solid(photo, mix(.66))
c = []                                                                  # the studio wall: fine level lines, darker to the edges
for i in range(118):
    y = 16.8 + i * 1.2; pts = [(CX - 55 + 110 * j / 44, y) for j in range(45)]; c.append(swell(pts, [.12 + .62 * (abs(j / 44 - .42) * 1.5) ** 1.7 + .10 * math.sin(i * .9 + j * .3) for j in range(45)], .10))
o.append(f'<g clip-path="url(#p)">{light(c, mix(.30))}</g>'); o.insert(0, f'<defs><clipPath id="p"><path d="{pathd(photo)}"/></clipPath></defs>')
# ---------- the man
body = both(bez([(0, 119), (14, 121), (26, 126), (44, 131), (53, 139), (55, 158)], 40)).intersection(photo); g_ = []
solid(body, INK)
neck = both([(13.5, 92), (13, 108), (16, 121), (6, 134), (0, 138)]); solid(neck, mix(.80), INK, .5)
shirt = both([(0, 118)] + bez([(17.5, 115), (19, 122), (17, 130), (9, 158)], 14) + [(0, 158)]).intersection(photo); solid(shirt, WHITE, INK, .5)
for s in (-1, 1):
    col = Polygon([(CX + s * x, y) for x, y in bez([(15.4, 108), (18.5, 112), (18.8, 119)], 10) + [(8.5, 131.5), (1.6, 121.5)] + bez([(1.6, 121.5), (8, 119), (14.4, 113)], 10)]).buffer(0); solid(col, WHITE, INK, .6)
    lap = Polygon([(CX + s * x, y) for x, y in [(18.4, 119.5), (25, 126), (27, 137), (21, 140), (23.5, 144), (8.5, 158), (6.5, 158)] + bez([(6.5, 158), (14, 140), (18.4, 119.5)], 12)]).buffer(0).intersection(photo); solid(lap, mix(.20), mix(.62), .4)
knot = both([(0, 121.5), (4.4, 122.4), (3.2, 130), (0, 131)]); tie = both([(0, 130), (3, 130), (6.2, 158), (0, 158)]).intersection(photo); solid(tie, RED, INK, .5); solid(knot, RED, INK, .5)
o.append(light([sw(bez([(CX - 1.4, 133), (CX - 2.4, 144), (CX - 3.2, 156)], 20), .7), sw(bez([(CX - 2.4, 124), (CX - 2, 127), (CX - 1.6, 129.4)], 10), .6)], WHITE))
ears = []
for s in (-1, 1): e = scale(Point(CX + s * 26.4, 73).buffer(1, 24), 4.2, 8.4); solid(rotate(e, s * 8), mix(.80), INK, .55)
head = both([(0, 30)] + bez([(0, 30), (17, 29.5), (28.5, 40), (27.5, 62)], 26) + bez([(27.5, 62), (27.5, 78), (23, 92), (13, 101)], 26) + bez([(13, 101), (8, 105.5), (0, 106)], 14)); solid(head, CREAM, INK, .6)
hair = both([(0, 24.5)] + bez([(0, 24.5), (19, 23), (31, 34), (29.4, 66)], 28) + bez([(29.4, 66), (26.6, 62), (26.4, 55), (24.6, 48)], 14) + bez([(24.6, 48), (18, 41.5), (8, 40), (0, 41)], 18)); solid(hair, INK)
part = LineString([(CX - 11, 25.4), (CX - 9.5, 40.6)]); c = []
for i in range(16): a = i / 15; x = CX - 9 + a * 34; c.append(sw(bez([(CX - 10.2 + a * 3, 27 + a * 2.0), (x - 6 + a * 4, 27 + a * 6), (min(x, CX + 27), 40 + a * a * 19)], 22), .55 + .35 * (i % 3 == 1)))
for i in range(7): a = i / 6; c.append(sw(bez([(CX - 11.4, 27.4 + a * 1.4), (CX - 18 - a * 6, 29 + a * 5), (CX - 17 - a * 10.4, 41 + a * a * 17)], 20), .5 + .35 * (i % 3 == 1)))
o.append(f'<clipPath id="h"><path d="{pathd(hair.buffer(-.6))}"/></clipPath><g clip-path="url(#h)">{light(c, mix(.66))}</g>')
c = [sw(bez([(CX + s * 25, 64), (CX + s * 25, 80), (CX + s * 20, 92), (CX + s * 11, 100)], 28), .9) for s in (1,)] + [sw([(CX + 12.6 - k * 3.4, 103.4 + k * 1.1 + q * .1) for q in range(0, 100, 6)] if False else [(CX - 11 + 22 * q / 20, 107 + k * 1.9 + 3.4 * math.sin(math.pi * q / 20)) for q in range(21)], .75 - k * .13) for k in range(4)]
o.append(light(c, mix(.38)))                                             # the shade of the chin, and nothing in the face
c = [sw(bez([(CX + s * 30, 134 + k * 6), (CX + s * (40 + k), 137 + k * 6), (CX + s * (50 + k * .6), 146 + k * 6)], 20), .5) for s in (-1, 1) for k in range(3)]; o.append(f'<g clip-path="url(#p)">{light(c, mix(.5))}</g>')
o.append(f'<path d="{pathd(photo)}" fill="none" stroke="{INK}" stroke-width=".5"/>')
open(f'{OUT}/n16-man.svg', 'w').write(svg(W, H, o)); print(os.path.getsize(f'{OUT}/n16-man.svg'))

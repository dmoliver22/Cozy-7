"""Page 11: one hundred and thirteen matches, laid one on another like a wall. Three of them burn. 122 x 447 mm.
python3 -P art/n11_matches.py images"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engrave import *
from shapely.geometry import Point, Polygon
OUT = sys.argv[1]; W, H = 122.0, 447.0; rnd = random.Random(113); N = 113; P0, P1 = 7.0, 440.0; ST = (P1 - P0) / (N - 1); o = []; LIT = {30, 57, 86}
def bez(p, n=18):
    out = []
    for i in range(n + 1):
        t = i / n; q = list(p)
        while len(q) > 1: q = [((1 - t) * a[0] + t * b[0], (1 - t) * a[1] + t * b[1]) for a, b in zip(q, q[1:])]
        out.append(q[0])
    return out
flames = []
for i in range(N):
    y = P0 + i * ST + rnd.uniform(-.12, .12); x0, x1 = 5 + rnd.uniform(-.8, 2.6), 91 + rnd.uniform(-3.4, 3.4); a = rnd.uniform(-.0024, .0024); h = 1.12
    if i in LIT: x1 += 6
    f = lambda x, e: (x, y + a * (x - 48) + e)
    o.append(shape([f(x0, -h + .1), f(x0 + 1.1, -h), f(x1, -h * .96), f(x1, h * .96), f(x0 + .8, h), f(x0, h - .25)], CREAM))
    for e in (-.30, .52): o.append(line([f(x0 + 2 + rnd.random() * 9 + (x1 - x0) * .9 * t / 9, e + .09 * math.sin(t * 1.7 + i)) for t in range(10) if x0 + 2 + (x1 - x0) * .9 * t / 9 + 9 < x1 - 2], .13, INK))
    if i in LIT:
        ch = [f(x1 - 17 + 17 * t / 9, -h * .96) for t in range(10)] + [f(x1 - 17 + 17 * t / 9, h * .96) for t in range(9, -1, -1)]
        o.append(shape([f(x1 - 9, -h * .96), f(x1, -h), f(x1, h), f(x1 - 12, h * .96), f(x1 - 8, .2)], INK)); o.append(f'<ellipse cx="{x1 + .8:.2f}" cy="{f(x1, 0)[1]:.2f}" rx="2.6" ry="1.35" fill="{INK}" stroke="{CREAM}" stroke-width=".35"/>'); flames.append((x1 + .8, f(x1, 0)[1]))
    else:
        o.append(f'<ellipse cx="{x1 + .9:.2f}" cy="{f(x1, 0)[1]:.2f}" rx="{3.1 + rnd.uniform(-.25, .3):.2f}" ry="1.62" fill="{RED}"/>'); o.append(f'<path d="{swell([f(x1 - .9 + 3.0 * t / 8, -.78 + .10 * abs(t - 4)) for t in range(9)], [.36 * math.sin(math.pi * (t + .5) / 9) for t in range(9)], .05)}" fill="{WHITE}"/>')
for k, (x, y) in enumerate(flames):                                      # flames lean out to the right and up, over the dark
    def fl(s, dx=0, dy=0): return bez([(x - 5.5 * s, y + 1.2 * s), (x - 3 * s, y + 6.2 * s), (x + 8 * s, y + 7.2 * s), (x + 11 * s, y - .5 * s)], 20) + bez([(x + 11 * s, y - .5 * s), (x + 12.4 * s, y - 5 * s), (x + 11.2 * s, y - 10 * s), (x + (17.5 + dx) * s, y - (19 + dy) * s)], 20) + bez([(x + (17.5 + dx) * s, y - (19 + dy) * s), (x + 6 * s, y - 15 * s), (x - 1 * s, y - 9 * s), (x - 5.5 * s, y + 1.2 * s)], 24)
    j = (0, 1.6, -1.4)[k]; o.append(shape(fl(1.12, j, j), INK)); o.append(shape(fl(1.0, j, j), RED)); o.append(shape([(q[0] + 1.6, q[1] + .5) for q in fl(.62, j, j)], CREAM)); o.append(shape([(q[0] + 2.0, q[1] + .6) for q in fl(.30, j, j)], WHITE))
open(f'{OUT}/n11-matches.svg', 'w').write(svg('%g' % W, '%g' % H, o)); print(len(''.join(o)) // 1024, 'KB', N, 'matches', ST)

"""Page 10: one hundred and thirteen matches, laid one on another like a wall. Three of them burn. On white paper. 134 x 447 mm.
python3 -P art/n10_matches.py images"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engrave import *
from shapely.geometry import Point, Polygon
OUT = sys.argv[1]; W, H = 134.0, 447.0; rnd = random.Random(113); N = 113; P0, P1 = 7.0, 440.0; ST = (P1 - P0) / (N - 1); o = []; LIT = {30, 57, 86}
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
    if i in LIT: x1 += 18.5
    f = lambda x, e: (x, y + a * (x - 48) + e)
    k_ = .42; o.append(shape([f(x0 - k_, -h - k_), f(x1, -h - k_), f(x1, h + k_), f(x0 - k_, h + k_)], INK))
    o.append(shape([f(x0, -h + .1), f(x0 + 1.1, -h), f(x1, -h * .96), f(x1, h * .96), f(x0 + .8, h), f(x0, h - .25)], CREAM))
    for e in (-.30, .52): o.append(line([f(x0 + 2 + rnd.random() * 9 + (x1 - x0) * .9 * t / 9, e + .09 * math.sin(t * 1.7 + i)) for t in range(10) if x0 + 2 + (x1 - x0) * .9 * t / 9 + 9 < x1 - 2], .13, INK))
    if i in LIT:
        o.append(shape([f(x1 - 12, -h - .3)] + [f(x1 - 12 + 12 * t / 9, -h - .3 + .25 * math.sin(t * 2.1)) for t in range(10)] + [f(x1 - 12 + 12 * t / 9, h + .3 + .25 * math.sin(t * 1.7)) for t in range(9, -1, -1)], INK))
        for q in range(9):                                               # the burn runs back into the wood along the grain, in tongues of its own length
            e = -h + 2 * h * q / 8; L = [15, 8, 21, 12, 27, 10, 18, 7, 13][(q + 4 * len(flames)) % 9]
            o.append(shape([f(x1 - 11, e - .2), f(x1 - 11 - L * .45, e - .15), f(x1 - 11 - L, e), f(x1 - 11 - L * .45, e + .15), f(x1 - 11, e + .2)], INK))
        flames.append((x1 + 2.0, f(x1, 0)[1]))
        o.append(light([swell([f(x1 - 17 + q * 5.2 + 2.2 * t / 6, -.5 + .9 * (q % 2)) for t in range(7)], [.3 * math.sin(math.pi * (t + .5) / 7) for t in range(7)], .05) for q in range(1, 3)], CREAM))
    else:
        o.append(f'<ellipse cx="{x1 + .9:.2f}" cy="{f(x1, 0)[1]:.2f}" rx="{3.1 + rnd.uniform(-.25, .3):.2f}" ry="1.62" fill="{RED}"/>'); o.append(f'<path d="{swell([f(x1 - .9 + 3.0 * t / 8, -.78 + .10 * abs(t - 4)) for t in range(9)], [.36 * math.sin(math.pi * (t + .5) / 9) for t in range(9)], .05)}" fill="{WHITE}"/>')
def flame(x, y, s, lean, fill, up=0.0, k=1.0):                           # it is fed from the match end at x, y: narrow at the foot, wide low down, one long tongue
    p = lambda a, b: (x + (a * k + lean * max(0, b) / 60 * 9) * s, y - (b * k + up) * s)
    left = bez([p(-3.2, -1.6), p(-11.5, 7), p(-10.5, 19), p(-4.2, 30)], 18) + bez([p(-4.2, 30), p(-1.0, 36), p(-1.6, 44), p(2.4, 60)], 18)[1:]
    right = bez([p(2.4, 60), p(4.6, 46), p(14.2, 36), p(12.4, 18)], 20)[1:] + bez([p(12.4, 18), p(11.4, 7), p(7.0, 0), p(-3.2, -1.6)], 18)[1:]
    o.append(shape(left + right, fill))
for j, (x, y) in enumerate(flames):
    s, lean = (1.0, 1.12, .92)[j], (.5, -.2, .9)[j]
    flame(x, y, s, lean, RED); flame(x, y, s, lean, CREAM, 1.2, .66); flame(x, y, s, lean, WHITE, 1.4, .40)
    o.append(f'<ellipse cx="{x - .6:.2f}" cy="{y:.2f}" rx="3.0" ry="1.7" fill="{INK}"/>')
open(f'{OUT}/n10-matches.svg', 'w').write(svg('%g' % W, '%g' % H, o)); print(len(''.join(o)) // 1024, 'KB', N, 'matches', ST)

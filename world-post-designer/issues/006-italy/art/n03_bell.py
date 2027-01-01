"""Page 3: a church bell in full swing. Flat, in ink, cream and red; ours, not a likeness of the bell of San Marco. 48 x 62 units.
python3 -P art/n03_bell.py images"""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engrave import *
OUT = sys.argv[1]; W, H = 48.0, 62.0; b = []
def cat(pts, k=12):
    out = []; n = len(pts)
    for i in range(n - 1):
        a, p, c, e = pts[max(i - 1, 0)], pts[i], pts[i + 1], pts[min(i + 2, n - 1)]
        for j in range(k): t = j / k; out.append(tuple(.5 * (2 * p[q] + (c[q] - a[q]) * t + (2 * a[q] - 5 * p[q] + 4 * c[q] - e[q]) * t * t + (3 * p[q] - a[q] - 3 * c[q] + e[q]) * t ** 3) for q in (0, 1)))
    return out + [pts[-1]]
# half the outline of the bell, measured from its middle line: shoulder, waist, lip
R = cat([(0, 13.0), (5.5, 13.4), (8.6, 15.6), (9.9, 20), (10.8, 28), (12.6, 36), (15.6, 42), (18.6, 45.2), (18.9, 47.4)])
rad = lambda y: next((a[0] + (c[0] - a[0]) * (y - a[1]) / (c[1] - a[1] + 1e-9) for a, c in zip(R, R[1:]) if a[1] <= y <= c[1]), 18.9)
arc = lambda y, lo=-1, hi=1, k=40: [(rad(y) * math.sin(math.pi / 2 * (lo + (hi - lo) * i / k)), y + rad(y) * .135 * math.cos(math.pi / 2 * (lo + (hi - lo) * i / k))) for i in range(k + 1)]
# the clapper, the yoke of wood with its iron straps, the crown of the bell
b += [line([(0, 40), (4.6, 51.5)], 1.7), f'<circle cx="5" cy="53" r="2.9" fill="{INK}"/>', f'<circle cx="4.2" cy="52.2" r=".8" fill="{CREAM}"/>']
b += [line([(-4.2, 14), (-4.6, 9.5), (-1.6, 8.2)], 1.7), line([(4.2, 14), (4.6, 9.5), (1.6, 8.2)], 1.7), line([(0, 14), (0, 8)], 1.9)]
b += [shape([(-17, 2.2), (17, 2.2), (17.6, 5), (14, 8.8), (-14, 8.8), (-17.6, 5)], RED, INK, .9)]
b += [shape([(x - 1.3, 1.6), (x + 1.3, 1.6), (x + 1.3, 9.4), (x - 1.3, 9.4)]) for x in (-9.5, 9.5)]
b += [line([(-21, 5.4), (-17, 5.4)], 1.7), line([(17, 5.4), (21, 5.4)], 1.7), line([(-7, 4.5), (7, 4.5)], .35), line([(-6, 6.4), (7.4, 6.4)], .35)]
body = [(-x, y) for x, y in reversed(R)] + R; lip = arc(47.4)
b += [shape(body + [(x, y) for x, y in reversed(lip)], INK)]
# light from the left: bent lines across the body, thick on the lit side and gone on the other
for i in range(24):
    y = 16.4 + i * 1.18
    if 17.6 < y < 21.6 or 36.6 < y < 41.0: continue
    p = arc(y, -.93, .62); n = len(p); b.append(light([swell(p, [.62 * math.exp(-((j / (n - 1) - .26) / .25) ** 2) for j in range(n)], .05)]))
for y, w, c in ((18.3, .5, CREAM), (20.9, .5, CREAM), (37.4, .5, CREAM), (40.2, .5, CREAM), (45.0, .8, CREAM)): p = arc(y, -.97, .97); n = len(p); b.append(light([swell(p, [w * (1 - .55 * j / (n - 1)) for j in range(n)], .05)], c))
p, q = arc(18.9, -.98, .98), arc(20.3, -.98, .98); b.append(light([d(p + q[::-1])], RED))
p, q = arc(38.0, -.985, .985), arc(39.6, -.985, .985); b.append(light([d(p + q[::-1])], RED))
open(f'{OUT}/n03-bell.svg', 'w').write(svg(W, H, [f'<g transform="translate(27.4 2.4) scale(.93) rotate(13 0 5)">{"".join(b)}</g>'])); print('n03-bell', len(''.join(b)) // 1000, 'kB')

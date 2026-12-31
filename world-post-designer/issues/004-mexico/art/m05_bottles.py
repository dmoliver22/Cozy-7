"""Page 5: twelve water bottles, tied by the necks two by two, as the women of La Patrona do it (thesis p. 58: "amarradas con un lazo por los cuellos, de dos en dos"). Our own drawing; plastic bottles that somebody has thrown away, so no two are the same.
python3 art/m05_bottles.py images"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engrave import *
OUT = sys.argv[1]; random.seed(1995); W, H, G = 206, 72, 66
def cub(a, b, c, e, n=20): return [tuple((1-t)**3*p + 3*t*(1-t)**2*q + 3*t*t*(1-t)*r + t**3*s for p, q, r, s in zip(a, b, c, e)) for t in [i/n for i in range(n+1)]]
def bottle(cx, h, w, k):
    """k: 0 plain with a waist, 1 ribbed, 2 round shoulders. Returns drawing and the point where the cord goes round the neck."""
    n = w * .19; top = G - h; nk = top + 6.4; sh = nk + (8 if k != 2 else 11); hw = w / 2
    r = [(cx + n, top + 4), (cx + n, nk)] + cub((cx + n, nk), (cx + n, nk + 4), (cx + hw, sh - 3), (cx + hw, sh + 3))
    y = sh + 3; body = []
    while y < G - 2.2:
        q = (y - sh) / (G - sh); e = 0
        if k == 0: e = -1.5 * math.exp(-((q - .52) / .13) ** 2)
        if k == 1: e = -.32 * (1 + math.cos(y * 1.65)) * (0.12 < q < .88)
        body.append((cx + hw + e, y)); y += .5
    r += body + [(cx + hw - .3, G - 1.2), (cx + hw - 1.6, G)]
    l = [(2 * cx - x, y) for x, y in r[::-1]]; o = [shape(r + l, WHITE, INK, 1.15)]
    o.append(shape([(cx - n - .7, top), (cx + n + .7, top), (cx + n + .7, top + 3.3), (cx - n - .7, top + 3.3)], INK))
    lv = sh + random.uniform(2, 7)                                               # the water: a bright line at the top, light running down through it
    cl = [(x, y) for x, y in r if y >= lv]; ins = [(x - 1.5, min(y, G - 1.6)) for x, y in cl]; o.append(shape(ins + [(2 * cx - x, y) for x, y in ins[::-1]], '#d9d4c9'))
    o.append(light([swell([(cx - hw + 1.1 + i * (w - 2.2) / 24, lv + .5 * math.sin(i / 24 * math.pi)) for i in range(25)], [.8 * math.sin(math.pi * (i + .6) / 25.2) + .25 for i in range(25)])], INK))
    for f, a, b, m, col in ((-.60, lv + 3, G - 5, 1.9, WHITE), (-.32, lv + 4, G - 13, .8, WHITE), (.72, lv + 3, G - 3.5, 2.3, INK), (.42, lv + 6, G - 6, 1.0, INK), (.18, lv + 12, G - 9, .5, INK)):
        P = [(cx + f * hw + (-1.1 * f * math.exp(-(((a + (b - a) * i / 30 - sh) / (G - sh) - .52) / .13) ** 2) if k == 0 else 0), a + (b - a) * i / 30) for i in range(31)]
        wd = [m * math.sin(math.pi * min(1, (i + .5) / 31)) ** .6 * ((.35 + .65 * abs(math.cos(P[i][1] * .825))) if k == 1 else 1) for i in range(31)]
        o.append(light([swell(P, wd)], col))
    for f, m in ((-.5, .8), (.25, .35)): o.append(light([swell(cub((cx + f * n, top + 5), (cx + f * n, nk + 3), (cx + f * hw * 1.1, sh - 4), (cx + f * hw * 1.25, sh + 1)), [m * math.sin(math.pi * (i + .5) / 21) for i in range(21)])], INK))
    for j in range(3): o.append(light([swell([(cx + random.uniform(-.4, .5) * w * .8, 0)] * 2, [0, 0])]))
    return o, (cx, top + 5.1, n)
o = [shape([(0, G + 1.2), (W, G + 1.2), (W, G + 1.9), (0, G + 1.9)])]
for i in range(38):                                                             # stones of the track bed
    x = random.uniform(2, W - 6); o.append(light([swell([(x + j * .5, G + 3.4 + random.uniform(0, 1.8) * 0 + (i % 3) * .95) for j in range(random.randint(6, 16))], [.15 + .35 * math.sin(math.pi * j / 15) for j in range(16)])], INK))
x = 9.5
for i in range(6):
    a, b = [(random.uniform(46, 57), random.uniform(12.2, 14.2), random.choice((0, 1, 2))) for _ in range(2)]
    A, pa = bottle(x, *a); x += (a[1] + b[1]) / 2 + 1.0; B, pb = bottle(x, *b); o += A + B
    up = min(pa[1], pb[1]) - random.uniform(5.5, 8); m = (pa[0] + pb[0]) / 2                    # the cord: round one neck, up in a loop for the hand, round the other
    c = cub((pa[0] + pa[2], pa[1]), (pa[0] + pa[2] + 2, pa[1] - 2), (m - 6, up), (m, up)) + cub((m, up), (m + 6, up), (pb[0] - pb[2] - 2, pb[1] - 2), (pb[0] - pb[2], pb[1]))[1:]
    o.append(line(c, 1.5, WHITE)); o.append(line(c, .95, RED))
    for q in (pa, pb):
        for dy in (-.5, .6): o.append(line([(q[0] - q[2] - .2, q[1] + dy), (q[0], q[1] + dy + .5), (q[0] + q[2] + .2, q[1] + dy)], .85, RED))
    x += b[1] / 2 + 13.6
print('last x', x)
open(OUT + '/m05-bottles.svg', 'w').write(svg(W, H, o))

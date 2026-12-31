"""Page 6: a rich feather and a precious stone, 100 x 446 mm. python3 -P art/m06_feather.py images"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engrave import *
OUT = sys.argv[1]; W, H = 100, 446; rnd = random.Random(11)
def bez(p, t):
    q = list(p)
    while len(q) > 1: q = [((1 - t) * a[0] + t * b[0], (1 - t) * a[1] + t * b[1]) for a, b in zip(q, q[1:])]
    return q[0]
S = [(30, 452), (18, 330), (30, 190), (52, 70), (86, 6)]
N = 420; sh = [bez(S, i / N) for i in range(N + 1)]
def fr(i):
    a, b = sh[max(0, i - 1)], sh[min(N, i + 1)]; dx, dy = b[0] - a[0], b[1] - a[1]; m = math.hypot(dx, dy); return dx / m, dy / m
def wid(t, side):                                                        # half-width of the vane along the shaft
    if t < .20: return 0
    u = (t - .20) / .80; return (27 if side > 0 else 23) * math.sin(math.pi * min(1, u ** .62 * .985 + .012)) ** .62 * (1 - .10 * u)
o = []; gaps = {1: [(.43, .012), (.71, .016)], -1: [(.55, .014), (.83, .012)]}
for side in (1, -1):
    k = 0
    for i in range(int(N * .20), N - 2, 1):
        t = i / N; w = wid(t, side) * (1 + .05 * math.sin(i * .7) * math.sin(i * .23))
        if w < 1: continue
        ux, uy = fr(i); nx, ny = -uy * side, ux * side; lift = .95 + .25 * t; x0, y0 = sh[i]; g = sum(max(0, 1 - abs(t - c) / r) for c, r in gaps[side]); sag = g * 7
        P = [(x0 + nx * w * s * (1 - .12 * s) + ux * (w * lift * s ** 1.35 - sag * s), y0 + ny * w * s * (1 - .12 * s) + uy * (w * lift * s ** 1.35 - sag * s)) for s in [j / 26 for j in range(27)]]
        fat = 1.02 if k % 7 else .55; k += 1
        o.append(light([swell(P, [fat * (1.0 - .55 * (j / 26) ** 3) * (1 + .16 * math.sin(j * .8 + i)) * min(1, (26.6 - j) / 5) for j in range(27)], .05)], INK))
        if k % 5 == 0 and .3 < t < .96:                                  # light running through the vane
            Q = P[5:20]; o.append(light([swell(Q, [.36 * math.sin(math.pi * (j + .5) / 15) for j in range(15)], .05)], WHITE))
for i in range(26):                                                      # down at the foot
    t = .165 + .05 * rnd.random(); j = int(t * N); s = rnd.choice((1, -1)); ux, uy = fr(j); L = rnd.uniform(8, 17); x0, y0 = sh[j]; b = rnd.uniform(-.5, .9)
    P = [(x0 + s * L * v + 2.2 * math.sin(v * 5 + i) * v, y0 - b * L * v + 9 * v * v) for v in [q / 16 for q in range(17)]]; o.append(light([swell(P, [.62 * (1 - q / 17) + .08 for q in range(17)], .04)], INK))
o.append(light([swell(sh, [3.1 * (1 - i / N) ** .75 + .35 for i in range(N + 1)], .05)], INK)); o.append(light([swell(sh[6:int(N * .86)], [1.15 * (1 - i / N) ** 1.2 for i in range(6, int(N * .86))], .05)], WHITE))
cx, cy = sh[36]                                                           # the precious stone, tied on with a cord
for a in (-1, 1): o.append(line([(cx - 5, cy - 9 + a * 1.4), (cx, cy - 7.4 + a * 1.4), (cx + 5, cy - 9 + a * 1.4)], 1.0, RED))
o.append(line([(cx + 4.5, cy - 8), (cx + 13, cy - 2), (cx + 17, cy + 9)], .9, RED)); bx, by = cx + 18, cy + 21
o.append(f'<circle cx="{bx:.1f}" cy="{by:.1f}" r="12.5" fill="{RED}"/><ellipse cx="{bx:.1f}" cy="{by-8:.1f}" rx="3.4" ry="1.7" fill="{INK}"/>')
o.append(light([swell([(bx + 9.6 * math.cos(v), by + 9.6 * math.sin(v)) for v in [2.2 + .06 * q for q in range(26)]], [1.7 * math.sin(math.pi * (q + .5) / 26) for q in range(26)], .05)], WHITE))
o.append(line([(cx + 17, cy + 9), (bx, by - 8)], .9, RED))
open(OUT + '/m06-feather.svg', 'w').write(svg(W, H, o))

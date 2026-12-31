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
k0 = 56; cx, cy = sh[k0]; ux, uy = fr(k0); hw = 1.55 * (1 - k0 / N) ** .75 + .35      # the precious stone, tied on with a cord
q = lambda u, v: (cx + ux * u - uy * v * hw, cy + uy * u + ux * v * hw)                    # u along the quill, v across it
for a in (-2.7, -.9, .9, 2.7): o.append(line([q(a - .5, -1.12), q(a - .15, -.5), q(a + .15, .5), q(a + .5, 1.12)], 1.25, RED))
side = 1 if q(0, 1)[0] > q(0, -1)[0] else -1; kx, ky = q(0, side * 1.45); bx = kx + 12.5; by = ky + 31
o.append(f'<circle cx="{kx:.2f}" cy="{ky:.2f}" r="1.35" fill="{RED}"/>')
o.append(line(sum([[((1 - t) ** 3 * kx + 3 * t * (1 - t) ** 2 * (kx + 7) + 3 * t * t * (1 - t) * bx + t ** 3 * bx, (1 - t) ** 3 * ky + 3 * t * (1 - t) ** 2 * (ky - 3) + 3 * t * t * (1 - t) * (ky + 4) + t ** 3 * (by - 11.6)) for t in [i / 30 for i in range(31)]]], []), 1.0, RED))
o.append(line([(kx, ky), (kx + 2.2, ky + 5), (kx + 1.2, ky + 9.5)], .9, RED))
o.append(f'<circle cx="{bx:.1f}" cy="{by:.1f}" r="12.5" fill="{RED}"/><ellipse cx="{bx:.1f}" cy="{by-10.2:.1f}" rx="2.5" ry="1.2" fill="{INK}"/>')
o.append(light([swell([(bx + 9.6 * math.cos(v), by + 9.6 * math.sin(v)) for v in [2.2 + .06 * u for u in range(26)]], [1.7 * math.sin(math.pi * (u + .5) / 26) for u in range(26)], .05)], WHITE))
open(OUT + '/m06-feather.svg', 'w').write(svg(W, H, o))

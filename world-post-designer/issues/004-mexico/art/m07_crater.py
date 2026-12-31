"""Page 7: the mouth of the volcano as the man in the sling saw it: the sky, the rim, three faces, and the rope coming down to him. 312 x 447 mm, on the ink panel.
python3 -P art/m07_crater.py images"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engrave import *
import numpy as np
OUT = sys.argv[1]; W, H = 312.0, 447.0; rnd = random.Random(12); np.random.seed(12)
CX, CY = 150.0, 122.0
def noise(seed, terms, amp):
    r = random.Random(seed); f = [(r.uniform(.5, 1) * amp / (k ** .9), k, r.uniform(0, 6.283)) for k in range(2, terms)]
    return lambda a: sum(A * math.sin(k * a + p) for A, k, p in f)
base = noise(3, 26, 5.0); fine = noise(8, 90, 2.1)
def R(a): return (104 + 26 * abs(math.cos(a)) ** 1.6) * 1.0 + base(a) + fine(a)              # the mouth: wider than high
N = 1440; A = [2 * math.pi * i / N for i in range(N + 1)]
rim = [(CX + R(a) * math.cos(a), CY + R(a) * math.sin(a) * .93) for a in A]
o = []
# the wall: ledges round the shaft, lit from the sky; each one follows the rim and grows looser as it comes down to us
paths = []; r = 0; k = 0
while r < 330:
    g = noise(100 + k, 60, 2.0 + r * .012); lit = noise(500 + k // 2, 40, .62); step = 2.7 + r * .030
    fall = math.exp(-r / 105.0); pts, ws = [], []
    for a in A:
        q = R(a) * (1 - .0010 * r) + r + 4.5 + g(a); x, y = CX + q * math.cos(a), CY + q * math.sin(a) * .93
        side = .56 + .44 * math.cos(a - math.radians(205))                 # the light falls on the left and upper wall
        w = (1.95 + r * .008) * fall * side * max(0, .62 + lit(a) * 1.25 + .35 * math.sin(a * 37 + k * 1.7) * math.sin(a * 13 - k))
        if not (0 <= x <= W and 0 <= y <= H): w = 0
        if x < 236: w *= min(1, max(0, (246 - y) / 26))                      # quiet ground under the story
        else: w *= min(1, max(0, (330 - y) / 80))
        pts.append((x, y)); ws.append(w)
    paths.append(swell(pts, ws, .16)); r += step; k += 1
o.append(light(paths)); o.append(shape(rim, CREAM))
# the rope: it bends over the rim at (E) and comes straight at us, thicker and thicker
ea = math.radians(47); E = (CX + (R(ea) - 3) * math.cos(ea), CY + (R(ea) - 3) * math.sin(ea) * .93); F = (283.0, H + 8)
def rp(s): return E[0] + (F[0] - E[0]) * s ** .92 + 3.5 * math.sin(s * 3.0) * (1 - s), E[1] + (F[1] - E[1]) * s
def wd(s): return 1.5 + 20.0 * s ** 1.75
n = 1500; S = [i / n for i in range(n + 1)]; P_ = [rp(s) for s in S]; ww = [wd(s) for s in S]
o.append(light([swell(P_, [w + 1.6 + 2.2 * s for w, s in zip(ww, S)])], INK))
o.append(light([swell(P_, ww)], CREAM))
u = [0.0]
for i in range(1, n + 1): u.append(u[-1] + math.dist(P_[i], P_[i - 1]) / ww[i])                 # length counted in thicknesses
def at(uu, v):
    lo, hi = 0, n
    while hi - lo > 1:
        m = (lo + hi) // 2
        if u[m] < uu: lo = m
        else: hi = m
    a, b = P_[max(0, lo - 2)], P_[min(n, lo + 2)]; dx, dy = b[0] - a[0], b[1] - a[1]; q = math.hypot(dx, dy) or 1
    return P_[lo][0] - dy / q * v * ww[lo] / 2, P_[lo][1] + dx / q * v * ww[lo] / 2, ww[lo]
cuts = []; t = -.6
while t < u[-1]:
    for off, thick in ((0, .10), (.12, .020), (.21, .020), (.30, .024), (.38, .034), (.45, .05)):          # the turns of the strands, and the shade in each
        q, w2 = [], []
        for j in range(19):
            v = -1 + 2 * j / 18; uu = t + off + .95 * (v + 1) / 2 + .13 * math.sin(math.pi * v)
            if 0 <= uu < u[-1]: x, y, w = at(uu, v); q.append((x, y)); w2.append(thick * w * (.55 + .45 * math.cos(v * 1.2)) * (1.9 if v > .35 and off else 1))
        if len(q) > 5: cuts.append(swell(q, w2, .02))
    t += .60
o.append(light(cuts, INK))
# three faces over the rim: they hold the rope
def man(x, y, s, hat, lean):
    m = []; c, sn = math.cos(lean), math.sin(lean); f = lambda p: [(x + s * (a * c - b * sn), y + s * (a * sn + b * c)) for a, b in p]
    m.append(shape(f([(-7.4 + 14.8 * i / 24, 11 if i in (0, 24) else 2.0 + 5.2 * abs(i / 12 - 1) ** 3.2) for i in range(25)]), INK))
    m.append(shape(f([(-1.4, 0), (1.4, 0), (1.8, 3.4), (-1.8, 3.4)]), INK))
    m.append(shape(f([(2.5 * math.cos(i * .2), -1.7 + 3.1 * math.sin(i * .2)) for i in range(32)]), INK))
    if hat == 'm': m.append(shape(f([(-5.2, -2.6), (-3.2, -3.4), (-2.6, -6.2), (0, -8.2), (2.6, -6.2), (3.2, -3.4), (5.2, -2.6), (2, -1.8), (-2, -1.8)]), INK))
    else: m.append(shape(f([(-4.6, -3.4), (-3.4, -5.6), (0, -6.6), (3.6, -5.2), (4.4, -3.1), (0, -2.6)]), INK))
    return m
def limb(p, w0, w1):                                                      # an arm: three points, thick at the shoulder
    q = [((1 - t) ** 2 * p[0][0] + 2 * t * (1 - t) * p[1][0] + t * t * p[2][0], (1 - t) ** 2 * p[0][1] + 2 * t * (1 - t) * p[1][1] + t * t * p[2][1]) for t in [i / 24 for i in range(25)]]
    return light([swell(q, [w0 + (w1 - w0) * i / 24 for i in range(25)])], INK) + f'<circle cx="{q[-1][0]:.2f}" cy="{q[-1][1]:.2f}" r="{w1*.72:.2f}" fill="{INK}"/>'
# the rope runs on over the rim, up into their hands
up = [(E[0] - 24 + 26 * t, E[1] - 23 + 25 * t + 2.5 * math.sin(math.pi * t)) for t in [i / 30 for i in range(31)]]
o.append(line(up, 3.0, INK)); o.append(line(up, 1.5, CREAM))
o += [line([(x - .5, y - .6), (x + .5, y + .6)], .35) for x, y in up[1::2]]
for deg, s, hat, tilt in ((31, 1.65, 'm', -26), (63.5, 1.75, 'c', 10), (86, 1.5, 'm', 12)):
    a = math.radians(deg); q = R(a) - 9.5 * s * .9; x, y = CX + q * math.cos(a), CY + q * math.sin(a) * .93; o += man(x, y, s, hat, math.radians(tilt))
    if deg == 86: continue
    c, sn = math.cos(math.radians(tilt)), math.sin(math.radians(tilt)); g = lambda u, v: (x + s * (u * c - v * sn), y + s * (u * sn + v * c)); k = -1 if deg < 45 else 1    # k: the side on which the rope lies
    for (u, v), i in zip(((k * 3.0, 5.2), (-k * 3.2, 4.4)), ((19, 9) if k < 0 else (24, 14))):
        A, B = g(u, v), up[i]; m = ((A[0] + B[0]) / 2 - 2.2, (A[1] + B[1]) / 2 - 4.5); o.append(limb((A, m, B), 4.6, 2.9))
open(OUT + '/m07-crater.svg', 'w').write(svg(W, H, o)); print(round(E[0]), round(E[1]))

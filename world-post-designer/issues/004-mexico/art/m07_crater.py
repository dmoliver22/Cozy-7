"""Page 7: the mouth of the volcano as the man in the sling saw it: the sky, the rim, three men, and the rope coming down to him. 312 x 447 mm, on the ink panel.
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
# three men on the rim, whole figures against the sky, leaning back on the rope: feet, knees, hips, a bent back, elbows
from shapely.geometry import Point, Polygon, LineString
from shapely.ops import unary_union
def pd(g): return ''.join(d(list(r.coords)) for p in getattr(g, 'geoms', [g]) if p.geom_type == 'Polygon' for r in [p.exterior, *p.interiors])
def bone(*pr): c = [Point(x, y).buffer(r, 16) for x, y, r in pr]; return unary_union([a.union(b).convex_hull for a, b in zip(c, c[1:])])
def ground(x):                                                                # the rim under a foot
    q = [p for p in rim if p[1] > CY and abs(p[0] - x) < 3]; return min(q, key=lambda p: abs(p[0] - x))[1]
def man(hx, k, lean, hat, rope, grip, step=(8.5, -2.5), beard=True):
    """hx: x of the hips; k: scale; lean: how far the shoulders lie behind the hips; rope: f(x) -> y; grip: x of the front and the back hand."""
    f1, f2 = hx + step[0] * k, hx + step[1] * k; g1, g2 = ground(f1) + .6, ground(f2) + .6; hy = (g1 + g2) / 2 - 15.5 * k; H_ = (hx, hy)
    sh = (hx - lean * k, hy - 13.2 * k); nk = (sh[0] + 1.0 * k, sh[1] - 2.6 * k); hd = (sh[0] + 2.2 * k, sh[1] - 6.4 * k); P2 = []
    for (fx, gy, b) in ((f1, g1, 2.6), (f2, g2, 1.2)):                              # legs, bent at the knee, a boot flat on the rock
        kn = ((hx + fx) / 2 + b * k, (hy + gy) / 2 - .8 * k); P2 += [bone((hx, hy, 2.7 * k), (*kn, 1.9 * k), (fx, gy - 1.6 * k, 1.25 * k)), bone((fx - .6 * k, gy - .9 * k, 1.25 * k), (fx + 2.7 * k, gy - .6 * k, .8 * k))]
    mid = ((hx + sh[0]) / 2 - 1.2 * k, (hy + sh[1]) / 2); P2.append(bone((hx, hy - .4 * k, 3.3 * k), (*mid, 3.5 * k), (sh[0], sh[1] + 1.2 * k, 3.7 * k)))        # the bent back
    P2.append(Polygon([(hx - 4.0 * k, hy - 3 * k), (hx + 3.4 * k, hy - 3.4 * k), (hx + 5.4 * k, hy + 3.4 * k), (hx - 5.6 * k, hy + 3.0 * k)]).buffer(.5 * k))            # skirt of the doublet
    P2 += [bone((*nk, 1.4 * k), (*hd, 1.4 * k)), Polygon([(hd[0] + 2.15 * k * math.cos(t), hd[1] + 2.75 * k * math.sin(t)) for t in [i * math.pi / 16 for i in range(32)]])]
    P2.append(Polygon([(hd[0] + 1.7 * k, hd[1] - 1.0 * k), (hd[0] + 3.1 * k, hd[1] + .5 * k), (hd[0] + 1.8 * k, hd[1] + .9 * k)]))                                                    # a nose
    if beard: P2.append(Polygon([(hd[0] + .2 * k, hd[1] + 1.2 * k), (hd[0] + 2.2 * k, hd[1] + 1.1 * k), (hd[0] + 3.0 * k, hd[1] + 4.0 * k), (hd[0] + .9 * k, hd[1] + 3.0 * k)]).buffer(.25 * k))
    if hat == 'brim': P2 += [bone((hd[0] - 4.0 * k, hd[1] - 1.4 * k, .5 * k), (hd[0] + 4.2 * k, hd[1] - 1.9 * k, .45 * k)), bone((hd[0] - .9 * k, hd[1] - 2.6 * k, 1.9 * k), (hd[0] + .9 * k, hd[1] - 2.8 * k, 1.7 * k))]
    elif hat == 'cap': P2 += [bone((hd[0] - 2.2 * k, hd[1] - 2.0 * k, 1.35 * k), (hd[0] + 1.6 * k, hd[1] - 2.4 * k, 1.1 * k))]
    else: P2 += [bone((hd[0] - 1.6 * k, hd[1] - .6 * k, 1.7 * k), (hd[0] + .2 * k, hd[1] - 2.0 * k, 1.5 * k)), bone((hd[0] - 2.0 * k, hd[1] + .4 * k, 1.1 * k), (hd[0] - 1.9 * k, hd[1] + 2.4 * k, .6 * k))]
    body = unary_union(P2).buffer(.35).buffer(-.35); arms = []
    for gx, drop in zip(grip, (1.6, 4.6)):                                             # arms: shoulder, elbow below it, hand on the rope
        hnd = (gx, rope(gx)); s0 = (sh[0] + .9 * k, sh[1] + .6 * k); e = ((s0[0] + hnd[0]) / 2 - .3 * k, (s0[1] + hnd[1]) / 2 + drop * k); arms.append((unary_union([bone((*s0, 1.9 * k), (*e, 1.45 * k), (*hnd, 1.0 * k)), Point(hnd).buffer(1.35 * k)]), e, s0, hnd))
    return body, arms, (hx, hy, sh, mid, k)
KN = [(118.0, 214.0), (138.0, 205.5), (152.0, 202.0), (180.0, 196.0), (207.0, 189.0), (217.0, 190.0), (E[0] + 1.0, E[1] - 1.0)]                 # the rope, from the tail to the edge
import numpy as _n; from scipy.interpolate import PchipInterpolator as _p; _f = _p([q[0] for q in KN], [q[1] for q in KN]); ropey = lambda x: float(_f(x))
men = [(203.5, 1.15, 7.6, 'brim', (218.0, 210.5), (8.5, -1.5), True), (173.5, 1.12, 5.6, 'hair', (188.0, 180.0), (8.0, -3.0), True), (143.5, 1.15, 6.6, 'cap', (158.5, 150.5), (9.0, -2.0), False)]
F_ = [man(hx, k, ln, hat, ropey, gr, st, bd) for hx, k, ln, hat, gr, st, bd in men]
for body, arms, _ in F_: o.append(f'<path d="{pd(arms[1][0].buffer(.5))}" fill="{CREAM}"/><path d="{pd(arms[1][0])}" fill="{INK}"/>')                 # the far arm goes behind
X1 = E[0] + 1.0; rp2 = [(X1 - (X1 - 138.0) * i / 90, ropey(X1 - (X1 - 138.0) * i / 90)) for i in range(91)]
tail = [(138.0, ropey(138)), (131, 209), (127, 216), (122, ground(122) - 1.8), (112, ground(112) - 1.7), (104, ground(104) - 1.6)]
for _ in range(4): tail = [tail[0]] + [q for a_, b_ in zip(tail, tail[1:]) for q in ((a_[0] * .75 + b_[0] * .25, a_[1] * .75 + b_[1] * .25), (a_[0] * .25 + b_[0] * .75, a_[1] * .25 + b_[1] * .75))] + [tail[-1]]
rp2 += tail; o.append(line(rp2, 2.6, INK)); o.append(line(rp2, 1.25, CREAM)); LS = LineString(rp2)
for i in range(int(LS.length / 2.1)): p, q = LS.interpolate(i * 2.1 + .6), LS.interpolate(i * 2.1 + 1.5); dx, dy = q.x - p.x, q.y - p.y; o.append(line([(p.x + dy * .45, p.y - dx * .45), (q.x - dy * .45, q.y + dx * .45)], .32))
for body, arms, (hx, hy, sh, mid, k) in F_:
    o.append(f'<path d="{pd(body)}" fill="{INK}"/>'); a0 = arms[0][0]; o.append(f'<path d="{pd(a0.buffer(.55).intersection(body))}" fill="{CREAM}"/><path d="{pd(a0)}" fill="{INK}"/>'); o.append(f'<path d="{pd(Point(arms[1][3]).buffer(1.35 * k))}" fill="{INK}"/>')
    cuts = [swell([(sh[0] + (hx - sh[0]) * t + (-2.7 + j * 1.15 - 1.7 * math.sin(math.pi * t)) * k, sh[1] + 1.0 * k + (hy - sh[1] - 1.5 * k) * t) for t in [i / 16 for i in range(17)]], [(.62 - .13 * j) * k * math.sin(math.pi * (i + .5) / 17) for i in range(17)], .06) for j in range(3)]       # light along the back
    cuts.append(swell([(hx - 4.3 * k + 8.4 * k * i / 12, hy - 1.9 * k + .5 * math.sin(math.pi * i / 12)) for i in range(13)], [.42 * k] * 13, .05)); o.append(light(cuts))                                                                       # a belt
open(OUT + '/m07-crater.svg', 'w').write(svg(W, H, o)); print(round(E[0]), round(E[1]))

"""Page 14. A clear plastic bag, knotted, hanging straight down, full of githeri: maize, wide at the crown with a pointed foot, and red beans. Line and flat red only, like the T-shirt on page 13. 124 x 176 mm. n14_bag.py out.svg"""
import sys, math
import numpy as np
rng = np.random.default_rng(100000); W, H = 124.0, 176.0; INK, RED, WHITE, CREAM = '#141211', '#B5121B', '#ffffff', '#faf4e6'; CX = 62.0; o = []; a = o.append
def smooth(P, closed=True):                                   # a soft line through points
    P = np.asarray(P, float); n = len(P); s = f'M{P[0][0]:.2f},{P[0][1]:.2f}'
    for i in range(n if closed else n - 1):
        p0, p1, p2, p3 = (P[(i + k) % n] if closed else P[min(max(i + k, 0), n - 1)] for k in (-1, 0, 1, 2)); c1, c2 = p1 + (p2 - p0) / 6, p2 - (p3 - p1) / 6
        s += f'C{c1[0]:.2f},{c1[1]:.2f} {c2[0]:.2f},{c2[1]:.2f} {p2[0]:.2f},{p2[1]:.2f}'
    return s + ('Z' if closed else '')
# the outline of the full bag, hung from the knot at (62, 33): sagging, a little crooked, its two bottom corners pulled out by the weight
OUT = [(62, 36), (54.5, 40), (46, 48), (33, 58), (20, 69), (12.4, 84), (9.4, 104), (9.2, 126), (11.6, 146), (13.4, 158), (12.6, 165.4), (17.6, 169.0), (30, 170.4), (48, 172.6), (66, 173.0), (84, 171.8), (99, 169.4), (108.4, 169.6), (112.6, 165.6), (111, 157), (113.4, 143), (115.4, 124), (114.6, 103), (111, 84), (103, 69), (90, 58), (78, 48), (69.5, 40)]
sys.path.insert(0, __file__.rsplit("/", 1)[0] if "/" in __file__ else "."); from outline import dense, inside_poly
D = dense(OUT); near = lambda q: np.sqrt(((D[None] - np.atleast_2d(q)[:, None]) ** 2).sum(-1)).min(1)
top = lambda x: 82 + 5.5 * math.sin((x - 20) / 19) + 3.0 * math.sin(x / 7.0 + 1)         # how high the beans lie
# places: three sweeps, the back ones first, so that no hole is left
items = []
for sweep, gap in ((0, 8.2), (1, 7.4)):
    pts = []
    for _ in range(26000):
        p = np.array([rng.uniform(8, 116), rng.uniform(74, 172)])
        if p[1] < top(p[0]) + (3.5 if sweep else 5): continue
        if pts and (((np.array(pts) - p) ** 2).sum(1).min() < gap ** 2): continue
        if not inside_poly(p, D)[0] or near(p)[0] < 3.7: continue
        pts.append(p)
    pts.sort(key=lambda p: p[1] + rng.uniform(-9, 9)); items += [(p, sweep) for p in pts]
def put(P, x, y, r, s=1.0):
    c, k = math.cos(r) * s, math.sin(r) * s; P = np.asarray(P, float); return np.stack([x + P[:, 0] * c - P[:, 1] * k, y + P[:, 0] * k + P[:, 1] * c], 1)
def bean(x, y, r, s):
    t = np.linspace(0, 2 * math.pi, 22, endpoint=False); X, Y = 8.0 * np.cos(t), 4.5 * np.sin(t) * (1 - .10 * np.cos(2 * t)); Y = Y - .034 * X ** 2 + .8 + 1.0 * np.exp(-(X / 2.8) ** 2) * (np.sin(t) < 0) * 0 - .9 * np.exp(-(X / 3.0) ** 2) * (np.sin(t) > 0); B = put(np.stack([X, Y], 1), x, y, r, s)
    a(f'<path d="{smooth(B)}" fill="{RED}" stroke="{INK}" stroke-width=".62"/>')
    a(f'<path d="{smooth(put([(-5.0, -2.6), (-2.6, -3.0), (0, -3.0)], x, y, r, s), False)}" fill="none" stroke="{WHITE}" stroke-width=".72" stroke-linecap="round"/>')
    a(f'<path d="{smooth(put([(-1.5, 3.05), (0, 2.75), (1.5, 3.05)], x, y, r, s), False)}" fill="none" stroke="{WHITE}" stroke-width="1.1" stroke-linecap="round"/>')
def maize(x, y, r, s):
    j = rng.uniform(-.35, .35, 8); K = [(-4.7 + j[0], -4.1), (-2.2, -5.5 + j[1]), (0, -5.1 + j[2] * .6), (2.3, -5.6 + j[3]), (4.8 + j[4], -4.0), (4.6, -.6 + j[5]), (2.9 + j[6] * .5, 3.4), (1.25, 5.9), (0, 6.5), (-1.25, 5.9), (-2.9, 3.3 + j[7]), (-4.6, -.8)]
    a(f'<path d="{smooth(put(K, x, y, r, s))}" fill="{WHITE}" stroke="{INK}" stroke-width=".62" stroke-linejoin="round"/>')
    a(f'<path d="{smooth(put([(-2.9, -3.5), (-1.2, -2.6), (1.1, -2.6), (2.8, -3.6)], x, y, r, s), False)}" fill="none" stroke="{INK}" stroke-width=".5" stroke-linecap="round"/>')          # the dent in the crown
    a(f'<path d="{smooth(put([(-1.5, 4.1), (-1.9, 1.6), (0, -.2), (1.9, 1.6), (1.5, 4.1)], x, y, r, s), False)}" fill="none" stroke="{INK}" stroke-width=".42" stroke-linecap="round"/>')      # the germ
    a(f'<path d="{smooth(put([(-1.15, 5.7), (0, 5.2), (1.15, 5.7), (0, 6.5)], x, y, r, s))}" fill="{INK}"/>')
    for k in range(3): u = 3.9 - k * .75; a(f'<path d="{smooth(put([(u, -2.9 + k * .3), (u - .15, -.6), (u - 1.0, 2.0 - k * .5)], x, y, r, s), False)}" fill="none" stroke="{INK}" stroke-width=".3"/>')
a(f'<defs><clipPath id="b"><path d="{smooth(OUT)}"/></clipPath></defs><path d="{smooth(OUT)}" fill="{WHITE}"/><g clip-path="url(#b)">')
xs = np.linspace(4, 120, 60); a(f'<path d="M4,176L' + ' '.join(f'{x:.1f},{top(x) + 5:.2f}' for x in xs) + f'L120,176Z" fill="{INK}"/>')
kind = {}; nb = nm = 0
for i, (p, sw) in enumerate(items):
    prev = [k for q, k in kind.values() if ((q - p) ** 2).sum() < 11.5 ** 2]; red = rng.random() < (.80 if prev.count(1) == 0 else .42 if prev.count(1) == 1 else .12); kind[i] = (p, int(red))
    ang = rng.uniform(0, 2 * math.pi); s = rng.uniform(.93, 1.07)
    if red: bean(*p, ang, s); nb += sw
    else: maize(*p, ang, s); nm += sw
a('</g>')
# the plastic: light catching it, and the creases that run down from the knot
def glint(P, w):                                              # a sliver of light: pointed at both ends
    Q = dense(np.vstack([P, P[::-1]]))[:14 * (len(P) - 1)]; d = np.gradient(Q, axis=0); d /= np.linalg.norm(d, axis=1)[:, None]; n = np.stack([-d[:, 1], d[:, 0]], 1) * (np.sin(np.linspace(0, math.pi, len(Q))) ** .7 * w / 2)[:, None]
    a('<path d="M' + 'L'.join(f'{x:.2f},{y:.2f}' for x, y in np.vstack([Q + n, (Q - n)[::-1]])) + f'Z" fill="{WHITE}" stroke="{INK}" stroke-width=".5" stroke-linejoin="round"/>')
for P, w in (([(17.6, 88), (15.4, 108), (15.6, 130), (19.0, 152)], 4.2), ([(23.6, 92), (22.0, 106), (22.4, 120)], 1.7), ([(103.6, 84), (108.8, 102), (109.6, 124)], 2.6), ([(98, 163.6), (84, 167.0), (68, 168.2)], 2.0)): glint(np.array(P, float), w)
for P, w in (([(59.5, 38), (52, 50), (41, 63), (30, 77)], .55), ([(60.6, 38), (56, 54), (50.5, 68), (46, 80)], .75), ([(61.8, 38), (61.4, 52), (62.5, 66), (61.2, 79)], .5), ([(63.4, 38), (68, 53), (73, 66), (76.4, 78)], .75), ([(64.6, 38), (73, 51), (84, 64), (94, 78)], .55), ([(58.8, 40), (48.6, 51), (35, 62), (24, 75)], .35), ([(65.4, 40), (76, 51), (90, 62.4), (100.6, 74)], .35), ([(61, 38), (58.8, 54), (56, 66)], .35), ([(62.8, 38), (65.4, 52), (67.6, 62)], .35),
             ([(12.8, 164.8), (17, 160.4), (19.4, 154)], .45), ([(13.4, 165.4), (20, 163.4), (26, 163.8)], .45), ([(112, 165.2), (107.6, 160.4), (105.6, 154)], .45), ([(111.6, 165.8), (104.6, 163.8), (99, 164.4)], .45)):
    a(f'<path d="{smooth(P, False)}" fill="none" stroke="{WHITE}" stroke-width="{w + 1.1}" stroke-linecap="round"/><path d="{smooth(P, False)}" fill="none" stroke="{INK}" stroke-width="{w}" stroke-linecap="round"/>')
a(f'<path d="{smooth(OUT)}" fill="none" stroke="{INK}" stroke-width="1.15" stroke-linejoin="round"/>')
# the twist above the beans, the knot, and the loose end
END = [(58.4, 30.5), (55, 24), (49.6, 16.4), (44.4, 9.6), (47.8, 8.4), (50.6, 5.2), (54.8, 6.8), (58, 3.2), (62.4, 5.6), (66.6, 2.8), (70, 6.6), (74.6, 5.6), (77, 9.2), (81.2, 10.6), (75.6, 17), (69.6, 24.4), (65.8, 30.5)]
a(f'<path d="{smooth(END)}" fill="{WHITE}" stroke="{INK}" stroke-width="1.05" stroke-linejoin="round"/>')
for P, w in (([(60, 29), (56.6, 20), (52, 11.4)], .5), ([(61.4, 29), (60.2, 18), (58.4, 8.6)], .7), ([(62.8, 29), (64.6, 18), (66.4, 8)], .5), ([(64.2, 29), (69, 19.6), (74.6, 11)], .7), ([(60.8, 28), (58.4, 21), (55.8, 15)], .3), ([(63.6, 28), (66.8, 21), (70, 14.6)], .3)):
    a(f'<path d="{smooth(P, False)}" fill="none" stroke="{INK}" stroke-width="{w}" stroke-linecap="round"/>')
KN = [(55.6, 34), (56.6, 30.2), (60.4, 28.6), (65, 28.8), (68.4, 31), (68.8, 35), (66.4, 38.4), (62, 39.2), (57.8, 37.8)]
a(f'<path d="{smooth(KN)}" fill="{WHITE}" stroke="{INK}" stroke-width="1.15"/>')
for P, w in (([(56.6, 36.2), (60, 33.4), (64.6, 32), (68, 32.6)], .9), ([(57, 33), (60.6, 31), (65, 30.2)], .5), ([(59, 38), (62.6, 35.4), (67.6, 35.2)], .6), ([(62.4, 38.6), (64.6, 37), (67, 36.6)], .35)):
    a(f'<path d="{smooth(P, False)}" fill="none" stroke="{INK}" stroke-width="{w}" stroke-linecap="round"/>')
open(sys.argv[1], 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W:g}mm" height="{H:g}mm" viewBox="0 0 {W:g} {H:g}">' + ''.join(o) + '</svg>'); print(nb, 'beans and', nm, 'grains in front')

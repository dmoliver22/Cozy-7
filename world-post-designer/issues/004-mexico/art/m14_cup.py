"""Page 14: a cup of chocolate seen from straight above, and what goes into it. Our own drawing, no source picture.
python3 art/m14_cup.py images/m14-cup.svg"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engrave import *
random.seed(14); W, H, X, Y = 312, 296, 156, 149; R = 141; o = []
C = lambda x, y, r, f='none', s=None, w=0: f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r:.2f}" fill="{f}"' + (f' stroke="{s}" stroke-width="{w}"' if s else '') + '/>'
pol = lambda r, a, x=X, y=Y: (x + r * math.cos(a), y + r * math.sin(a))
o.append(C(X + 3.4, Y + 4.4, R + .6, '#d8d1c4')); o.append(C(X, Y, R, WHITE, INK, 1.5))
# the rim: strokes that swell, all the way round, like the turned lip of a clay cup
N = 220; rim = []
for i in range(N):
    a = 2 * math.pi * i / N; s = .5 + .5 * math.cos(a - math.radians(58)); pts = [pol(R - 1.4 - 5.6 * k / 8, a + .03 * k / 8) for k in range(9)]; rim.append(swell(pts, [(.16 + 1.15 * s) * math.sin(math.pi * (k + .3) / 8.6) for k in range(9)]))
o.append(light(rim, INK)); o.append(C(X, Y, R - 10.4, 'none', RED, 3.0)); L = R - 14.5
o.append(C(X, Y, L, INK))
# foam: bubbles packed against the rim, thinning to a trailing swirl
B = []
def edge(a): return 9 + 6.5 * math.sin(3 * a + .6) + 4.5 * math.sin(5 * a + 2) + 11 * max(0, math.cos(a - math.radians(112))) ** 6
def put(r, tries, reach):
    for _ in range(tries):
        a = random.uniform(0, 2 * math.pi); t = random.random() ** 1.5 * reach * max(4, edge(a)); rr = L - .4 - r - t
        x, y = pol(rr, a)
        if all((x - p) ** 2 + (y - q) ** 2 > (r + s + .22) ** 2 for p, q, s, _ in B): B.append((x, y, r, t / max(4, edge(a))))
for r, n, m in ((4.6, 60, .5), (3.6, 160, .7), (2.8, 420, .85), (2.1, 1100, 1), (1.5, 2600, 1.05), (1.0, 5000, 1.15), (.62, 7000, 1.4)): put(r, n, m)
for x, y, r, t in B:
    solid = random.random() > t * .62
    o.append(C(x, y, r, CREAM) if solid else C(x, y, r - .16, 'none', CREAM, .32))
    if r > 1.3:
        a0, col = math.radians(200), INK if solid else CREAM; arc = [pol(r * .66, a0 + k * .16, x, y) for k in range(9)]
        o.append(line(arc, .3 if r > 2.4 else .22, col))
# a chile, red, along the lower left
def body(path, wid): return d([(x - dy * w, y + dx * w) for (x, y, dx, dy), w in zip(path, wid)] + [(x + dy * w, y - dx * w) for (x, y, dx, dy), w in reversed(list(zip(path, wid)))])
def arcp(cx, cy, r, a0, a1, n=60, wob=0): 
    P = [(cx + (r + wob * math.sin(i / n * 7)) * math.cos(math.radians(a0 + (a1 - a0) * i / n)), cy + (r + wob * math.sin(i / n * 7)) * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]; out = []
    for i, (x, y) in enumerate(P):
        a, b = P[max(0, i - 1)], P[min(n, i + 1)]; q = math.hypot(b[0] - a[0], b[1] - a[1]); out.append((x, y, (b[0] - a[0]) / q, (b[1] - a[1]) / q))
    return out
ch = arcp(66, 226, 46, 178, 78, 60, 1.6); wid = [9.4 * (.62 + .38 * math.sin(math.pi / 2 * min(1, i / 20))) * (1 - (i / 60) ** 2.4) ** .85 + .25 for i in range(61)]
o.append(f'<path d="{body(ch, wid)}" fill="{RED}"/>')
o.append(light([swell([(x - dy * w * f, y + dx * w * f) for (x, y, dx, dy), w in list(zip(ch, wid))[a:b]], [mx * math.sin(math.pi * k / (b - a - 1)) for k in range(b - a)]) for f, a, b, mx in ((-.55, 5, 44, .9), (-.28, 9, 30, .5), (.45, 14, 50, .55), (.12, 24, 46, .4), (-.75, 16, 36, .4))]))
x, y, dx, dy = ch[0]; o.append(shape([(x - 5.6, y + 1.2), (x - 4.2, y - 2.6), (x - 1.3, y - 4), (x - 1.9, y - 15), (x + .2, y - 17.4), (x + 2.6, y - 15.6), (x + 1.7, y - 4), (x + 4.6, y - 2.6), (x + 6, y + 1.2), (x + 3, y - .2), (x, y + 1.6), (x - 3, y - .2)]))
# almonds and hazelnuts, lower right
def almond(x, y, a, s=1):
    P = [(12.5 * math.cos(t), 7.0 * math.sin(t) * (1 - .34 * math.cos(t))) for t in [2 * math.pi * i / 72 for i in range(72)]]; P = [(p if p > -9 else p * 1.05, q) for p, q in P]
    g = [shape(P)] + [light([swell([(-10.6 + 20.6 * k / 16, f * (6.2 * math.sin(math.acos(max(-1, min(1, (-10.6 + 20.6 * k / 16) / 12.5)))) * (1 - .3 * (-10.6 + 20.6 * k / 16) / 12.5))) for k in range(17)], [.62 * math.sin(math.pi * (k + .4) / 16.8) for k in range(17)]) for f in (-.72, -.42, -.12, .2, .5, .78)])]
    return f'<g transform="translate({x} {y}) rotate({a}) scale({s})">{"".join(g)}</g>'
def hazel(x, y, a):
    P = [(7.6 * math.cos(t), 7.9 * math.sin(t) - (1.1 if abs(math.sin(t) + 1) < .02 else 0)) for t in [2 * math.pi * i / 72 for i in range(72)]]
    cap = [(7.2 * math.cos(math.radians(k)), 4.0 + 1.5 * math.sin(math.radians(k * 6)) * .35 + 1.2 * math.sin(math.radians(k))) for k in range(0, 181, 6)]
    g = [shape(P), shape([(7.5 * math.cos(math.radians(k)), 7.9 * math.sin(math.radians(k))) for k in range(32, 149, 6)], CREAM, INK, .5)] + [light([swell([(u * math.cos(math.radians(t)) , -6.6 + 11 * (t + 90) / 124) for t in range(-80, 31, 8)], [.55 * math.sin(math.pi * k / 13) for k in range(14)]) for u in (-5.6, -3.4, -1.2, 1.2, 3.4, 5.6)])]
    return f'<g transform="translate({x} {y}) rotate({a})">{"".join(g)}</g>'
o += [almond(275, 254, -38), almond(296, 243, 64), almond(250, 278, 12), almond(281, 279, -12), almond(300, 211, 96), almond(298, 286, 4)]
o += [hazel(288, 227, 20), hazel(264, 267, -40), hazel(302, 263, 150), hazel(230, 285, 80), hazel(267, 286.5, 10), hazel(287, 264, -90)]
# cinnamon, upper left: two rolled quills
def quill(x, y, a, l):
    g = [shape([(0, -5), (l, -5), (l, 5), (0, 5)]), light([swell([(1.5 + (l - 3) * k / 24, f + .3 * math.sin(k * .8 + f)) for k in range(25)], [m * math.sin(math.pi * (k + .3) / 24.6) for k in range(25)]) for f, m in ((-3.6, .5), (-2.2, .8), (0, .35), (1.6, .6), (3.4, .45))])]
    g.append(f'<ellipse cx="{l}" cy="0" rx="2.6" ry="5" fill="{CREAM}" stroke="{INK}" stroke-width=".8"/><path d="M{l-1.2} -2.4C{l+1.6} -3.4 {l+1.6} -.2 {l} -.1C{l-1.4} 0 {l-1} -1.8 {l+.2} -1.5M{l-1.2} 2.6C{l+1.6} 3.4 {l+1.6} .4 {l} .3" fill="none" stroke="{INK}" stroke-width=".7"/>')
    return f'<g transform="translate({x} {y}) rotate({a})">{"".join(g)}</g>'
o += [quill(6.5, 55, -44, 58), quill(8.5, 73, -50, 44)]
# vanilla, upper right, following the cup
for cr, a0, a1, w in ((153, -66, -22, 2.5), (161, -58, -17, 2.2)):
    v = arcp(X, Y, cr, a0, a1, 70, .7); wd = [w * min(1, .35 + i / 9) * min(1, .08 + (70 - i) / 16) for i in range(71)]
    o.append(f'<path d="{body(v, wd)}" fill="{INK}"/>' + light([swell([(x - dy * u * f, y + dx * u * f) for (x, y, dx, dy), u in list(zip(v, wd))[6:64]], [.45 * math.sin(math.pi * k / 57) for k in range(58)]) for f in (-.45, .3)]))
    x, y, dx, dy = v[0]; o.append(line([(x, y), (x - dx * 4, y - dy * 4), (x - dx * 6 + dy * 2.4, y - dy * 6 - dx * 2.4)], 1.7))
open(sys.argv[1], 'w').write(svg(W, H, o)); print(len(B), 'bubbles', len(''.join(o)) // 1000, 'KB')

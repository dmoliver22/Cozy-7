"""Page 13: Peru 3, Bulgaria 2, growing out of a flowerpot. Every flower stands at the height of its minute: y = 300 - 290 x minute / 90. Ours; nobody measured the pot. 194 x 397 mm. python3 -P art/n13_pot.py images"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from flat import *
W, H = 194, 397; o = []; Y = lambda m: 300 - 290 * m / 90
def ball(x, y, r, petal, c2):
    it = []
    for i in range(10): a = 2 * math.pi * i / 10 - math.pi / 2; it.append(f'<ellipse cx="0" cy="{-r * 1.42:.2f}" rx="{r * .44:.2f}" ry="{r * .78:.2f}" fill="{petal}" transform="translate({x:.2f} {y:.2f}) rotate({math.degrees(a) + 90 + 18:.1f})"/>')
    it.append(circ(x, y, r, WHITE, INK, .9)); P = lambda q, a: (x + q * math.cos(a), y + q * math.sin(a)); body = [P(r, 2 * math.pi * i / 60) for i in range(60)]; inn = []
    pent = [P(r * .36, -math.pi / 2 + 2 * math.pi * i / 5) for i in range(5)]; inn.append(shape(pent, INK))
    for i in range(5):
        a = -math.pi / 2 + 2 * math.pi * i / 5; inn.append(line([P(r * .36, a), P(r * .68, a)], .9, INK)); inn.append(shape([P(r * .68, a), P(r * .86, a + .36), P(r * 1.1, a + .3), P(r * 1.1, a - .3), P(r * .86, a - .36)], INK)); inn.append(line([P(r * .86, a + .36), P(r * .86, a + 2 * math.pi / 5 - .36)], .9, INK))
    return it + [clip(f'b{int(x)}{int(y)}', body, inn), circ(x, y, r, 'none', INK, .9)]
def leaf(x, y, a, l):
    c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); T = lambda u, v: (x + u * c - v * s, y + u * s + v * c)
    return [blob([T(0, 0), T(l * .3, -l * .17), T(l * .68, -l * .13), T(l, 0), T(l * .66, l * .13), T(l * .28, l * .15)], INK, k=8), line([T(l * .08, 0), T(l * .86, 0)], .6, WHITE)]
o.append(line([(2, Y(45)), (194, Y(45))], .7, INK))      # half-time
# goals: minute, x, petals, the leaves on its stem
G = [(13, 38, INK, 9.5), (50, 58, INK, 10.5), (51, 160, RED, 11.5), (56, 109, RED, 11.5), (73, 92, RED, 13)]
for m, x, c, r in G:
    x0 = 97 + (x - 97) * .30; y = Y(m); pts = [(x0, 318), (x0 + (x - x0) * .25, 300 - (300 - y) * .30), (x0 + (x - x0) * .8, 300 - (300 - y) * .66), (x, y)]; o.append(curve(pts, 2.1))
    q = smooth(pts, 10, False)
    for t, s in ((.42, 1), (.55 if m == 73 else .66, -1)) if m > 20 else ((.5, -1),): p = q[int(t * len(q))]; o += leaf(p[0], p[1], -35 if s > 0 else -145, 16)
for m, x, c, r in G: o += ball(x, Y(m), r, c, c)
# the earth, the rim, the pot
o.append(blob([(44, 303), (60, 297), (80, 300), (98, 296), (118, 300), (136, 297), (150, 303), (140, 312), (54, 312)], INK))
for x, y, r in ((40, 299.5, 1.1), (154, 298, 1.3), (160, 302, .8), (70, 294.5, 1)): o.append(circ(x, y, r, INK))
o += [shape([(48, 322), (146, 322), (134, 394), (60, 394)], RED), shape([(38, 303), (156, 303), (153, 324), (41, 324)], RED), shape([(40.9, 323.4), (153.1, 323.4), (152, 328.5), (42, 328.5)], INK), shape([(60, 394), (134, 394), (134, 397), (60, 397)], INK)]
save('n13-pot', W, H, o); print({m: round(Y(m), 1) for m in (0, 13, 45, 50, 51, 56, 73, 90)})

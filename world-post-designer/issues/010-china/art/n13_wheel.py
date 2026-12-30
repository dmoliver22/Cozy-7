"""Page 13. A cart wheel with fifty spokes, one for each day of the term that the Tang code gave for broken bones. Spokes 1-19 are dark: the days that the file covers (4th to 22nd of the month).
Spoke 50 is red. n13_wheel.py out.svg (300 x 300 mm)"""
import sys, math, random; sys.path.insert(0, __file__.rsplit('/', 1)[0] or '.')
from latin import word
R = 150; INK, RED, CREAM, WHITE = '#141211', '#B5121B', '#faf4e6', '#ffffff'; random.seed(762); o = []; a = o.append
P = lambda r, t: (R + r * math.cos(t), R + r * math.sin(t)); f = lambda v: ('%.2f' % v).rstrip('0').rstrip('.')
pt = lambda r, t: ' '.join(map(f, P(r, t)))
def ring(r0, r1, fill): a(f'<path fill-rule="evenodd" fill="{fill}" d="M{R-r1},{R}a{r1},{r1} 0 1 0 {2*r1},0a{r1},{r1} 0 1 0 {-2*r1},0zM{R-r0},{R}a{r0},{r0} 0 1 0 {2*r0},0a{r0},{r0} 0 1 0 {-2*r0},0z"/>')
def arc(r, t0, t1, w, c, op=1): a(f'<path d="M{pt(r,t0)}A{f(r)},{f(r)} 0 {int(t1-t0>math.pi)} 1 {pt(r,t1)}" fill="none" stroke="{c}" stroke-width="{f(w)}" stroke-linecap="round"/>')
N = 50; step = 2 * math.pi / N; T0 = -math.pi / 2 + step / 2
r_in, r_out, hub = 126, 149, 27
# spokes: a flat blade, broad at the nave, narrow in the middle, broad again under the rim
for i in range(N):
    t = T0 + i * step; d = i + 1
    w = [(hub - 2, 1.55), (40, 2.0), (58, 2.35), (84, 2.6), (104, 2.7), (118, 3.1), (r_in + 1, 3.6)]
    L = [(r, -k) for r, k in w] + [(r, k) for r, k in reversed(w)]
    q = []
    for r, k in L: x, y = P(r, t); q.append((x - k * math.sin(t), y + k * math.cos(t)))
    path = 'M' + 'L'.join(f'{f(x)},{f(y)}' for x, y in q) + 'z'
    fill, line = (INK, INK) if d <= 19 else (RED, RED) if d == 50 else (WHITE, INK)
    a(f'<path d="{path}" fill="{fill}" stroke="{line}" stroke-width=".42" stroke-linejoin="round"/>')
    g = WHITE if fill != WHITE else INK                     # the grain of the wood
    for k in (-1.15, -.3, .6, 1.35):
        r0 = 34 + random.random() * 30; r1 = r0 + 25 + random.random() * 45
        x0, y0 = P(r0, t); x1, y1 = P(min(r1, 121), t); s, c = math.sin(t), math.cos(t); j = k + random.uniform(-.2, .2)
        a(f'<path d="M{f(x0-j*s)},{f(y0+j*c)}L{f(x1-j*1.15*s)},{f(y1+j*1.15*c)}" stroke="{g}" stroke-width=".16" fill="none"/>')
# the rim: ten felloes, each with its grain, joints, dowels and iron studs
ring(r_in, r_out, INK)
for k in range(10):
    t0 = T0 - step / 2 + k * 5 * step
    a(f'<path d="M{pt(r_in,t0)}L{pt(r_in+9,t0+.012)}L{pt(r_in+13,t0-.012)}L{pt(r_out,t0)}" stroke="{WHITE}" stroke-width=".7" fill="none"/>')
    for r in [r_in + 1.2 + j * 1.05 for j in range(4)] + [r_out - 1.2 - j * 1.05 for j in range(4)]:
        u = t0 + .02
        while u < t0 + 5 * step - .03:
            v = min(u + random.uniform(.05, .3), t0 + 5 * step - .015); arc(r + random.uniform(-.15, .15), u, v, random.choice((.12, .18, .24)), WHITE); u = v + random.uniform(.012, .06)
# the numbers, cut in the rim, upright to somebody standing at the foot of each spoke
for i in range(N):
    t = T0 + i * step; x, y = P((r_in + r_out) / 2, t); deg = math.degrees(t) + 90
    if 0 < math.sin(t): deg += 180
    a(f'<g transform="translate({f(x)} {f(y)}) rotate({f(deg)})">' + word(str(i + 1), 0, 3.3, 10.2, WHITE) + '</g>')
# the nave
a(f'<circle cx="{R}" cy="{R}" r="{hub}" fill="{INK}"/>')
for r in (hub - 1.6, hub - 3.4, 17.6, 16.2): a(f'<circle cx="{R}" cy="{R}" r="{r}" fill="none" stroke="{WHITE}" stroke-width=".35"/>')
for r in [18.5 + j * .8 for j in range(6)]:
    u = random.uniform(0, 1)
    while u < 6.6: v = u + random.uniform(.2, .9); arc(r, u, v, .16, WHITE); u = v + random.uniform(.05, .3)
a(f'<circle cx="{R}" cy="{R}" r="10.5" fill="{WHITE}"/><circle cx="{R}" cy="{R}" r="8.8" fill="{INK}"/>')
for i in range(72):                                                   # shade in the axle hole
    t = i * math.pi / 36; r = 8.8 - 3.2 * (.5 + .5 * math.cos(t - .8)); a(f'<path d="M{pt(8.6,t)}L{pt(r,t)}" stroke="{WHITE}" stroke-width=".2"/>')
open(sys.argv[1], 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 300" width="300mm" height="300mm">' + ''.join(o) + '</svg>')

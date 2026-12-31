"""Page 2: the five things that carried letters, each 60 x 52 mm.
python3 -P art/m02_fruit.py images"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engrave import *
from HersheyFonts import HersheyFonts
OUT = sys.argv[1]; W, H = 60, 52; random.seed(9)
hf = HersheyFonts(); hf.load_default_font('futural')
def pricks(t, x, y, k, step, r, color, bendf=lambda u, v: (u, v)):
    seg = list(hf.lines_for_text(t)); xs = [p[0] for s in seg for p in s]; m = (min(xs) + max(xs)) / 2; out = []; seen = []
    for a, b in seg:
        L = math.dist(a, b) * k; n = max(1, round(L / step))
        for i in range(n + 1):
            u, v = (a[0] + (b[0] - a[0]) * i / n - m) * k, (a[1] + (b[1] - a[1]) * i / n) * k
            if any((u - p) ** 2 + (v - q) ** 2 < (step * .72) ** 2 for p, q in seen): continue
            seen.append((u, v)); u, v = bendf(u, v); out.append(f'<circle cx="{x+u:.2f}" cy="{y+v:.2f}" r="{r}" fill="{color}"/>')
    return out
def ell(cx, cy, a, b, n=90, t0=0, t1=2 * math.pi): return [(cx + a * math.cos(t0 + (t1 - t0) * i / n), cy + b * math.sin(t0 + (t1 - t0) * i / n)) for i in range(n + 1)]
def save(name, o): open(f'{OUT}/m02-{name}.svg', 'w').write(svg(W, H, o))
# 1 the stone, at its real size (45 x 48 mm)
def ball(cx, cy, a, b, mid=-.62, wide=.34, m=1.0):
    cuts = []
    for k in range(1, 30):
        la = -math.pi / 2 + math.pi * k / 30; pts, ws = [], []
        for j in range(0, 91):
            lo = -math.pi / 2 + math.pi * j / 90; X, Y, Z = math.cos(la) * math.sin(lo), math.sin(la), math.cos(la) * math.cos(lo)
            li = -.52 * X - .74 * Y + .42 * Z; pts.append((cx + a * X, cy + b * (Y + .10 * Z * Z * (1 - Y * Y)))); ws.append(m * (max(0, li - .72) / .28) ** 1.1 * (1 if Z > .04 else 0) * min(1, max(0, (-.22 - Y) / .2)))
        cuts.append(swell(pts, ws, .07))
    return cuts
save('1', [shape(ell(30, 26, 22.5, 24)), light(ball(30, 26, 22.5, 24))] + pricks('Paciencia', 30, 25, .235, .78, .26, CREAM) + pricks('como Job', 30, 33.5, .235, .78, .26, CREAM))
# 2 the pear
def pear(n=160):
    p = []
    for i in range(n):
        t = 2 * math.pi * i / n; s, c = math.sin(t), -math.cos(t)
        y = 32 + (15.5 * c if c > 0 else 24.5 * c); x = 30 + 17.5 * s * (1 if c > 0 else 1 - .56 * (-c) ** 1.25)
        p.append((x, y))
    return p
P = pear(); o = [line([(30.5, 8), (31.2, 4.5), (33.6, 1.6)], 1.8), shape(P)]
cuts = []
for k in range(1, 27):
    y = 9 + k * 1.45; xs = [x for (x, yy) in P if abs(yy - y) < .8]
    if len(xs) < 2 or y > 22.5: continue
    a, b = min(xs), max(xs); q = [(a + (b - a) * j / 60, y + 1.4 * math.sin(math.pi * j / 60)) for j in range(61)]
    cuts.append(swell(q, [1.05 * bump(j / 60, .20, .15) ** .8 * min(1, k / 5) * min(1, max(0, (9.6 - k) / 4)) for j in range(61)], .07))
o.append(light(cuts)); o += pricks('Enviame', 30.6, 29.5, .165, .66, .23, CREAM) + pricks('mi angel', 30.4, 35.3, .165, .66, .23, CREAM) + pricks('nuevas', 30.2, 41, .165, .66, .23, CREAM)
save('2', o)
# 3 the lime leaf, run through with a little stick
def leaf(u): return 13.2 * math.sin(math.pi * min(1, u) ** .85) ** .8
def L(u, v, a=math.radians(-28)):                                        # u 0..1 along the leaf, v across
    x, y = (u - .5) * 46, v * leaf(u) + 2.2 * math.sin(math.pi * u); return 30 + x * math.cos(a) - y * math.sin(a), 26 + x * math.sin(a) + y * math.cos(a)
U = [i / 80 for i in range(81)]
o = [shape([L(u, 1) for u in U] + [L(u, -1) for u in reversed(U)])]
cuts = [swell([L(u, 0) for u in U], [.95 * (1 - u) + .15 for u in U], .05)]
for i in range(1, 12):
    u0 = i / 12.6
    for s in (1, -1): cuts.append(swell([L(min(.995, u0 + .13 * k / 14 + .03 * (k / 14) ** 2), s * .90 * k / 14) for k in range(15)], [(.42 if s > 0 else .62) * (1 - .6 * k / 14) for k in range(15)], .05))
o.append(light(cuts)); x, y = L(0, 0); o.append(line([(x - 5, y + 2.6), (x + .6, y - .3)], 1.5))
st = [(13.5, 5.5), (20.8, 17.8)], [(24.4, 23.9), (32.6, 37.8)], [(35.2, 42.2), (39.2, 49)]
st = [(17, 3), (24.6, 17.9)], [(26.7, 22.0), (32.2, 32.8)], [(34.6, 37.5), (40.6, 49.2)]
for a in st: o.append(line(a, 3.2)); o.append(line(a, 1.7, RED))
save('3', o)
# 4 the rose among the sponge cakes
def cake(x, y, w, h, dd):
    a = [shape([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], CREAM, INK, .9), shape([(x, y), (x + dd, y - dd * .62), (x + w + dd, y - dd * .62), (x + w, y)], INK, INK, .9), shape([(x + w, y), (x + w + dd, y - dd * .62), (x + w + dd, y + h - dd * .62), (x + w, y + h)], INK, INK, .9)]
    for _ in range(46):
        u, v = x + 1.5 + random.random() * (w - 3), y + 2.4 + random.random() * (h - 3.6); a.append(f'<ellipse cx="{u:.2f}" cy="{v:.2f}" rx="{.28+random.random()*.32:.2f}" ry="{.2+random.random()*.2:.2f}" fill="{INK}"/>')
    a.append(light([swell([(x + dd * f + .8 + i, y - dd * .62 * f) for i in range(int(w - 1))], [.5 * math.sin(math.pi * i / (w - 1)) for i in range(int(w - 1))], .06) for f in (.3, .55, .8)])); return a
o = cake(4, 32, 19, 14, 6) + cake(35.5, 32, 17, 14, 6)
cx, cy = 29.8, 17.5
o.append(line([(30, 27), (30.6, 37), (29.4, 49.5)], 1.9))
for s in (-1, 1):
    lf = [(30.3 + s * 10.5 * k / 12, 41 - 6.5 * (k / 12) + 3.0 * math.sin(math.pi * k / 12)) for k in range(13)] + [(30.3 + s * 10.5 * k / 12, 41 - 6.5 * (k / 12) - 2.0 * math.sin(math.pi * k / 12)) for k in range(12, -1, -1)]
    o.append(shape(lf, INK, WHITE, .7, 'paint-order="stroke"'))
def petal(ang, r, w, dep): 
    q = []
    for i in range(33):
        t = -1 + 2 * i / 32; rr = r * (1 - .20 * abs(t) ** 2.4 + .035 * math.cos(t * 5)); a = ang + w * t; q.append((cx + rr * math.cos(a), cy + rr * .92 * math.sin(a)))
    return q + [(cx + dep * math.cos(ang + w * .7), cy + dep * math.sin(ang + w * .7)), (cx + dep * math.cos(ang - w * .7), cy + dep * math.sin(ang - w * .7))]
for r, n, w, off in ((15.6, 5, .78, .3), (11.6, 5, .80, .95), (8.0, 4, .92, .2), (4.9, 3, 1.15, .8)):
    for i in range(n):
        q = petal(off + i * 2 * math.pi / n, r, w, r * .30); o.append(shape(q, RED, INK, .75))
o.append(line([(cx + (3.1 - .085 * k) * math.cos(k * .42), cy + (2.9 - .08 * k) * math.sin(k * .42)) for k in range(34)], .7))
save('4', o)
# 5 the cheese, and the small letter pinned to it
o = [shape([(4, 27), (40, 14), (57, 24), (57, 42), (22, 49.5), (4, 44)], INK), shape([(5.4, 27.6), (39.8, 15.4), (55, 24.4), (21.6, 33.4)], CREAM)]
o.append(shape([(5.2, 29.4), (21.2, 35.2), (21.2, 47.6), (5.2, 42.8)], CREAM))
for x, y, a, b in ((29, 41, 3.2, 2.2), (42, 36.2, 2.2, 1.6), (49, 30.4, 1.3, .9), (36, 44, 1.2, .8), (12, 36, 1.9, 2.0), (17, 43, 1.0, 1.0)): o.append(shape(ell(x, y, a, b), CREAM if x > 22 else INK))
o.append(light([swell([(24 + i, 47.4 - k * 2.2 - i * .215) for i in range(31)], [.42 * math.sin(math.pi * (i + 1) / 33) for i in range(31)], .06) for k in range(6)]))
sh = [(18, 9.5), (39, 3.8), (43.2, 16.4), (22.4, 24.0)]; o.append(shape(sh, WHITE, INK, .9))
for k in range(5):
    a = (20.4 + .95 * k, 11.9 + 2.55 * k); o.append(line([(a[0] + 16.2 * i / 24, a[1] - 4.7 * i / 24 + .42 * math.sin(i * 2.3 + k)) for i in range(25 if k < 4 else 14)], .5, RED))
o.append(line([(30.2, 6.2), (32.8, 15.2)], 1.0)); o.append(f'<circle cx="29.9" cy="5.2" r="1.7" fill="{INK}"/>')
save('5', o)

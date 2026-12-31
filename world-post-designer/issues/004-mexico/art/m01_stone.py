"""Front page: half an avocado, and on its stone the words that Luis de Carvajal pricked with a pin in May 1595 (the readable words of the first stone, as the jailer's statement gives them; no accents, as in the file).
python3 -P art/m01_stone.py images      writes m01-stone.svg (312 x 326 mm)
The stone is an ellipsoid; every hatching line is a parallel of it, thick where it is dark. The letters are single-stroke capitals and small letters (Hershey, public domain), set as pin-holes and bent over the same ellipsoid."""
import math, sys, random
import numpy as np
from HersheyFonts import HersheyFonts
OUT = sys.argv[1]; INK, CREAM, RED = '#141211', '#faf4e6', '#B5121B'
W, H = 312.0, 326.0
random.seed(4)
# --- the fruit: a pear-shaped outline, r(angle) round (cx, cy)
cx, cy = 156.0, 206.0
def fruit(k=1.0, n=240, dx=0, dy=0):
    p = []
    for i in range(n):
        t = 2 * math.pi * i / n; s, c = math.sin(t), -math.cos(t)          # c > 0 is down
        x = 142 * s; y = 118 * c if c > 0 else 204 * c
        if c < 0: x = 142 * math.copysign(abs(s) ** .74, s) * (1 - .22 * (-c) ** 1.5)      # the neck draws in towards the stalk, and stays blunt
        p.append((cx + dx + x * k, cy + dy + y * k))
    return p
def path(p): return 'M' + 'L'.join('%.2f %.2f' % q for q in p) + 'Z'
def inset(p, d):
    out = []; n = len(p)
    for i in range(n):
        (x0, y0), (x1, y1) = p[i - 1], p[(i + 1) % n]; dx, dy = x1 - x0, y1 - y0; q = math.hypot(dx, dy) or 1
        out.append((p[i][0] - dy / q * d, p[i][1] + dx / q * d))
    return out
skin = fruit(); flesh = inset(skin, 6.5); ring = inset(skin, 10.5)
# --- the stone
sx, sy, A, B = 156.0, 212.5, 98.0, 93.0
def P(lon, lat):                                                            # a point of the stone, seen from the front, tilted a little
    X, Y, Z = math.cos(lat) * math.sin(lon), math.sin(lat), math.cos(lat) * math.cos(lon); ti = math.radians(-8)
    Y, Z = Y * math.cos(ti) - Z * math.sin(ti), Y * math.sin(ti) + Z * math.cos(ti)
    return sx + A * X, sy + B * Y, X, Y, Z
L = np.array([-.50, -.80, .34]); L = L / np.linalg.norm(L)
hatch = []
for k in range(1, 50):                                                      # cream lines on the dark stone: the light, falling from the upper left
    lat = -math.pi / 2 + math.pi * k / 50; pts = []
    for j in range(0, 181):
        lon = -math.pi / 2 + math.pi * j / 180; x, y, X, Y, Z = P(lon, lat); li = max(0.0, float(L @ np.array([X, Y, Z])))
        edge = max(0.0, 1 - Z) ** 2
        w = 2.3 * (max(0, li - .74) / .26) ** 1.1 * min(1, max(0, (-.50 - Y) / .16)) + .6 * max(0, .30 - Z) / .30 * (1 if X + Y > .35 else 0)
        w *= 1 + .16 * math.sin(lon * 23 + lat * 31) * math.sin(lon * 7 - lat * 13)
        pts.append((x, y, w if Z > .02 else 0))
    run = []
    for q in pts + [(0, 0, 0)]:
        if q[2] > .12: run.append(q)
        elif run:
            if len(run) > 3: hatch.append('M' + 'L'.join('%.2f %.2f' % (a, b - c / 2) for a, b, c in run) + 'L' + 'L'.join('%.2f %.2f' % (a, b + c / 2) for a, b, c in reversed(run)) + 'Z')
            run = []
# --- the writing
LINES = ['Paciencia como Job', 'almas de mi corazon', 'visiteos  A. N. S.', 'Yo la tengo gloria', 'a Dios con grillos', 'estoy por mi D.']
f = HersheyFonts(); f.load_default_font('futural')
def strokes(t): return [[(a[0], a[1]), (b[0], b[1])] for a, b in f.lines_for_text(t)]
def chains(t):
    out = []
    for a, b in strokes(t):
        if out and math.dist(out[-1][-1], a) < 1e-6: out[-1].append(b)
        else: out.append([a, b])
    return out
holes = []; STEP = 2.0; top = -.47; dl = .247
for i, t in enumerate(LINES):
    ch = chains(t); xs = [x for c in ch for x, _ in c]; mid = (min(xs) + max(xs)) / 2; k = .60
    lat0 = top + i * dl
    seen = []
    for c in ch:
        q = [((x - mid) * k, y * k) for x, y in c]; q = [(x, y) for x, y in q]; d = 0; pos = []
        for (x0, y0), (x1, y1) in zip(q, q[1:]):
            l = math.hypot(x1 - x0, y1 - y0)
            while d <= l and l > 0:
                pos.append((x0 + (x1 - x0) * d / l, y0 + (y1 - y0) * d / l)); d += STEP
            d -= l
        for x, y in pos:
            if any((x - a) ** 2 + (y - b) ** 2 < 1.50 ** 2 for a, b in seen): continue
            seen.append((x, y))
            lon, lat = x / (A * math.cos(lat0) ** .6), lat0 + y / B; px, py, X, Y, Z = P(lon, lat)
            slip = random.random() < .035; j = 1.5 if slip else .36                 # a pin, in a hand that wears irons
            holes.append((px + random.uniform(-j, j), py + random.uniform(-j, j), random.choice((.62, .74, .80, .86, .98)) * (.60 + .40 * Z), math.degrees(math.atan2(Y, X)), Z))
print(len(holes), 'pin-holes;', 'x', round(min(h[0] for h in holes)), round(max(h[0] for h in holes)), 'y', round(min(h[1] for h in holes)), round(max(h[1] for h in holes)))
near = lambda x, y: False
o = [f'<path d="{path(skin)}" fill="{INK}"/>', f'<path d="{path(flesh)}" fill="{CREAM}"/>', f'<path d="{path(ring)}" fill="none" stroke="{INK}" stroke-width=".5" stroke-dasharray="1.2 2.1"/>']
o.append(f'<ellipse cx="{sx+2.5}" cy="{sy+2.4}" rx="{A+5.2}" ry="{B+5.2}" fill="none" stroke="{INK}" stroke-width=".55"/>')
o.append(f'<ellipse cx="{sx}" cy="{sy}" rx="{A}" ry="{B}" fill="{INK}"/>')
o.append(f'<path d="{"".join(hatch)}" fill="{CREAM}"/>')
o += [f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r+.75:.2f}" fill="{INK}"/>' for x, y, r, a, z in holes]
o += [f'<ellipse cx="{x:.2f}" cy="{y:.2f}" rx="{r*max(.45,z):.2f}" ry="{r:.2f}" transform="rotate({a:.0f} {x:.2f} {y:.2f})" fill="{CREAM}"/>' for x, y, r, a, z in holes]
open(OUT + '/m01-stone.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}">{"".join(o)}</svg>')

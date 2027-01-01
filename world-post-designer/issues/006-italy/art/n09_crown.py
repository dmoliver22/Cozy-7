"""Pages 8 and 9: the king is asleep. A crown that has slid sideways on a red pillow. Flat, in the manner of the crowns on the map. 150 x 104 mm.
python3 -P art/n09_crown.py images"""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engrave import *
OUT = sys.argv[1]; W, H = 150.0, 104.0; o = []
def smooth(pts, k=14, closed=True):
    n = len(pts); out = []
    for i in range(n if closed else n - 1):
        a, b, c, e = (pts[i - 1] if closed or i else pts[0]), pts[i], pts[(i + 1) % n], (pts[(i + 2) % n] if closed or i + 2 < n else pts[-1])
        for j in range(k): t = j / k; out.append(tuple(.5 * (2 * b[q] + (c[q] - a[q]) * t + (2 * a[q] - 5 * b[q] + 4 * c[q] - e[q]) * t * t + (3 * b[q] - a[q] - 3 * c[q] + e[q]) * t ** 3) for q in (0, 1)))
    return out if closed else out + [pts[-1]]
def fold(pts, w, f=INK): q = smooth(pts, 10, False); n = len(q); return light([swell(q, [w * math.sin(math.pi * (i + .4) / (n - .2)) for i in range(n)], .06)], f)
DARK = '#7d1016'
# the tassels: a knob and five threads at each corner
def tassel(x, y, ang):
    g = []
    for k, a in enumerate((-26, -13, 0, 13, 26)):
        r = math.radians(ang + a); L = 15 - abs(a) * .09; g.append(line([(x, y), (x + math.cos(r) * L * .6, y + math.sin(r) * L * .6), (x + math.cos(r + .05) * L, y + math.sin(r + .05) * L)], 2.1)); g.append(line([(x + math.cos(r) * 5, y + math.sin(r) * 5), (x + math.cos(r + .05) * (L - .8), y + math.sin(r + .05) * (L - .8))], .8, CREAM))
    return ''.join(g) + f'<circle cx="{x}" cy="{y}" r="3.6" fill="{INK}"/><circle cx="{x}" cy="{y}" r="2.3" fill="{CREAM}"/>'
C = [(17, 22), (135, 17), (132, 88), (20, 91)]
for (x, y), a in zip(C, (214, -34, 36, 146)): o.append(tassel(x, y, a))
# the pillow: four sides drawn in between the corners, pressed down in the middle where the crown lies
P = smooth([(17, 22), (40, 27.5), (78, 30.5), (113, 25.5), (135, 17), (130.5, 35), (128.5, 54), (130, 73), (132, 88), (110, 84), (76, 82.5), (42, 85.5), (20, 91), (24.5, 72), (25.5, 54), (23.5, 38)], 12)
o += [shape(P, RED, INK, 1.5)]
o += [fold([(21, 86.5), (48, 79.5), (78, 77), (106, 78.5), (129, 84.5)], 3.0, DARK), fold([(128, 82), (123.5, 66), (123, 48), (126.5, 30)], 2.4, DARK)]
for p, w in (([(20, 25.5), (31, 34), (43, 39)], 1.7), ([(24, 30), (30, 39), (34, 49)], 1.1), ([(132, 20.5), (121, 31), (111, 37)], 1.7), ([(127, 29), (121, 38), (118, 46)], 1.0), ([(23, 87.5), (33, 78), (44, 73)], 1.6), ([(27, 79), (32, 70), (35, 62)], 1.0), ([(129, 85), (119, 75), (109, 71)], 1.6), ([(124, 75), (119, 68), (117, 61)], 1.0)): o.append(fold(p, w))
o += [fold([(36, 31.5), (60, 34), (84, 34.3), (106, 31.5)], 1.3, '#e9a3a5'), fold([(28.5, 44), (29.6, 54), (28.6, 64)], 1.0, '#e9a3a5')]
# the crown, tipped over to the right: a band, five points, a ball on each; we look into it a little from above
def put(items, x, y, a): return f'<g transform="translate({x} {y}) rotate({a})">{"".join(items)}</g>'
def band(y0, r, k=40, lo=0, hi=math.pi): return [(-r * math.cos(lo + (hi - lo) * i / k), y0 + 7.2 * math.sin(lo + (hi - lo) * i / k)) for i in range(k + 1)]
GREY = '#b9b3a8'; g = []
back = [(-25, 8)] + [(-29.0, -13), (-15.5, -2.5), (-14.6, -19.5), (0, -6.0), (14.6, -19.5), (15.5, -2.5), (29.0, -13)] + [(25, 8)]
g += [shape(back, GREY, INK, 1.2)]
g += [f'<circle cx="{x}" cy="{y}" r="2.5" fill="{CREAM}" stroke="{INK}" stroke-width="1"/>' for x, y in ((-14.6, -20.6), (14.6, -20.6))]
front = [(-25, 8), (-30.5, -12.5), (-13.5, 4.4), (0, -12.5), (13.5, 4.4), (30.5, -12.5), (25, 8)]
g += [shape(front + band(19, 25)[::-1], CREAM, INK, 1.3)]
g += [light([d(band(11.2, 25) + band(15.4, 25)[::-1])], RED), line(band(11.2, 25), .7), line(band(15.4, 25), .7)]
g += [light([d([(20, 3.2), (29.4, -10.5), (25, 8)] + [p for p in band(19, 25)[::-1] if p[0] > 17.5])], GREY + '" opacity=".75')]
for i, t in enumerate((.22, .36, .5, .64, .78)): x, y = -25 * math.cos(math.pi * t), 13.3 + 7.2 * math.sin(math.pi * t); g.append(f'<ellipse cx="{x:.2f}" cy="{y:.2f}" rx="1.5" ry="1.35" fill="{CREAM}" stroke="{INK}" stroke-width=".6"/>')
g += [f'<circle cx="{x}" cy="{y}" r="3.1" fill="{CREAM}" stroke="{INK}" stroke-width="1.15"/>' for x, y in ((-30.8, -14.2), (0, -14.6), (30.8, -14.2))]
sh = [(44, 66), (58, 76), (80, 79.5), (101, 75), (113, 64), (104, 58), (76, 62)]
o.append(f'<path d="{d(smooth(sh))}" fill="{DARK}"/>'); o.append(put(g, 76, 50, 24))
open(f'{OUT}/n09-crown.svg', 'w').write(svg(W, H, o)); print('n09-crown', len(''.join(o)) // 1000, 'kB')

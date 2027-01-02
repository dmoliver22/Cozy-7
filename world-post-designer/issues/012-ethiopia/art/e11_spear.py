"""Page 11: the king's spear, standing in the middle of a bare footprint, 130 x 332 mm. Usage: python3 -P art/e11_spear.py <out>"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from flat import *
RED = '#B5121B'; W, H = 130, 332; c = 62; tip = 309; o = []
# the print of a right foot, heel on the left, toes on the right: heel, outer edge, ball, and five toes
fy = 304
sole = [(8, fy - 1), (11, fy - 12), (22, fy - 16.5), (34, fy - 13), (46, fy - 8), (58, fy - 7), (70, fy - 12), (82, fy - 19), (94, fy - 20), (102, fy - 13), (104, fy - 2), (101, fy + 9), (92, fy + 17), (80, fy + 20), (64, fy + 19), (46, fy + 16.5), (30, fy + 15), (17, fy + 12)]
o.append(blob(sole, CREAM))
for x, y, rx, ry, t in ((112.5, fy - 16.5, 9.2, 7.2, -6), (115.5, fy - 2.6, 5.8, 4.8, 2), (113.4, fy + 7.6, 5, 4.2, 10), (108, fy + 16, 4.4, 3.7, 22), (99.5, fy + 22, 3.9, 3.2, 34)): o.append(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{CREAM}" transform="rotate({t} {x} {y})"/>')
# blood: a few drops round the point
for x, y, r in ((c - 9, tip + 1, 1.7), (c + 9.5, tip - 3, 1.3), (c + 7, tip + 6, 2.2), (c - 5, tip + 7.5, 1.2), (c + 15, tip + 3, .9), (c - 15, tip - 5, .9), (c + 2, tip + 10, .9)): o.append(circ(x, y, r, RED))
def q(a, b, c_, n=20): return [tuple((1 - t) ** 2 * u + 2 * (1 - t) * t * v + t * t * w for u, v, w in zip(a, b, c_)) for t in [i / n for i in range(n + 1)]]
b0 = tip - 72; R = q((c + 2, b0), (c + 13.5, b0 + 26), (c, tip)); L = [(2 * c - x, y) for x, y in reversed(R)]
o += [shape([(c - 1.9, 0), (c + 1.9, 0), (c + 2, b0 + 2), (c - 2, b0 + 2)], RED), shape(R + L, RED), line([(c, b0 + 3), (c, tip - 7)], .7, INK), *[shape([(c - 2.9, y), (c + 2.9, y), (c + 2.9, y + 2.2), (c - 2.9, y + 2.2)], RED) for y in (b0 - 10, b0 - 6.6, b0 - 3.2)], *[line([(c - 2.9, y), (c + 2.9, y)], .35, INK) for y in (b0 - 7.2, b0 - 3.8)]]
save('e11-spear', W, H, o)

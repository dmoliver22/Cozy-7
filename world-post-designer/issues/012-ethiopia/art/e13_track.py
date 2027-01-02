"""Page 13: a running track seen from above, round the whole page. On the right, four finals, lane by lane: the winner on the line, and the man behind him at his true distance in time (25 mm = 1 second). On the left, two runners side by side, and confetti. Usage: python3 -P art/e13_track.py <out>"""
import sys, os, math, random; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from flat import *
RED = '#B5121B'; W, H = 312, 447; L = 17; o = []; R0 = 42
def loop(d, f, s=None, w=0):                                          # the track's edge, d mm in from the paper's panel
    r = R0 + 68 - d if d else 92
    return f'<rect x="{d}" y="{d}" width="{W - 2 * d}" height="{H - 2 * d}" rx="{r}" fill="{f}"' + (f' stroke="{s}" stroke-width="{w}"' if s else '') + '/>'
rect = lambda x, y, w, h, f: shape([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], f)
o += [rect(0, 0, W, H, RED)]
o += [f'<rect x="{d}" y="{d}" width="{W - 2 * d}" height="{H - 2 * d}" rx="{R0 + 68 - d}" fill="none" stroke="{CREAM}" stroke-width=".9"/>' for d in (L * .06, L, L * 2, L * 3)]
o += [f'<rect x="68" y="68" width="{W - 136}" height="{H - 136}" rx="{R0}" fill="{CREAM}"/>']
# gaps in the lane lines for the names, so that no letter touches a line (picture coordinates: page x - 10, y - 18)
o += [rect(W - 67.2, 161, 66.8, 15, RED), rect(18, 271, 35.5, 8, RED)]
# the finish on the right: a chequered line across the four lanes
fy = 196; x0 = W - 68
for i in range(17):
    for j in range(2): o.append(rect(x0 + i * 4, fy - 8 + j * 4, 4, 4, CREAM if (i + j) % 2 else INK))
def runner(x, y, f, ring=None, back=0, up=True):                      # a dot, and the air behind it
    s = 1 if up else -1; g = []
    if back: g += [shape([(x - 4.2, y), (x + 4.2, y), (x + .5, y + s * back), (x - .5, y + s * back)], f, extra='fill-opacity=".28"')]
    g += [circ(x, y, 4.9, f, ring, 1.1 if ring else 0)]
    return g
for i, gap in enumerate((4.29, .54, 3.13, 1.60)):
    x = x0 + L * (i + .5); y = fy + 5.4
    o += [line([(x, y), (x, y + gap * 25)], .7, CREAM)] + runner(x, y, CREAM) + runner(x, y + gap * 25, INK, None, 26)
# the left side: two in step, running down the page
o += runner(L * 1.5, 262, INK, None, 30, False) + runner(L * 2.5, 262, CREAM, None, 30, False)
random.seed(26)                                                       # confetti, thickest where they are going
n = 0
while n < 120:
    x, y = random.uniform(4, 250), random.uniform(214, 443)
    if 61 < x < 260 and y < 386: continue
    if 6 < x < 62 and 222 < y < 300: continue
    if x > 70 and random.random() < (x - 60) / 190: continue
    a, s = random.uniform(0, math.pi), random.uniform(1.5, 2.6); c, q = math.cos(a), math.sin(a)
    o.append(shape([(x + s * (u * c - v * q), y + s * (u * q + v * c)) for u, v in ((-1, -.55), (1, -.55), (1, .55), (-1, .55))], random.choice([CREAM, CREAM, INK]))); n += 1
save('e13-track', W, H, o)

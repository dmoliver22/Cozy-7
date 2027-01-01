"""Front page: a black telephone receiver of the 1970s, standing, open to the right, its coiled cord running off the foot of the panel. Drawn for the issue; a general type, no maker's mark."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from flat import *
W, H = 312, 345
def ell(cx, cy, rx, ry, f, s=None, w=0): return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{f}"' + (f' stroke="{s}" stroke-width="{w}"' if s else '') + '/>'
it = []
# cord: loops from the lower end, down and then right, off the panel
path = smooth([(36, 300), (30, 318), (40, 331), (70, 333), (120, 328), (180, 333), (240, 328), (345, 332)], 60, False)
L = [0]
for a, b in zip(path, path[1:]): L.append(L[-1] + math.hypot(b[0] - a[0], b[1] - a[1]))
def at(s):
    import bisect
    i = min(len(path) - 2, max(0, bisect.bisect(L, s) - 1)); k = (s - L[i]) / ((L[i + 1] - L[i]) or 1); a, b = path[i], path[i + 1]
    q = math.hypot(b[0] - a[0], b[1] - a[1]) or 1
    return a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k, (b[0] - a[0]) / q, (b[1] - a[1]) / q
pitch, R = 6.6, 8.2; pts = []
n = int(L[-1] / pitch * 28)
for i in range(n):
    s = i / 28 * pitch; x, y, tx, ty = at(s); a = 2 * math.pi * i / 28
    g = min(1, max(0, (s - 6) / 16)); r = R * g
    pts.append((x - ty * r * math.sin(a) + tx * 3.4 * g * math.cos(a), y + tx * r * math.sin(a) + ty * 3.4 * g * math.cos(a)))
it.append(line(pts, 3.7, '#5d070c')); it.append(line(pts, 3.1, INK))
# small lights on the cord, on the upper front of each loop
for i in range(28, n - 28, 28):
    seg = pts[i + 15:i + 21]
    it.append(line(seg, .55, mix(.42)))
# body
outer = [(92, 7), (62, 8), (37, 22), (24, 58), (18.5, 108), (17, 162), (18.5, 216), (24, 264), (37, 300), (62, 315), (92, 316)]
inner = [(92, 236), (74, 236), (61, 222), (55.5, 196), (54, 162), (55.5, 128), (61, 102), (74, 88), (92, 87)]
o, i_ = smooth(outer, 14, False), smooth(inner, 14, False)
it.append(shape([(x + 2.2, y + 2.6) for x, y in o + i_], '#5d070c')); it.append(shape(o + i_, INK))
# long light down the back of the handle
lit = smooth([(40, 34), (30.5, 62), (25.5, 110), (24, 162), (25.5, 214), (30.5, 258), (38, 284)], 14, False)
it.append(light([swell(lit, [0.2 + 4.6 * math.sin(math.pi * k / (len(lit) - 1)) ** .8 for k in range(len(lit))])], mix(.30)))
it.append(light([swell([(x + 1.2, y) for x, y in lit], [1.25 * math.sin(math.pi * k / (len(lit) - 1)) ** 1.4 for k in range(len(lit))])], mix(.72)))
rim = smooth([(70, 92), (60, 104), (54.6, 130), (53, 162), (54.6, 194), (60, 220), (70, 232)], 12, False)
it.append(light([swell([(x - 2.2, y) for x, y in rim], [1.5 * math.sin(math.pi * k / (len(rim) - 1)) for k in range(len(rim))])], mix(.24)))
# the two caps: short drums whose faces look to the right
for cy, kind in ((47, 'ear'), (276, 'mouth')):
    ry, rx, x0, x1 = 42.5, 15.5, 88, 108
    it.append(ell(x1 + 1.8, cy + 2.4, rx, ry, '#5d070c'))
    # the drum swells out of the handle in one curve, no step
    it.append(f'<path d="M72 {cy-39.6} C82 {cy-40} 84 {cy-ry} 96 {cy-ry} L{x1} {cy-ry} L{x1} {cy+ry} L96 {cy+ry} C84 {cy+ry} 82 {cy+40} 72 {cy+39.6} Z" fill="{INK}"/>')
    for k in range(3): it.append(f'<path d="M{x0+8+k*4.2} {cy-ry+.8} A{rx} {ry-.8} 0 0 0 {x0+8+k*4.2} {cy+ry-.8}" fill="none" stroke="{mix(.17)}" stroke-width=".8"/>')
    it.append(ell(x1, cy, rx, ry, mix(.10), mix(.55), .9)); it.append(ell(x1 + .5, cy, rx - 2.6, ry - 6.8, INK, mix(.22), .5))
    rings = ((0, 1), (.36, 6), (.70, 12)) if kind == 'ear' else ((0, 1), (.30, 6), (.56, 10), (.82, 16))
    for q, m in rings:
        for j in range(m):
            a = 2 * math.pi * j / m + .26 * (q > .5); cxx, cyy = x1 + .5 + (rx - 3.4) * q * math.cos(a), cy + (ry - 8) * q * math.sin(a)
            it.append(ell(round(cxx, 2), round(cyy, 2), .95 if kind == 'ear' else .7, 2.35 if kind == 'ear' else 1.75, mix(.62 if kind == 'ear' else .5)))
save('n01-receiver', W, H, [f'<rect width="{W}" height="{H}" fill="{RED}"/>', '<g transform="translate(-9 0)">', *it, '</g>'])

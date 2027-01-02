"""Small helpers for the flat drawings of this issue."""
import sys, os, math, random; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engrave import *
def mix(k): return '#%02x%02x%02x' % tuple(round(a + (b - a) * k) for a, b in zip((0x14, 0x12, 0x11), (0xfa, 0xf4, 0xe6)))      # ink 0, cream 1
def circ(x, y, r, f=INK, s=None, w=0): return f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r:.2f}" fill="{f}"' + (f' stroke="{s}" stroke-width="{w}"' if s else '') + '/>'
def smooth(pts, k=10, closed=True):
    n = len(pts); out = []
    for i in range(n if closed else n - 1):
        g = (lambda j: pts[j % n]) if closed else (lambda j: pts[max(0, min(n - 1, j))]); a, b, c, e = g(i - 1), g(i), g(i + 1), g(i + 2)
        for j in range(k): t = j / k; out.append(tuple(.5 * (2 * b[q] + (c[q] - a[q]) * t + (2 * a[q] - 5 * b[q] + 4 * c[q] - e[q]) * t * t + (3 * b[q] - a[q] - 3 * c[q] + e[q]) * t ** 3) for q in (0, 1)))
    return out if closed else out + [pts[-1]]
def blob(pts, fill=INK, stroke=None, w=0, k=10, extra=''): return shape(smooth(pts, k), fill, stroke, w, extra)
def curve(pts, w=1., color=INK, k=10): return line(smooth(pts, k, False), w, color)
def mir(pts, cx): return [(2 * cx - x, y) for x, y in pts]
def clip(i, p, items): return f'<clipPath id="{i}"><path d="{d(p)}"/></clipPath><g clip-path="url(#{i})">{"".join(items)}</g>'
def save(name, w, h, items): open(f'{sys.argv[1]}/{name}.svg', 'w').write(svg(w, h, items)); print(name, w, h)

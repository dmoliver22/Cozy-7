"""Page 15: the board of eight picture riddles (our own): the squares and the things, flat, in the manner of the crown on page 9. 312 x 164 mm. The letters are art/n15_board.py.
python3 -P art/n15_things.py images"""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engrave import *
OUT = sys.argv[1]; TW, TH = 78, 82; W, H = TW * 4, TH * 2; o = []
GREY, DARK, PINK, COAL = '#b9b3a8', '#7d1016', '#e9a3a5', '#4c4843'; N = 0
for r in range(2):
    for c in range(4): o.append(f'<rect x="{c * TW}" y="{r * TH}" width="{TW}" height="{TH}" fill="{INK if (c + r) % 2 == 0 else CREAM}"/>')
def smooth(pts, k=10):
    n = len(pts); out = []
    for i in range(n - 1):
        a, b, c, e = (pts[i - 1] if i else pts[0]), pts[i], pts[i + 1], (pts[i + 2] if i + 2 < n else pts[-1])
        for j in range(k): t = j / k; out.append(tuple(.5 * (2 * b[q] + (c[q] - a[q]) * t + (2 * a[q] - 5 * b[q] + 4 * c[q] - e[q]) * t * t + (3 * b[q] - a[q] - 3 * c[q] + e[q]) * t ** 3) for q in (0, 1)))
    return out + [pts[-1]]
def fold(pts, w, f=INK): q = smooth(pts); n = len(q); return light([swell(q, [w * math.sin(math.pi * (i + .4) / (n - .2)) for i in range(n)], .05)], f)
def rr(x, y, w, h, r, f, s=INK, sw=1.3): return f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" rx="{r}" fill="{f}"' + (f' stroke="{s}" stroke-width="{sw}"' if sw else '') + '/>'
def ci(x, y, r, f, sw=1.1): return f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r}" fill="{f}"' + (f' stroke="{INK}" stroke-width="{sw}"' if sw else '') + '/>'
def at(x, y, a, items): return f'<g transform="translate({x} {y}) rotate({a})">{"".join(items)}</g>'
def clip(shape_, items): global N; N += 1; return f'<clipPath id="k{N}">{shape_}</clipPath><g clip-path="url(#k{N})">{"".join(items)}</g>'
# 4: a bar of chocolate, bitten, half out of its red paper
g = [rr(-18, -32, 36, 44, 1.2, INK, INK, 1.3)]
for i in range(3):
    for j in range(4):
        x, y = -18 + 12 * i, -32 + 10.6 * j
        g += [rr(x + .9, y + .9, 10.2, 8.8, .7, COAL, sw=0), rr(x + 2.5, y + 2.4, 7.0, 5.8, .4, INK, sw=0), rr(x + 3.2, y + 3.1, 5.6, 4.4, .3, COAL, sw=0), line([(x + 1.7, y + 8.3), (x + 1.7, y + 1.8), (x + 9.4, y + 1.8)], .55, GREY)]
bite = []      # four bites of teeth in the corner
for cx, cy, r_, a0, a1 in ((6.2, -33.0, 5.0, 178, 62), (10.9, -26.6, 4.4, 168, 60), (15.0, -20.9, 4.2, 168, 62), (19.6, -16.4, 4.0, 172, 80)):
    bite += [(cx + r_ * math.cos(math.radians(a0 + (a1 - a0) * i / 12)), cy + r_ * math.sin(math.radians(a0 + (a1 - a0) * i / 12))) for i in range(13)]
g += [shape(bite + [(24, -13), (24, -38), (0, -38)], CREAM), line([p for p in bite if p[0] < 18.4 and p[1] > -32.4], 1.3)]
zig = [(-20 + 40 * i / 16, (-5.2 if i % 2 else -1.4) + .9 * math.sin(i * 2.1)) for i in range(17)]
g += [shape(zig + [(20, 6), (-20, 6)], GREY, INK, 1.1), light([d([zig[i], ((zig[i][0] + zig[i + 1][0]) / 2 + .2, 5), (zig[i][0] + .2, 5)]) for i in range(1, 16, 2)], CREAM)]
top = smooth([(-20, 2.4), (-12, 1.0), (-3, 2.6), (6, 1.2), (14, 2.4), (20, 1.2)])
g += [shape(top + [(19.8, 34), (-19.8, 34)], RED, INK, 1.3), rr(-12.6, 12, 25.2, 12.4, 1, CREAM, INK, 1.0), line([(-8.4, 16.4), (8.4, 16.4)], 1.3, RED), line([(-5.6, 20), (5.6, 20)], .9)]
g += [fold([(-18.6, 5), (-17.4, 14), (-18.2, 24)], 1.1, PINK), fold([(18.6, 6), (17.2, 12), (18.2, 19)], 1.1, DARK), fold([(-19, 31.6), (-8, 30.4), (4, 31.4), (18.6, 30.2)], 1.5, DARK), fold([(-14, 4.5), (-13, 7.6), (-14.4, 10)], .8), fold([(9, 3.8), (8.2, 6.8), (9.6, 9.6)], .8)]
o.append(at(TW * 3 + 26, 41.5, -7.4, g))
# 5: a suitcase
body = rr(-28, -14.5, 56, 35, 4, RED, sw=0)
g = [rr(-9, -21.6, 18, 13, 4.2, INK, sw=0), rr(-5.6, -18.2, 11.2, 12, 2.2, CREAM, sw=0), body]
g.append(clip(rr(-28, -14.5, 56, 35, 4, RED, sw=0), [rr(-28, 15.5, 56, 6, 0, DARK, sw=0), line([(-28, 1.2), (28, 1.2)], 1.0), ci(-28, -14.5, 9, INK, 0), ci(28, -14.5, 9, INK, 0), ci(-28, 20.5, 9, INK, 0), ci(28, 20.5, 9, INK, 0)] + [rr(x, -16, 5.2, 38, 0, INK, sw=0) for x in (-19, 13.8)]))
g += [rr(-28, -14.5, 56, 35, 4, 'none', INK, 1.5), fold([(-10.4, -11.4), (0, -11.9), (10.4, -11.4)], 1.1, PINK), fold([(-10.4, 4.2), (0, 3.8), (10.4, 4.2)], .9, PINK)]
g += [x for s in (-19, 13.8) for x in (rr(s - 1.1, -3.2, 7.4, 7.0, 1.1, CREAM, INK, 1.0), rr(s + 1.0, -1.2, 3.2, 3.0, .4, INK, sw=0))]
g += [f'<circle cx="{sx * 24.4}" cy="{y}" r=".8" fill="{CREAM}"/>' for sx in (-1, 1) for y in (-11, 17)]
o.append(at(39, TH + 27, 0, g))
# 6: a price tag on a string
tag = [(-24, -13.5), (30, -13.5), (30, 13.5), (-24, 13.5), (-33, 6), (-33, -6)]
g = [shape([(x + 1.6, y + 2.2) for x, y in tag], COAL), shape(tag, CREAM), shape([(27.4, -13.5), (30, -13.5), (30, 13.5), (-24, 13.5), (-26.4, 11.5), (27.4, 11.5)], GREY), ci(-26.5, 0, 3.4, GREY, 0), ci(-26.5, 0, 2.1, INK, 0)]
o.append(at(TW + 41, TH + 25, -7.4, g)); q = (TW + 41 - 26.5 * math.cos(.13), TH + 25 + 26.5 * math.sin(.13))
o.append(clip(rr(TW, TH, TW, TH, 0, CREAM, sw=0), [line(smooth([q, (q[0] + a_, q[1] - 7), (q[0] + b_, q[1] - 15), (q[0] + c_, q[1] - 30)]), w_, f_) for w_, f_ in ((2.3, INK), (1.05, CREAM)) for a_, b_, c_ in ((1.4, -1.6, 4), (4.6, 2.6, 9))]))
# 7: a car and a fort
g = [shape(smooth([(-18.4, 4.6), (-18.8, -1), (-16.6, -3.6), (-11.4, -4.2), (-7.6, -10.8), (-4.6, -12.2), (4.2, -12.2), (7.2, -10.8), (12, -4.2), (17.2, -3), (18.8, .6), (18.4, 4.6), (16, 6), (-16, 6), (-18.4, 4.6)], 8), RED, INK, 1.4)]
g += [shape([(-9, -4), (-6.2, -9.4), (-4.4, -10.3), (-1, -10.3), (-1, -4)], CREAM, INK, .9), shape([(.8, -4), (.8, -10.3), (4, -10.3), (6, -9.4), (9.4, -4)], CREAM, INK, .9), light([d([(-6.6, -4.6), (-4.2, -9.6), (-2.8, -9.6), (-5.2, -4.6)]), d([(3, -4.6), (4.6, -9.2), (5.6, -8.8), (4.6, -4.6)])], GREY)]
g += [line([(-.1, -3.4), (-.1, 5.2)], .8), line([(2, -1.4), (4.4, -1.4)], .9), fold([(-16.4, -1.4), (-10, -2.0), (-3, -1.8)], .9, PINK), line([(-18, 2.6), (18, 2.6)], .8, DARK), f'<ellipse cx="16.6" cy="-.9" rx="1.5" ry="1.7" fill="{CREAM}" stroke="{INK}" stroke-width=".8"/>']
for x in (-10.4, 10.8): g += [ci(x, 5.4, 5.0, INK, 0), ci(x, 5.4, 2.7, CREAM, 0), ci(x, 5.4, .9, INK, 0)]
o.append(at(TW * 2 + 22, TH + 24, 0, g))
def batt(x0, x1, y, n, hh): w_ = (x1 - x0) / (2 * n - 1); return [q for i in range(n) for q in ((x0 + 2 * i * w_, y), (x0 + 2 * i * w_, y - hh), (x0 + (2 * i + 1) * w_, y - hh), (x0 + (2 * i + 1) * w_, y))]
g = [shape([(-13, 0), *batt(-13, 13, -18, 5, 2.8), (13, 0)], CREAM, INK, 1.2)]
for s in (-1, 1):
    x = 14 * s; g += [shape([(x - 6, 0), (x - 6, -27), (x + 6, -27), (x + 6, 0)], CREAM, INK, 1.2), light([d([(x + 2.4, -.6), (x + 2.4, -26.4), (x + 5.4, -26.4), (x + 5.4, -.6)])], GREY), shape([(x - 7.6, -26.4), *batt(x - 7.6, x + 7.6, -28.4, 4, 3.2), (x + 7.6, -26.4)], CREAM, INK, 1.2), rr(x - 1, -20, 2, 6.6, 1, INK, sw=0)]
    g += [line([(x + a, y), (x + b, y)], .6) for a, b, y in ((-5, -2, -23.5), (-3.6, .6, -10), (-5, -2.6, -7.2), (-2, 1.4, -4))]
g += [line([(a, y), (b, y)], .6) for a, b, y in ((-7.4, -4, -14.6), (3.6, 6.8, -14.6), (-1.6, 1.6, -16.4), (-7.4, -5.4, -9.6), (5.6, 7.4, -7.4))]
g += [f'<path d="M-4.6 0V-8.6A4.6 4.6 0 0 1 4.6 -8.6V0Z" fill="{INK}"/>'] + [line([(a, -.6), (a, -11.6 + abs(a) * .7)], .5, CREAM) for a in (-2.4, 0, 2.4)] + [line([(-4.2, y), (4.2, y)], .5, CREAM) for y in (-3, -6, -9)]
o.append(at(TW * 2 + 23, TH + 75, 0, g))
open(f'{OUT}/n15-board.svg', 'w').write(svg(W, H, o)); print('n15-board', len(''.join(o)) // 1000, 'kB')

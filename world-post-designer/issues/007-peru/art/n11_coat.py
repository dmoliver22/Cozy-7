"""Page 11: don Pedro's coat of leather "trimmed with many braids", closed in front with a silk cord; four pairs of feet under it, and room for a fifth. 312 x 399 mm; the words of the page are printed inside. Ours, after the words of Garcilaso. python3 -P art/n11_coat.py images"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from flat import *
W, H = 312, 399; cx = 156; o = []
half = [(26, 6), (46, 2), (84, 9), (118, 20), (131, 30), (130, 42), (136, 60), (143, 90), (148, 135), (150.5, 190), (151, 250), (149.5, 310), (147, 352)]      # right half, from the collar down; a very stout coat
R_ = smooth([(cx + x, y) for x, y in half], 10, False); L_ = mir(R_, cx); hem = smooth([(cx + 147, 352), (cx + 80, 357), (cx, 359), (cx - 80, 357), (cx - 147, 352)], 10, False); neck = smooth([(cx - 26, 6), (cx - 18, 20), (cx, 27), (cx + 18, 20), (cx + 26, 6)], 8, False)
# legs and feet of four boys, in the two halves, with the middle left free
def foot(x, s, fill):      # lower leg and shoe, toe to the side s
    return [shape(smooth([(x - 6.3, 345), (x - 5.4, 368), (x - 4.2, 384), (x + 4.2, 384), (x + 5.4, 368), (x + 6.3, 345)], 6), fill), blob([(x - s * 5.4, 381), (x - s * 5.8, 392), (x - s * 4, 396.5), (x + s * 8, 397), (x + s * 15, 396), (x + s * 14.5, 391.5), (x + s * 8, 388.5), (x + s * 4.8, 381)], INK, k=8)]
for x, c in ((34, RED), (82, mix(.55)), (230, mix(.55)), (278, RED)):
    for dx, s in ((-9, -1), (9, 1)): o += foot(x + dx, s, c)
coat = R_ + hem + L_[::-1] + neck[::-1][::-1]
o.append(shape(R_ + hem + L_[::-1] + neck, CREAM, INK, 1.6))
def off(p, k):      # the line k mm inside the coat's edge
    q = []
    for i in range(1, len(p) - 1): (x0, y0), (x1, y1) = p[i - 1], p[i + 1]; n = math.hypot(x1 - x0, y1 - y0) or 1; q.append((p[i][0] - (y1 - y0) / n * k, p[i][1] + (x1 - x0) / n * k))
    return q
inner = []
for k, w, c in ((3.2, 1.9, RED), (5.6, .7, INK), (7.6, .9, RED)):
    q = off(R_, k); q = [(q[0][0] - (q[3][0] - q[0][0]) * 2.2, q[0][1] - (q[3][1] - q[0][1]) * 2.2)] + q; inner += [line(q, w, c), line(mir(q, cx), w, c), line([(x, y - k) for x, y in hem], w, c)]
# the collar
for k, w, c in ((3.6, 2.2, RED), (6.8, .8, INK)): p = [(x, y + k) for x, y in neck]; a, b = p[0], p[3]; z = (a[0] - (b[0] - a[0]) * 1.4, a[1] - (b[1] - a[1]) * 1.4); inner.append(line([z] + p + [(2 * cx - z[0], z[1])], w, c))
o.append(clip('c', R_ + hem + L_[::-1] + neck, inner)); o.append(shape(R_ + hem + L_[::-1] + neck, 'none', INK, 1.6))      # the edge lies over the ends of the braids
# the opening and the silk cord, laced from side to side
y0, y1 = 31, 346; o.append(line([(cx, y0), (cx, y1)], .7, INK)); n = 21; st = (y1 - y0 - 8) / (n - 1)
for i in range(n):
    y = y0 + 4 + i * st; a = 5.2
    if i < n - 1: o += [line([(cx - a, y), (cx + a, y + st)], 1.5, INK), line([(cx + a, y), (cx - a, y + st)], 1.5, INK)]
    o += [circ(cx - a, y, 1.7, RED, INK, .5), circ(cx + a, y, 1.7, RED, INK, .5)]
o += [curve([(cx, y0 + 3), (cx - 9, y0 - 6), (cx - 15, y0 + 4), (cx - 4, y0 + 3)], 1.5), curve([(cx, y0 + 3), (cx + 9, y0 - 6), (cx + 15, y0 + 4), (cx + 4, y0 + 3)], 1.5), curve([(cx, y0 + 3), (cx - 6, y0 + 12), (cx - 10, y0 + 22)], 1.5), curve([(cx, y0 + 3), (cx + 6, y0 + 12), (cx + 10, y0 + 22)], 1.5)]
save('n11-coat', W, H, o)

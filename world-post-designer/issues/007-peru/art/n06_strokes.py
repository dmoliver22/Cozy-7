"""Page 6: one stroke for every year from 1781, when Juan Bautista was sentenced, to 1822, when the two men landed. From 1813 there are two side by side. Three rows of fourteen; 312 x 170 mm. python3 -P art/n06_strokes.py images"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from flat import *
W, H = 312, 170; R = random.Random(4); o = []
def stroke(x, y0, y1, w, col):      # a mark scratched from the top down: broad, then running out
    n = 22; L, Q = [], []; lean = R.uniform(-1.6, 1.6)
    for i in range(n + 1): t = i / n; ww = w * (.55 + .5 * min(1, t * 6) - .62 * max(0, t - .45) ** 1.25) * R.uniform(.94, 1.06); xx = x + lean * (t - .5) + R.uniform(-.13, .13); y = y0 + (y1 - y0) * t; L.append((xx - ww / 2, y)); Q.append((xx + ww / 2, y))
    return shape(L + Q[::-1], col)
st = 312 / 14
for i, y in enumerate(range(1781, 1823)):
    r, c = divmod(i, 14); x = st * (c + .5); a, b = r * 58 + 2 + R.uniform(-1.5, 1.5), r * 58 + 49 + R.uniform(-1.5, 1.5)
    if y < 1813: o.append(stroke(x, a, b, 5.6, INK))
    else: o += [stroke(x - 3.9, a, b, 5.4, INK), stroke(x + 3.9, a + R.uniform(-1, 1), b + R.uniform(-1, 1), 5.4, RED)]
save('n06-strokes', W, H, o)

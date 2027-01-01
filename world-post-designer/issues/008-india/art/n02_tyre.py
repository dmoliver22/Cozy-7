"""Page 2: a scooter tyre with its tube cut open and bundles of blank paper slips inside. No note design is shown. Drawn for the issue."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from flat import *
W = H = 150; C = 75; random.seed(5)
def ring(r, a0=0, a1=360, n=180): return [(C + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), C + r * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]
it = []
tread = []
for i in range(72):
    a = i * 5
    for k, r in ((0, 73.6), (1.6, 73.6), (1.9, 70.5), (4.7, 70.5)): q = math.radians(a + k); tread.append((C + r * math.cos(q), C + r * math.sin(q)))
it.append(f'<path fill-rule="evenodd" d="{d(tread)}{d(ring(39.5))}" fill="{INK}"/>')
for r, w, k in ((66.5, .7, .34), (63.6, .35, .28), (47.5, .5, .30), (44, 1.0, .45)): it.append(circ(C, C, r, 'none', mix(k), w))
# light on the wall of the tyre
for a0, a1, r, w in ((196, 262, 57, 3.4), (18, 62, 57, 2.0)):
    p = ring(r, a0, a1, 50); it.append(light([swell(p, [w * math.sin(math.pi * i / 50) for i in range(51)])], mix(.36)))
# the tube inside, cut open at the top: a pale lip, and three bundles in it
it.append(f'<path fill-rule="evenodd" d="{d(ring(39.5))}{d(ring(27))}" fill="{mix(.13)}"/>'); it.append(circ(C, C, 27, 'none', mix(.40), .7)); it.append(circ(C, C, 36.5, 'none', mix(.28), .5))
gap = ring(38.2, 222, 318, 60) + ring(28.2, 318, 222, 60); it.append(shape(gap, RED))
for a, off in ((238, 0), (270, 1.2), (301, -.3)):
    b = [f'<rect x="-10.5" y="-7.4" width="21" height="14.8" fill="{CREAM}" stroke="{INK}" stroke-width=".7"/>'] + [line([(-10.2, -7.4 + 1.48 * k + random.uniform(-.2, .2)), (10.2, -7.4 + 1.48 * k + random.uniform(-.2, .2))], .28) for k in range(1, 10)] + [f'<rect x="-2.6" y="-7.9" width="5.2" height="15.8" fill="{RED}" stroke="{INK}" stroke-width=".6"/>']
    q = math.radians(a); r = 34.5 + off; it.append(f'<g transform="translate({C + r * math.cos(q):.2f} {C + r * math.sin(q):.2f}) rotate({a + 90})">{"".join(b)}</g>')
save('n02-tyre', W, H, it)

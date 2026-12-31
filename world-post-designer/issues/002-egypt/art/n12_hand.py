"""Page 12: the back of a grown right hand at life size, the forefinger only a broken red line. Drawn for the issue; millimetres.   python3 -P art/n12_hand.py images"""
import sys, math
from shapely.geometry import Point, Polygon, LineString
from shapely.ops import unary_union
O = sys.argv[1]; K, C, R = '#141211', '#faf4e6', '#B5121B'
W, H = 150, 347; ox, oy = 84, 214                                   # the wrist; y grows upwards in the hand's own measure
def limb(P):                                                       # P: (x, y, r) … a chain of tapering joints
    return unary_union([unary_union([Point(a[0], a[1]).buffer(a[2], 32), Point(b[0], b[1]).buffer(b[2], 32)]).convex_hull for a, b in zip(P, P[1:])])
def finger(x, y, ang, L, r):                                         # three bones, slightly thicker at the joints
    a = math.radians(ang); q = lambda t, w: (x + math.sin(a) * L * t, y + math.cos(a) * L * t, w)
    return [q(-.25, r * 1.06), q(.02, r * 1.02), q(.24, r * .95), q(.47, r * 1.0), q(.62, r * .88), q(.76, r * .91), q(.90, r * .80)], a
F = {'index': (-29.5, 91, -7, 89, 10.3), 'middle': (-8.5, 96, -.5, 98, 10.4), 'ring': (12.3, 92, 5.5, 92, 9.9), 'little': (31, 80, 14, 75, 8.6)}
palm = Polygon([(-30, 0), (30, 0), (37, 30), (41, 62), (41, 80), (31, 91), (12, 101), (-9, 104), (-31, 99), (-41, 86), (-41, 64), (-37, 34)]).buffer(1)
arm = Polygon([(-29, 6), (29, 6), (29.5, -14), (32, -45), (36, -85), (40, -135), (-40, -135), (-36, -85), (-31.5, -45), (-29, -14)])
wrist = unary_union([palm, arm]).buffer(70, 64).buffer(-70, 64)
thumb = limb([(-22, 22, 16), (-40, 44, 14.5), (-55, 66, 11.8), (-61, 78, 11.6), (-68, 96, 10.2), (-72, 105, 8.8)])
hand = [wrist, thumb] + [limb(finger(*F[k])[0]) for k in ('middle', 'ring', 'little')]
fi, a = finger(*F['index']); stump = limb([fi[0], fi[1], (F['index'][0] + math.sin(a) * 14, F['index'][1] + math.cos(a) * 14, 9.4)])
body = unary_union(hand + [stump]).buffer(3, 24).buffer(-6, 24).buffer(3, 24)
whole = unary_union(hand + [limb(fi)]).buffer(3, 24).buffer(-6, 24).buffer(3, 24)
gone = whole.boundary.difference(body.buffer(.8))
gone = max(getattr(gone, 'geoms', [gone]), key=lambda g: g.length) if gone.geom_type != 'MultiLineString' else max(__import__('shapely').line_merge(gone).geoms, key=lambda g: g.length) if __import__('shapely').line_merge(gone).geom_type == 'MultiLineString' else __import__('shapely').line_merge(gone)
q = lambda x, y: (ox + x, oy - y)
def d(co, z=False): return 'M' + ' L'.join(f'{q(x, y)[0]:.2f} {q(x, y)[1]:.2f}' for x, y in co) + ('Z' if z else '')
o = [f'<path d="{d(body.exterior.coords, True)}" fill="{C}"/>']
o.append(f'<path d="{d(gone.coords)}" fill="none" stroke="{R}" stroke-width="1.5" stroke-dasharray="5 3.2" stroke-linecap="round"/>')
line = lambda P, w=.55, c=K: o.append(f'<path d="M{q(*P[0])[0]:.2f} {q(*P[0])[1]:.2f} Q{q(*P[1])[0]:.2f} {q(*P[1])[1]:.2f} {q(*P[2])[0]:.2f} {q(*P[2])[1]:.2f}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>')
def detail(x, y, ang, L, r, c=K, nail=True):
    a = math.radians(ang); at = lambda t, s: (x + math.sin(a) * L * t + math.cos(a) * s, y + math.cos(a) * L * t - math.sin(a) * s)
    for t, w in ((.445, .55), (.475, .62), (.505, .5), (.735, .5), (.762, .42)): line([at(t, -r * w), at(t + .014, 0), at(t, r * w)], .5, c)
    if nail:
        n = r * .56; p = [at(.83, -n), at(.80, 0), at(.83, n), at(.955, n * .98), at(.995, 0), at(.955, -n * .98)]; s = lambda v: f'{q(*v)[0]:.2f} {q(*v)[1]:.2f}'
        o.append(f'<path d="M{s(p[0])} Q{s(p[1])} {s(p[2])} L{s(p[3])} Q{s(p[4])} {s(p[5])} Z" fill="none" stroke="{c}" stroke-width=".55" stroke-linejoin="round"/>')
for k in ('middle', 'ring', 'little'): detail(*F[k])
for x, y, w in ((-29, 87, 5), (-8.5, 92, 5.5), (12, 88, 5), (30, 76, 4.4)): line([(x - w, y - 1.5), (x, y + 2.6), (x + w, y - 1.5)], .5)
A = math.radians(-22); at = lambda t, s: (-55 + (-17) * t + math.cos(A) * s, 66 + 39 * t - math.sin(A) * s)
for t, w in ((.26, 6), (.32, 6.6), (.38, 5.6)): line([at(t, -w), at(t + .035, 0), at(t, w)], .5)
n = 6; p = [at(.72, -n), at(.66, 0), at(.72, n), at(1.02, n), at(1.13, 0), at(1.02, -n)]; s = lambda v: f'{q(*v)[0]:.2f} {q(*v)[1]:.2f}'
o.append(f'<path d="M{s(p[0])} Q{s(p[1])} {s(p[2])} L{s(p[3])} Q{s(p[4])} {s(p[5])} Z" fill="none" stroke="{K}" stroke-width=".55" stroke-linejoin="round"/>')
open(f'{O}/n12-hand.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}mm" height="{H}mm">{"".join(o)}</svg>')
b = whole.bounds; print('hand', [round(v, 1) for v in b], 'middle fingertip', round(b[3]))

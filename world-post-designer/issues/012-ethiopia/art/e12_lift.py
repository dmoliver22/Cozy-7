"""Page 12: two lift doors as tall as the page, open. Between them, in the dark, what stands outside: one red suitcase with a label. Nobody is shown. Usage: python3 -P art/e12_lift.py <out>"""
import sys, os, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from flat import *
RED = '#B5121B'; W, H = 312, 447; o = []
rect = lambda x, y, w, h, f: shape([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], f)
rr = lambda x, y, w, h, r, f, s=None, sw=0: f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" rx="{r}" fill="{f}"' + (f' stroke="{s}" stroke-width="{sw}"' if s else '') + '/>'
o += [rect(0, 0, W, H, mix(.34)), rect(0, 0, W, 34, INK), rect(8, 34, 296, H - 34, INK)]
# the floors, in a row over the door: the light stands on the ground floor
for i, x in enumerate(range(96, 217, 20)): o += [circ(x, 17, 6.4, RED if i == 0 else 'none', CREAM if i else None, .6 if i else 0)]
# the doors
for x0, d in ((8, 1), (218, -1)):
    o.append(rect(x0, 34, 86, H - 34, mix(.84)))
    for k in range(43): x = x0 + 1 + k * 2; o.append(line([(x, 34), (x, H)], .12, mix(.74)))
    e = x0 + 86 if d == 1 else x0                                    # the edge that faces the gap: a rubber lip, and a shadow
    o += [rect(e - 2.4 if d == 1 else e, 34, 2.4, H - 34, mix(.28)), rect(e - 3.2 if d == 1 else e + 2.4, 34, .8, H - 34, mix(.62))]
# the floor outside, and the light of the lift lying on it
base = 424; cx = 156
o += [shape([(94, 372), (218, 372), (218, H), (94, H)], mix(.1)), shape([(112, 372), (200, 372), (218, H), (94, H)], mix(.26)), line([(94, 372), (218, 372)], .5, mix(.4))]
def case(x, y, w, h, f, trim, lab=False):
    g = [rr(x, y, w, h, 2.6, f), rr(x + 1.5, y + 1.5, w - 3, h - 3, 1.8, 'none', trim, .45)]
    g += [rr(x + w / 2 - 7, y - 4.6, 14, 6.2, 2.2, 'none', trim if f == RED else f, 1.9)]
    for k in (.2, .8): g += [rect(x + w * k - 1.7, y, 3.4, h, trim if f != RED else INK), rr(x + w * k - 2.4, y + 3.2, 4.8, 3.4, .6, CREAM if f == RED else mix(.9))]
    if lab: g += [line([(x + w / 2 + 6, y - .4), (x + w / 2 + 12, y + 8)], .5, CREAM), shape([(x + w / 2 + 8.4, y + 8.4), (x + w / 2 + 14.6, y + 6), (x + w / 2 + 19, y + 17.6), (x + w / 2 + 12.8, y + 20)], CREAM), line([(x + w / 2 + 11.8, y + 11.8), (x + w / 2 + 15.4, y + 10.4)], .5, INK), line([(x + w / 2 + 12.8, y + 14.2), (x + w / 2 + 16.4, y + 12.8)], .5, INK)]
    return g
# one suitcase, with a label: all there is to see
o += [f'<ellipse cx="{cx}" cy="{base + 1}" rx="47" ry="3.4" fill="{mix(.06)}"/>'] + case(cx - 42, base - 62, 84, 62, RED, CREAM, True)
save('e12-lift', W, H, o)

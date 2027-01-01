"""Pages 1 and 2. The coffin from above, head to the left, and the gun that lay in it, taken to pieces and laid out like a body: the same box of 296 x 112 mm on both pages, the gun back to front, so that page 1 held up to the light shows it inside. The shape of both is ours: no source describes them.
python3 -P art/n01_coffin.py images"""
import sys, math, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engrave import *
OUT = sys.argv[1]; W, H = 296, 112
half = [(3, 30), (80, 52), (293, 25)]                         # from the head (left) to the foot: distance from the middle line
def hexa(k, x0=0.): L = [(x + (x0 if x < 50 else (-x0 if x > 200 else 0)), h - k) for x, h in half]; return [(x, 56 - h) for x, h in L] + [(x, 56 + h) for x, h in L[::-1]]
# --- the coffin
it = [shape(hexa(0), CREAM), shape(hexa(3.2, 3.0), 'none', INK, .55), shape(hexa(7.6, 7.4), 'none', INK, .3)]
def screw(x, y): return f'<circle cx="{x}" cy="{y}" r="1.9" fill="{INK}"/><path d="M{x-1.1} {y-.7}L{x+1.1} {y+.7}" stroke="{CREAM}" stroke-width=".45"/>'
for x, h in ((9, 29.6), (80, 46.6), (186, 33.2), (287, 20.6)): it += [screw(x, 56 - h + .1), screw(x, 56 + h - .1)]
open(f'{OUT}/n01-coffin.svg', 'w').write(svg(W, H, it))
# --- the gun, back to front: x becomes W - x
M = lambda p: [(W - x, y) for x, y in p]
g = [shape(M(hexa(0)), 'none', INK, .45)]
def ring(x, y, r, th, sp=12, a0=0.):
    x = W - x; o = [f'<circle cx="{x}" cy="{y}" r="{r - th / 2}" fill="none" stroke="{INK}" stroke-width="{th}"/>']
    for i in range(sp):
        a = a0 + 2 * math.pi * i / sp; c, s = math.cos(a), math.sin(a); n = (-s, c); w0, w1 = 1.55, .95
        o.append(shape([(x + c * 6 + n[0] * w0, y + s * 6 + n[1] * w0), (x + c * (r - th) + n[0] * w1, y + s * (r - th) + n[1] * w1), (x + c * (r - th) - n[0] * w1, y + s * (r - th) - n[1] * w1), (x + c * 6 - n[0] * w0, y + s * 6 - n[1] * w0)]))
    for i in range(6): a = a0 + 2 * math.pi * (i + .5) / 6; o.append(f'<path d="M{x + math.cos(a) * (r - th + .1):.2f} {y + math.sin(a) * (r - th + .1):.2f}L{x + math.cos(a) * r:.2f} {y + math.sin(a) * r:.2f}" stroke="{WHITE}" stroke-width=".5"/>')
    o.append(f'<circle cx="{x}" cy="{y}" r="7.6" fill="{INK}"/><circle cx="{x}" cy="{y}" r="5.4" fill="none" stroke="{WHITE}" stroke-width=".6"/><circle cx="{x}" cy="{y}" r="2.5" fill="{WHITE}"/>')
    return o
B = lambda p, w=1.5: shape(M(p), INK, WHITE, w)             # a piece with a white edge, lying on another
cy = 56
g += ring(39, cy, 27.5, 5.2, 12, math.pi / 12)               # the head
g += ring(138, cy, 34, 5.8, 12)                               # the chest and belly
# the legs: the two cheeks of the carriage, coming together at the foot
for s in (-1, 1):
    g.append(B([(176, cy + s * 24), (190, cy + s * 27.5), (284, cy + s * 16.5), (284, cy + s * 9.5), (196, cy + s * 14), (182, cy + s * 13)]))
    for x, y in ((190, 20.5), (222, 17.4), (254, 14.6), (276, 13)): g.append(f'<circle cx="{W - x}" cy="{cy + s * y}" r="1.25" fill="{WHITE}"/>')
# the arms: the axle
g.append(B([(77.5, cy - 42), (84.5, cy - 42), (85.5, cy - 34), (87.5, cy - 30), (87.5, cy + 30), (85.5, cy + 34), (84.5, cy + 42), (77.5, cy + 42), (76.5, cy + 34), (74.5, cy + 30), (74.5, cy - 30), (76.5, cy - 34)]))
# the spine: the barrel, muzzle to the foot
b = [(70, 4.2), (72, 7.2), (77, 8.0), (79, 10.8), (84, 11.2), (86, 10.4), (118, 9.6), (119, 10.9), (123, 10.9), (124, 9.4), (176, 7.6), (177, 8.8), (180, 8.8), (181, 7.4), (226, 6.0), (228, 7.6), (234, 8.2), (236, 7.0)]
g.append(B([(x, cy - r) for x, r in b] + [(x, cy + r) for x, r in b[::-1]], 1.8))
for s in (-1, 1): g.append(B([(126, cy + s * 9), (126, cy + s * 16), (134, cy + s * 16), (134, cy + s * 9)], 1.2))      # the trunnions
g.append(f'<circle cx="{W - 65.5}" cy="{cy}" r="5.2" fill="{INK}" stroke="{WHITE}" stroke-width="1.2"/>')
for x0, x1, r0, r1 in ((88, 117, 5.0, 4.6), (126, 174, 4.5, 3.7), (183, 224, 3.5, 2.8)): g.append(shape(M([(x0, cy - r0), (x1, cy - r1), (x1, cy - r1 + 1.0), (x0, cy - r0 + 1.0)]), WHITE))
open(f'{OUT}/n02-gun.svg', 'w').write(svg(W, H, g))

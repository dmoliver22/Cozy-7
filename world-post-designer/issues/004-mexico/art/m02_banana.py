"""Page 2: a banana with a pen and a sheet of paper in it. 312 x 128 mm.
python3 -P art/m02_banana.py images"""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engrave import *
OUT = sys.argv[1]; W, H = 312, 128
# the banana: a line of the middle, an arc of a circle that hangs, and a half-width along it
CX, CY, R = 152.0, -78.0, 163.0; A0, A1 = math.radians(148), math.radians(34)      # from the left end to the right
def mid(t): a = A0 + (A1 - A0) * t; return CX + R * math.cos(a), CY + R * math.sin(a), a
def half(t):
    body = 27.5 * (max(0.0, math.sin(math.pi * min(1, max(0, (t + .02) / 1.0)))) ** .52)
    if t < .10: q = max(0, (t - .012) / .088); body = 5.2 + (body - 5.2) * (q * q * (3 - 2 * q))
    if t > .90: s = (t - .90) / .10; body = body * (1 - s) ** 1.0 + 4.6 * s
    return max(4.4, body)
def pt(t, v): x, y, a = mid(t); r = R + half(t) * v; return CX + r * math.cos(a), CY + r * math.sin(a)      # v = -1 inside of the bend (top), +1 outside (bottom)
N = 260; T = [i / N for i in range(N + 1)]
skin = [pt(t, -1) for t in T] + [pt(t, 1) for t in reversed(T)]
o = [shape(skin)]
cuts = []
for k in range(0, 27):
    v = -.94 + 1.88 * k / 26; ws = []
    for t in T:
        w = 0
        w += 2.15 * bump(v, -.60, .30) ** .9                       # the lit upper side
        w += 1.25 * bump(v, .12, .13)                                # the light on the second edge
        w += .55 * bump(v, .80, .14)                                # a little light from below
        w *= min(1, max(0, (t - .07) / .10)) * min(1, max(0, (.90 - t) / .10))
        w *= 1 + .13 * math.sin(t * 61 + v * 9) * math.sin(t * 23 - v * 5)
        ws.append(w)
    cuts.append(swell([pt(t, v) for t in T], ws, .14))
o.append(light(cuts))
# the slit in the upper side, the flesh and the hollow in it
t0, t1 = .37, .665
def lens(g, lo, hi): 
    n = 60; up, dn = [], []
    for i in range(n + 1):
        s = i / n; t = t0 - g + (t1 - t0 + 2 * g) * s; b = math.sin(math.pi * s) ** .62
        up.append(pt(t, -.30 - lo * b)); dn.append(pt(t, -.30 + hi * b))
    return up + dn[::-1]
o += [shape(lens(.012, .56, .58)), shape(lens(0, .47, .49), CREAM), shape(lens(-.022, .30, .31), INK)]
# the sheet, rolled, and the pen: both go into the hollow
def rot(p, x, y, a): c, s = math.cos(a), math.sin(a); return [(x + u * c - v * s, y + u * s + v * c) for u, v in p]
hx, hy = pt(.52, -.30)
an = math.radians(-32)
paper = rot([(-6, -8.5), (92, -8.5), (92, 8.5), (-6, 8.5)], hx + 7, hy - 3, an)
o.append(shape(paper, WHITE, INK, 1.1))
end = rot([(92 + 3.4 * math.cos(q), 8.5 * math.sin(q)) for q in [i * math.pi / 20 for i in range(41)]], hx + 7, hy - 3, an); o.append(shape(end, WHITE, INK, 1.1))
roll = rot([(92 + 2.0 * (1 - k / 60) * math.cos(k * .28), 6.0 * (1 - k / 60) * math.sin(k * .28)) for k in range(52)], hx + 7, hy - 3, an); o.append(line(roll, .8))
o.append(light([swell(rot([(u, v) for u in range(2, 90, 2)], hx + 7, hy - 3, an), [.9 * bump(u, 30, 70) * f for u in range(2, 90, 2)], .1) for v, f in ((5.2, 1), (6.9, 1.3), (3.4, .6))], INK))
# the pen: a goose quill, the point in the fruit, the feather up to the left
b = math.radians(-143); qx, qy = hx - 4, hy + 1; LQ = 126.0
bend = lambda u: -.0011 * (u - 20) ** 2 if u > 20 else 0                      # the shaft curves a little
def vane(u, side):                                                        # the edge of the feather, at u along the shaft
    a0, a1 = (30, LQ + 5) if side > 0 else (38, LQ + 5)
    if u < a0 or u > a1: return 0
    s = (u - a0) / (a1 - a0); return (15.5 if side > 0 else 8.8) * min(1, (s / .16)) ** .7 * (1 - max(0, (s - .55) / .45) ** 2.0) ** .8
for side in (1, -1):
    U = [30 + i * .5 for i in range(int((LQ + 5 - 30) * 2) + 1)]
    edge = [(u, bend(u) + side * (vane(u, side) + 1.0)) for u in U]
    # nicks, where the barbs have parted
    nick = {1: ((58, 9), (87, 7), (104, 5)), -1: ((70, 5), (96, 4))}[side]
    e2 = []
    for (u, v) in edge:
        cut = max([dep * max(0, 1 - abs(u - m) / 1.6) for m, dep in nick]); e2.append((u - cut * .9, v - side * cut))
    o.append(shape(rot(e2 + [(LQ + 5, bend(LQ + 5)), (30, bend(30))], qx, qy, b), INK, WHITE, 1.6, 'paint-order="stroke"'))
    bars = []
    for i in range(62):                                                  # the light between the barbs
        u = 34 + i * 1.55; m = min(vane(u + 5, side), vane(u + 10.5, side))
        if m < 2: continue
        q = [(u + 5.2 * k / 10 + 4.5 * (k / 10) ** 2, bend(u) + side * (1.6 + (m - 2.3) * k / 10)) for k in range(1, 11)]
        if min(abs(q[-1][0] - n) for n, _ in nick) < 3.4: continue
        bars.append(swell(rot(q, qx, qy, b), [(.62 if side > 0 else .42) * math.sin(math.pi * (k + .6) / 12) ** .6 for k in range(1, 11)], .08))
    o.append(light(bars))
sh = [(u, bend(u)) for u in range(-6, int(LQ) + 5, 2)]; wd = [4.6 * (1 - max(0, u + 6) / (LQ + 14)) ** .8 + .35 for u, _ in sh]
o.append(light([swell(rot(sh, qx, qy, b), [w + 1.7 for w in wd])], INK)); o.append(light([swell(rot(sh, qx, qy, b), wd)], CREAM))
o.append(light([swell(rot([(u, v + w * .28) for (u, v), w in zip(sh, wd)], qx, qy, b), [w * .16 for w in wd], .05)], INK))
# the lip of the slit in front of both, so that they stand IN the fruit
lip = []; n = 60
for i in range(n + 1): s = i / n; t = t0 + .022 + (t1 - t0 - .044) * s; lip.append(pt(t, -.30 + .30 * math.sin(math.pi * s) ** .62))
low = [];
for i in range(n + 1): s = i / n; t = t0 + (t1 - t0) * s; low.append(pt(t, -.30 + .49 * math.sin(math.pi * s) ** .62))
o.append(shape(lip + low[::-1], CREAM))
open(OUT + '/m02-banana.svg', 'w').write(svg(W, H, o))

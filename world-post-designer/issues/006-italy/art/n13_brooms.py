"""Page 13: a parade of sorghum brooms going home above a wall, Gorizia, 13 August 1950. Only the brooms are seen. 312 x 262 mm.
python3 -P art/n13_brooms.py images"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engrave import *
OUT = sys.argv[1]; W, H = 312.0, 262.0; rnd = random.Random(1950); o = []
def mix(k): return '#%02x%02x%02x' % tuple(round(a + (b - a) * k) for a, b in zip((0x14, 0x12, 0x11), (0xfa, 0xf4, 0xe6)))
def bez(p, n=14):
    out = []
    for i in range(n + 1):
        t = i / n; q = list(p)
        while len(q) > 1: q = [((1 - t) * a[0] + t * b[0], (1 - t) * a[1] + t * b[1]) for a, b in zip(q, q[1:])]
        out.append(q[0])
    return out
def broom(x, y, s, ang, body=INK, hair=CREAM, pole=None, seed=0):
    """Head up, the pole down. (x, y): where the head is bound to the pole; s: scale (head about 66 x s high)."""
    r = random.Random(seed); g = []; ph = [r.uniform(-1, 1) for _ in range(6)]
    def half(t): return 4.2 + 23.5 * t ** .80 - 2.2 * t ** 4                # half the width of the head at height t (0 bound, 1 top)
    def sway(t): return ph[0] * 2.2 * t * t
    HT = 66.0
    # the pole
    pc = pole or mix(.58); g.append(shape([(-2.3, -4), (2.3, -4), (2.5, 460), (-2.5, 460)], pc, INK, .7)); g.append(light([d([(.5, 6), (1.7, 6), (1.9, 460), (.7, 460)])], INK if pole is None else body))
    for k in range(5): yy = 30 + 50 * k + r.uniform(-8, 8); g.append(line(bez([(-1.5, yy), (-.9, yy + 6), (-1.6, yy + 13)], 6), .4, INK))
    # the silhouette, with a ragged top
    L = [(-half(t) + sway(t), -HT * t) for t in [i / 24 for i in range(25)]]; R = [(half(t) + sway(t), -HT * t) for t in [i / 24 for i in range(25)]]; top = []; n = 46
    for i in range(n + 1): u = i / n; xx = L[-1][0] + (R[-1][0] - L[-1][0]) * u; top.append((xx, -HT - (r.uniform(0, 3.4) if i % 2 else r.uniform(3.5, 9.5)) * (1 - .45 * abs(2 * u - 1) ** 2) - 3.2 * (1 - (2 * u - 1) ** 2)))
    g.append(shape([(-4.2, 3)] + L + top + R[::-1] + [(4.2, 3)], body))
    # loose stalks sticking out
    for i in range(16):
        u = r.uniform(-1.04, 1.04); t0 = .55; x0, x1 = u * half(t0) + sway(t0), u * (half(1) + 1.5) + sway(1) + r.uniform(-1.5, 1.5); yy = -HT - r.uniform(5, 13); g.append(line([(x0, -HT * t0), (x1, yy)], .55, body)); g.append(f'<circle cx="{x1:.2f}" cy="{yy:.2f}" r=".75" fill="{body}"/>')
    # the stalks, cut out as light
    c = []
    for i in range(40):
        u = -0.95 + 1.9 * (i + r.uniform(.1, .9)) / 40; a, b = r.uniform(.10, .34), r.uniform(.72, 1.02); w0 = r.uniform(.45, 1.25) * (1.15 if u < .1 else .62); pts = [(u * half(a + (b - a) * k / 15) + sway(a + (b - a) * k / 15) + .3 * math.sin(k * .7 + i), -HT * (a + (b - a) * k / 15)) for k in range(16)]; c.append(swell(pts, [w0 * math.sin(math.pi * (k + .6) / 16.4) ** .6 for k in range(16)], .08))
    g.append(light(c, hair))
    # three rows of string across the head, and the binding
    for t, w in ((.20, 1.5), (.31, 1.5), (.42, 1.5)):
        hw = half(t) + .5; p = [(-hw + 2 * hw * k / 16 + sway(t), -HT * t + 1.7 * (1 - (2 * k / 16 - 1) ** 2)) for k in range(17)]; g.append(line(p, w + 1.0, body)); g.append(line(p, w, RED if body != RED else CREAM)); g.append(''.join(line([(q[0] - .5, q[1] - .75), (q[0] + .5, q[1] + .75)], .35, body) for q in p[1:-1]))
    for k in range(6): yy = 1.8 - 2.15 * k; hw = 4.5 + .16 * k; g.append(line([(-hw, yy), (0, yy + .9), (hw, yy)], 1.45, body)); g.append(line([(-hw + .4, yy), (0, yy + .9), (hw - .4, yy)], .7, hair))
    o.append(f'<g transform="translate({x:.2f} {y:.2f}) rotate({ang:.2f}) scale({s:.3f})">{"".join(g)}</g>')
back = [(8, 92, .50), (33, 70, .52), (60, 88, .50), (84, 64, .53), (112, 82, .50), (137, 60, .52), (164, 78, .50), (190, 58, .53), (217, 80, .50), (243, 62, .52), (270, 84, .50), (297, 66, .52)]
for i, (x, y, s) in enumerate(back): broom(x + rnd.uniform(-3, 3), y + rnd.uniform(-4, 4), s, rnd.uniform(4, 17), mix(.50), mix(.86), mix(.72), 100 + i)
mid = [(20, 130, .74), (62, 118, .76), (103, 134, .74), (146, 114, .77), (187, 130, .74), (229, 112, .76), (272, 128, .75), (306, 116, .74)]
for i, (x, y, s) in enumerate(mid): broom(x + rnd.uniform(-4, 4), y + rnd.uniform(-5, 5), s, rnd.uniform(3, 18), mix(.24), mix(.80), mix(.62), 200 + i)
fr = [(38, 196, 1.06, 9), (98, 178, 1.10, 15), (160, 198, 1.04, 6), (221, 176, 1.10, 13), (283, 194, 1.06, 8)]
for i, (x, y, s, a) in enumerate(fr): broom(x, y, s, a, *((RED, WHITE, mix(.80)) if i == 3 else (INK, CREAM, mix(.66))), seed=300 + i)
# the wall they pass behind
wy = 236.0; o.append(f'<rect x="0" y="{wy}" width="{W}" height="{H - wy}" fill="{INK}"/>')
for r_ in range(3):
    yy = wy + 2.2 + r_ * 8.2; x = -rnd.uniform(0, 14)
    while x < W: w = rnd.uniform(15, 24); o.append(f'<rect x="{x:.2f}" y="{yy:.2f}" width="{w - 1.1:.2f}" height="7.1" rx=".8" fill="{mix(rnd.uniform(.10, .24))}"/>'); x += w
open(f'{OUT}/n13-brooms.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}">{"".join(o)}</svg>'); print(sum(map(len, o)) // 1000, 'kB')

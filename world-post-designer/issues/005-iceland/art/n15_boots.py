"""Page 15: five pairs of boots in a hall: a girl's, her mother's, her father's, her grandfather's (patched) and a small boy's, in red. 384 x 122 units, printed 312 mm wide; the floor is at y = 100.
python3 -P art/n15_boots.py images"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engrave import *
from shapely.geometry import Point, Polygon, LineString, box
from shapely.affinity import rotate, translate, scale
from shapely.ops import unary_union
OUT = sys.argv[1]; W, H, FL = 384.0, 122.0, 100.0; rnd = random.Random(905); o = []
def mix(k): return '#%02x%02x%02x' % tuple(round(a + (b - a) * k) for a, b in zip((0x14, 0x12, 0x11), (0xfa, 0xf4, 0xe6)))
def bez(p, n=18):
    out = []
    for i in range(n + 1):
        t = i / n; q = list(p)
        while len(q) > 1: q = [((1 - t) * a[0] + t * b[0], (1 - t) * a[1] + t * b[1]) for a, b in zip(q, q[1:])]
        out.append(q[0])
    return out
def pathd(g): return ''.join(d(list(r.coords)) for a in (g.geoms if hasattr(g, 'geoms') else [g]) if hasattr(a, 'exterior') for r in [a.exterior, *a.interiors])
def solid(g, fill=INK, stroke=None, w=0): o.append(f'<path d="{pathd(g)}" fill="{fill}" fill-rule="evenodd"' + (f' stroke="{stroke}" stroke-width="{w}" stroke-linejoin="round"' if stroke else '') + '/>')
def sw(pts, w): n = len(pts); return swell(pts, [w * math.sin(math.pi * (i + .5) / n) ** .7 for i in range(n)], .07)
def outline(top, s0, s1, ankle, foot, th=6.0):
    """Side view, toe to the right, the floor at 0, heights negative. top: height; s0, s1: back and front of the shaft; ankle: height of the bend; foot: length."""
    up = bez([(s0, -top), (s0 - .5, -top * .6), (s0 + 5, -ankle * 1.25), (s0 - 1.5, -ankle * .45), (s0 - 1.5, -th)])
    fr = bez([(foot, -th), (foot + 1.5, -th - 9), (foot - 7, -th - 13), (foot - 18, -ankle * .55)]) + bez([(foot - 18, -ankle * .55), (s1 + 8, -ankle * .78), (s1 - 3.5, -ankle * 1.05), (s1 - 1, -top * .7), (s1, -top)])
    return Polygon(up + fr).buffer(0)
def sole(s0, foot, th, heel=13, grip=True):
    g = Polygon([(s0 - 2, -th - .3), (foot + .6, -th - .3)] + bez([(foot + .6, -th - .3), (foot + 1.4, -th * .5), (foot - 3, 0)], 8) + [(s0 + heel + 3, 0), (s0 + heel + 1.5, -1.9), (s0 + heel, 0), (s0 - 1, 0)]).buffer(0)
    if grip: g = g.difference(unary_union([box(x, -1.0, x + .7, .2) for x in [s0 + heel + 5 + 2.6 * i for i in range(int((foot - 6 - s0 - heel - 5) / 2.6))]]))
    return g
def put(gs, x): return [translate(g, x, FL) for g in gs]
def lights(paths, x, col): o.append(f'<g transform="translate({x:.2f} {FL})">{light(paths, col)}</g>')
def shine(top, s0, s1, ankle, foot, k=1.0):
    c = [sw(bez([(s1 - 4.2, -top + 7), (s1 - 5, -top * .62), (s1 - 6.5, -ankle * 1.2), (s1 + 1, -ankle * .82)], 34), 1.9 * k), sw(bez([(s1 - 7.4, -top + 12), (s1 - 8, -top * .6), (s1 - 8.6, -ankle * 1.25)], 26), .7 * k)]
    c.append(sw(bez([(foot - 17, -ankle * .5), (foot - 9, -17), (foot - 3.5, -13), (foot - 1.6, -9)], 22), 1.7 * k)); c.append(sw(bez([(s0 + 2, -top + 9), (s0 + 2.4, -top * .55), (s0 + 5, -ankle * 1.1)], 24), .6 * k))
    for i in range(3): y = -ankle * (1.0 - .14 * i); c.append(sw(bez([(s1 - 3 + i * 1.2, y), (s1 - 10, y + 3.2), (s0 + 8, y + 1.4)], 16), .55 * k))      # folds at the ankle
    return c
def shadow(x, s0, foot): solid(translate(Point(0, 0).buffer(1, 40), 0, 0) if False else scale(Point(x + (s0 + foot) / 2 + 2, FL + .4).buffer(1, 40), (foot - s0) / 2 + 9, 2.2), mix(.62))
# ---------- 1 the girl's: short, with a knitted sock showing over the edge
def girl(x, front):
    top, s0, s1, an, ft = 40, 0, 20, 17, 40
    sock = Polygon(bez([(s0 + .6, -top - 11), (s0 - .6, -top - 5), (s0 + .4, -top + 2)], 8) + bez([(s1 - .4, -top + 2), (s1 + .8, -top - 5), (s1 - .8, -top - 11)], 8)); g, = put([sock], x); solid(g, CREAM, INK, .5); c = []
    for i in range(9): u = s0 + 1.2 + i * 2.2; c.append(d([(u, -top - 10), (u + .5, -top - 7.6)], False))
    o.append(f'<g transform="translate({x} {FL})"><path d="{"".join(c)}" stroke="{INK}" stroke-width=".55" fill="none"/>')
    zig = [(s0 + .4 + i * 1.2, -top - (5.6 if i % 2 else 3.4)) for i in range(17)]; o.append(line(zig, .85, INK)); o.append(''.join(f'<circle cx="{s0 + 1.6 + i * 2.4:.2f}" cy="{-top - 1.3}" r=".55" fill="{INK}"/>' for i in range(8)) + '</g>')
    b, s = put([outline(top, s0, s1, an, ft, 5), sole(s0, ft, 5, 9)], x); solid(b, INK, CREAM, .5); solid(s, mix(.45), INK, .5)
    if front: lights(shine(top, s0, s1, an, ft, .8), x, CREAM)
    else: lights(shine(top, s0, s1, an, ft, .45), x, mix(.6))
# ---------- 2 the mother's: tall, with a strap and a buckle
def mother(x, front):
    top, s0, s1, an, ft = 80, 0, 25, 24, 51
    b, s = put([outline(top, s0, s1, an, ft, 5.5), sole(s0, ft, 5.5, 12)], x); solid(b, INK, CREAM, .5); solid(s, mix(.45), INK, .5); lights(shine(top, s0, s1, an, ft, 1.0 if front else .5), x, CREAM if front else mix(.6))
    st, = put([outline(top, s0, s1, an, ft, 5.5).intersection(box(-5, -73, 60, -67.5)).buffer(.35)], x); solid(st, mix(.52), INK, .4)
    rim, hole = put([scale(Point((s0 + s1) / 2, -top).buffer(1, 40), (s1 - s0) / 2 + .7, 2.9), scale(Point((s0 + s1) / 2, -top + .1).buffer(1, 40), (s1 - s0) / 2 - 1.1, 1.7)], x); solid(rim, mix(.52 if front else .40), INK, .5); solid(hole, INK)      # the open top
    if front: bk = box(x + 14.5, FL - 74.2, x + 20.5, FL - 66.4).buffer(.6); solid(bk.difference(box(x + 16, FL - 72.6, x + 19, FL - 68)), CREAM, INK, .4)
# ---------- 3 the father's: the largest, leather, laced
def father(x, front):
    top, s0, s1, an, ft = 56, 0, 35, 27, 76; g = outline(top, s0, s1, an, ft, 7); b, s = put([g, sole(s0, ft, 7, 18)], x); tone = mix(.42 if front else .30)
    solid(b, tone, INK, .7); solid(s, INK)
    ton = Polygon(bez([(s1 - 5, -top), (s1 - 1, -top - 7), (s1 + 5, -top - 6), (s1 + 3, -top + 3)], 14)); t, = put([ton], x); solid(t, mix(.62), INK, .5); solid(b, tone, INK, .7)
    cap, = put([g.intersection(Polygon([(ft - 17, 0), (ft - 14, -14), (ft - 10, -26), (ft + 9, -26), (ft + 9, 0)]))], x); solid(cap, mix(.30 if front else .22), INK, .5)
    heel, = put([g.intersection(Polygon([(-9, 0), (-9, -26), (5, -27), (10, -14), (11, 0)]))], x); solid(heel, mix(.30 if front else .22), INK, .5)
    eyes = [(s1 - 5.5, -top + 5), (s1 - 6.2, -top + 12), (s1 - 6, -top + 19), (s1 - 3.4, -top + 26), (s1 + 2.5, -top + 31.5), (s1 + 10, -top + 35)]; edge = [(s1 - .2, -top + 3), (s1 - .8, -top + 10), (s1 - .3, -top + 17), (s1 + 2.8, -top + 22.5), (s1 + 9, -top + 27), (s1 + 16.5, -top + 31)]
    q = []
    for i in range(6):
        if i < 5: q.append(line([eyes[i], edge[i]], 1.5, INK)); q.append(line([eyes[i], edge[i]], .9, CREAM))       # the lowest lace ends in its hole
        if i < 5: q.append(line([edge[i], eyes[i + 1]], 1.5, INK)); q.append(line([edge[i], eyes[i + 1]], .9, CREAM))
        q.append(f'<circle cx="{eyes[i][0]:.2f}" cy="{eyes[i][1]:.2f}" r="1.05" fill="{INK}"/><circle cx="{eyes[i][0]:.2f}" cy="{eyes[i][1]:.2f}" r=".45" fill="{CREAM}"/>')
    if front:                                                           # the bow, hanging
        for p in (bez([eyes[0], (s1 - 21, -top - 1), (s1 - 25, -top + 15), eyes[0]], 24), bez([eyes[0], (s1 - 13, -top + 9), (s1 - 16, -top + 17), (s1 - 13.5, -top + 26)], 16), bez([eyes[0], (s1 - 9, -top + 8), (s1 - 10.5, -top + 14), (s1 - 8.6, -top + 21)], 16)): q += [line(p, 1.5, INK), line(p, .9, CREAM)]
    c = [sw(bez([(4, -top + 6), (4, -top * .6), (7, -an * 1.1)], 20), .9), sw(bez([(ft - 11, -17), (ft - 5, -16), (ft - 2.6, -10)], 14), 1.4), sw(bez([(12, -9.5), (30, -10.5), (ft - 19, -9.5)], 20), .5)] + [sw(bez([(12 + i, -top + 9 + i * 7), (18 + i, -top + 10 + i * 7), (24 + i * .6, -top + 8 + i * 7)], 12), .5) for i in range(5)]
    o.append(f'<g transform="translate({x} {FL})">{light(c, CREAM if front else mix(.7))}{"".join(q)}</g>')
# ---------- 4 the grandfather's: old sea-boots, the tops turned down, one of them patched
def grandpa(x, front):
    top, s0, s1, an, ft = 74, 0, 30, 25, 62
    b, s = put([outline(top, s0, s1, an, ft, 6.5), sole(s0, ft, 6.5, 15)], x); solid(b, INK, CREAM, .5); solid(s, mix(.45), INK, .5); lights(shine(top - 16, s0, s1, an, ft, .8 if front else .45), x, CREAM if front else mix(.6))
    fold = Polygon(bez([(s0 - 1, -top - 2), (s0 - 5, -top + 6), (s0 - 5.5, -top + 20)], 10) + bez([(s0 - 5.5, -top + 20), (s0 + 8, -top + 25), (s1 - 4, -top + 21), (s1 + 6, -top + 24)], 16) + bez([(s1 + 6, -top + 24), (s1 + 5, -top + 8), (s1 + 1, -top - 2)], 10) + bez([(s1 + 1, -top - 2), (s1 - 10, -top - 4), (s0 - 1, -top - 2)], 12)).buffer(0); g, = put([fold], x); solid(g, mix(.60 if front else .46), INK, .6)
    c = [sw(bez([(s0 + 1 + i * 5.2, -top + 1), (s0 - .5 + i * 5.8, -top + 9), (s0 - 1.5 + i * 6.3, -top + 19)], 14), .7) for i in range(6)]; lights(c, x, INK)
    if front:
        pt = rotate(box(12, -31, 27, -18).buffer(1.6), 9, origin=(20, -24)); g, = put([pt], x); solid(g, mix(.72), INK, .7); g, = put([pt.buffer(-1.7)], x); o.append(f'<path d="{pathd(g)}" fill="none" stroke="{INK}" stroke-width=".45" stroke-dasharray="1.5 1.1"/>')
# ---------- 5 the boy's: red, and one of them has fallen over
def boy(x, front):
    top, s0, s1, an, ft = 27, 0, 14.5, 10, 26; g, s = outline(top, s0, s1, an, ft, 3.4), sole(s0, ft, 3.4, 6)
    rim = g.intersection(box(-5, -top - 1, 40, -top + 2.6)).buffer(.3); c = [sw(bez([(s1 - 2.6, -top + 5), (s1 - 3.2, -top * .6), (s1 - 3, -an * 1.1)], 18), 1.3), sw(bez([(ft - 9, -8.6), (ft - 4, -9), (ft - 1.4, -5.6)], 12), 1.0)]
    if front:
        for a, col, e in zip(put([g, s, rim], x), (RED, INK, WHITE), (INK, None, INK)): solid(a, col, e, .5)
        lights(c, x, WHITE)
    else:                                                               # lying on its back edge, the toe in the air
        T = lambda q: translate(rotate(q, -90, origin=(0, 0)), x + 27.4, FL - 1.2)
        for a, col, e in zip((g, s, rim), (RED, INK, WHITE), (INK, None, INK)): solid(T(a), col, e, .5)
        o.append(f'<g transform="translate({x + 27.4} {FL - 1.2}) rotate(-90)">{light(c, WHITE)}</g>')
# ---------- the hall: skirting board, floor, a row of pairs
o.append(f'<rect x="0" y="{FL - 17}" width="{W}" height="17" fill="{mix(.80)}"/>'); o.append(line([(0, FL - 17), (W, FL - 17)], .6, INK)); o.append(line([(0, FL - 14.4), (W, FL - 14.4)], .3, INK))
o.append(f'<rect x="0" y="{FL - 2.4}" width="{W}" height="{H - FL + 2.4}" fill="{mix(.70)}"/>'); o.append(line([(0, FL - 2.4), (W, FL - 2.4)], .6, INK))
for f, x, dx, s0, ft in ((girl, 14, 9, 0, 40), (mother, 77, 11, 0, 51), (father, 149, 11, 0, 76), (grandpa, 251.5, 9, 0, 60)):
    shadow(x + dx / 2, s0, ft + dx); f(x + dx, False); f(x, True)
shadow(340, 0, 26); boy(342, True); boy(336, True)
open(f'{OUT}/n15-boots.svg', 'w').write(svg(W, H, o)); print(os.path.getsize(f'{OUT}/n15-boots.svg'))

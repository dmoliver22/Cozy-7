"""Pages 4 and 5: the hand from the train and the hand with the bread. One picture, 664 x 214 mm, cut at the fold.
python3 -P art/m04_reach.py images"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engrave import *
from shapely.geometry import Point, Polygon, LineString, box
from shapely.ops import unary_union
OUT = sys.argv[1]; W, H = 664.0, 214.0; rnd = random.Random(5)
def bez(p, n=26):
    out = []
    for i in range(n + 1):
        t = i / n; q = list(p)
        while len(q) > 1: q = [((1 - t) * a[0] + t * b[0], (1 - t) * a[1] + t * b[1]) for a, b in zip(q, q[1:])]
        out.append(q[0])
    return out
def limb(pts, r):                                                       # a limb: circles of changing size along a line
    n = len(pts); rr = [r[0] + (r[-1] - r[0]) * i / (n - 1) if len(r) == 2 else interp(r, i / (n - 1)) for i in range(n)]
    parts = [Point(p).buffer(q, 24) for p, q in zip(pts, rr)]
    return unary_union([parts[i].union(parts[i + 1]).convex_hull for i in range(n - 1)]), list(zip(pts, rr))
def interp(r, t): 
    k = t * (len(r) - 1); i = min(len(r) - 2, int(k)); return r[i] + (r[i + 1] - r[i]) * (k - i)
def poly(g): return max(g.geoms, key=lambda a: a.area) if g.geom_type != 'Polygon' else g
def pathd(g): return ''.join(d(list(r.coords)) for a in (g.geoms if hasattr(g, 'geoms') else [g]) for r in [a.exterior, *a.interiors])
o = []
def solid(g, fill=INK, halo=None, w=2.2): o.append(f'<path d="{pathd(g)}" fill="{fill}" fill-rule="evenodd"' + (f' stroke="{halo}" stroke-width="{w}" stroke-linejoin="round" paint-order="stroke"' if halo else '') + '/>')
def hatch(spine, side=-1, lo=-.86, hi=.30, n=9, peak=1.5, t0=.04, t1=.97, clip=None, rough=.18, least=.12):
    """Cream lines that follow a limb, on its lit side (side -1: left of its direction)."""
    cuts = []
    for k in range(n):
        v = lo + (hi - lo) * k / max(1, n - 1); q, w = [], []
        for i in range(len(spine)):
            (x, y), r = spine[i]; a, b = spine[max(0, i - 1)][0], spine[min(len(spine) - 1, i + 1)][0]; dx, dy = b[0] - a[0], b[1] - a[1]; m = math.hypot(dx, dy) or 1; t = i / (len(spine) - 1)
            px, py = x - dy / m * r * v * -side, y + dx / m * r * v * -side; q.append((px, py))
            ww = peak * math.sin(math.pi * min(1, max(0, (k + .8) / (n + .6)))) ** .7 * min(1, max(0, (t - t0) / .12)) * min(1, max(0, (t1 - t) / .10)) * (1 + rough * math.sin(i * .9 + k * 2.1) * math.sin(i * .37 + k))
            if clip is not None and not clip.contains(Point(px, py)): ww = 0
            w.append(ww)
        cuts.append(swell(q, w, least))
    return cuts
# ---------- the train: its side runs across both pages, and it is moving
o.append(f'<rect width="{W}" height="{H}" fill="{RED}"/>')
o.append(f'<rect width="{W}" height="58" fill="{INK}"/>')
for x0 in (-60, 250, 560):                                              # three wagons: ribs, a sill, a coupling
    o.append(f'<rect x="{x0+288}" y="0" width="22" height="46" fill="{RED}"/><rect x="{x0+286}" y="36" width="26" height="6" fill="{INK}"/>')
    for i in range(1, 14): o.append(light([swell([(x0 + i * 20.4 + .3 * math.sin(j), -2 + j * 4.4) for j in range(12)], [1.0 + .35 * math.sin(j * 1.3 + i) for j in range(12)], .1)]))
    o.append(light([swell([(x0 + 3 + j * 6.7, 49 + .25 * math.sin(j)) for j in range(43)], [1.5 + .5 * math.sin(j * .8) for j in range(43)], .1)]))
for i in range(46):                                                     # the wind of it
    y = 62 + 26 * rnd.random() ** 1.6; x = rnd.uniform(-60, 640); L = rnd.uniform(60, 220); m = 30
    o.append(light([swell([(x + L * j / m, y + .3 * math.sin(j * .5)) for j in range(m + 1)], [.9 * math.sin(math.pi * j / m) * (1 - (y - 62) / 40) for j in range(m + 1)], .08)], INK))
# ---------- the hand from the train: down from the upper left, open, palm down, seen from the thumb's side
arm, s_arm = limb(bez([(96, -10), (136, 44), (184, 84), (224, 104)]), [26, 23.5, 19.5, 14.6, 13.8])
sleeve = Polygon([(30, -40), (170, -40), (176, -6), (186, 26), (181, 40), (158, 66), (134, 82), (119, 78), (92, 52), (58, 12)]).buffer(7).buffer(-4)
back = Polygon(bez([(214, 91), (230, 84), (250, 84), (266, 92)], 14) + bez([(266, 92), (278, 101), (278, 114), (268, 124)], 14) + bez([(268, 124), (258, 134), (246, 136), (236, 132)], 14) + bez([(236, 132), (222, 128), (212, 122), (210, 114)], 14)).buffer(2.4).buffer(-1)
F = [([(262, 93), (279, 92), (296, 95), (311, 105)], [8.2, 7.5, 7.3, 6.2, 5.6, 4.1]),                       # little finger's side is far; the four fingers fan
     ([(268, 102), (288, 103), (305, 110), (319, 124)], [8.4, 7.7, 7.6, 6.5, 5.9, 4.3]),
     ([(268, 112), (287, 117), (302, 127), (313, 142)], [8.4, 7.6, 7.5, 6.4, 5.8, 4.2]),
     ([(262, 121), (277, 129), (289, 140), (296, 155)], [7.8, 7.0, 6.8, 5.8, 5.2, 3.9]),
     ([(224, 118), (231, 136), (245, 150), (262, 156)], [9.6, 9.4, 7.6, 7.4, 6.4, 4.8])]                      # thumb
fs = [limb(bez(p), r) for p, r in F]
hand = unary_union([arm, back] + [f[0] for f in fs]).buffer(2.4).buffer(-4.4).buffer(2.0)
solid(hand)
cu = hatch(s_arm, 1, -.86, -.12, 8, 1.35, .52, .985, hand.buffer(-1.0))
for f, (n, pk) in zip(fs, ((4, 1.15), (4, 1.15), (4, 1.1), (4, 1.0), (5, 1.3))): cu += hatch(f[1], 1, -.70, -.08, n, pk, .10, .80, hand.buffer(-1), .3)
for (x0, y0, x1, y1, x2, y2), w in zip(((222, 97, 244, 92, 262, 96), (220, 102, 244, 99, 266, 104), (219, 108, 242, 107, 265, 113), (220, 114, 240, 116, 258, 122)), (1.5, 1.7, 1.6, 1.2)):   # tendons on the back of the hand
    for q in (-1.5, 0, 1.5): cu.append(swell(bez([(x0, y0 + q), (x1, y1 + q), (x2, y2 + q * .5)], 24), [w * (1 - abs(q) * .3) * math.sin(math.pi * (i + .5) / 25) ** 1.2 * (1 + .25 * math.sin(i * 1.3 + q)) for i in range(25)], .08))
o.append(light(cu))
for f, k in zip(fs, (.50, .50, .50, .52)):                                 # knuckle creases
    sp = f[1]; i = int(k * (len(sp) - 1)); (x, y), r = sp[i]; (a1, b1), _ = sp[i - 1]; (a2, b2), _ = sp[i + 1]; m = math.hypot(a2 - a1, b2 - b1); ux, uy = (a2 - a1) / m, (b2 - b1) / m
    for e in (-1.6, 1.0): o.append(light([swell([(x + ux * (e - .9 * math.cos(v * 1.4)) - uy * v * r * .62, y + uy * (e - .9 * math.cos(v * 1.4)) + ux * v * r * .62) for v in [j / 6 - 1 for j in range(13)]], [.95 * math.cos(math.pi * v / 2.1) for v in [j / 6 - 1 for j in range(13)]], .06)], INK))
def nail(sp, l, w, off=.12):
    (x, y), r = sp[-1]; (a, b), _ = sp[-4]; m = math.hypot(x - a, y - b); ux, uy = (x - a) / m, (y - b) / m; cx, cy = x + ux * .4 + uy * r * off, y + uy * .4 - ux * r * off
    o.append(shape([(cx + ux * l * math.cos(t) - uy * w * math.sin(t), cy + uy * l * math.cos(t) + ux * w * math.sin(t)) for t in [i * math.pi / 14 for i in range(28)]], CREAM, INK, .5))
for f in fs: nail(f[1], 3.3, 2.2)
# the sleeve: cloth, so few and broad folds, and a cuff
solid(sleeve, CREAM, INK, 2.4)
o.append(f'<clipPath id="k"><path d="{pathd(sleeve.buffer(-1.2))}"/></clipPath><g clip-path="url(#k)">')
for p, w in (([(168, -40), (166, 0), (172, 24), (160, 44)], 9), ([(150, -40), (140, -6), (142, 14), (128, 36)], 5.5), ([(120, -40), (108, -14), (104, 10), (84, 26)], 6.5), ([(92, -40), (84, -18), (74, -4), (56, 2)], 5), ([(134, 6), (128, 28), (116, 46), (98, 54)], 4)):
    o.append(light([swell(bez(p, 30), [w * math.sin(math.pi * (i + .4) / 31) ** 1.3 for i in range(31)], .1)], INK))
o.append('</g>')
cuff = Polygon(bez([(190, 27), (184, 48), (162, 74), (134, 88)], 20) + bez([(123, 78), (150, 66), (172, 42), (177, 18)], 20)).buffer(1.4)
solid(cuff, INK, CREAM, 1.4)
# ---------- the bag of bread, and the hand under it
def loaf(x, y, a, b, an):                                               # a bolillo: pointed ends, one cut along the top
    c, s = math.cos(an), math.sin(an); f = lambda u, v: (x + u * c - v * s, y + u * s + v * c)
    out = [f(a * math.cos(t) * (1 + .10 * abs(math.cos(t)) ** 9), b * math.sin(t) * (1 - .15 * abs(math.cos(t)) ** 5)) for t in [i * math.pi / 40 for i in range(80)]]
    q = [shape(out, CREAM, INK, 1.3), light([swell([f(a * (-.66 + 1.32 * i / 20), b * (-.34 + .20 * math.sin(math.pi * i / 20))) for i in range(21)], [2.3 * math.sin(math.pi * (i + .6) / 21.2) for i in range(21)], .1)], INK)]
    q.append(light([swell([f(a * (-.8 + 1.6 * i / 20), b * (.42 + k * .17 + .08 * math.cos(math.pi * (i / 20 - .5)) * 2)) for i in range(21)], [(1.0 - .2 * k) * math.sin(math.pi * (i + .6) / 21.2) for i in range(21)], .08) for k in range(3)], INK)); return q
bx, by = 384.0, 122.0
bag = Polygon(bez([(bx - 7, by - 46), (bx - 20, by - 34), (bx - 47, by - 22), (bx - 45, by + 12)], 20) + bez([(bx - 45, by + 12), (bx - 43, by + 44), (bx - 4, by + 50), (bx + 14, by + 46)], 20) + bez([(bx + 14, by + 46), (bx + 48, by + 40), (bx + 52, by - 2), (bx + 38, by - 20)], 20) + bez([(bx + 38, by - 20), (bx + 26, by - 34), (bx + 14, by - 36), (bx + 8, by - 46)], 20))
ear1 = Polygon(bez([(bx - 5, by - 46), (bx - 14, by - 62), (bx - 30, by - 72), (bx - 34, by - 58)], 16) + bez([(bx - 34, by - 58), (bx - 26, by - 50), (bx - 14, by - 48), (bx - 4, by - 42)], 16)).buffer(0)
ear2 = Polygon(bez([(bx + 4, by - 46), (bx + 12, by - 66), (bx + 30, by - 74), (bx + 32, by - 60)], 16) + bez([(bx + 32, by - 60), (bx + 26, by - 50), (bx + 14, by - 46), (bx + 4, by - 42)], 16)).buffer(0)
back_thumb, s_bt = limb(bez([(428, 190), (440, 168), (436, 148), (424, 134)]), [11, 9, 7.4, 5.6])
arm2, s_a2 = limb(bez([(560, 250), (510, 222), (468, 204), (430, 190)]), [30, 26, 21, 16])
palm2 = Polygon([(416, 168), (440, 166), (460, 184), (462, 210), (440, 216), (416, 212)]).buffer(6).buffer(-2)
base0 = unary_union([arm2, palm2]).buffer(-4).buffer(4); base = unary_union([arm2, palm2, back_thumb]).buffer(7).buffer(-11).buffer(4); solid(base, INK, RED, 2)     # thumb, palm and wrist are one piece; the bag lies in front of the thumb
solid(bag, WHITE, INK, 3.2)
o.append(f'<clipPath id="b"><path d="{pathd(bag.buffer(-1.2))}"/></clipPath><g clip-path="url(#b)">')
for q in (loaf(bx - 17, by - 14, 27, 12.5, -.5), loaf(bx + 20, by - 11, 27, 12.5, .55), loaf(bx + 2, by + 8, 30, 13, -.06), loaf(bx - 20, by + 28, 27, 12.5, .35), loaf(bx + 22, by + 27, 27, 12.5, -.42)): o += q
o.append('</g>')
o.append(light([swell(bez(p, 20), [w * math.sin(math.pi * (i + .5) / 21) for i in range(21)], .08) for p, w in (([(bx - 4, by - 42), (bx - 14, by - 30), (bx - 34, by - 18)], 1.6), ([(bx, by - 42), (bx - 2, by - 32), (bx - 8, by - 24)], 1.3), ([(bx + 3, by - 42), (bx + 8, by - 32), (bx + 18, by - 26)], 1.3), ([(bx + 6, by - 42), (bx + 18, by - 32), (bx + 32, by - 18)], 1.6))], INK))
for e in (ear1, ear2): solid(e, WHITE, INK, 2.6)
o.append(shape([(bx - 9, by - 50), (bx + 9, by - 50), (bx + 10, by - 41), (bx - 10, by - 41)], INK))
# the lower hand: fingers over the front of the bag, the arm up from the lower right
G = [([(424, 176), (404, 166), (386, 160), (370, 158)], [8.4, 7.6, 6.8, 5.4]), ([(420, 187), (398, 178), (378, 173), (360, 172)], [8.6, 7.8, 7.0, 5.5]), ([(420, 198), (398, 191), (378, 187), (361, 186)], [8.4, 7.6, 6.7, 5.3]), ([(424, 207), (406, 203), (390, 200), (376, 199)], [7.6, 6.7, 5.8, 4.7])]
gs = [limb(bez(p), r) for p, r in G]
solid(base0)                                                            # the palm again, over the foot of the bag
for g in gs[::-1]: solid(g[0], INK, WHITE, 2.0)
solid(unary_union([base0, *[g[0].intersection(box(408, 100, 480, 240)) for g in gs]]))
cu = []
for g, pk in zip(gs, (1.25, 1.2, 1.1, .95)): cu += hatch(g[1], -1, -.76, .02, 5, pk, .10, .93, g[0].buffer(-.8))
cu += hatch(s_a2, -1, -.88, .20, 11, 1.9, .10, .97, base0.buffer(-1.2), .3)
o.append(light(cu))
for g in gs:                                                            # nails
    (x, y), r = g[1][-1]; o.append(shape([(x - r * .45 + 2.9 * math.cos(t), y - r * .18 + 2.1 * math.sin(t)) for t in [i * math.pi / 12 for i in range(24)]], CREAM, INK, .5))
# her sleeve
sl2, s_s2 = limb(bez([(590, 268), (558, 250), (534, 238), (512, 226)]), [44, 38, 33, 31]); solid(sl2, CREAM, INK, 2.2)
o.append(f'<clipPath id="s"><path d="{pathd(sl2.buffer(-1.1))}"/></clipPath><g clip-path="url(#s)">')
for i in range(40):
    for j in range(9): o.append(f'<circle cx="{486+i*7.6+(j%2)*3.8:.1f}" cy="{182+j*6.4:.1f}" r="1.25" fill="{INK}"/>')
o.append('</g>')
for name, x in (('L', 10), ('R', 332)):
    open(f'{OUT}/m04-reach-{name}.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x} 6 322 206">{"".join(o)}</svg>')
open('/tmp/claude-0/s/504754327388/scratchpad/mexico/ex/reach.svg', 'w').write(svg(W, H, o))

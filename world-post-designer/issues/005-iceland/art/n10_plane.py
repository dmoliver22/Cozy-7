"""Page 10: a cut through the ice of Bárðarbunga, spring 1951: men digging, six metres of snow, the ski-Dakota inside it. All to one scale, 15.2 mm to the metre. 312 x 236 mm.
The aeroplane is drawn from the type's published measurements (Douglas C-47: length 19.4 m, height 5.2 m). No markings are drawn.
python3 -P art/n10_plane.py images"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engrave import *
import numpy as np
from scipy.interpolate import PchipInterpolator as PI
from shapely.geometry import Point, Polygon, LineString, box
from shapely.affinity import scale as sc, rotate, translate
from shapely import transform
from shapely.ops import unary_union
OUT = sys.argv[1]; W, H = 312.0, 236.0; rnd = random.Random(1951); K = 15.2; TOP = 137.0; BED = TOP + 6 * K; o = []
def bez(p, n=22):
    out = []
    for i in range(n + 1):
        t = i / n; q = list(p)
        while len(q) > 1: q = [((1 - t) * a[0] + t * b[0], (1 - t) * a[1] + t * b[1]) for a, b in zip(q, q[1:])]
        out.append(q[0])
    return out
def pathd(g): return ''.join(d(list(r.coords)) for a in (g.geoms if hasattr(g, 'geoms') else [g]) if a.geom_type == 'Polygon' for r in [a.exterior, *a.interiors])
def solid(g, fill=INK): o.append(f'<path d="{pathd(g)}" fill="{fill}" fill-rule="evenodd"/>')
def sw(pts, w, wob=.12):
    n = len(pts); ph = rnd.random() * 9; return swell(pts, [w * math.sin(math.pi * (i + .5) / n) ** .7 * (1 + wob * math.sin(i * 1.9 + ph)) for i in range(n)], .07)
# ---------- the ground and the sky
surf = lambda x: TOP + 1.5 * math.sin(x / 41 + .6) + .8 * math.sin(x / 17 + 2)
o.append(f'<rect width="{W}" height="{H}" fill="{WHITE}"/>')
xs = [W * i / 160 for i in range(161)]
pit = Polygon([(37, 100), (40, TOP + 9), (47, TOP + 9.6), (50, TOP + 18.4), (87, TOP + 18.9), (90, TOP + 8.6), (100, TOP + 8.2), (104, 100)])
sky = Polygon([(0, 0), (W, 0)] + [(x, surf(x)) for x in xs[::-1]]); air = sky.union(pit).buffer(.6).buffer(-.6); solid(air, INK)
# ---------- a night of stars, kept away from the words
c = []
for x, y, r in ((306, 34, .4), (304, 66, .35)): o.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{CREAM}"/>')
# ---------- the snow: a winter's falls, one on another
snow = box(0, 0, W, H).difference(air)
A = math.atan2(2.5, 12.4); GX, GY = 4.3, -2.75                          # the attitude on the ground; the main skis
def T(p):                                                               # metres of the aeroplane to mm of the picture
    x, y = p[0] - GX, p[1] - GY; return (64.6 + K * (x * math.cos(A) + y * math.sin(A)), BED - 1.6 - K * (y * math.cos(A) - x * math.sin(A)))
def TT(ps): return [T(p) for p in ps]
fx = [0, .3, .8, 1.5, 1.95, 2.65, 3.4, 6, 10, 13, 16, 18, 19.3]
top = PI(fx, [-.30, .20, .44, .60, .66, 1.22, 1.36, 1.42, 1.38, 1.25, 1.02, .80, .58]); bot = PI(fx, [-.30, -.80, -1.02, -1.12, -1.16, -1.18, -1.2, -1.2, -1.12, -.80, -.28, .15, .44])
X = np.linspace(0, 19.3, 220)
fus = Polygon(TT([(x, float(top(x))) for x in X] + [(x, float(bot(x))) for x in X[::-1]])).buffer(0)
fin = Polygon(TT(bez([(13.7, 1.12), (15.2, 1.2), (15.95, 2.3)], 14) + bez([(16.75, 3.75), (17.25, 4.6), (18.1, 4.6)], 12) + bez([(18.1, 4.6), (19.1, 4.55), (19.35, 3.1)], 14) + bez([(19.35, 3.1), (19.75, 1.5), (19.25, .5)], 14) + [(15.5, .8)])).buffer(0)
def lens(x0, x1, y, t, n=20): return [(x0 + (x1 - x0) * i / n, y + t * (math.sin(math.pi * (i / n) ** .6))) for i in range(n + 1)] + [(x1 - (x1 - x0) * i / n, y - t * .55 * math.sin(math.pi * (1 - i / n) ** .6)) for i in range(n + 1)]
tail = Polygon(TT(lens(15.7, 18.7, .62, .17))).buffer(0)
wing = unary_union([Polygon(TT(lens(4.3, 8.9, -1.02, .26))), Polygon(TT(lens(5.1, 7.7, -.12, .12)))]).convex_hull
nac = Polygon(TT(bez([(2.62, -.16), (3.4, -.02), (5.0, -.22), (6.7, -.86)], 20) + bez([(6.7, -.86), (5.6, -1.5), (4.0, -1.62), (2.62, -1.52)], 20))).buffer(0)
gx, gy = T((4.25, -1.4)); kx, ky = T((GX, GY)); leg = unary_union([LineString([(gx - 3, gy), (kx, BED - 6)]).buffer(1.5), LineString([(gx + 12, gy + 2), (kx + 1, BED - 6)]).buffer(.8)])
def ski(cx, L, t): return Polygon(bez([(cx - L / 2 - 2, BED - 6.4 * t), (cx - L / 2 + 1.5, BED - .4), (cx - L / 2 + 10 * t, BED - .4)], 10) + [(cx + L / 2, BED - .4), (cx + L / 2, BED - 2.0 * t), (cx + L * .12, BED - 3.6 * t), (cx - L * .12, BED - 3.6 * t)] + bez([(cx - L / 2 + 10 * t, BED - 2.4 * t), (cx - L / 2 + 1.5, BED - 3), (cx - L / 2 - .6, BED - 7.2 * t)], 10)).buffer(0)
main = ski(kx - 2, 50, 1.0); tw = T((16.6, -.1)); tl = LineString([tw, (tw[0] + 1, BED - 2.6)]).buffer(1.1); tsk = ski(tw[0], 17, .62)
hub = T((2.42, -.85)); ax = A
def blade(ang, L):
    u = (math.cos(ang), -math.sin(ang)); n = (u[1], -u[0]); q = [(0, .5), (.18, 1.3), (.5, 1.9), (.85, 1.6), (1, .3)]
    return Polygon([(hub[0] + u[0] * a * L + n[0] * b, hub[1] + u[1] * a * L + n[1] * b) for a, b in q] + [(hub[0] + u[0] * a * L - n[0] * b * .55, hub[1] + u[1] * a * L - n[1] * b * .55) for a, b in q[::-1]]).buffer(.3)
prop = unary_union([blade(math.pi / 2 - ax, 1.75 * K), blade(-math.pi / 2 - ax - .03, .92 * K), Point(hub).buffer(2.6)])
whole = unary_union([fus, fin, tail, wing, nac, leg, main, tl, tsk, prop])
c = []; strata = [surf(0) - TOP + 7 + 8.4 * k for k in range(12)]
for k, s in enumerate(strata):
    base = lambda x: TOP + s + (1.7 - .1 * k) * math.sin(x / 41 + .6 + k * .5) + (.9) * math.sin(x / 19 + k * 1.3)
    run = LineString([(x, base(x)) for x in xs]).intersection(snow.buffer(-1.2)).difference(whole.buffer(3.2))
    for g in getattr(run, 'geoms', [run]):
        if g.length < 6: continue
        x = 0
        while x < g.length:
            L = 12 + rnd.random() * 34; a, b = x, min(g.length, x + L)
            if b - a > 5: c.append(sw([(lambda p: (p.x, p.y + .12 * math.sin(i)))(g.interpolate(a + (b - a) * i / 26)) for i in range(27)], .30 + .20 * (k % 3 == 0) + .14 * rnd.random()))
            x += L + 3 + rnd.random() * 12
o.append(light(c, INK)); c = []
for _ in range(330):
    x, y = rnd.random() * W, TOP + 4 + rnd.random() * 90; p = Point(x, y)
    if snow.buffer(-1.5).contains(p) and not whole.buffer(2.6).contains(p): o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{.13 + .16 * rnd.random():.2f}" fill="{INK}"/>')
o.append(light([sw([(x, BED + 1.4 + .5 * math.sin(x / 23)) for x in np.linspace(2, W - 2, 90)], .9)], INK))
# ---------- the aeroplane
for g in (leg, main, tl, tsk): solid(g.buffer(.9), WHITE); solid(g)
solid(fin.buffer(.9), WHITE); solid(fin); solid(fus.buffer(.9), WHITE); solid(fus); solid(fin.intersection(fus.buffer(2)), INK)
c = []
def along(f, a, b, w, n=60): c.append(sw(TT([(x, float(bot(x)) + (float(top(x)) - float(bot(x))) * f) for x in np.linspace(a, b, n)]), w))
along(.93, 3.3, 15.5, 1.5); along(.86, 3.2, 16.6, .7); along(.80, 3.4, 13, .42)
for f, w, a, b in ((.40, .4, 1.0, 18.6), (.32, .5, .8, 18.4), (.24, .62, 1.2, 18), (.16, .8, 1.4, 17), (.08, .95, 2, 15)): along(f, a, b, w)
for x in (3.6, 5.2, 7.0, 8.9, 10.8, 12.0, 14.4, 15.6, 16.8, 18.0): c.append(sw(TT([(x, float(bot(x)) + (float(top(x)) - float(bot(x))) * (.04 + .92 * i / 14)) for i in range(15)]), .42))
c.append(sw(TT(bez([(.22, -.05), (.7, .3), (1.7, .5)], 14)), 1.0)); c.append(sw(TT(bez([(.2, -.5), (.9, -.75), (2.2, -.85)], 14)), .6))
for a, b in (((16.7, 2.0), (17.9, 4.1)), ((16.9, 1.6), (18.3, 4.0)), ((16.4, 1.7), (17.35, 3.6)), ((15.4, 1.35), (16.5, 2.5))): c.append(sw(TT([(a[0] + (b[0] - a[0]) * i / 16, a[1] + (b[1] - a[1]) * i / 16) for i in range(17)]), .55))
hinge = TT(bez([(17.75, .9), (17.95, 2.6), (18.05, 4.45)], 16)); c.append(sw(hinge, 1.1))
for y in (1.5, 2.1, 2.7, 3.3, 3.8): c.append(sw(TT([(18.15 + (19.1 - .28 * max(0, y - 2.9) - 18.15) * i / 10, y) for i in range(11)]), .5))
o.append(light(c, WHITE))
def pane(ps): solid(Polygon(TT(ps)).buffer(.35), WHITE)
pane([(2.02, .55), (2.58, 1.1), (2.62, .55)]); pane([(2.74, .55), (2.74, 1.14), (3.22, 1.18), (3.22, .55)])
for i in range(7): x = 5.0 + i * .97; pane([(x, .32), (x, .78), (x + .46, .78), (x + .46, .32)])
dr = Polygon(TT([(12.35, -.62), (12.35, .95), (14.05, .86), (14.05, -.36)])); solid(dr.buffer(.5).difference(dr.buffer(-.15)), WHITE); solid(Polygon(TT([(13.18, -.50), (13.18, .92), (13.22, .92), (13.22, -.48)])).buffer(.15), WHITE); pane([(12.65, .34), (12.65, .74), (12.95, .73), (12.95, .33)]); pane([(13.5, .32), (13.5, .70), (13.8, .69), (13.8, .31)])
solid(tail.buffer(.9), WHITE); solid(tail); solid(wing.buffer(.9), WHITE); solid(wing); c = [sw(TT([(5.0 + .1 * k + (8.6 - .28 * k - 5.0) * i / 24, -.95 + .19 * k + .10 * math.sin(math.pi * i / 24)) for i in range(25)]), .55) for k in range(5)]; c.append(sw(TT([(15.9 + 2.5 * i / 12, .68) for i in range(13)]), .7)); o.append(light(c, WHITE))
solid(nac.buffer(.9), WHITE); solid(nac); c = [sw(TT(bez([(2.8, -.4 + e), (4.2, -.3 + e * .9), (6.2, -.86 + e * .15)], 18)), w) for e, w in ((.13, 1.1), (-.12, .6), (-.36, .5), (-.6, .5), (-.84, .7), (-1.0, .9))]
for x, a, b in ((3.35, -.10, -1.56), (3.5, -.10, -1.57), (4.5, -.2, -1.55)): c.append(sw(TT([(x, a + (b - a) * i / 12) for i in range(13)]), .7))
o.append(light(c, WHITE)); solid(prop.buffer(.7), WHITE); solid(prop); solid(Point(hub).buffer(1.1), WHITE)
o.append(light([sw([(kx - 20 + 38 * i / 20, BED - 1.7) for i in range(21)], .6)], WHITE))
# ---------- the men, 1.75 m tall
def man(x, y, pose, flip=1, blob=None):
    m = lambda q: (x + flip * q[0] * K, y - q[1] * K); L = lambda ps, r: LineString([m(p) for p in ps]).buffer(r * K, 8)
    P = {'dig': dict(legs=[[(-.02, .9), (-.22, .5), (-.36, .02)], [(.02, .9), (.36, .52), (.24, .02)]], tor=[(0, .92), (.16, 1.18), (.42, 1.30)], head=(.63, 1.44), arms=[[(.42, 1.26), (.62, .98), (.86, .74)], [(.36, 1.24), (.40, .92), (.52, .98)]], sh=[(.40, 1.06), (1.22, .36)], bl=(1.22, .36, 1.52, .10)),
         'throw': dict(legs=[[(0, .92), (-.16, .48), (-.34, .02)], [(0, .92), (.24, .5), (.30, .02)]], tor=[(0, .94), (-.02, 1.2), (.04, 1.42)], head=(.12, 1.65), arms=[[(.04, 1.36), (.36, 1.24), (.62, 1.42)], [(.0, 1.34), (.10, 1.04), (.30, 1.18)]], sh=[(.12, 1.06), (1.02, 1.72)], bl=(1.02, 1.72, 1.32, 1.92)),
         'rest': dict(legs=[[(0, .92), (-.08, .48), (-.14, .02)], [(0, .92), (.12, .48), (.14, .02)]], tor=[(0, .94), (-.02, 1.2), (0, 1.43)], head=(.06, 1.66), arms=[[(0, 1.38), (.22, 1.14), (.44, 1.14)], [(0, 1.36), (.10, 1.10), (.42, 1.10)]], sh=[(.46, 1.16), (.46, .34)], bl=(.46, .36, .46, .02)),
         'point': dict(legs=[[(0, .92), (-.08, .48), (-.14, .02)], [(0, .92), (.12, .48), (.16, .02)]], tor=[(0, .94), (0, 1.2), (.04, 1.43)], head=(.12, 1.65), arms=[[(.04, 1.38), (.34, 1.22), (.62, 1.02)], [(0, 1.36), (-.10, 1.08), (.02, .94)]], sh=None)}[pose]
    legs = unary_union([L(l, .095) for l in P['legs']] + [L([l[-1], (l[-1][0] + .13, .03)], .062) for l in P['legs']])
    tor = unary_union([L(P['tor'], .185), L([(P['tor'][0][0], .80), P['tor'][0]], .195)]); hd = Point(m(P['head'])).buffer(.148 * K, 16); far, near = L(P['arms'][1], .068), L(P['arms'][0], .072)
    if P['sh']:
        s = L(P['sh'], .024); a, b, e, f = P['bl']; dx, dy = e - a, f - b; q = math.hypot(dx, dy); n = (-dy / q * .13, dx / q * .13); bl = Polygon([m(p) for p in ((a + n[0], b + n[1]), (e + n[0] * .92, f + n[1] * .92), (e - n[0] * .92, f - n[1] * .92), (a - n[0], b - n[1]))]).buffer(.4)
    hx, hy = P['head']; lean = math.atan2(P['tor'][-1][0] - P['tor'][0][0], P['tor'][-1][1] - P['tor'][0][1]); up = lambda a, b: m((hx + a * math.cos(lean * .6) + b * math.sin(lean * .6), hy - a * math.sin(lean * .6) + b * math.cos(lean * .6)))
    solid(far, CREAM)
    if P['sh']: solid(s.buffer(.5), INK); solid(s, CREAM); solid(bl.buffer(.5), INK); solid(bl, RED)
    solid(legs, CREAM); solid(tor.buffer(.55), INK); solid(tor, CREAM); cap = Point(up(0, .185)).buffer(.052 * K, 10); solid(cap.buffer(.4), INK); solid(cap, CREAM); solid(hd.buffer(.45), INK); solid(hd, CREAM); solid(near.buffer(.5), INK); solid(near, CREAM)
    o.append(light([sw([up(-.17 + .34 * i / 8, .035) for i in range(9)], .95), sw([up(-.12 + .25 * i / 8, .085) for i in range(9)], .35), sw([up(-.15 + .3 * i / 8, -.125 + .02 * math.sin(i)) for i in range(9)], .75)], INK))
    a, b = P['tor'][0], P['tor'][1]; q = (b[0] - a[0], b[1] - a[1]); o.append(light([sw([m((a[0] - .24 + .48 * i / 10, a[1] + .10 - (.24 - .48 * i / 10) * -q[0] * .9)) for i in range(11)], .7)] + [sw([m((l[-1][0] * .65 + l[1][0] * .35 - .12 + .24 * i / 6, l[-1][1] * .65 + l[1][1] * .35)) for i in range(7)], .6) for l in P['legs']], INK))
    if blob: o.append(''.join(f'<circle cx="{m((bx, by))[0]:.2f}" cy="{m((bx, by))[1]:.2f}" r="{r}" fill="{WHITE}"/>' for bx, by, r in blob))
man(18, surf(18), 'rest'); man(57, TOP + 18.4, 'dig'); man(112, surf(112), 'throw', 1, [(1.42, 2.02, 1.7), (1.56, 2.12, 1.2), (1.50, 1.90, .9), (1.70, 2.02, .8), (1.78, 2.2, .55), (1.88, 1.94, .5)]); man(158, surf(158), 'dig', -1); man(190, surf(190), 'dig'); man(238, surf(238), 'rest', -1); man(272, surf(272), 'dig', -1); man(294, surf(292), 'point', -1)
def heap(x, w, h): solid(Polygon([(x - w / 2, surf(x - w / 2) + .7)] + [(x - w / 2 + w * i / 20, surf(x) + .4 - h * math.sin(math.pi * i / 20) ** .8 * (1 + .09 * math.sin(i * 2.2))) for i in range(1, 20)] + [(x + w / 2, surf(x + w / 2) + .7)]), WHITE)
heap(146, 26, 7); heap(213, 22, 6); heap(28.5, 13, 4)
o.append(light([sw([(136 + 18 * i / 12, surf(146) - 1.2 - 1.6 * math.sin(math.pi * i / 12)) for i in range(13)], .5), sw([(205 + 16 * i / 12, surf(213) - 1 - 1.4 * math.sin(math.pi * i / 12)) for i in range(13)], .5)], INK))
o.append(light([sw([(4.2, surf(4) + 1.5 + (BED - surf(4) - 3) * i / 30) for i in range(31)], .9, .02)] + [sw([(.8 + 6.8 * i / 8, yy) for i in range(9)], 1.0) for yy in (surf(4) + 1.6, BED - 1.2)], INK))   # the measure: six metres, surface to skis
open(f'{OUT}/n10-plane.svg', 'w').write(svg('%g' % W, '%g' % H, o)); print(len(''.join(o)) // 1024, 'KB', 'bed', BED, 'whole', [round(v, 1) for v in whole.bounds])

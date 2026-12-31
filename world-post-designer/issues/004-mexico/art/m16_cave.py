"""Page 16: the sea and three ships, seen from inside a cave. Our own drawing, no source picture.
python3 -P art/m16_cave.py images/m16-cave.svg"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shapely.geometry import Polygon, Point, box, LineString
from shapely.ops import unary_union
from shapely.affinity import scale, translate
from engrave import *
random.seed(1627); W, H = 312, 236; HZ = 150
def pd(g): return ''.join('M' + 'L'.join('%.2f %.2f' % c for c in r.coords) + 'Z' for p in getattr(g, 'geoms', [g]) if p.geom_type == 'Polygon' for r in [p.exterior, *p.interiors])
# the mouth: a broken edge of straight facets
ang = [2 * math.pi * i / 54 for i in range(54)]; ph = [random.uniform(0, 6.28) for _ in range(5)]
def rad(a):
    c, s = math.cos(a), math.sin(a); base = 1 / ((abs(c) / 143) ** 3.2 + (abs(s) / (84 if s < 0 else 88)) ** 3.2) ** (1 / 3.2)
    return base * (1 + .025 * math.sin(5 * a + ph[0]) + .02 * math.sin(9 * a + ph[1]))
M = []
for i, a in enumerate(ang): r = rad(a) + random.uniform(-3.4, 3.4) * (1.5 if math.sin(a) < 0 else 1); M.append((156 + r * math.cos(a), 98 + r * math.sin(a)))
mouth = Polygon(M).buffer(0); o = [f'<path d="M0 0H{W}V{H}H0Z" fill="{INK}"/>', f'<path d="{pd(mouth)}" fill="{CREAM}"/>']
sea = []
for k in range(15):                                                       # the sea: broken strokes, wider and heavier as it comes near
    y = HZ + 1.2 + k * 1.15 + k * k * .13; x = random.uniform(0, 16)
    while x < W:
        l = random.uniform(8, 20) + k * 2.2; p = [(x + l * i / 14, y + (.12 + k * .055) * math.sin(i * .9 + k)) for i in range(15)]; g = LineString(p)
        if mouth.buffer(-1).contains(g): sea.append(swell(p, [(.32 + k * .085) * math.sin(math.pi * (i + .3) / 14.6) for i in range(15)]))
        x += l + random.uniform(1.5, 7) + k * .8
o.append(light(sea, INK)); hz = LineString([(0, HZ), (W, HZ)]).intersection(mouth); o.append(line(list(hz.coords), .5))
def ship(x, s, flip=1):
    hull = Polygon([(-17, -4.6), (-14.6, -4.4), (-14, -2.9), (9, -2.6), (11, -5.6), (17.5, -6.4), (15.6, 1.2), (-12.4, 1.2)]); masts = [LineString([(m, -2), (m, -h)]).buffer(.34) for m, h in ((-8.6, 21), (1, 26), (10.6, 18))]
    def sail(m, y0, y1, w0, w1): return Polygon([(m - w0, y0), (m + w0, y0)] + [(m + w1 + 1.5 * math.sin(math.pi * t / 6), y0 + (y1 - y0) * t / 6) for t in range(1, 7)] + [(m - w1 + 1.5 * math.sin(math.pi * t / 6), y0 + (y1 - y0) * t / 6) for t in range(6, 0, -1)])
    sl = [sail(-8.6, -19.6, -13.4, 2.6, 4), sail(-8.6, -12.6, -5.4, 4.2, 4.8), sail(1, -24.4, -16.4, 3, 4.6), sail(1, -15.6, -5.2, 4.8, 5.6), Polygon([(5.6, -7.6), (16.4, -19.4), (15.2, -7.2)])]
    bow = LineString([(-16, -4), (-24, -8.4)]).buffer(.32); g = unary_union([hull, bow, *masts, *sl]); g = scale(g, s * flip, s, origin=(0, 0)); return f'<path d="{pd(translate(g, x, HZ - .8 * s))}" fill="{INK}"/>'
o += [ship(152, .62), ship(196, .86), ship(110, .5)]
# light on the rock: strokes that follow the edge, weaker with every step into the dark
rock = box(0, 0, W, H).difference(mouth); ls = []
for k in range(1, 9):
    ring = mouth.buffer(k * k * .32 + k * 1.5, join_style=1).simplify(.5).exterior; D = random.uniform(0, 20)
    while D < ring.length:
        l = random.uniform(9, 34) * (1 - k * .05); n = max(6, int(l / 1.4)); p = [ring.interpolate((D + l * i / n) % ring.length) for i in range(n + 1)]; q = p[n // 2]
        up = .55 + .45 * (q.y < 100); m = max(0, (1.15 - k * .125)) * up * random.uniform(.55, 1.1)
        if all(1 < c.x < W - 1 and 1 < c.y < H - 1 for c in p) and q.y < 189 and random.random() > k * .065: ls.append(swell([(c.x, c.y) for c in p], [m * math.sin(math.pi * (i + .3) / (n + .6)) for i in range(n + 1)], .12))
        D += l + random.uniform(1.5, 6) + k * 1.4
o.append(light(ls, CREAM)); open(sys.argv[1], 'w').write(svg(W, H, o))

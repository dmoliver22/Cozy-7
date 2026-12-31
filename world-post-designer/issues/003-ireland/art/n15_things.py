"""Page 15: the six things in the cases, 46 x 46 mm each.   python3 -P art/n15_things.py images   -> n15-hive, chip, nail, brooch, pile, balls .svg"""
import sys, math, random
from shapely.geometry import Polygon, LineString, Point, box
from shapely.ops import unary_union
from shapely import affinity
INK, RED, CREAM, WHITE = '#141211', '#B5121B', '#faf4e6', '#ffffff'; R = random.Random(51); out = []
def d_(g):
    gs = [g] if g.geom_type == 'Polygon' else [p for p in getattr(g, 'geoms', []) if p.geom_type == 'Polygon']
    return ''.join('M' + 'L'.join(f'{x:.2f} {y:.2f}' for x, y in r.coords[:-1]) + 'Z' for p in gs for r in [p.exterior, *p.interiors])
def add(g, f):
    if not g.is_empty: out.append(f'<path d="{d_(g)}" fill="{f}" fill-rule="evenodd"/>')
def cr(P, n=22):
    P = [P[0], *P, P[-1]]; o = []
    for i in range(1, len(P) - 2):
        a, b, c, e = P[i-1:i+3]
        for k in range(n + 1):
            t = k/n; o.append(tuple(.5*((2*b[j]) + (-a[j]+c[j])*t + (2*a[j]-5*b[j]+4*c[j]-e[j])*t*t + (-a[j]+3*b[j]-3*c[j]+e[j])*t**3) for j in (0, 1)))
    return o
def save(n):
    open(f'{sys.argv[1]}/n15-{n}.svg', 'w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 46 46" width="46mm" height="46mm">' + ''.join(out) + '</svg>'); out.clear()
L = lambda P, w: LineString(cr(P)).buffer(w)
# a straw hive on its bench
body = Polygon(cr([(6, 40), (6.4, 30), (9, 19), (14.5, 9.5), (23, 5), (31.5, 9.5), (37, 19), (39.6, 30), (40, 40)])); add(body, INK)
for i in range(9):
    y = 38.4 - i*3.75; hw = 17 * math.sqrt(max(0, 1 - ((40 - y)/36.4)**2.5)); 
    if hw > 1.5: add(LineString([(23 - hw + .7 + 2*(hw - .7)*k/40, y + 1.1*math.sin(math.pi*k/40)) for k in range(41)]).buffer(.42), WHITE)
for i in range(8):
    y = 36.6 - i*3.75; hw = 16.2 * math.sqrt(max(0, 1 - ((40 - y)/36.4)**2.5))
    for k in range(int(hw/1.5)*2 + 1):
        x = 23 - hw + 1.2 + k*1.5 + (.75 if i % 2 else 0)
        if x < 23 + hw - 1: add(LineString([(x, y - .75), (x + .7, y + 1.15)]).buffer(.16), WHITE)
add(Polygon(cr([(19.2, 40.2), (19.3, 36), (23, 33.2), (26.7, 36), (26.8, 40.2)])), WHITE); add(Polygon(cr([(20.1, 40.2), (20.2, 36.4), (23, 34.2), (25.8, 36.4), (25.9, 40.2)])), RED)
add(box(2, 40, 44, 43), INK); add(box(6, 43, 9, 46), INK); add(box(37, 43, 40, 46), INK); save('hive')
# an axe in a block, and the chip on its way
add(Polygon([(1, 33), (30, 31), (45, 33.5), (45, 46), (1, 46)]), INK)
for x0, y0, x1, y1 in ((3, 37, 26, 35.4), (5, 41, 40, 38.6), (20, 43.6, 44, 42)): add(LineString([(x0, y0), (x1, y1)]).buffer(.32), WHITE)
han = Polygon([(12, 11.2), (45.4, 5.6), (46, 9.2), (12.6, 15.4)]).buffer(.4); add(han, INK)
head = Polygon(cr([(8.2, 6.6), (18.6, 5.6), (19.4, 15.6), (22.2, 24.0), (26.6, 32.4)], 14) + cr([(26.6, 32.4), (15, 35.2), (3.0, 33.2)], 14) + cr([(3.0, 33.2), (6.6, 24.6), (8.4, 16.4), (8.2, 6.6)], 14)).buffer(.2); add(head.buffer(.9), WHITE); add(head, INK); add(L([(5.6, 30.4), (14.6, 32.0), (23.6, 30.0)], .42), WHITE); add(Polygon([(11.2, 9.4), (16.0, 8.8), (16.4, 15.0), (11.6, 15.8)]).buffer(.2), WHITE); add(Polygon([(12.1, 10.3), (15.2, 9.9), (15.5, 14.2), (12.4, 14.8)]).buffer(.2), INK)
add(affinity.translate(affinity.rotate(Polygon([(0, 0), (4.6, -2.4), (10.4, -.8), (7.4, 2.1), (2.8, 2.8)]).buffer(.3), -28, origin=(4, 0)), 32.0, 17.6), RED)
for a, b in (((29.4, 28.2), (31.6, 24.6)), ((32.8, 29.0), (36.0, 25.4)), ((27.0, 26.0), (28.0, 22.2))): add(LineString([a, b]).buffer(.32), INK)
save('chip')
# a finger on a string, and its nail on the way down
for i, x in enumerate((8, 15, 22, 29, 36)): add(box(x - .34, 0, x + .34, 46), INK) if x != 22 else add(L([(22, 0), (20.6, 12), (18.2, 20.5), (20.6, 30), (22, 46)], .42), INK)
f = Polygon(cr([(46.5, 10.5), (36, 12.2), (25.5, 14.6), (19.4, 17.4), (18.0, 20.6), (20.0, 23.8), (26.5, 24.6), (36, 24.4), (46.5, 26)])).intersection(box(0, 0, 46, 46)); add(f.buffer(1.0), WHITE); add(f.intersection(box(0, 0, 46, 46)), INK)
add(L([(20.4, 17.6), (22.4, 20.4), (21.6, 23.2)], .38), WHITE); add(L([(35.6, 13.4), (36.6, 17), (36.0, 20.6)], .3), WHITE); add(L([(33.6, 13.8), (34.4, 17), (34.0, 20)], .3), WHITE)
n = Polygon(cr([(0, 0), (3.6, -1.9), (7.4, -.9), (8.4, 1.4), (7.4, 3.6), (3.6, 4.1), (0, 2.6), (0, 0)])); n = affinity.translate(affinity.rotate(affinity.scale(n, 1.15, 1.15, origin=(0, 0)), 24, origin=(0, 0)), 7.2, 33); add(n.buffer(.9), WHITE); add(n, RED); add(L([(9.8, 36.0), (13, 37.8), (15.2, 39.4)], .35), WHITE); save('nail')
# a ring brooch with its long pin
C = Point(22, 24); ring = C.buffer(16.5, 60).difference(C.buffer(10.6, 60)); gap = Polygon([(22, 24), (30, 50), (14, 50)]); ring = ring.difference(gap); term = [Point(22 + 13.6*math.sin(s*.40), 24 + 13.6*math.cos(.40)).buffer(4.7, 30) for s in (-1, 1)]; br = unary_union([ring, *term]); add(br, INK)
for k in range(46):
    a = math.pi/2 + .62 + (2*math.pi - 1.24)*k/45; x, y = 22 + 13.6*math.cos(a), 24 + 13.6*math.sin(a); s = 1 if k % 2 else -1; add(affinity.translate(affinity.rotate(affinity.scale(Point(0, 0).buffer(1, 10), .42, 1.75), math.degrees(a) + 90 + 32*s, origin=(0, 0)), x, y), WHITE)
for t in term: add(t.buffer(-1.0), WHITE); add(t.buffer(-1.7), RED); add(Point(t.centroid.x, t.centroid.y).buffer(1.0), WHITE)
pin = Polygon([(35.6, -.4), (39.6, 2.4), (6.6, 45.6), (5.6, 45.2)]).buffer(.3); add(pin.buffer(.9), WHITE); add(pin, INK); knob = Point(36.8, 3.4).buffer(3.6); add(knob.buffer(.8), WHITE); add(knob, INK); add(knob.buffer(-1.5), RED); save('brooch')
# what the dog left
for i in range(15): x = 2 + i*3.05; add(L([(x, 45.6), (x + R.uniform(-.6, .6), 42), (x + R.uniform(-1.8, 1.8), 45.6 - R.uniform(5, 9.5))], .42), INK)
tiers = [Polygon(cr([(6.5, 40), (8, 34.6), (14, 32.2), (24, 31.6), (34, 32.8), (39.4, 36), (39, 41.6), (30, 44), (16, 44), (8.4, 42.8), (6.5, 40)])), Polygon(cr([(11, 32), (12.4, 26.8), (18, 24.4), (28, 24.6), (34, 27.8), (33.8, 32.6), (26, 34.4), (16, 34.2), (11, 32)])), Polygon(cr([(16.4, 24.8), (18, 19.4), (22, 15.6), (25.6, 9.6), (25.0, 5.2), (29.6, 10.4), (29.8, 17), (31, 22.4), (28.4, 26), (21, 26.6), (16.4, 24.8)]))]
for t in tiers: add(t.buffer(.9), WHITE); add(t, INK)
for P in ([(11, 37.6), (18, 35.4), (26, 35.2)], [(15.4, 29.4), (20, 27.6), (26, 27.6)], [(20, 21.8), (23, 18.2), (26.4, 13.6)]): add(L(P, .6), WHITE)
for x, y, h in ((7.5, 24, 13), (12.0, 16, 11), (37.4, 21, 14)): add(L([(x, y), (x + 1.7, y - h*.25), (x - 1.0, y - h*.55), (x + 1.2, y - h*.85), (x + .4, y - h)], .5), RED)
save('pile')
# five balls in the air, one of them coming down
P = [(4.9, 31), (9.0, 15.4), (21.6, 7.6), (34.2, 13.4), (40.6, 27.4)]
for i, (x, y) in enumerate(P):
    r = 5.2 if i == 3 else 4.5; b = Point(x, y).buffer(r, 30); add(b, RED if i == 3 else INK); add(L([(x - r*.62, y - r*.1), (x - r*.42, y - r*.5), (x - r*.05, y - r*.68)], .42), WHITE)
for a, b in (((28.6, 5.6), (26.2, 3.0)), ((32.8, 4.4), (31.8, 1.2)), ((37.2, 6.0), (38.0, 2.8))): add(LineString([a, b]).buffer(.3), RED)
m = unary_union([Point(22.4, 31.4).buffer(4.5, 30), Polygon([(20.6, 34), (24.2, 34), (24.6, 39), (20.2, 39)]), Polygon(cr([(12.4, 46), (12.6, 41.4), (16.4, 38.6), (22.4, 38.0), (28.4, 38.6), (32.2, 41.4), (32.4, 46)])), L([(14.4, 41.4), (8.6, 43.0), (4.6, 39.6)], 1.7), L([(30.4, 41.4), (36.2, 41.8), (40.4, 35.8)], 1.7), Polygon(cr([(17.8, 30.6), (16.2, 26.2), (12.4, 25.2), (18.4, 23.4), (22.4, 25.6), (26.4, 23.4), (32.4, 25.2), (28.6, 26.2), (27.0, 30.6)]))]); add(m.intersection(box(0, 0, 46, 46)), INK)
for x, y in ((12.4, 25.4), (32.4, 25.4)): add(Point(x, y).buffer(1.5), RED)
save('balls')

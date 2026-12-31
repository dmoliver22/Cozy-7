"""Page 13: tall Kangaroo Hart carries the piano to the Skellig, and Miss Power sings.   python3 -P art/n13_piano.py images/n13-piano.svg   312 x 184 mm (page x 10, y 98)"""
import sys, math, random
from shapely.geometry import Polygon, LineString, Point, box
from shapely.ops import unary_union
from shapely import affinity
W, H = 312, 184; INK, RED, WHITE = '#141211', '#B5121B', '#ffffff'; G = 143.0; R = random.Random(1830); out = []
def d_(g):
    gs = [g] if g.geom_type == 'Polygon' else [p for p in getattr(g, 'geoms', []) if p.geom_type == 'Polygon']
    return ''.join('M' + 'L'.join(f'{x:.2f} {y:.2f}' for x, y in r.coords[:-1]) + 'Z' for p in gs for r in [p.exterior, *p.interiors])
def add(g, f):
    if not g.is_empty: out.append(f'<path d="{d_(g)}" fill="{f}" fill-rule="evenodd"/>')
def cr(P, n=24, dim=2):
    P = [P[0], *P, P[-1]]; o = []
    for i in range(1, len(P) - 2):
        a, b, c, e = P[i-1:i+3]
        for k in range(n + 1):
            t = k/n; o.append(tuple(.5*((2*b[j]) + (-a[j]+c[j])*t + (2*a[j]-5*b[j]+4*c[j]-e[j])*t*t + (-a[j]+3*b[j]-3*c[j]+e[j])*t**3) for j in range(dim)))
    return o
def limb(*P): return unary_union([Point(x, y).buffer(max(r, .15), 18) for x, y, r in cr(list(P), 30, 3)])
def shape(P): return Polygon(cr(P)).buffer(0)
def soft(g, r): return g.buffer(r, 20).buffer(-2*r, 20).buffer(r, 20)
U = lambda g: affinity.scale(g, 1, -1, origin=(0, 0))                                   # drawn with y upwards, feet at 0
# ---- the sea and the rock, far off
HZ = 104.0; CREAM = '#faf4e6'                  # the rock itself is a photograph now (art/n13_hut.py), set at the right
for i in range(16):
    y = HZ + .4 + i * (1.2 + i * .16); 
    if y > G - 6: break
    x = 118 + i * 1.5; 
    e = 209 - i*.9 + 4*math.sin(i*1.7) if i < 7 else 194      # the waves stop short of the cut edge of the photograph
    while x < e - 5:
        l = R.uniform(6, 22) + i; g = R.uniform(1.2, 5); x1 = min(x + l, e) if e - x - l > 5 else e; x1 = 202 if 192 < x1 < 202 and i < 7 else x1; w = .16 + i * .028
        add(LineString([(x + (x1 - x)*k/12, y + (.25 + i*.07) * math.sin(k/12*math.pi*2 + i)) for k in range(13)]).buffer(w), INK); x = x1 + g
road = Polygon([(0, 150), (0, G - 2.5)] + [(x, G - 2.2 + 1.5*math.sin(x*.021 + .6) + .5*math.sin(x*.13)) for x in range(0, 313, 3)] + [(312, 150)]); add(road.buffer(1.1), WHITE); add(road, INK)
# ---- the man, bent double (y up)
def T(g, x, y=0): return affinity.translate(U(g), x, G + y)
legB = limb((42, 46, 9.5), (33, 27, 7.0), (18, 14, 4.8), (9, 5.5, 3.6)); footB = shape([(5.5, 9), (12.5, 4.5), (20, 1.2), (21.5, -1.4), (10, -1.6), (2.0, 3.4), (5.5, 9)])
legF = limb((44, 46, 9.5), (62, 30, 7.4), (60, 14, 5.0), (57.5, 4, 3.6)); footF = shape([(53, 7), (59.5, 6.5), (66, 3), (71.5, .8), (71, -1.6), (53.5, -1.6), (53, 7)])
torso = limb((43, 47, 10), (56, 56, 11), (70, 63, 11.5), (79, 67, 8.5)); tail = Polygon([(36, 54), (30, 38), (36.5, 41), (38.5, 33), (46, 44)]).buffer(1.2)   # the tails of his coat
head = unary_union([affinity.rotate(affinity.scale(Point(92, 70).buffer(8.2, 40), .92, 1.08), -28, origin=(92, 70)), Polygon([(97, 74.5), (101.8, 68.3), (99.5, 67.2), (100.2, 65.2), (97.8, 60.8), (92, 61)]).buffer(.7), limb((80, 67, 5.5), (87, 68, 5.0))])
hat = affinity.rotate(unary_union([box(82.5, 77.0, 103, 79.2).buffer(.4), Polygon([(86, 79), (85, 96), (101, 96), (100, 79)]).buffer(.8)]), -30, origin=(92, 76))
armF = limb((76, 63, 6.2), (84, 46, 4.6), (97, 38, 3.6)); hand = Point(99.5, 37.5).buffer(3.6); stick = LineString([(96, 45), (107, -1.5)]).buffer(1.05)
whisk = shape([(88, 68), (90.5, 62), (95, 60.2), (93.2, 66), (90.4, 71), (88, 68)])
man_ = unary_union([soft(unary_union([legB, legF, torso, armF]), 1.4), footB, footF, tail, head, hat, hand]); MX = 36
# ---- the piano on his back
PW, PH = 96, 74
def piano():
    b = [box(0, 0, PW, PH), box(-2.5, PH, PW + 2.5, PH + 3.4), box(-1.6, -3.2, PW + 1.6, 3)]; b += [box(3, -9, 10, 0), box(PW - 10, -9, PW - 3, 0), box(-1.5, 27, PW + 1.5, 39)]      # case, lid, feet, key bed
    return unary_union(b)
w_ = [box(4.5, 32.2, PW - 4.5, 37.2)]                                                    # the keys
panel = [box(5, 43, PW/2 - 2.6, 70), box(PW/2 + 2.6, 43, PW - 5, 70)]; low = [box(5, 6.5, PW - 5, 24)]
inner = [p.buffer(-.9, join_style=2) for p in panel + low]; fr = [p.difference(i) for p, i in zip(panel + low, inner)]
fret = []
for p in panel:      # pleated silk behind the panels, gathered in the middle, as in pianos of the time
    x0, y0, x1, y1 = p.bounds; cx, cy = (x0+x1)/2, (y0+y1)/2
    for k in range(30):
        a = 2*math.pi*k/30; q = min(((x1-x0)/2 - 2)/max(abs(math.cos(a)), 1e-6), ((y1-y0)/2 - 2)/max(abs(math.sin(a)), 1e-6)); fret.append(Polygon([(cx + 3.6*math.cos(a), cy + 3.6*math.sin(a)), (cx + q*math.cos(a-.045), cy + q*math.sin(a-.045)), (cx + q*math.cos(a+.045), cy + q*math.sin(a+.045))]))
    fret.append(Point(cx, cy).buffer(2.5, 20))
nk = 42; kw = (PW - 9)/nk; blacks = [box(4.5 + kw*(i+1) - kw*.30, 34.2, 4.5 + kw*(i+1) + kw*.30, 37.3) for i in range(nk - 1) if (i % 7) not in (2, 6)]; seams = [box(4.5 + kw*(i+1) - .09, 32.2, 4.5 + kw*(i+1) + .09, 37.2) for i in range(nk - 1)]
sc = [unary_union([box(x - .55, 52, x + .55, 60), Polygon([(x - 2.6, 60), (x + 2.6, 60), (x + 1.5, 57.8), (x - 1.5, 57.8)]), box(x - .9, 60, x + .9, 67.5)]) for x in (PW/2 - 0,)]
ANG = 31; place = lambda g: affinity.translate(affinity.rotate(g, ANG, origin=(0, 0)), 19.5, 59.0)
P = place(piano()); white = [place(g) for g in w_ + fr + fret + sc]; ink = [place(g) for g in blacks + seams]
def put(g, f, halo=0): 
    if halo: add(T(g, MX).buffer(halo), WHITE)
    add(T(g, MX), f)
put(stick, INK, .7); put(P, INK, .9)
for g in white: put(g, WHITE)
for g in ink: put(g, INK)
put(man_, INK, 1.0); put(stick, INK)
front = Polygon([(90.2, 92), (91.2, 77), (90.6, 71), (88.6, 66), (89.4, 60), (110, 55), (110, 92)])
face = head.intersection(front).buffer(-.75); put(face, CREAM); put(shape([(88, 68.4), (90.2, 63.4), (93.4, 61.0), (92.6, 65.4), (91.6, 71), (90.6, 74.4), (88, 68.4)]), INK)      # cream skin, dark whiskers
put(LineString(cr([(98.9, 65.3), (96.8, 65.0), (95.2, 65.9)])).buffer(.33), INK); put(LineString(cr([(94.4, 74.0), (96.6, 74.6), (98.6, 73.6)])).buffer(.36), INK); put(LineString(cr([(94.6, 69.2), (95.6, 68.2), (97.0, 68.0)])).buffer(.22), INK)
put(hand.buffer(-.7), CREAM); put(LineString([(96.9, 38.6), (101.4, 36.6)]).buffer(.26), INK); put(LineString([(96.9, 36.8), (100.8, 35.2)]).buffer(.26), INK)
rope = [place(LineString([(24, PH + 3.6), (24, -3.4)]).buffer(1.15)), place(LineString([(72, PH + 3.6), (72, -3.4)]).buffer(1.15))]
for r in rope: put(r.buffer(.45), INK); put(r, WHITE)
strap = LineString(cr([(76, 72), (83, 66), (82, 58), (74, 53)])).buffer(1.25); put(strap, WHITE); 
put(Point(96.4, 71.4).buffer(.72), INK)                                                    # his eye
put(LineString([(85.0, 82.6), (100.6, 73.6)]).buffer(.75), WHITE)                           # hatband
for (x, y) in ((104, 76), (107.5, 71.5), (105.5, 82)): put(shape([(x, y + 2.6), (x + 1.3, y - .6), (x, y - 1.7), (x - 1.3, y - .6), (x, y + 2.6)]), INK)   # sweat
# ---- Miss Power, singing (y up)
WX = 176
skirt = shape([(-3, 58), (-12, 44), (-22, 22), (-27, 5), (-23, 1.5), (-10, 2.6), (4, .8), (18, 2.4), (29, 1.0), (32, 5), (25, 24), (13, 45), (6, 58), (1.5, 60), (-3, 58)])
bod = shape([(-5, 57), (-6.5, 66), (-6, 76), (-1, 80), (6, 79), (9.5, 73), (8, 64), (6.3, 57), (1, 55.5), (-5, 57)])
slB = shape([(-3, 78), (-12, 78), (-17.5, 71), (-15, 62.5), (-8.5, 63), (-3.5, 69), (-3, 78)]); aB = limb((-14, 65, 2.8), (-10, 55, 2.3), (1, 52, 1.8), (7, 56, 1.6))
slF = shape([(4, 78), (12, 82), (21, 81), (24, 74), (18, 69), (9, 69), (4, 78)]); aF = limb((20, 77, 2.8), (31, 82, 2.2), (39, 92, 1.7), (41, 97, 1.5))
hB = unary_union([Point(8.5, 57).buffer(2)]); hF = unary_union([Point(41.6, 98).buffer(1.8), *[limb((41.6, 98.5, .8), (41.6 + 5*math.cos(a), 98.5 + 5*math.sin(a), .55)) for a in (.35, .8, 1.2, 1.65)], limb((42, 97.5, .8), (45.4, 97.2, .5))])
neck = limb((1.5, 77, 2.5), (3.6, 85, 2.4))
hd = affinity.rotate(unary_union([affinity.scale(Point(5, 92).buffer(6.6, 40), .95, 1.08), Polygon([(10.4, 95.4), (13.6, 92.6), (11.6, 91.8), (12.2, 90.2), (9.8, 90.6)]).buffer(.4), Polygon([(5, 85), (10.4, 84.0), (11.0, 86.4), (8.2, 88.6), (5, 89)]).buffer(.5)]), 16, origin=(5, 90))
bon = affinity.rotate(shape([(6.5, 101.5), (13.5, 106), (12, 98.5), (7.0, 95), (4.2, 88.5), (-1.5, 85), (-7.5, 88.5), (-8, 96), (-2.5, 101.5), (6.5, 101.5)]), 16, origin=(5, 90)); rib = LineString(cr([(2, 86), (-4, 79), (-3, 72), (-8, 66)])).buffer(.8)
shoe = unary_union([shape([(10, 4), (15, 3), (21, .4), (20.5, -1.6), (10, -1.6), (10, 4)]), shape([(-14, 4), (-9, 3), (-3, .4), (-3.5, -1.6), (-14, -1.6), (-14, 4)])])
she = unary_union([soft(unary_union([skirt, bod, slB, slF, neck, aB, aF]), .5), hB, hF, hd, bon])
def pw(g, f, halo=0):
    if halo: add(T(g, WX).buffer(halo), WHITE)
    add(T(g, WX), f)
pw(shoe, INK); pw(she, RED, 1.1)
for off, a in ((0, 9.5), (1, 14.5)): pw(LineString([(x, a + 1.5*math.sin(x*.42 + off)) for x in [(-34 + i*.8) for i in range(90)]]).buffer(.55).intersection(skirt.buffer(-.4)), WHITE)
for pts in ([(-1, 56), (-9, 38), (-15, 20)], [(2, 56), (1, 38), (0, 19)], [(5, 56), (12, 38), (18, 20)]): pw(LineString(cr(pts)).buffer(.4), WHITE)
pw(LineString(cr([(-5.4, 57.8), (1, 56.2), (6.6, 57.8)])).buffer(.8), WHITE); pw(LineString(cr([(-3.6, 76), (-7.5, 70), (-8.6, 63.6)])).buffer(.4), WHITE); pw(LineString(cr([(4.4, 77.6), (6.5, 72), (9.4, 69.6)])).buffer(.4), WHITE)
pw(affinity.rotate(LineString(cr([(5.6, 101), (4.8, 95), (1.8, 88.4)])).buffer(.5), 16, origin=(5, 90)), WHITE)
sheet = affinity.rotate(box(3, 52, 17, 70), -14, origin=(9, 58)); pw(sheet.buffer(.5), INK); pw(sheet, WHITE)
for i in range(5): pw(affinity.rotate(LineString([(5, 55.6 + i*2.8), (15, 55.6 + i*2.8)]).buffer(.3), -14, origin=(9, 58)), INK)
rt = lambda g: affinity.rotate(g, 16, origin=(5, 90))
skin = unary_union([hd.difference(bon.buffer(.5)), limb((3.0, 82.4, 1.9), (3.6, 85, 2.0)).difference(bon.buffer(.4))]).buffer(-.42); pw(skin, CREAM)
pw(unary_union([hF, limb((36.6, 89, 1.6), (39, 92, 1.7), (41, 97, 1.5))]).buffer(-.36), CREAM); pw(limb((6.4, 56.6, 1.7), (9.6, 58.6, 1.5), (11.4, 60.4, .9)), RED); pw(limb((6.6, 56.8, 1.25), (9.6, 58.6, 1.05), (11.2, 60.2, .55)), CREAM)       # her thumb holds the sheet
pw(rt(affinity.scale(Point(8.6, 94.2).buffer(.72), 1, 1.2)), INK); pw(rt(LineString(cr([(7.4, 96.8), (8.8, 97.4), (10, 96.8)])).buffer(.26)), INK); pw(rt(affinity.scale(Point(10.0, 88.2).buffer(1.25, 20), 1, 1.0)), INK)      # singing
# ---- the notes
def note(x, y, s, two=False):
    h = affinity.rotate(affinity.scale(Point(0, 0).buffer(3.0, 24), 1.25, .9), -22, origin=(0, 0)); g = [h, box(2.7, -19, 3.7, -.8)]
    if two: g += [affinity.translate(h, 13, -2), box(15.7, -21, 16.7, -2.8), Polygon([(2.7, -19), (16.7, -21), (16.7, -17.4), (2.7, -15.4)])]
    else: g += [shape([(3.2, -19), (6, -14), (9.6, -11), (8.4, -4.8), (8.2, -9), (5.6, -11.6), (3.2, -13), (3.2, -19)])]
    add(affinity.translate(affinity.scale(unary_union(g), s, s, origin=(0, 0)), x, y), INK)
note(207, 40, .62); note(220, 33, .66, True); note(245, 30, .6); note(260, 27, .7, True); note(287, 31, .62); note(302, 27, .56)
open(sys.argv[1], 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 -34 {W} {H}" width="{W}mm" height="{H}mm">' + ''.join(out) + '</svg>')

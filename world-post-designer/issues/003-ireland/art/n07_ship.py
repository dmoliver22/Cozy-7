"""The ship in the sky, page 7: a hull seen from below, a red rope down the whole page, a man swimming, an anchor caught on a church door.
python3 -P art/n07_ship.py images/n07-ship.svg      page millimetres minus (10,17): 312 x 448"""
import sys, math, random
from shapely.geometry import Polygon, LineString, Point, box
from shapely.ops import unary_union
from shapely import affinity
W, H = 312, 448; INK, RED, CREAM = '#141211', '#B5121B', '#faf4e6'; R = random.Random(749)
out = []
def d_(g):
    gs = [g] if g.geom_type == 'Polygon' else [p for p in g.geoms if p.geom_type == 'Polygon']; s = ''
    for p in gs:
        for r in [p.exterior, *p.interiors]: s += 'M' + 'L'.join(f'{x:.2f} {y:.2f}' for x, y in r.coords[:-1]) + 'Z'
    return s
def add(g, f): out.append(f'<path d="{d_(g)}" fill="{f}" fill-rule="evenodd"/>')
def bez(p, n=40):
    r = []
    for i in range(0, len(p) - 1, 3):
        a, b, c, e = p[i:i + 4]
        for k in range(n + (i + 4 >= len(p))):
            t = k / n; u = 1 - t; r.append(tuple(u**3*a[j] + 3*u*u*t*b[j] + 3*u*t*t*c[j] + t**3*e[j] for j in (0, 1)))
    return r
def cap(a, b, ra, rb, n=14):
    return unary_union([Point(a[0] + (b[0]-a[0])*i/n, a[1] + (b[1]-a[1])*i/n).buffer(ra + (rb-ra)*i/n, 24) for i in range(n + 1)]).convex_hull
def limb(*pr): return unary_union([cap(pr[i][:2], pr[i+1][:2], pr[i][2], pr[i+1][2]) for i in range(len(pr) - 1)])
def soft(g, r): return g.buffer(r, 24).buffer(-2 * r, 24).buffer(r, 24)
# --- the hull: clinker planks, seen from the side and below; the page's top line is the surface
X0, X1, D = 2, 311, 68
def strake(t):   # t 0 = water line, 1 = keel; the planks sweep up at both ends
    dep = D * t
    l = X0 + 30 * t ** 1.5; r = X1 - 30 * t ** 1.35
    return bez([(l, 0 if t == 0 else dep * .02), (l + 24 * t + 6, dep * .80), (l + 66, dep), (l + 118, dep), (r - 100, dep), (r - 44, dep * .92), (r, dep * .02 if t else 0)], 60)
keel = strake(1); hull = Polygon([(keel[0][0], 0)] + keel + [(keel[-1][0], 0)]).buffer(0)
add(hull, INK)
rows = [.18, .345, .50, .64, .77, .89]
for t in rows:
    ln = LineString(strake(t)).intersection(hull.buffer(-1.0)); add(ln.buffer(.42, cap_style=2), CREAM)
    pts = ln if ln.geom_type == 'LineString' else max(ln.geoms, key=lambda g: g.length); s = 5
    while s < pts.length - 4:      # clench nails above every seam
        p = pts.interpolate(s); q = Point(p.x, p.y - 1.9)
        if hull.buffer(-1.2).contains(q): add(q.buffer(.48, 8), CREAM)
        s += 6.2 + R.uniform(-.4, .4)
for i, t in enumerate([.09, .26, .42, .57, .705, .83]):   # plank ends, one or two in each row
    ln = LineString(strake(t))
    for f in ([.28, .71] if i % 2 else [.47, .86]):
        p = ln.interpolate(f, normalized=True); h = D * .066
        add(box(p.x - .3, p.y - h, p.x + .3, p.y + h).intersection(hull.buffer(-1)), CREAM)
# the steering oar at the stern (left)
add(soft(Polygon([(47, -1), (53, -1), (61, 50), (68, 77), (55, 81), (50, 53)]), 1.6), CREAM); add(soft(Polygon([(48, -1), (52, -1), (59.7, 50), (66, 76), (56, 79), (51, 53)]), 1.2), INK)
# --- the church door
CX, FOOT, SP = 262, 448, 384     # middle, ground, springing line of the arch
def ring(r0, r1, a0, a1, n=10):
    p = [(CX + r1*math.cos(a), SP - r1*math.sin(a)) for a in [a0 + (a1-a0)*i/n for i in range(n+1)]]; q = [(CX + r0*math.cos(a), SP - r0*math.sin(a)) for a in [a1 + (a0-a1)*i/n for i in range(n+1)]]
    return Polygon(p + q)
door = Polygon([(CX - 24, FOOT), (CX - 24, SP)] + [(CX - 24*math.cos(math.pi*i/60), SP - 24*math.sin(math.pi*i/60)) for i in range(61)] + [(CX + 24, FOOT)])
arch = []
def stones(r0, r1, n, tone, z=False):
    for i in range(n):
        g = .010; a0, a1 = math.pi*i/n + g, math.pi*(i+1)/n - g
        s = ring(r0, r1, a0, a1).buffer(-.35).buffer(.35); arch.append((s, tone))
        if z:   # a chevron cut in each stone
            am = (a0 + a1)/2; P = lambda r, a: (CX + r*math.cos(a), SP - r*math.sin(a))
            arch.append((LineString([P(r0 + 1.3, a0 + .01), P(r1 - 1.6, am), P(r0 + 1.3, a1 - .01)]).buffer(.62, join_style=2), INK))
    y = SP + .4; k = 0
    while y < FOOT - 1:
        h = min(9.6 + R.uniform(-1.4, 1.4), FOOT - y); 
        if FOOT - y - h < 4: h = FOOT - y
        for sg in (-1, 1): 
            s = box(min(CX + sg*r0, CX + sg*r1) + .25, y + .3, max(CX + sg*r0, CX + sg*r1) - .25, y + h - .3); arch.append((s, tone))
            if z: arch.append((LineString([(CX + sg*(r0 + 1.3), y + .8), (CX + sg*(r1 - 1.6), y + h/2), (CX + sg*(r0 + 1.3), y + h - .8)]).buffer(.62, join_style=2), INK))
        y += h
add(Polygon([(CX - 50, FOOT), (CX - 50, SP)] + [(CX - 50*math.cos(math.pi*i/60), SP - 50*math.sin(math.pi*i/60)) for i in range(61)] + [(CX + 50, FOOT)]), INK)
stones(24.6, 32.6, 13, CREAM); stones(33.4, 41, 17, CREAM, True); stones(41.8, 49.2, 15, CREAM)
for g, f in arch: add(g, f)
# --- the anchor: one fluke behind the arch
AX, AY = CX + 7, SP - 24 - 44
def anchor():
    sh = LineString([(AX, AY + 4), (AX, AY + 64)]).buffer(2.3, cap_style=2); c = (AX, AY + 48); r = 16.5
    arm = Polygon([(c[0] + (r + 2.2 + 1.4*math.cos(a))*math.sin(a), c[1] + (r + 1.6 + 1.6*math.cos(a))*math.cos(a)) for a in [math.radians(-88 + 176*i/60) for i in range(61)]] + [(c[0] + (r - 2.0)*math.sin(a), c[1] + (r - 2.4)*math.cos(a)) for a in [math.radians(88 - 176*i/60) for i in range(61)]])
    fl = [Polygon([(c[0] + s*r - 6, c[1] + 4), (c[0] + s*r + s*.8, c[1] - 11), (c[0] + s*r + 6, c[1] + 4), (c[0] + s*r, c[1] + 1)]).buffer(.4) for s in (-1, 1)]
    stock = affinity.rotate(LineString([(AX - 15, AY + 10), (AX + 15, AY + 10)]).buffer(1.9), -4, origin=(AX, AY + 10))
    rg = Point(AX, AY).buffer(5.0, 32).difference(Point(AX, AY).buffer(2.9, 32))
    return affinity.rotate(unary_union([sh, arm, *fl, stock, rg]), 13, origin=(AX, AY)), affinity.rotate(unary_union([sh.intersection(box(0, 0, 400, AY + 46)), stock, rg]), 13, origin=(AX, AY))
A, front = anchor()
add(front.buffer(1.3).difference(door), CREAM); add(front.difference(door), INK); add(A.intersection(door), CREAM)
# --- the rope, red, from over the ship's side to the ring of the anchor
P0, P1 = (276, 0), (AX, AY - 2.5)
rope = LineString(bez([P0, (280, 90), (272, 200), P1], 200)); L = rope.length
def at(s):
    a, b = rope.interpolate(max(0, s - .3)), rope.interpolate(min(L, s + .3)); m = rope.interpolate(s); dx, dy = b.x - a.x, b.y - a.y; q = math.hypot(dx, dy)
    return m.x, m.y, dx/q, dy/q
add(rope.buffer(3.3, cap_style=2), CREAM)
add(rope.buffer(2.7, cap_style=2), RED)
s = 1.0; pitch = 4.3; w = 2.8
while s < L - 1:
    q = []
    for u, v in [(-w, 2.5), (-w*.5, 1.5), (0, 0), (w*.5, -1.5), (w, -2.5)]:
        x, y, dx, dy = at(min(max(s + v, 0), L)); q.append((x - dy*u, y + dx*u))
    add(LineString(q).buffer(.36, cap_style=2).intersection(box(-5, 0, 320, 448)), CREAM); s += pitch
# --- the man, swimming down the rope head first
def spl(pts, n=26):      # a limb that bends: x, y, radius along a smooth curve
    P = [pts[0], *pts, pts[-1]]; dots = []
    for i in range(1, len(P) - 2):
        a, b, c, e = P[i-1:i+3]
        for k in range(n + 1):
            t = k / n; v = [.5*((2*b[j]) + (-a[j] + c[j])*t + (2*a[j] - 5*b[j] + 4*c[j] - e[j])*t*t + (-a[j] + 3*b[j] - 3*c[j] + e[j])*t**3) for j in (0, 1, 2)]; dots.append(v)
    return unary_union([Point(x, y).buffer(max(r, .2), 20) for x, y, r in dots])
def man(k):              # standing upright here, feet at the bottom; turned over afterwards
    head_ = unary_union([affinity.scale(Point(.6, -40).buffer(5.3, 32), .92, 1.12), Polygon([(-3.6, -43), (-5.7, -39.4), (-4.3, -38.4), (-4.9, -37.0), (-4.2, -34.8), (0, -34)]).buffer(.5)])
    neck = spl([(1, -24, 3.3), (1.0, -34, 2.7)])
    torso = spl([(0, 2, 6.3), (.6, -8, 5.7), (.6, -18, 7.0), (.8, -24, 6.4)])
    armF = spl([(-4.5, -24.5, 3.6), (-12, -36, 2.9), (-14.5, -47, 2.3), (-13.8, -58, 1.7)])
    armB = spl([(5.5, -24.5, 3.6), (15, -24, 2.8), (24, -17, 2.2), (31, -7, 1.6)])
    hB = unary_union([spl([(30.5, -8, 1.7), (33.5, -3.6, 1.6)]), *[spl([(33, -4.5, .95), (33 + 6.2*math.cos(a), -4.5 + 6.2*math.sin(a), .65)]) for a in (.15, .5, .85, 1.2)], spl([(31.5, -6, .9), (30.4, -.6, .6)])])
    legA = spl([(-3, 3, 5.4), (-9, 18, 4.3), (-13, 30, 3.3), (-6.5, 43, 2.9), (-1.5, 53, 1.9), (3, 59, 1.0)])
    legB = spl([(3, 3, 5.4), (8, 20, 4.4), (8.5, 35, 3.3), (13, 49, 2.8), (15.5, 60, 1.8), (16.5, 68, .9)])
    hem = bez([(-14.6, 15.0), (-11.6, 18.6), (-8.6, 15.6), (-5.4, 18.2), (-2.2, 21.0), (1.0, 17.4), (4.4, 19.2), (7.8, 21.0), (10.4, 17.0), (14.8, 18.6)], 16)      # the skirt of a shirt, lifted by the water
    tunic = Polygon(bez([(-6.4, -23), (-6.8, -12), (-6.2, -6), (-6.2, -2), (-6.8, 6), (-11.6, 9), (-14.6, 15.0)], 16) + hem + bez([(14.8, 18.6), (12.4, 10), (7.4, 6), (6.6, -2), (6.6, -6), (7.4, -12), (7.4, -23)], 16)).buffer(.3)
    hair = unary_union([spl([(-2.0, -45.2, .8), (1.6, -45.4, 1.6), (4.4, -42.6, 1.9), (5.8, -39.0, 1.8), (6.6, -35.8, 1.1), (8.4, -33.2, .2)]), spl([(4.6, -39.0, 1.8), (5.2, -35.6, 1.4), (6.0, -31.8, .3)])])      # short hair, lifted at the ends
    body = soft(unary_union([neck, torso, armF, armB, legA, legB, tunic]), 1.0)
    g = unary_union([body, head_, hB, soft(hair, .25)]); belt = unary_union([LineString(bez([(-8, -3), (-3, -1.4), (3, -1.4), (8.4, -3.4)], 20)).buffer(.7, cap_style=2), LineString([(x, y + .3) for x, y in hem]).buffer(.42, cap_style=2)])
    return affinity.scale(g.difference(belt), k, k, origin=(0, 0))
mx, my, _, _ = at(250); g = man(1.12); rot = 184
g = affinity.rotate(g, rot, origin=(0, 0)); hx, hy = affinity.rotate(Point(-13.8*1.12, -58*1.12), rot, origin=(0, 0)).coords[0]
g = affinity.translate(g, mx - hx - 1.2, my - hy)
add(g.buffer(1.2), CREAM); add(g, INK)
_, _, dx, dy = at(250)
for o in (-3.2, -.6, 2.0, 4.6):   # the fingers round the rope
    f = LineString([(mx - 3.0, my + o - .5), (mx + 2.9, my + o + .7)]).buffer(1.05); add(f.buffer(.35), CREAM); add(f, INK)
bx, by = mx - 27, my - 40
for x, y, r in [(0, 0, 1.6), (-4.5, -7, 2.6), (.5, -14, 1.3), (-5.5, -20, 1.9), (-1.5, -29, 3.0), (-6.5, -37, 1.4)]:
    add(Point(bx + x, by + y).buffer(r, 24).difference(Point(bx + x, by + y).buffer(r - .55, 24)), INK)
open(sys.argv[1], 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}mm" height="{H}mm">' + ''.join(out) + '</svg>')

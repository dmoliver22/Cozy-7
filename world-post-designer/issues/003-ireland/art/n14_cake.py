"""Page 14: the cake at its real size (200 mm) on its board and pole, and the dancers three metres below.   python3 -P art/n14_cake.py images/n14-cake.svg    312 x 322 mm (page x 10, y 72)"""
import sys, math, random
from shapely.geometry import Polygon, LineString, Point, box
from shapely.ops import unary_union
from shapely import affinity
W, H = 312, 322; INK, RED, CREAM, WHITE = '#141211', '#B5121B', '#faf4e6', '#ffffff'; R = random.Random(1682); out = []
CX, CY = 156, 53.0; E = math.radians(18); S, C = math.sin(E), math.cos(E); RR, HH, SIDE = 100.0, 41.0, 25.0        # centre of the rim of the dome; real millimetres
def d_(g):
    gs = [g] if g.geom_type == 'Polygon' else [p for p in getattr(g, 'geoms', []) if p.geom_type == 'Polygon']
    return ''.join('M' + 'L'.join(f'{x:.2f} {y:.2f}' for x, y in r.coords[:-1]) + 'Z' for p in gs for r in [p.exterior, *p.interiors])
def add(g, f):
    if g is not None and not g.is_empty: out.append(f'<path d="{d_(g)}" fill="{f}" fill-rule="evenodd"/>')
P3 = lambda x, y, z: (CX + x, CY + y*S - z*C)                                       # y towards the reader, z up
wob = lambda a: 1 + .012*math.sin(3*a + .7) + .008*math.sin(7*a + 2) + .005*math.sin(13*a)
def dome(t, a):   # t: 0 rim .. 1 top
    k = t*math.pi/2; r = RR*math.cos(k)**.86*wob(a); z = HH*math.sin(k)**.92*(1 + .02*math.sin(4*a + 1)*math.cos(k)); return r*math.cos(a), r*math.sin(a), z
def norm(t, a):
    e = 1e-3; p = dome(t, a); q = dome(min(t + e, .9999), a); s = dome(t, a + e); u = [q[i] - p[i] for i in range(3)]; v = [s[i] - p[i] for i in range(3)]
    n = (v[1]*u[2] - v[2]*u[1], v[2]*u[0] - v[0]*u[2], v[0]*u[1] - v[1]*u[0]); l = math.hypot(*n) or 1; return tuple(c/l for c in n)
L = (-.52, .30, .80); l_ = math.hypot(*L); L = tuple(c/l_ for c in L); VW = (0, C, S); HV = [L[i] + VW[i] for i in range(3)]; h_ = math.hypot(*HV); HV = [c/h_ for c in HV]
def tone(n):
    d = max(0, sum(n[i]*L[i] for i in range(3))); s = max(0, sum(n[i]*HV[i] for i in range(3)))**38; return min(1, .16 + .84*d**1.1 + .75*s)
def ribbon(pts):  # points with half widths -> outline
    if len(pts) < 2: return None
    up, dn = [], []
    for i, (x, y, w) in enumerate(pts):
        a = pts[max(i-1, 0)]; b = pts[min(i+1, len(pts)-1)]; dx, dy = b[0]-a[0], b[1]-a[1]; l = math.hypot(dx, dy) or 1; up.append((x - dy/l*w, y + dx/l*w)); dn.append((x + dy/l*w, y - dx/l*w))
    return Polygon(up + dn[::-1]).buffer(0)
def engraved(curve, step_w, mn=.10):   # a curve of (x, y, tone, seen), broken where the light is full
    run = []
    for x, y, t, seen in curve:
        w = step_w*max(0, 1.02 - t)**1.0*.5
        if seen and w > mn*.5: run.append((x, y, max(w, .085)))
        else:
            if len(run) > 3: add(ribbon(run), INK)
            run = []
    if len(run) > 3: add(ribbon(run), INK)
# ---- the pole, seen from above, running away downwards
FY = 288.0
pole = Polygon([(CX - 9.5, 100), (CX + 9.5, 100), (CX + 2.4, FY), (CX - 2.4, FY)]); add(pole, INK)
for k, (u, a, b) in enumerate([(-.62, .03, .93), (-.36, .0, .6), (-.40, .66, .99), (-.12, .12, .82), (.10, .0, .35), (.14, .45, .97), (-.78, .2, .7)]):
    q = [(CX + u*(9.5 + (2.4 - 9.5)*t) + .25*math.sin(t*22 + k), 100 + (FY - 100)*t, (.62 if u < -.2 else .34)*(1 - .7*t)) for t in [a + (b - a)*i/60 for i in range(61)]]; add(ribbon(q), WHITE)
# ---- the board
BR = 128.0; bz = -SIDE; brim = [P3(BR*math.cos(a), BR*math.sin(a), bz) for a in [i*math.pi/90 for i in range(180)]]; low = [(x, y + 5) for x, y in brim]
add(unary_union([Polygon(brim), Polygon(low)]).convex_hull.buffer(.5), INK); add(Polygon(brim).buffer(-.5), CREAM)
for i in range(-13, 14):   # the grain
    y0 = i*9.3; half = math.sqrt(max(0, BR**2 - y0**2)) - 2
    if half > 6: add(LineString([P3(x, y0 + 1.3*math.sin(x*.05 + i), bz) for x in [-half + 2*half*k/60 for k in range(61)]]).buffer(.13), INK)
sh = Polygon([P3(12 + RR*1.10*math.cos(a), 6 + RR*1.06*math.sin(a), bz) for a in [i*math.pi/60 for i in range(120)]]); add(sh.intersection(Polygon(brim).buffer(-.6)), INK)
def petal(l, w, notch=0):
    p = [(0, 0), (w*.45, l*.35), (w*.5, l*.72), (w*.28, l*.97)] + ([(0, l*(1 - notch))] if notch else [(0, l*1.03)]) + [(-w*.28, l*.97), (-w*.5, l*.72), (-w*.45, l*.35)]; return Polygon(p).buffer(.35).buffer(-.15)
def flower(kind, x, y, s, rot, tilt):
    n, l, w, no, fill, mid, mr = {'daisy': (14, 6.4, 2.3, 0, WHITE, RED, 2.0), 'prim': (5, 6.2, 6.2, .22, WHITE, RED, 1.0), 'red': (6, 5.4, 4.4, .12, RED, WHITE, 1.1), 'bud': (8, 4.0, 2.6, 0, RED, INK, 1.2)}[kind]; g = []
    for i in range(n): g.append(affinity.rotate(petal(l, w, no), 360*i/n + R.uniform(-4, 4), origin=(0, 0)))
    tr = lambda q: affinity.translate(affinity.scale(affinity.rotate(q, rot, origin=(0, 0)), s, s*tilt, origin=(0, 0)), x, y)
    add(tr(unary_union(g)).buffer(.55), INK)
    for q in g: add(tr(q.buffer(-.12)), INK); add(tr(q.buffer(-.30)), fill)
    if kind == 'prim':
        for i in range(n): add(tr(affinity.rotate(LineString([(0, 1.4), (0, 3.6)]).buffer(.16), 360*i/n, origin=(0, 0))), INK)
    add(tr(Point(0, 0).buffer(mr + .4)), INK); add(tr(Point(0, 0).buffer(mr)), mid)
def leaf(x, y, l, rot):
    p = Polygon([(0, 0), (l*.25, l*.13), (l*.6, l*.15), (l, 0), (l*.6, -l*.15), (l*.25, -l*.13)]).buffer(.5); tr = lambda q: affinity.translate(affinity.rotate(q, rot, origin=(0, 0)), x, y); add(tr(p).buffer(.35), WHITE); add(tr(p), INK); add(tr(LineString([(l*.12, 0), (l*.9, 0)]).buffer(.2)), WHITE)
kinds = ['daisy', 'prim', 'red', 'daisy', 'bud', 'prim', 'daisy', 'red']
def garland(A, lo, hi, st=0):
    for k, a in enumerate(A):
        x, y = P3((BR + 1)*math.cos(a), (BR + 1)*math.sin(a), bz - 1)
        for r_ in (R.uniform(20, 75), R.uniform(105, 160), R.uniform(-30, 10) if k % 2 else R.uniform(170, 210)): leaf(x + R.uniform(-2, 2), y + 1.5, R.uniform(9, 14)*hi, r_)
    order = list(range(len(A))); R.shuffle(order)
    for k in order: a = A[k]; x, y = P3((BR + 1)*math.cos(a), (BR + 1)*math.sin(a), bz - 1); flower(kinds[(k + st) % 8], x + R.uniform(-1, 1), y + R.uniform(-1.6, 2.6), R.uniform(lo, hi), R.uniform(0, 90), R.uniform(.74, .95))
garland([-.24 - .125*k for k in range(8)], .78, .95, 1); garland([math.pi + .24 + .125*k for k in range(8)], .78, .95, 4)
# ---- the cake: side and dome
base = [P3(RR*.965*wob(a)*math.cos(a), RR*.965*wob(a)*math.sin(a), bz) for a in [i*math.pi/90 for i in range(180)]]; top = [P3(*dome(t, a)) for t in [0, .06, .14, .24, .35, .47, .6, .75, .9] for a in [i*math.pi/90 for i in range(180)]]
from shapely.geometry import MultiPoint
domeS = unary_union([Polygon([P3(*dome(t, i*math.pi/90)) for i in range(180)]).buffer(0) for t in [k*.02 for k in range(50)]]).buffer(.4).buffer(-.4)
rim = [P3(*dome(0, a)) for a in [i*math.pi/90 for i in range(180)]]; body = unary_union([MultiPoint(base + rim).convex_hull, domeS]); add(body.buffer(.75), INK); add(body, CREAM)
for i in range(0, 118):    # the straight side: upright strokes, as the tin left it
    a = math.pi*(i + .5)/118; x0, y0 = P3(*dome(0, a)); x1, y1 = P3(RR*.965*wob(a)*math.cos(a), RR*.965*wob(a)*math.sin(a), bz); n = (math.cos(a), math.sin(a), .1); t = tone(n)*.8
    f = R.uniform(.02, .10); g = R.uniform(.0, .06); w = 1.45*(1.05 - t)*.5*max(.35, math.sin(a)); add(ribbon([(x0 + (x1 - x0)*u, y0 + (y1 - y0)*u, max(.09, w*(.75 + .5*u))) for u in [f + (1 - f - g)*k/12 for k in range(13)]]), INK)
N = 46
for j in range(1, N):      # the dome: rings of latitude
    t = (j/N)**1.0; cur = []
    for i in range(0, 361):
        a = i*math.pi/180 + math.pi/2 + math.pi; n = norm(t, a); x, y = P3(*dome(t, a)); seen = sum(n[k]*VW[k] for k in range(3)) > .015; cur.append((x, y, tone(n), seen))
    engraved(cur, 1.95)
for i in range(150):       # and a second set of strokes where it is dark
    a = 2*math.pi*i/150; cur = []
    for k in range(60):
        t = .012 + .75*k/60; n = norm(t, a); x, y = P3(*dome(t, a)); q = tone(n); cur.append((x, y, min(1, q + .42), sum(n[m]*VW[m] for m in range(3)) > .03 and q < .52))
    engraved(cur, 1.5)
# the split round the top, where it rose out of the tin
for a0, a1, t0 in ((.45, 1.35, .075), (1.6, 2.75, .06)):
    q = [(*P3(*dome(t0 + .012*math.sin(a*19) + .008*math.sin(a*41), a)), .15 + .95*math.sin((a - a0)/(a1 - a0)*math.pi)) for a in [a0 + (a1 - a0)*k/70 for k in range(71)]]; add(ribbon(q), INK)
# currants, real size
cur = []; tries = 0
while len(cur) < 74 and tries < 9000:
    tries += 1; t = math.asin(R.random()**.8)/(math.pi/2); a = R.uniform(0, 2*math.pi); n = norm(t, a); v = sum(n[k]*VW[k] for k in range(3)); x, y = P3(*dome(t, a))
    if v < .16 or any(math.hypot(x - q[0], (y - q[1])) < 9.5 for q in cur): continue
    cur.append((x, y, v, n))
for a in [R.uniform(.25, 2.9) for _ in range(26)]:
    z = R.uniform(-SIDE + 4, -4); x, y = P3(RR*.98*math.cos(a), RR*.98*math.sin(a), z)
    if any(math.hypot(x - q[0], y - q[1]) < 8.5 for q in cur): continue
    cur.append((x, y, max(.3, math.sin(a)), (math.cos(a), math.sin(a), 0)))
for x, y, v, n in cur:
    r = R.uniform(2.5, 3.7); g = Polygon([((r*(1 + .09*math.sin(3*b + R.random()) + .05*math.sin(5*b + 1)))*math.cos(b), r*R.uniform(.93, 1.0)*math.sin(b)) for b in [k*math.pi/12 for k in range(24)]]).buffer(.35).buffer(-.2)
    side = abs(n[2]) < .02; sx, sy = (max(.35, v), 1.0) if side else (1, max(.42, v)); ang = 0 if side else math.degrees(math.atan2(-n[2]*C + n[1]*S, n[0] + 1e-6)) - 90
    g = affinity.rotate(affinity.scale(g, sx, sy, origin=(0, 0)), ang if not side else 0, origin=(0, 0)); g = affinity.translate(g, x, y); add(g.buffer(.55), CREAM); add(g, INK)
    hl = affinity.translate(affinity.scale(Point(-r*.32, -r*.30*sy).buffer(r*.19, 10), 1.6, .8), x, y); add(hl, CREAM); add(affinity.translate(affinity.scale(Point(r*.25, r*.18*sy).buffer(r*.10, 8), 1.8, .7), x, y), CREAM)
for _ in range(90):        # caraway seeds
    t = math.asin(R.random()**.8)/(math.pi/2); a = R.uniform(0, 2*math.pi); n = norm(t, a); v = sum(n[k]*VW[k] for k in range(3)); x, y = P3(*dome(t, a))
    if v < .2 or any(math.hypot(x - q[0], y - q[1]) < 5 for q in cur): continue
    g = affinity.rotate(affinity.scale(Point(0, 0).buffer(.5, 8), 3.2, .8), R.uniform(0, 180), origin=(0, 0)); g = affinity.translate(g, x, y); add(g.buffer(.3), CREAM); add(g, INK)
# ---- the garland of meadow flowers round the board
garland([(-.10 + (math.pi + .20)*k/33) for k in range(34)], .92, 1.16)
# ---- far below: the ring of couples and the piper
def cap(x0, y0, x1, y1, r0, r1): return unary_union([Point(x0, y0).buffer(r0, 8), Point(x1, y1).buffer(r1, 8)]).convex_hull
def person(x, y, s, woman, f, k, hands=(), lean=0):
    p = [Point(0, -10.9).buffer(1.0, 12)]; st = R.uniform(-.3, .3)
    if woman: p += [Polygon([(-1.3, -9.4), (1.3, -9.4), (.9, -6.6), (3.6, -.9), (1.2, -.5), (-3.0, -1.0), (-.9, -6.6)]).buffer(.2), cap(-.8, -1, -1.6, 0, .4, .35), cap(1.2, -1, 2.2, -.4, .4, .35), Point(-.2, -11.4).buffer(1.05, 10)]
    else: p += [Polygon([(-1.7, -9.4), (1.7, -9.4), (1.2, -5.4), (-1.2, -5.4)]).buffer(.25), cap(-.6, -5.4, -2.2 - st, -1.0, .75, .45), cap(-2.2 - st, -1.0, -3.0, -.5, .4, .35), cap(.6, -5.4, 2.6, -4.0, .75, .55), cap(2.6, -4.0, 2.2 + st, -.6, .55, .4), affinity.scale(Point(0, -11.75).buffer(1, 14), 2.15, .30), Polygon([(-.98, -11.8), (.98, -11.8), (.82, -13.5), (-.82, -13.5)]).buffer(.12)]
    g = unary_union(p).buffer(.1); g = affinity.rotate(affinity.scale(g, f*s, s, origin=(0, 0)), lean, origin=(0, 0)); g = affinity.translate(g, x, y)
    for hx, hy in hands:
        sh = affinity.rotate(Point((1.15 if hx > x else -1.15)*s, -8.95*s), lean, origin=(0, 0)); SX, SY = x + sh.x, y + sh.y      # the shoulder, where the leaning body really has it
        g = g.union(unary_union([cap(SX, SY, (x + hx)/2 + (0), (y - 9.0*s + hy)/2 + 1.1*s, .56*s, .42*s), cap((x + hx)/2, (y - 9.0*s + hy)/2 + 1.1*s, hx, hy, .42*s, .34*s)]))      # the arms: every hand holds the next one
    return g
GX, GY, GA, GB = CX, FY + 9, 128, 21; ring = []; M = 26; SZ = lambda y: 1.62 + .017*(y - GY)
for i in range(M):
    a = 2*math.pi*i/M + .06; ring.append((GY + GB*math.sin(a), GX + GA*math.cos(a), i % 2, 1 if math.sin(a) > 0 else -1, i))
add(affinity.scale(Point(GX, GY).buffer(1, 40), 7, 1.6), INK); front = [r for r in ring if r[0] >= GY]; back = [r for r in ring if r[0] < GY]
by = {r[4]: r for r in ring}; hand = {}
for i in range(M):      # where neighbour i and neighbour i + 1 hold hands
    p, q = by[i], by[(i + 1) % M]; sp, sq = SZ(p[0]), SZ(q[0]); hand[i] = ((p[1] + q[1])/2, ((p[0] - 9.6*sp) + (q[0] - 9.6*sq))/2 - (1.6 if i % 2 else .2)*sp)
def put(rs):
    for y, x, w, f, i in sorted(rs): g = person(x, y, SZ(y), w, f, 0, (hand[i], hand[(i - 1) % M]), 7*f*math.cos(i*1.3)); add(g.buffer(.4), WHITE); add(g, RED if w else INK)
put(back); add(Polygon([(CX - 3.5, FY - 29), (CX + 3.5, FY - 29), (CX + 2.5, FY + 9.2), (CX - 2.5, FY + 9.2)]), INK); put(front)
open(sys.argv[1], 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}mm" height="{H}mm">' + ''.join(out) + '</svg>'); print(len(out), 'shapes')

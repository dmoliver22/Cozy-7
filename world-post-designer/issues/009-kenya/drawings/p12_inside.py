"""Issue 009 page 12: how many were left inside. The outline of Fort Jesus three times, traced from the plan of 1635 (simplified), with one dot for each person.
Boxer and Azevedo, Fort Jesus (1960): fifty Portuguese soldiers and 2,500 who could carry arms, March 1696 (pp. 58-60); seventeen Swahili, four other Africans,
"a few women" and a Portuguese boy of eleven, September 1697 (p. 64); the governor, eight Portuguese soldiers, three Indians, two African women and a boy, 12 December
1698 (p. 69). Red: Portuguese. White: everybody else. Where a dot stands means nothing. Usage: p12_inside.py out.svg (SIZE=312x104)."""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import start, finish, text, P, INK, RED, SOFT, PALE, CLAY
W, H, o = start('312x104'); del o[2]
RAW = [(274, 333), (349, 347), (428, 331), (411, 402), (436, 477), (388, 484), (378, 497), (334, 497), (324, 484), (274, 478), (291, 405)]
k = 80 / 166; cx0, cy0 = 355, 414
OUT = [((x - cx0) * k, (y - cy0) * k) for x, y in RAW]
def inset(pts, d):
    n = len(pts); a = sum(pts[i][0] * pts[(i + 1) % n][1] - pts[(i + 1) % n][0] * pts[i][1] for i in range(n)); s = 1 if a > 0 else -1; r = []
    for i in range(n):
        p, q, t = pts[i - 1], pts[i], pts[(i + 1) % n]
        def nrm(u, v): L = math.hypot(v[0] - u[0], v[1] - u[1]); return (-(v[1] - u[1]) / L * s, (v[0] - u[0]) / L * s), ((v[0] - u[0]) / L, (v[1] - u[1]) / L)
        (n1, d1), (n2, d2) = nrm(p, q), nrm(q, t); a1 = (q[0] + n1[0] * d, q[1] + n1[1] * d); a2 = (q[0] + n2[0] * d, q[1] + n2[1] * d)
        den = d1[0] * d2[1] - d1[1] * d2[0]; m = ((a2[0] - a1[0]) * d2[1] - (a2[1] - a1[1]) * d2[0]) / den; r.append((a1[0] + d1[0] * m, a1[1] + d1[1] * m))
    return r
IN = inset(OUT, 1.9); DOTS = inset(OUT, 3.0)
def inside(x, y, poly):
    c = False; n = len(poly)
    for i in range(n):
        (x1, y1), (x2, y2) = poly[i], poly[(i + 1) % n]
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1: c = not c
    return c
def grid(s):
    pts = []; j = 0; y = -50.0
    while y < 50:
        x = -50 + (s / 2 if j % 2 else 0)
        while x < 50:
            if inside(x, y, DOTS): pts.append((x, y))
            x += s
        y += s * 0.866; j += 1
    return pts
lo, hi = 0.6, 3.0                                           # the widest spacing that still has room for 2,550
for _ in range(40):
    m = (lo + hi) / 2
    if len(grid(m)) >= 2550: lo = m
    else: hi = m
ALL = grid(lo); rnd = random.Random(1696); rnd.shuffle(ALL); CROWD = ALL[:2550]
def scatter(n, dmin, seed):
    r = random.Random(seed); pts = []; big = inset(OUT, 6.0)
    while len(pts) < n:
        p = (r.uniform(-40, 40), r.uniform(-40, 42))
        if inside(*p, big) and all(math.hypot(p[0] - q[0], p[1] - q[1]) > dmin for q in pts): pts.append(p)
    return pts
CY = 43.0
def fort(cx, pts, red, r):
    T = lambda poly: P([(cx + x, CY + y) for x, y in poly])
    o.append(f'<polygon points="{T(OUT)}" fill="{INK}"/><polygon points="{T(IN)}" fill="none" stroke="{SOFT}" stroke-width="0.5"/>')
    for i, (x, y) in enumerate(pts): o.append(f'<circle cx="{cx+x:.2f}" cy="{CY+y:.2f}" r="{r*(1.9 if i < red and len(pts) > 99 else 1)}" fill="{RED if i < red else "#fff"}"/>')
def lab(cx, a, ls):
    text(o, cx, 90.6, a, 5.2, 'middle', 'Oswald', 700, INK, ls=0.4)
    for i, l in enumerate(ls): text(o, cx, 95.8 + 4.5 * i, l, 3.9, 'middle', 'Newsreader', 400, INK)
fort(52, CROWD, 50, 0.46); lab(52, 'MARCH 1696: 2,550', ('Fifty Portuguese soldiers, and 2,500 of the', 'townspeople who could carry arms'))
def name(cx, p, s, side=1):                                # a person whom the story names or singles out: a ring, and the word beside it
    x, y = cx + p[0], CY + p[1]; o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="2.3" fill="none" stroke="#fff" stroke-width="0.4"/>')
    text(o, x + side * 3.4, y + 1.3, s, 3.7, 'start' if side > 0 else 'end', 'Newsreader', 400, '#fff', True)
MID = scatter(22, 9, 5); fort(156, MID, 1, 1.35); lab(156, 'SEPTEMBER 1697: 22', ('Seventeen Swahili, the prince among them; four', 'other Africans; a boy. And a few women, not counted'))
END = scatter(15, 11, 12); NAMES = os.environ.get('NAMES', '8,0').split(',')
fort(260, END, 9, 1.35); lab(260, '12 DECEMBER 1698: 15', ('Nine Portuguese, three Indians,', 'two African women and a boy'))
name(156, MID[0], 'the boy'); name(156, MID[int(NAMES[0])], 'Prince Dau'); name(260, END[int(NAMES[1])], 'the governor')
print([(i, round(a), round(b)) for i, (a, b) in enumerate(MID)], [(i, round(a), round(b)) for i, (a, b) in enumerate(END[:9])])
print(len(CROWD), 'dots, spacing', round(lo, 2)); finish(o, sys.argv[1], 'inside')

"""Page 10: one man going up through black water with everybody's letters in his socks. 124 x 366 mm, on black. Ours; no photograph of the swim exists. python3 -P art/n10_swimmer.py images"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from flat import *
W, H = 124, 366; R = random.Random(11); o = []; BODY = CREAM; SH = mix(.72)
def limb(pts, ws, fill, k=10, stroke=None, w=0, cap=True):       # a limb: middle line and half widths
    P = smooth([(x, y, ) for x, y in pts], k, False); Q = smooth([(i, v) for i, v in enumerate(ws)], k, False); n = len(P); L, Rr = [], []
    for i, (x, y) in enumerate(P):
        a, b = P[max(0, i - 1)], P[min(n - 1, i + 1)]; dx, dy = b[0] - a[0], b[1] - a[1]; m = math.hypot(dx, dy) or 1; h = Q[i][1]; L.append((x - dy / m * h, y + dx / m * h)); Rr.append((x + dy / m * h, y - dx / m * h))
    return shape(L + Rr[::-1], fill, stroke, w), P, L, Rr
# the light above, and the way to it
for r, c in ((34, .07), (27, .13), (20.5, .22)): o.append(circ(86, 36, r, mix(c)))
o.append(circ(86, 36, 14, CREAM))
# arms, reaching up (farther off, so thinner)
for pts, ws in (([(55, 184), (48.5, 164), (50, 144), (62, 121), (74, 100)], [4.0, 6.0, 5.0, 4.0, 2.6]), ([(72, 184), (79.5, 163), (86, 144), (86, 121), (82, 99)], [4.0, 6.0, 5.0, 4.0, 2.6])): o.append(limb(pts, ws, BODY)[0])
o += [blob([(72, 102), (72.6, 92), (76.4, 84), (79, 86), (78, 94), (77.4, 102)], BODY, k=8), blob([(79.6, 101), (80, 92), (82.6, 82.6), (85.4, 84), (85.4, 93), (85, 101)], BODY, k=8)]
# the trunk in its overalls, and the head thrown back
o.append(blob([(44, 168), (51, 160), (63, 157), (75, 159), (84, 167), (82, 186), (78, 206), (82, 226), (85, 244), (74, 254), (62, 252), (50, 254), (39.5, 246), (42, 226), (46.5, 206), (45, 188)], BODY, k=10))
o.append(blob([(57, 161), (56.4, 148), (58, 139), (65, 134.4), (72, 138), (74, 147), (73, 161)], BODY, INK, 1.0, k=10))
o.append(blob([(56.2, 152), (55.6, 143), (58.4, 135), (65.4, 131.2), (72.6, 135), (75, 143), (74.2, 152), (69.6, 156.5), (64.6, 157.6), (59.8, 156.2)], mix(.34), k=10))       # hair, seen from below and behind
o += [blob([(55.8, 149), (53.4, 147), (53.2, 151.4), (55.4, 154)], BODY, k=6), blob([(74.6, 149), (77, 147), (77.2, 151.4), (75, 154)], BODY, k=6), curve([(60, 139), (64.5, 136.6), (69.6, 138.6)], .7, INK), curve([(59, 145), (65, 142.4), (71.6, 145)], .7, INK)]
# legs: one long, one kicking
lg = [(54.5, 234), (48.5, 266), (44, 292), (37, 330), (33, 352)]; rg = [(70.5, 234), (79, 262), (92, 284), (91, 314), (85, 338)]
for L in (lg, rg): o.append(limb(L[:4], [10.5, 12.2, 9.8, 8], BODY)[0])
o.append(curve([(62.4, 252), (62.2, 244), (62.6, 234)], .9, INK)); o.append(curve([(46.8, 207.5), (62, 211.5), (77.6, 207)], 1.5, INK)); o.append(curve([(63, 212), (62.4, 190), (64, 166)], .7, INK))
o += [curve([(48, 262), (54, 259), (59, 261)], .7, INK), curve([(74, 259), (80, 257), (86, 260)], .7, INK), curve([(52, 181), (56, 186), (57, 194)], .7, INK), curve([(75, 180), (71, 186), (70, 193)], .7, INK)]
def sock(pts, ws, foot, seed):
    r = random.Random(seed); top = pts[0]; a = math.atan2(pts[1][1] - pts[0][1], pts[1][0] - pts[0][0]) - math.pi / 2; c, s = math.cos(a), math.sin(a); T = lambda u, v: (top[0] + u * c - v * s, top[1] + u * s + v * c); out = []; w0 = ws[0]
    sheets = []
    for i in range(7):        # the letters, standing up out of the cuff
        x = -w0 + 2 * w0 * (i + .5) / 7 + r.uniform(-.8, .8); b = math.radians(x / w0 * 24 + r.uniform(-5, 5)); w = r.uniform(8.5, 11); h = r.uniform(15, 25); rot = lambda u, v: T(x + u * math.cos(b) - v * math.sin(b), 9 + u * math.sin(b) + v * math.cos(b))
        it = [shape([rot(-w / 2, 0), rot(-w / 2, -h - 6), rot(w / 2, -h - 6), rot(w / 2, 0)], WHITE if i % 2 else CREAM, INK, .75)]
        for j in range(3): yy = -h - 2.6 + 3.1 * j; e = w * r.uniform(.5, .8); it.append(line([rot(-w * .36, yy), rot(-w * .36 + e, yy)], .6, INK))
        sheets.append((r.random(), ''.join(it)))
    out += [x for _, x in sorted(sheets)]
    sh, P, L, Rr = limb(pts, ws, RED, k=12); out.append(sh); out.append(foot)
    out += [line([T(x, -1), T(x * 1.03, 7.5)], .7, INK) for x in [(-w0 + 1.6) + (2 * w0 - 3.2) * i / 8 for i in range(9)]]; out.append(curve([T(-w0 * 1.02, 8.5), T(0, 10.4), T(w0 * 1.02, 8.5)], 1.1, INK))
    n = len(P)
    for f, side in ((.34, -1), (.44, 1), (.56, -1), (.64, .6)):       # the corners of letters pressing through the wool
        i = int(f * n); x, y = P[i]; h = ws[1] * .46 * side; g = 3.4; out.append(line([(x + h - g, y + g * .6), (x + h, y - g * .5), (x + h + g, y + g * .9)], .9, INK))
    return out
o += sock([(43.5, 288), (41.4, 304), (37.4, 322), (33.4, 338)], [13.2, 14.4, 11.4, 7.6], blob([(25.4, 336), (24, 345), (20.5, 355), (20, 363), (24, 365.4), (30, 361), (37.4, 351), (41, 342), (40.6, 335)], RED, k=9), 5)
o += sock([(91.4, 286), (94, 302), (92, 320), (87, 336)], [13.0, 14.2, 11.2, 7.4], blob([(79.8, 333), (78.6, 342), (76, 351), (77, 359), (81.4, 360), (88, 353), (93.6, 345), (95, 337), (94, 332)], RED, k=9), 9)
# the air he lets go: small at the mouth, bigger as it rises
for x, y, r in ((52, 138, 1.6), (47, 130, 2.0), (50, 121, 1.5), (44, 113, 2.6), (50, 102, 3.2), (42, 92, 2.4), (52, 82, 4.2), (60, 70, 3.0), (50, 60, 5.2), (63, 50, 3.6), (40, 46, 3.0), (54, 30, 6.4), (38, 22, 4.2), (68, 14, 4.8), (30, 70, 2.0), (106, 74, 2.4), (100, 96, 1.7), (110, 120, 1.5), (30, 9, 2.6)): o.append(circ(x, y, r, 'none', CREAM, .8)); o.append(f'<path d="M{x - r * .45:.2f} {y - r * .25:.2f}A{r * .55:.2f} {r * .55:.2f} 0 0 1 {x + r * .05:.2f} {y - r * .55:.2f}" fill="none" stroke="{CREAM}" stroke-width=".6"/>')
save('n10-swimmer', W, H, o)

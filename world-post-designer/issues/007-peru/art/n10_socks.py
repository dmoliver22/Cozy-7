"""Page 10: a swimmer's legs, going up; the letters of twenty-two men in two socks. 124 x 366 mm, on black. Ours; no photograph of the swim exists. python3 -P art/n10_socks.py images"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from flat import *
W, H = 124, 366; R = random.Random(8); o = []; SK = mix(.62)
def leg(cx, lean, up):
    def T(x, y): t = y / H; return (cx + x + lean * (t - .5) * 26, y * .93 + up)
    L = [(-19, -40), (-18.5, 12), (-20.5, 34), (-23.5, 68), (-22.5, 100), (-17, 140), (-12, 180)]; Rr = [(18, -40), (17.5, 12), (20.5, 30), (25, 62), (23.5, 96), (17, 140), (12, 180)]
    out = [blob([T(*p) for p in L + Rr[::-1]], SK, k=12)]
    top = 112
    # the letters, standing up out of the cuff, behind the sock's edge
    papers = []
    n = 6 if cx < W / 2 else 5
    for i in range(n):
        x = -21 + 42 * (i + .5) / n + R.uniform(-1, 1); a = math.radians((x / 21) * 15 + R.uniform(-5, 5)); w = R.uniform(13, 17); h = R.uniform(30, 50); y0 = top + 26
        q = [(-w / 2, 0), (-w / 2, -h), (w / 2, -h), (w / 2, 0)]; rot = lambda p: T(x + p[0] * math.cos(a) - p[1] * math.sin(a), y0 + p[0] * math.sin(a) + p[1] * math.cos(a))
        it = [shape([rot(p) for p in q], CREAM if i % 2 else WHITE, INK, .9)]
        for j in range(3, int(h - 6), 4):
            ln = w * R.uniform(.55, .8) if j < 7 else w * .8; x0 = -w * .4; pts = [(x0 + ln * s / 10, -h + j + .55 * math.sin(s * 2.3 + j) * R.uniform(.5, 1)) for s in range(11)]; it.append(line(smooth([rot(p) for p in pts], 4, False), .5, INK))
        papers.append((R.random(), ''.join(it)))
    out += [p for _, p in sorted(papers)]
    # the sock: a ribbed cuff, the calf with bulges where the paper is, the heel, the pointed foot
    l = [(-25, top), (-26.5, top + 22), (-28, top + 44), (-25.5, top + 66), (-21, top + 92), (-16.5, top + 120), (-14.5, top + 146), (-17.5, top + 164), (-17.5, top + 184), (-15, top + 212), (-10.5, top + 232), (-5.5, top + 244), (0, top + 248)]
    r = [(26, top), (28, top + 20), (29.5, top + 42), (26, top + 66), (20, top + 94), (15.5, top + 122), (14, top + 146), (17, top + 164), (19, top + 190), (17, top + 216), (11, top + 234), (6, top + 245), (0, top + 248)]
    body = smooth([T(*p) for p in l], 10, False) + smooth([T(*p) for p in r], 10, False)[::-1]; cid = 'k%d' % cx
    rib = [line([T(x, top - 2), T(x * 1.06, top + 19)], .8, INK) for x in range(-24, 27, 4)]
    fold = [curve([T(-27, top + 21), T(0, top + 25), T(29, top + 20)], 1.3, INK)]
    heel = [blob([T(-17, top + 152), T(0, top + 168), T(17, top + 152), T(20, top + 172), T(13, top + 190), T(0, top + 196), T(-13, top + 190), T(-20, top + 172)], INK if 0 else mix(.0), k=8)]
    toe = [shape([T(-24, top + 226), T(-8, top + 221), T(8, top + 221), T(24, top + 226), T(24, top + 262), T(-24, top + 262)], INK)]
    edge = [curve([T(-17, top + 226), T(0, top + 220), T(17, top + 226)], 1.0, RED)]
    # the corners of more letters, showing through the wool
    sh = []
    for (x, y, a, w, h) in ((-9, 40, -12, 20, 15), (11, 52, 9, 19, 14), (-4, 74, 20, 17, 13), (6, 96, -8, 14, 12)):
        c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); q = [T(x + u * c - v * s, top + y + u * s + v * c) for u, v in ((-w / 2, h / 2), (-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2))]; sh += [line(q, .9, INK), line([q[1], T(x + 1, top + y + 1), q[2]], .6, INK)]
    out += [shape(body, RED), clip(cid, body, rib + fold + sh + toe[:0] + [blob([T(-20, top + 156), T(0, top + 170), T(20, top + 156), T(22, top + 176), T(12, top + 192), T(0, top + 196), T(-12, top + 192), T(-22, top + 176)], CREAM), shape([T(-24, top + 228), T(0, top + 222), T(24, top + 228), T(24, top + 264), T(-24, top + 264)], CREAM)])]
    return out
o += leg(33, .25, -10) + leg(86, -.25, 12)
for x, y, r in ((62, 30, 2.6), (58, 52, 1.5), (66, 66, 1.1), (61, 250, 2.2), (65, 268, 1.3), (60, 300, 1.7), (8, 232, 1.4), (116, 268, 1.8), (118, 290, 1.1)): o.append(circ(x, y, r, 'none', CREAM, .5))
save('n10-socks', W, H, o)

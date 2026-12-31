"""Page 12: what the dog of 1771 wore home, as an engraving. Rope, his owner's tag, the charm, the silver. Characters: Yuji Boku (OFL).
PYTHONPATH=../010-china/art python3 -P art/n12_collar.py images"""
import sys, math, random, brush
O = sys.argv[1]; INK = '#141211'; W, H = 312, 280; random.seed(1771); out = []
f2 = lambda p: '%.2f %.2f' % p
def ribbon(pts, ws):
    """a line whose width changes: polygon round the points"""
    L, R = [], []
    for i, (x, y) in enumerate(pts):
        a, b = pts[max(0, i - 1)], pts[min(len(pts) - 1, i + 1)]; dx, dy = b[0] - a[0], b[1] - a[1]; q = math.hypot(dx, dy) or 1; h = ws[i] / 2
        L.append((x - dy / q * h, y + dx / q * h)); R.append((x + dy / q * h, y - dx / q * h))
    return 'M' + 'L'.join(map(f2, L + R[::-1])) + 'Z'
def path(d, fill=INK, extra=''): out.append(f'<path d="{d}" fill="{fill}" {extra}/>')
# --- the rope: a U, a superellipse open at the top
A, B, CX, CY, N = 147.5, 153.0, 156.0, -2.0, 4.6
C = []
for i in range(4001):
    a = math.pi * (1 - i / 4000); c, s = math.cos(a), math.sin(a); C.append((CX + math.copysign(abs(c) ** (2 / N), c) * A, CY + abs(s) ** (2 / N) * B))
acc = [0]
for p, q in zip(C, C[1:]): acc.append(acc[-1] + math.dist(p, q))
LEN = acc[-1]; j = 0
import bisect
def at(s):
    s = min(max(s, 0), LEN); i = min(max(bisect.bisect_left(acc, s), 1), 4000); t = (s - acc[i - 1]) / ((acc[i] - acc[i - 1]) or 1); p, q = C[i - 1], C[i]
    d = math.dist(p, q) or 1; return (p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t), (-(q[1] - p[1]) / d, (q[0] - p[0]) / d)
def loc(s, t): (x, y), (nx, ny) = at(s); return (x + nx * t, y + ny * t)
RW, PI, K = 13.5, 11.5, 15; n = int(LEN / PI) + 2
for k in range(-1, n):
    for m in range(K):
        u = (m + .5) / K; pts, ws = [], []                                                             # u: across one strand, 0 and 1 are the grooves
        for i in range(15):
            v = -1 + 2 * i / 14; s = (k + u) * PI + v * PI * .62 + math.sin(v * math.pi) * .8; t = v * RW / 2 * (1 - .10 * abs(2 * u - 1) ** 3)
            if not 0 <= s <= LEN: continue
            groove = abs(2 * u - 1) ** 3; side = max(0, v) ** 1.6; light = math.exp(-((v + .35) / .28) ** 2) * (1 - groove)
            pts.append(loc(s, t)); ws.append(max(.10, .17 + .66 * groove + .30 * side - .26 * light + random.uniform(-.03, .03)))
        if len(pts) > 2: path(ribbon(pts, ws))
for v in (-1, 1): path(ribbon([loc(LEN * i / 600, v * RW / 2 * (.985 + .03 * math.sin(i * LEN / 600 / PI * 2 * math.pi + v))) for i in range(601)], [.5] * 601))
for _ in range(120):                                                                                    # loose straw
    s = random.uniform(8, LEN - 8); v = random.choice((-1, 1)); a = random.uniform(2, 6.5); path(ribbon([loc(s, v * RW * .47), loc(s + a * .6, v * (RW * .5 + a * .22)), loc(s + a, v * (RW * .5 + a * random.uniform(.25, .7)))], [.3, .24, .08]))
def ball(cx, cy, r, sq=1.0, tilt=0.0, pitch=.86):
    path(ribbon([(cx + r * math.cos(a) * (1 + .03 * math.sin(3 * a + tilt)), cy + r * sq * math.sin(a)) for a in [i * math.pi / 36 for i in range(73)]], [.42] * 73))
    k = int(r * sq * 2 / pitch)
    for i in range(1, k):
        y = -r * sq + i * 2 * r * sq / k; hw = r * math.sqrt(max(0, 1 - (y / (r * sq)) ** 2)) * .985; P, w = [], []
        for q in range(25):
            x = -hw + 2 * hw * q / 24; nx, ny = x / r, y / (r * sq); nz = math.sqrt(max(0, 1 - nx * nx - ny * ny)); d = max(0, -.50 * nx - .60 * ny + .62 * nz); sh = max(0, 1 - d) ** 1.25 - .5 * math.exp(-((d - .99) / .05) ** 2)
            P.append((cx + x, cy + y + .5 * math.sin((x / r) * 1.5) * 0 + r * .10 * (1 - (x / r) ** 2) * (y / r))); w.append(max(.05, min(.80, .9 * sh)))
        path(ribbon(P, w))
def cord(x0, y0, x1, y1, w=1.5):
    L = math.dist((x0, y0), (x1, y1)); ux, uy = (x1 - x0) / L, (y1 - y0) / L; path(f'M{x0 - w/2:.2f} {y0:.2f}L{x0 + w/2:.2f} {y0:.2f}L{x1 + w/2:.2f} {y1:.2f}L{x1 - w/2:.2f} {y1:.2f}Z', '#fff')
    for i in range(int(L / 1.5)): a = i * 1.5; path(ribbon([(x0 + ux * a - w / 2, y0 + uy * a), (x0 + ux * (a + 1.7) + w / 2, y0 + uy * (a + 1.7))], [.34, .34]))
    for v in (-1, 1): path(ribbon([(x0 + v * w / 2, y0), (x1 + v * w / 2, y1)], [.3, .3]))
def halo(ch, x, y, s, w=26): d, _ = brush.glyph(ch); k = s / 1000; out.append(f'<path transform="translate({x:.2f} {y:.2f}) scale({k:.5f})" d="{d}" fill="{INK}" stroke="#fff" stroke-width="{w}" paint-order="stroke" stroke-linejoin="round"/>')
YB = CY + B + RW / 2                                                                                     # the under side of the rope at the bottom
def ropey(x): return min((abs(p[0] - x), p[1]) for p in C if p[1] > CY + B * .6)[1] + RW / 2 - .3
def wraps(x):
    YB = ropey(x)
    for i in range(7): path(f'M{x - 5 + i * 1.55:.2f} {YB - RW - .6:.2f}q1.4 {RW / 2:.2f} 0 {RW + 1.2:.2f}l1.25 0q1.4 {-RW / 2:.2f} 0 {-RW - 1.2:.2f}Z', '#fff', f'stroke="{INK}" stroke-width=".34"')
# --- the tag
tx, ty, tw, th = 22, YB + 20, 31, 98; wraps(tx + tw / 2); cord(tx + tw / 2, ropey(tx + tw / 2), tx + tw / 2, ty + 9.5)
tag = f'M{tx + 8} {ty}L{tx + tw - 8} {ty}L{tx + tw} {ty + 9}L{tx + tw} {ty + th}L{tx} {ty + th}L{tx} {ty + 9}Z'
path(tag, '#fff', f'stroke="{INK}" stroke-width=".7"')
out.append(f'<clipPath id="t"><path d="{tag}"/></clipPath><g clip-path="url(#t)">')
for i in range(20):
    x = tx + 1 + i * 1.54; kx, ky = tx + 23, ty + 88; P, w = [], []
    for q in range(60):
        y = ty + q * th / 59; g = math.exp(-((y - ky) / 9) ** 2); d = x - kx; push = (math.copysign(2.6, d) * math.exp(-abs(d) / 5)) * g; P.append((x + push + .9 * math.sin(y / 23 + i * .16), y)); w.append(.12 + .16 * (.5 + .5 * math.sin(y / 9 + i * 1.7)) + (.14 if i % 5 == 0 else 0))
    path(ribbon(P, w))
path(f'M{tx + tw - 1.6} {ty}h1.6v{th}h-1.6Z')
out.append('</g>'); path(f'M{tx + tw / 2 - 2.6} {ty + 9}a2.6 2.6 0 1 0 5.2 0a2.6 2.6 0 1 0 -5.2 0Z', INK); cord(tx + tw / 2, ropey(tx + tw / 2), tx + tw / 2, ty + 8.6)
for i, ch in enumerate('高田善兵衛'): halo(ch, tx + 6.5, ty + 14.5 + i * 16.2, 17)
# --- the charm: a folded paper
cx, cy, cw, ch_ = 122, YB + 16, 31, 92; wraps(cx + cw / 2); cord(cx + cw / 2, YB, cx + cw / 2, cy + 2)
path(f'M{cx} {cy}L{cx + cw} {cy + 1.5}L{cx + cw - .8} {cy + ch_}L{cx + .6} {cy + ch_ - 1.4}Z', '#fff', f'stroke="{INK}" stroke-width=".7"')
path(f'M{cx} {cy}L{cx + cw} {cy + 1.5}L{cx + cw * .52} {cy + 12}Z', '#fff', f'stroke="{INK}" stroke-width=".6"')
for i in range(12): a = i / 12; path(ribbon([(cx + cw * .52 + (cw * .48) * a, cy + 12 - 10.5 * a), (cx + cw * .52 + (cw * .48) * a + .4, cy + 12 - 10.5 * a + 4.2 * (1 - a) + 1.2)], [.32, .08]))
for i in range(int(ch_ / 1.1)): y = cy + 3 + i * 1.1; path(ribbon([(cx + cw - .5, y), (cx + cw - 3.6 - 1.4 * math.sin(i * .5), y + .3)], [.34, .05]))
path(ribbon([(cx + 4.6, cy + 7), (cx + 4.8, cy + ch_ - 1.4)], [.22, .22]))
for i, c in enumerate('御祓'): halo(c, cx + 6, cy + 28 + i * 25, 21.5, 0)
# --- the silver
sx = 230; wraps(sx); Z = 1.28; cord(sx, ropey(sx), sx, YB + 12)
for x, y, r, q in [(x * Z, y * Z, r * Z, q) for x, y, r, q in [(0, 16, 8.6, .86), (-10.5, 28.5, 7.6, .9), (8.8, 30.5, 9.0, .84), (-3.6, 42.5, 8.2, .9), (13.2, 47, 6.4, .95), (-14, 45.5, 5.2, .95), (4.4, 58, 7.0, .88), (-8.2, 60, 6.0, .92)]][::-1]:
    d = 'M%.2f %.2fa%.2f %.2f 0 1 0 %.2f 0a%.2f %.2f 0 1 0 %.2f 0Z' % (sx + x - r, YB + y, r, r * q, 2 * r, r, r * q, -2 * r); path(d, '#fff'); ball(sx + x, YB + y, r, q, x)
    path('M%.2f %.2fa.9 .7 0 1 0 1.8 0a.9 .7 0 1 0 -1.8 0Z' % (sx + x - .9, YB + y - r * q * .55))
open(f'{O}/n12-collar.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}mm" height="{H}mm">{"".join(out)}</svg>'); print(len(out), LEN, YB)

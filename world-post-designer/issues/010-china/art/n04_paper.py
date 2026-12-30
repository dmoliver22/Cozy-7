"""A paper man coming in through the roof and growing. Drawn by The World Post. python3 -I n04_paper.py out.svg"""
import sys, math, random
W, H = 312, 285
def rough(pts, amp, step, rnd):
    out = []
    for (x0, y0), (x1, y1) in zip(pts, pts[1:] + pts[:1]):
        n = max(1, round(math.hypot(x1 - x0, y1 - y0) / step))
        for i in range(n):
            t = i / n; out.append((x0 + (x1 - x0) * t + rnd.uniform(-amp, amp), y0 + (y1 - y0) * t + rnd.uniform(-amp, amp)))
    return out
def arc(cx, cy, rx, ry, a0, a1, n):
    return [(cx + rx * math.cos(math.radians(a0 + (a1 - a0) * i / n)), cy + ry * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]
P = lambda p: 'M' + 'L'.join(f'{x:.2f} {y:.2f}' for x, y in p) + 'Z'
def fringe(x0, y0, x1, y1, n, dx, dy):
    """a row of V cuts along an edge"""
    out = []
    for i in range(n):
        t = (i + 0.5) / n; u = (i + 1) / n
        out += [(x0 + (x1 - x0) * t + dx, y0 + (y1 - y0) * t + dy), (x0 + (x1 - x0) * u, y0 + (y1 - y0) * u)]
    return out
def man(seed):
    """cut as such figures are cut: the paper folded down the middle, the shape cut once, the fold opened. Units: about 100 wide, 128 high, centre 0,0"""
    r = random.Random(seed)
    half = [(0, -64), (3.2, -64), (3.6, -59.5)] + arc(0, -48, 11.4, 12, -68, 66, 14) + [(3.8, -36), (4.2, -32.5), (15, -31), (30, -34.5), (49, -42)]
    half += [(50.5, -40)] + fringe(50.5, -40, 45, -8, 5, -5.5, -1) + [(33, -13), (17.5, -10.5), (17, 2), (21, 22), (28, 45)]
    half += fringe(28, 45, 0, 49.5, 5, -0.2, -5)[:-1]
    half = [p for p in half]
    legs = [(5, 47), (5.5, 60), (4, 63.5), (14, 63.5), (13.5, 60), (14.5, 45)]
    left = [(-x, y) for x, y in half[::-1] if x > 0]
    body = rough(half + [(0, 49.5)] + left, 0.16, 4, r)
    holes = []
    for s in (1, -1):
        holes.append([(s * 2.6, -49.2), (s * 5.4, -51), (s * 8.4, -49.6), (s * 5.4, -48.2)])
        holes.append([(s * 24, -28.5), (s * 40, -33), (s * 38.5, -29.5), (s * 25, -25)])
        holes.append([(s * 26, -21.5), (s * 38.5, -25), (s * 37.4, -21.8), (s * 26.5, -18.4)])
        holes.append([(s * 9, 6), (s * 13, 8.5), (s * 16.5, 22), (s * 12, 19)])
        holes.append([(s * 11, 26), (s * 16, 29), (s * 20.5, 40), (s * 14.5, 38)])
    holes.append([(0, -43.4), (2.2, -41.6), (0, -39.8), (-2.2, -41.6)])
    for i, y in enumerate((-22, -9, 5, 20, 35)):
        a = 3.4 + i * 0.5; holes.append([(0, y - a * 1.35), (a, y), (0, y + a * 1.35), (-a, y)])
    feet = [rough([(s * x, y) for x, y in legs], 0.15, 5, r) for s in (1, -1)]
    return P(body) + ''.join(P(rough(h, 0.12, 6, r)) for h in holes), ''.join(P(f) for f in feet)
# down through the dark: x, y, height in mm, turn, lean
fall = [(286, 14, 11, 38, 10), (258, 24, 17, -24, 8), (280, 50, 27, 28, -6), (232, 62, 42, -30, 9), (262, 112, 64, 16, -6), (119, 142, 232, -16, 4)]
defs = ('<linearGradient id="g" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#e6dcc6"/><stop offset=".3" stop-color="#faf4e6"/><stop offset=".497" stop-color="#fffdf7"/><stop offset=".503" stop-color="#d3cbbb"/><stop offset=".72" stop-color="#f3eee2"/><stop offset="1" stop-color="#faf4e6"/></linearGradient>'
        '<filter id="s" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="2.2"/></filter>')
out = ''
for i, (x, y, h, turn, lean) in enumerate(fall):
    d, feet = man(i + 1); k = h / 128; t = f'translate({x} {y}) rotate({turn}) skewX({lean}) scale({k:.4f})'
    out += f'<g transform="translate({2 + h * .03:.1f} {2 + h * .035:.1f})"><path transform="{t}" d="{feet}{d}" fill="#000" fill-rule="nonzero" opacity=".8" filter="url(#s)"/></g>' if h > 200 else ''
    out += f'<g transform="{t}"><path d="{feet}" fill="#d3cbbb"/><path d="{d}" fill="url(#g)" fill-rule="evenodd"/></g>'
open(sys.argv[1], 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}"><defs>{defs}</defs><rect width="{W}" height="{H}" fill="#141211"/>{out}</svg>')

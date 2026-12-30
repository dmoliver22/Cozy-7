"""Page 2: a thousand people outside, and the 290 behind him. Every figure is counted. python3 -I n02_people.py <images>"""
import sys, random, math
O = sys.argv[1]; INK = '#141211'; random.seed(1923)
def poly(p): return 'M' + 'L'.join('%.2f %.2f' % q for q in p) + 'Z'
def disc(x, y, r): return f'M{x-r:.2f} {y:.2f}a{r:.2f} {r:.2f} 0 1 0 {2*r:.2f} 0a{r:.2f} {r:.2f} 0 1 0 {-2*r:.2f} 0Z'
B = [[(-1.0, -7.6), (1.0, -7.6), (1.9, -6.9), (2.7, -3.9), (1.5, -3.6), (1.45, -5), (1.75, 0), (-1.75, 0), (-1.45, -5), (-1.5, -3.6), (-2.7, -3.9), (-1.9, -6.9)],                                   # long robe
     [(-1.1, -7.6), (1.1, -7.6), (1.9, -6.8), (2.3, -3.8), (1.45, -3.7), (1.35, -4.6), (1.6, 0), (.5, 0), (0, -3.2), (-.5, 0), (-1.6, 0), (-1.35, -4.6), (-1.45, -3.7), (-2.3, -3.8), (-1.9, -6.8)],       # short coat, legs
     [(-1.1, -7.6), (1.0, -7.6), (1.7, -7.2), (2.9, -10.6), (3.7, -10.3), (2.5, -6.0), (1.5, -5.2), (2.0, 0), (.9, 0), (.1, -3.2), (-1.1, 0), (-2.2, 0), (-1.4, -4.4), (-1.5, -3.6), (-2.5, -3.9), (-1.9, -6.8)]]  # arm up
def person(x, y, k, s, kind, pole):
    f = random.choice((-1, 1)); T = lambda p: [(x + f * a * s * k, y + b * s * k) for a, b in p]; d = poly(T(B[kind])) + disc(x + f * random.uniform(-.25, .25) * s, y - 8.9 * s * k, 1.22 * s * k)
    if pole:
        h = random.uniform(13.5, 18.5); t = random.uniform(-.32, .32); a = (2.5 if kind < 2 else 3.2); q = [(a - .17, -2.2), (a + .17, -2.2), (a + .17 + h * math.sin(t), -2.2 - h * math.cos(t)), (a - .17 + h * math.sin(t), -2.2 - h * math.cos(t))]; d += poly(T(q))
    return d
def svg(n, w, h, d, c=INK): open(f'{O}/{n}.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}mm" height="{h}mm"><path fill="{c}" d="{d}"/></svg>')
def scatter(n, inside, box, k):
    """n points, none on top of another: of k random places the one farthest from its neighbours (rows count for less than columns)"""
    pts = []; cell = {}
    def near(x, y):
        b = 99; cx, cy = int(x // 6), int(y // 6)
        for i in range(cx - 1, cx + 2):
            for j in range(cy - 1, cy + 2):
                for a, c in cell.get((i, j), ()): b = min(b, math.hypot(x - a, (y - c) * 1.15))
        return b
    while len(pts) < n:
        best = None
        for _ in range(k):
            x, y = random.uniform(box[0], box[2]), random.uniform(box[1], box[3])
            if inside(x, y):
                d = near(x, y)
                if best is None or d > best[0]: best = (d, x, y)
        if best: pts.append(best[1:]); cell.setdefault((int(best[1] // 6), int(best[2] // 6)), []).append(best[1:])
    return sorted(pts, key=lambda p: p[1])
W, H = 312, 84; S = .76
edge = lambda x: 24 + 9 * math.sin(x / 47 + 1) * math.sin(x / 19) + 5 * math.sin(x / 11)                                   # the back of the crowd is ragged, the front is a line
P = scatter(1000, lambda x, y: y > edge(x) or random.random() < .05, (2.6, 14, W - 2.8, H - .4), 26); assert len(P) == 1000
svg('n02-crowd', W, H, ''.join(person(x, y, random.uniform(.93, 1.07), S, random.choices((0, 1, 2), (3, 5, 2))[0], random.random() < .34) for x, y in P))
w, h = 182, 58; S = .9
P = scatter(290, lambda x, y: ((x - w / 2) / (w / 2 - 2.8)) ** 2 + ((y - 34) / 23.4) ** 2 < 1, (2.8, 10, w - 2.8, h - .4), 40); assert len(P) == 290
svg('n02-inside', w, h, ''.join(person(x, y, .62 if random.random() < .09 else random.uniform(.94, 1.04), S, random.choice((0, 0, 1)), False) for x, y in P), '#B5121B')

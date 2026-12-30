"""Page 15: thirty children round a pond (hers in black, his in red, in the order of the Jinkoki, NDL 3508170 frame 47), the coin trick, and two small prints from the same book, cleaned.
python3 -I n15_games.py <dl-E2> <images>"""
import sys, math, random, numpy as np
from PIL import Image, ImageDraw, ImageFilter
D, O = sys.argv[1:3]; K, C, R = '#141211', '#faf4e6', '#B5121B'; r = random.Random(1634)
RING = 'TTSTTTSSSSSTTSSTTTTSTSSSTSSTTS'; assert len(RING) == 30 and RING.count('T') == 15
def count(alive, start, stop):                                                          # every tenth child is out
    a = alive[alive.index(start):] + alive[:alive.index(start)]; out = []
    while len(a) > stop: a = a[9 % len(a):] + a[:9 % len(a)]; out.append(a.pop(0))
    return a, out
a, o1 = count(list(range(1, 31)), 1, 16); assert all(RING[i - 1] == 'S' for i in o1) and len(o1) == 14; red = [i for i in a if RING[i - 1] == 'S']; assert red == [14]
b, o2 = count(sorted(a), 14, 1); assert b == [14] and all(RING[i - 1] == 'T' for i in o2); print(o1, o2)
def kid(x, y, col, n, f, arm, hair):
    """feet at x, y; 24 mm tall"""
    q = lambda *p: ' '.join(f'{x + f*a:.2f},{y - b:.2f}' for a, b in p); g = []
    for s in (-1.7, 1.7): g.append(f'<path d="M{x+s-1.3:.2f} {y:.2f} q1.3 -1.7 2.6 0 z" fill="{K}"/>')
    g.append(f'<polygon points="{q((-3.7,1),(3.7,1),(2.9,7.5),(3.1,14.4),(1.4,15.4),(-1.4,15.4),(-3.1,14.4),(-2.9,7.5))}" fill="{col}" stroke="{col}" stroke-width=".7" stroke-linejoin="round"/>')
    if arm == 0: P = [((-2.2,14.6),(-6.6,8.4),(-3.6,6.8),(-1.6,11)), ((2.2,14.6),(6.6,8.4),(3.6,6.8),(1.6,11))]
    elif arm == 1: P = [((-2.2,14.6),(-6.6,8.4),(-3.6,6.8),(-1.6,11)), ((1.6,14.8),(6.4,19),(8.2,16),(2.4,10.8))]
    else: P = [((-2.4,14.6),(-5.4,10.4),(-1.2,7.8),(1,9.6)), ((2.4,14.6),(5.4,10.4),(1.2,7.8),(-1,9.6))]
    for p in P: g.append(f'<polygon points="{q(*p)}" fill="{col}" stroke="{C}" stroke-width=".35" stroke-linejoin="round"/>')
    g.append(f'<polyline points="{q((-1.5,15.2),(.5,11.6),(1.6,15.2))}" fill="none" stroke="{C}" stroke-width=".55" stroke-linejoin="round"/><rect x="{x-3.05:.2f}" y="{y-9.6:.2f}" width="6.1" height="1.7" fill="{C}"/>')
    hx, hy = x, y - 19.2; g.append(f'<circle cx="{hx:.2f}" cy="{hy:.2f}" r="3.75" fill="#fff" stroke="{K}" stroke-width=".55"/>')
    if hair == 0: g.append(f'<path d="M{hx-1.9:.2f} {hy-3.1:.2f} q1.9 -1.4 3.8 0 q-.4 1.7 -1.9 1.7 q-1.5 0 -1.9 -1.7 z" fill="{K}"/><path d="M{hx:.2f} {hy-3.6:.2f} l-.8 -2.3 q.8 -.9 1.6 0 z" fill="{K}"/>')
    elif hair == 1: g.append(f'<path d="M{hx-3.8:.2f} {hy:.2f} a3.8 3.8 0 0 1 7.6 0 q-1.1 -2.1 -3.8 -2 q-2.7 -.1 -3.8 2 z" fill="{K}"/>')
    else: g.append(f'<path d="M{hx-3.8:.2f} {hy+.2:.2f} a3.8 3.8 0 0 1 2.2 -3.6 q.2 2.4 -2.2 3.6 z M{hx+3.8:.2f} {hy+.2:.2f} a3.8 3.8 0 0 0 -2.2 -3.6 q-.2 2.4 2.2 3.6 z" fill="{K}"/><circle cx="{hx:.2f}" cy="{hy-4.1:.2f}" r="1.25" fill="{K}"/>')
    for s in (-1.35, 1.35): g.append(f'<circle cx="{hx+s+f*.4:.2f}" cy="{hy+.7:.2f}" r=".38" fill="{K}"/>')
    g.append(f'<path d="M{hx+f*.4-.6:.2f} {hy+2.05:.2f} q.6 {r.choice((-.5,.45,.45))} 1.2 0" stroke="{K}" stroke-width=".3" fill="none"/>'); return ''.join(g)
W, H = 312, 268; CX, CY, AX, AY = 156, 134.5, 145, 120; o = []
pond = lambda k, w, da='': f'<ellipse cx="{CX}" cy="{CY-8}" rx="{(AX-17)*k:.1f}" ry="{(AY-20)*k:.1f}" fill="none" stroke="{K}" stroke-width="{w}" {da}/>'
o.append(f'<ellipse cx="{CX}" cy="{CY-8}" rx="{AX-17}" ry="{AY-20}" fill="{C}"/>' + pond(1, 1.1) + pond(.982, .3) + pond(.966, .25, 'stroke-dasharray="46 9 20 14 70 12"'))
N = 4000; pts = [(CX + AX*math.sin(2*math.pi*i/N), CY - AY*math.cos(2*math.pi*i/N)) for i in range(N + 1)]; L = [0]                 # equal steps along the ring, clockwise from the top
for p, q in zip(pts, pts[1:]): L.append(L[-1] + math.dist(p, q))
pos = []; j = 0
for i in range(30):
    t = (i - .5) * L[-1] / 30 % L[-1]; j = next(k for k in range(N) if L[k + 1] >= t); pos.append((pts[j][0], pts[j][1] + 12))
import json; json.dump([[round(x, 2), round(y, 2)] for x, y in pos], open(__file__.rsplit('/', 1)[0] + '/n15-ring.json', 'w'))
for i in sorted(range(30), key=lambda i: pos[i][1]): o.append(kid(pos[i][0], pos[i][1], K if RING[i] == 'T' else R, i + 1, 1 if pos[i][0] < CX else -1, r.choice((0, 0, 1, 2)), r.choice((0, 1, 2))))
x, y = pos[0]; o.append(f'<path d="M{x-2.6:.2f} {y+3.2:.2f} h5.2 l-2.6 -2.6 z" fill="{K}"/>')
open(O + '/n15-ring.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W*6}" height="{H*6}">{"".join(o)}</svg>')
# the coin trick: a hollow square of 28, and the same coins with one side kept and the rest packed beside it, 8 + 8 + 8 + 4
o = []; c = lambda x, y, f: f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2.35" fill="{f}" stroke="{K}" stroke-width=".5"/><rect x="{x-.6:.2f}" y="{y-.6:.2f}" width="1.2" height="1.2" fill="{C if f == K else K}"/>'; P = 5.7; n = 0
for i in range(8):
    for j in range(8):
        if i in (0, 7) or j in (0, 7): o.append(c(3 + i*P, 3 + j*P, K if i == 0 else '#fff')); n += 1
assert n == 28; o.append(f'<path d="M49 23 h7 m-2.4 -2.2 l2.6 2.2 l-2.6 2.2" fill="none" stroke="{K}" stroke-width=".9"/>'); m = 0
for col, k in enumerate((8, 8, 8, 4)):
    for j in range(k): o.append(c(63 + col*P, 3 + j*P, K if col == 0 else R if k == 4 else '#fff')); m += 1
assert m == 28; open(O + '/n15-coins.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 -9.6 84 65.14" width="1008" height="782">{"".join(o)}</svg>')
# the two prints: paper to white, line to ink, six times as large, both cut to one shape (98 x 76 mm); in the second, worm holes and a stroke of the text go
for n, box, clean in (('silkpic', (24, 93, 430, 408), ()), ('oilpic', (47, 51, 399, 324), ([(322, 20), (440, 20), (440, 175), (376, 175), (352, 150), (322, 140)], [(362, 170), (440, 170), (440, 330), (384, 330), (372, 250), (358, 205)]))):
    a = Image.open(f'{D}/{n}.jpg').convert('L'); d = ImageDraw.Draw(a)
    for p in clean: d.polygon(p, fill=202)
    bg = np.asarray(a.filter(ImageFilter.MedianFilter(5)).filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(14)).resize((a.width*6, a.height*6), Image.BICUBIC), 'float32')
    g = np.asarray(a.resize((a.width*6, a.height*6), Image.LANCZOS).filter(ImageFilter.GaussianBlur(2.4)), 'float32') / bg; t = np.clip((.775 - g) / .13 + .5, 0, 1); x = np.array((20, 18, 17)) + (255 - np.array((20, 18, 17))) * (1 - t[..., None])
    im = Image.fromarray(x.clip(0, 255).astype('uint8')).crop(tuple(v*6 for v in box)); im.quantize(24, dither=Image.Dither.NONE).save(f'{O}/n15-{n[:-3]}.png', optimize=True); print(im.size, round(im.width/im.height, 4))

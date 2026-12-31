"""Page 2: the 290 people he took in, so that a reader can count them. python3 -I n02_people.py <images>
Five rows of 58, none touching another: 44 columns filled (5 x 44 = 220 Koreans), 14 in outline (5 x 14 = 70 Chinese)."""
import sys, random, math
O = sys.argv[1]; RED = '#B5121B'; random.seed(1923)
def poly(p): return 'M' + 'L'.join('%.2f %.2f' % q for q in p) + 'Z'
def disc(x, y, r): return f'M{x-r:.2f} {y:.2f}a{r:.2f} {r:.2f} 0 1 0 {2*r:.2f} 0a{r:.2f} {r:.2f} 0 1 0 {-2*r:.2f} 0Z'
B = [[(-1.0, -7.6), (1.0, -7.6), (1.9, -6.9), (2.5, -3.9), (1.5, -3.6), (1.45, -5), (1.75, 0), (-1.75, 0), (-1.45, -5), (-1.5, -3.6), (-2.5, -3.9), (-1.9, -6.9)],   # long robe
     [(-1.1, -7.6), (1.1, -7.6), (1.9, -6.8), (2.3, -3.8), (1.45, -3.7), (1.35, -4.6), (1.6, 0), (.5, 0), (0, -3.2), (-.5, 0), (-1.6, 0), (-1.35, -4.6), (-1.45, -3.7), (-2.3, -3.8), (-1.9, -6.8)]]   # short coat, legs
H = 10.2                       # height of a grown figure in the drawing's own units
def person(x, y, s, kind, inset=0):
    f = random.choice((-1, 1)); lean = random.uniform(-.25, .25)
    return poly([(x + f * a * s, y + b * s) for a, b in B[kind]]) + disc(x + lean * s, y - 8.9 * s, 1.22 * s)
W, HT, COLS, ROWS, KOREANS = 312, 50, 58, 5, 44
GAP = 5.0; PX = (W - GAP) / COLS; PY = HT / ROWS; full, line = '', ''; n = [0, 0]
for r in range(ROWS):
    for c in range(COLS):
        grown = random.random() > .1; s = (random.uniform(.8, .88) if grown else random.uniform(.5, .62))
        x = PX * (c + .5) + random.uniform(-.3, .3) + (GAP if c >= KOREANS else 0); y = PY * (r + 1) - .5 + random.uniform(-.3, .3)
        p = person(x, y, s, random.choice((0, 0, 1)))
        if c < KOREANS: full += p; n[0] += 1
        else: line += p; n[1] += 1
assert n == [220, 70]
open(f'{O}/n02-inside.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {HT}" width="{W}mm" height="{HT}mm"><path fill="{RED}" d="{full}"/><path fill="none" stroke="{RED}" stroke-width=".34" stroke-linejoin="round" d="{line}"/></svg>')

"""Issue 008 · page 4: "1729, two ways". Two piles of unit cubes drawn to one scale: 12³ + 1³ and 10³ + 9³.
Sums checked: 12³ + 1 = 1,729 = 10³ + 9³ = 7 × 13 × 19; 59⁴ + 158⁴ = 133⁴ + 134⁴ = 635,318,657 (Euler's example, Hardy's 1927 footnote).
Hardy's words from Proc. Roy. Soc. A 99 (1921) p. xxviii, read on the page image. Usage: p04_cubes.py out.svg (SIZE=WxH in mm)."""
import sys, math
from common import *

W, H, o = start('312x62')
o[2] = ''
u = 2.0                     # one unit cube edge, in mm on the vertical
c, s = math.cos(math.radians(30)) * u, 0.5 * u
BASE = 51.0                 # screen y of every pile's lowest corner

def cube(cx, n, top, left, right, grid=True, gw=0.12, edge=0.3):
    """An n × n × n block of unit cubes, its lowest corner at (cx, BASE)."""
    oy = BASE - 2 * n * s
    def p(x, y, z): return (cx + (x - y) * c, oy + (x + y) * s - z * u)
    faces = [([p(0, 0, n), p(n, 0, n), p(n, n, n), p(0, n, n)], top),
             ([p(n, 0, n), p(n, n, n), p(n, n, 0), p(n, 0, 0)], right),
             ([p(0, n, n), p(n, n, n), p(n, n, 0), p(0, n, 0)], left)]
    for pts, fill in faces:
        o.append(f'<polygon points="{P(pts)}" fill="{fill}" stroke="{INK}" stroke-width="{edge}"/>')
    if grid and n > 1:
        g = []
        for i in range(1, n):
            g += [(p(i, 0, n), p(i, n, n)), (p(0, i, n), p(n, i, n)),          # top
                  (p(n, i, n), p(n, i, 0)), (p(n, 0, i), p(n, n, i)),          # right
                  (p(i, n, n), p(i, n, 0)), (p(0, n, i), p(n, n, i))]          # left
        for a, b in g:
            o.append(f'<line x1="{a[0]:.2f}" y1="{a[1]:.2f}" x2="{b[0]:.2f}" y2="{b[1]:.2f}" stroke="{SOFT}" stroke-width="{gw}"/>')
    return cx - n * c, cx + n * c          # left and right extent

def sign(x, ch):
    text(o, x, BASE - 9, ch, 9, 'middle', fam='Oswald', weight=300, fill=SOFT)

def label(x, a, b, col=INK):
    text(o, x, BASE + 4.6, a, 3.0, 'middle', fam='Oswald', weight=600, fill=col, ls=0.15)
    text(o, x, BASE + 8.4, b, 2.7, 'middle', italic=True, fill=SOFT)

# the words, left
text(o, 0.5, 7.5, 'TAXICAB No.', 3.4, 'start', fam='Oswald', weight=600, fill=RED, ls=0.5)
text(o, 0, 27, '1729', 23, 'start', fam='Oswald', weight=700, fill=INK)
for i, ln in enumerate(['“It is the smallest number', 'expressible as a sum of two', 'cubes in two different ways.”']):
    text(o, 0.5, 34 + i * 4.3, ln, 3.2, 'start', italic=True)
text(o, 0.5, 48.6, 'Ramanujan to G. H. Hardy, as Hardy', 2.6, 'start', fill=SOFT)
text(o, 0.5, 52.0, 'told it in 1921. And 1729 = 7 × 13 × 19.', 2.6, 'start', fill=SOFT)

# pile one: 12 × 12 × 12 and a single cube
x = 84
l, r = cube(x, 12, CRUMB, CLAY, GRAVEL)
label(x, '12 × 12 × 12', '1,728 little cubes')
sign(r + 6, '+')
x1 = r + 13
cube(x1, 1, PINK, RED, RED, grid=False, edge=0.25)
label(x1, '1', 'one more', RED)
sign(x1 + 10, '=')
# pile two: 10 × 10 × 10 and 9 × 9 × 9
x2 = x1 + 20 + 10 * c
l, r = cube(x2, 10, CRUMB, CLAY, GRAVEL)
label(x2, '10 × 10 × 10', '1,000 little cubes')
sign(r + 6, '+')
x3 = r + 12 + 9 * c
l, r = cube(x3, 9, CRUMB, CLAY, GRAVEL)
label(x3, '9 × 9 × 9', '729 little cubes')

# the footnote, right
tx = r + 10
o.append(f'<line x1="{tx - 4}" y1="4" x2="{tx - 4}" y2="{BASE + 8}" stroke="{PALE}" stroke-width="0.3"/>')
text(o, tx, 7.5, 'BOTH PILES: 1,729 CUBES', 3.2, 'start', fam='Oswald', weight=600, fill=RED, ls=0.3)
for i, ln in enumerate(['No smaller number can be built',
                        'from two cubes in two ways.',
                        '',
                        'Hardy asked about fourth powers.',
                        'Ramanujan could see no obvious',
                        'example, and thought the first',
                        '“must be very large”. It is:',
                        ]):
    if ln: text(o, tx, 13.5 + i * 4.2, ln, 3.1, 'start')
text(o, tx, 13.5 + 7 * 4.2 + 1.2, '59<tspan baseline-shift="super" font-size="68%">4</tspan> + 158<tspan baseline-shift="super" font-size="68%">4</tspan> = 133<tspan baseline-shift="super" font-size="68%">4</tspan> + 134<tspan baseline-shift="super" font-size="68%">4</tspan>', 3.4, 'start', fam='Oswald', weight=500)
text(o, tx, 13.5 + 8 * 4.2 + 2.0, '= 635,318,657', 3.4, 'start', fam='Oswald', weight=500, fill=RED)
text(o, tx, 13.5 + 9 * 4.2 + 2.2, 'Euler had already found it, Hardy noted.', 2.6, 'start', italic=True, fill=SOFT)

finish(o, sys.argv[1], 'p04_cubes')

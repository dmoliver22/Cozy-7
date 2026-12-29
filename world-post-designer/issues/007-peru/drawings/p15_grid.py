"""Issue 007 page 15: a solving grid for the relay puzzle (runners against legs and loads; loads against legs). 95.33 x 60 mm.
Run: python3 p15_grid.py out.svg"""
import sys
from common import INK, RED, SOFT, PALE, start, text, finish
W, H, o = start('95.33x60'); del o[2]
o[1] = '<rect width="95.33" height="60" fill="#fff"/>'
C, LW, HH = 5.6, 17.0, 12.5
runners = ['Amaru', 'Waman', 'Kuntur', 'Uturunku']; legs = ['LEG 1', 'LEG 2', 'LEG 3', 'LEG 4']; loads = ['FISH', 'KHIPU', 'COCA', 'FEATHER']
x0 = (W - (LW + 8 * C)) / 2 - 8.5; y0 = 2.0
gx, gy = x0 + LW, y0 + HH
def box(x, y, w, h, sw=0.35): o.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" fill="none" stroke="{INK}" stroke-width="{sw}"/>')
def grid(x, y, n, m):
    for i in range(1, n): o.append(f'<line x1="{x+i*C:.2f}" y1="{y:.2f}" x2="{x+i*C:.2f}" y2="{y+m*C:.2f}" stroke="{PALE}" stroke-width="0.2"/>')
    for j in range(1, m): o.append(f'<line x1="{x:.2f}" y1="{y+j*C:.2f}" x2="{x+n*C:.2f}" y2="{y+j*C:.2f}" stroke="{PALE}" stroke-width="0.2"/>')
    box(x, y, n * C, m * C)
grid(gx, gy, 4, 4); grid(gx + 4 * C, gy, 4, 4); grid(gx, gy + 4 * C, 4, 4)
for i, s in enumerate(legs + loads):
    cx = gx + (i + 0.5) * C
    text(o, cx + 0.9, gy - 1.2, s, size=2.3, fam='Oswald', weight=500, fill=SOFT, ls=0.2, rotate=-90)
for j, s in enumerate(runners): text(o, gx - 1.5, gy + (j + 0.5) * C + 0.9, s, size=2.6, anchor='end')
for j, s in enumerate(loads): text(o, gx - 1.5, gy + (4 + j + 0.5) * C + 0.9, s, size=2.3, fam='Oswald', weight=500, fill=SOFT, ls=0.2, anchor='end')
nx = gx + 4 * C + 3
for i, s in enumerate(['Put a cross where a clue', 'rules something out, and a', 'tick where you are sure.', 'Every row and column has', 'just one tick.']):
    text(o, nx, gy + 4 * C + 5 + i * 3.6, s, size=2.6, italic=True)
finish(o, sys.argv[1], 'p15_grid')

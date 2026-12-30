"""Issue 008 · page 15: Kaprekar's routine worked for the year 876 (page 6's garden stone), written 0876, and how many four-digit numbers take how many steps to reach 6174.
All our own calculation (Python, every number from 0000 to 9999 whose four digits are not all the same: 9,990 numbers; the
counts by steps are 0: 1, 1: 383, 2: 576, 3: 2,400, 4: 1,272, 5: 1,518, 6: 1,656, 7: 2,184).
Usage: p15_kaprekar.py out.svg (SIZE=WxH in mm)."""
import os
from common import *

W, H, o = start('95x90')
o[2] = ''
# the chain for 876, written 0876 (8760 - 0678 = 8082; 8820 - 0288 = 8532; 8532 - 2358 = 6174)
text(o, 0.5, 4.0, 'THE YEAR 876 (PAGE 6) GOES IN, AS 0876', 3.0, 'start', 'Oswald', 600, INK, ls=0.3)
rows = [('8760', '0678', '8082'), ('8820', '0288', '8532'), ('8532', '2358', '6174')]
y = 11.0
x0 = 4.0
for i, (a, b, c) in enumerate(rows):
    text(o, x0 - 3.2, y, f'{i + 1}', 2.6, 'middle', 'Oswald', 500, SOFT)
    text(o, x0 + 13.5, y, a, 4.4, 'end', 'Oswald', 500, INK, ls=0.4)
    text(o, x0 + 17.2, y, '−', 4.4, 'middle', 'Oswald', 400, INK)
    text(o, x0 + 31.5, y, b, 4.4, 'end', 'Oswald', 500, INK, ls=0.4)
    text(o, x0 + 35.2, y, '=', 4.4, 'middle', 'Oswald', 400, INK)
    last = i == len(rows) - 1
    text(o, x0 + 49.5, y, c, 4.4, 'end', 'Oswald', 600, RED if last else INK, ls=0.4)
    if not last:
        o.append(f'<path d="M{x0 + 51.5:.2f},{y - 1.6:.2f} C{x0 + 56:.2f},{y - 1.2:.2f} {x0 + 56:.2f},{y + 3.6:.2f} {x0 + 51.5:.2f},{y + 4.4:.2f}" fill="none" stroke="{PALE}" stroke-width="0.35"/>')
    y += 6.0
lab = [('largest first', x0 + 7.5), ('smallest first', x0 + 25.5)]
for s, xx in lab:
    text(o, xx, y - 0.9, s, 2.3, 'middle', fill=SOFT, italic=True)
# 6174 loops
lx = x0 + 56
o.append(f'<path d="M{x0 + 51:.2f},{y - 7.6:.2f} C{lx + 6:.2f},{y - 9.5:.2f} {lx + 6:.2f},{y - 2:.2f} {x0 + 51:.2f},{y - 4.4:.2f}" fill="none" stroke="{RED}" stroke-width="0.4"/>')
o.append(f'<path d="M{x0 + 52.6:.2f},{y - 5.4:.2f} L{x0 + 51:.2f},{y - 4.4:.2f} L{x0 + 52.8:.2f},{y - 3.4:.2f}" fill="none" stroke="{RED}" stroke-width="0.4"/>')
for i, l in enumerate(['and 6174 makes', '7641 − 1467 = 6174', 'for ever']):
    text(o, lx + 7.5, y - 9.0 + i * 3.1, l, 2.6, 'start', fill=RED if i == 1 else INK, italic=i != 1)

# the chart: how many steps
cy0 = y + 5.0
o.append(f'<line x1="0.3" y1="{cy0 - 3.2:.2f}" x2="{W - 0.3:.2f}" y2="{cy0 - 3.2:.2f}" stroke="{INK}" stroke-width="0.3"/>')
text(o, 0.5, cy0 + 1.0, 'HOW MANY STEPS? ALL 9,990 NUMBERS', 3.0, 'start', 'Oswald', 600, INK, ls=0.3)
counts = [1, 383, 576, 2400, 1272, 1518, 1656, 2184]
base = H - 5.0
top = cy0 + 7.5
mx = 2400
bw = 8.6; gap = (W - 1 - 8 * bw) / 7
for k, n in enumerate(counts):
    x = 0.5 + k * (bw + gap)
    h = (base - top) * n / mx
    col = RED if k == 7 else CLAY
    if h > 0.3:
        o.append(f'<path d="M{x:.2f},{base:.2f} L{x:.2f},{base - h + 0.8:.2f} Q{x:.2f},{base - h:.2f} {x + 0.8:.2f},{base - h:.2f} L{x + bw - 0.8:.2f},{base - h:.2f} Q{x + bw:.2f},{base - h:.2f} {x + bw:.2f},{base - h + 0.8:.2f} L{x + bw:.2f},{base:.2f} Z" fill="{col}"/>')
    text(o, x + bw / 2, base - h - 1.1, f'{n:,}', 2.5, 'middle', 'Oswald', 500, RED if k == 7 else INK)
    text(o, x + bw / 2, base + 3.5, f'{k}', 2.7, 'middle', 'Oswald', 500, INK)
o.append(f'<line x1="0.3" y1="{base:.2f}" x2="{W - 0.3:.2f}" y2="{base:.2f}" stroke="{INK}" stroke-width="0.3"/>')
text(o, 0.5, top + 1.0, 'Steps to 6174, along the bottom;', 2.4, 'start', fill=SOFT, italic=True)
text(o, 0.5, top + 3.9, 'how many numbers take them, above.', 2.4, 'start', fill=SOFT, italic=True)
finish(o, os.sys.argv[1], 'p15-kaprekar')

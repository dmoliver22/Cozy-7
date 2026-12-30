"""Issue 008 · page 4: Bose's cells, after his own description in Z. Phys. 26 (1924) p. 180: "Let p0 be the number of empty cells,
p1 the number of those that contain one quantum, p2 the number of cells that contain two quanta, and so on" (our translation).
An explanation, not a copy of a figure (the paper has none). Usage: p04_cells.py out.svg (SIZE=WxH in mm)."""
import sys
from common import *

W, H, o = start('92x30')
o[2] = ''
if __import__('os').environ.get('BG'):
    o[1] = o[1].replace('#fff', __import__('os').environ['BG'])
cells = [0, 1, 0, 2, 1, 0, 0, 3, 1, 0, 2, 0]
n = len(cells); cw = (W - 4) / n; y0 = 8.0; ch = cw
for i, k in enumerate(cells):
    x = 2 + i * cw
    o.append(f'<rect x="{x:.2f}" y="{y0}" width="{cw:.2f}" height="{ch:.2f}" fill="#fff" stroke="{INK}" stroke-width="0.35"/>')
    pos = {1: [(0.5, 0.5)], 2: [(0.32, 0.5), (0.68, 0.5)], 3: [(0.3, 0.35), (0.7, 0.35), (0.5, 0.7)]}.get(k, [])
    for fx, fy in pos:
        o.append(f'<circle cx="{x + fx*cw:.2f}" cy="{y0 + fy*ch:.2f}" r="{cw*0.12:.2f}" fill="{RED}"/>')
def tag(i, s, up=True):
    x = 2 + (i + 0.5) * cw
    if up:
        o.append(f'<line x1="{x:.2f}" y1="{y0 - 0.4}" x2="{x:.2f}" y2="{y0 - 2.2}" stroke="{SOFT}" stroke-width="0.25"/>')
        text(o, x, y0 - 3.0, s, 2.6, 'middle', italic=True, fill=SOFT)
    else:
        o.append(f'<line x1="{x:.2f}" y1="{y0 + ch + 0.4:.2f}" x2="{x:.2f}" y2="{y0 + ch + 2.2:.2f}" stroke="{SOFT}" stroke-width="0.25"/>')
        text(o, x, y0 + ch + 5.0, s, 2.6, 'middle', italic=True, fill=SOFT)
tag(2, 'an empty cell')
tag(8, 'one quantum')
tag(3, 'two quanta', up=False)
tag(7, 'three', up=False)
text(o, W / 2, H - 1.2, 'He counted the cells holding none, one, two and so on. Drawn from his words.', 2.4, 'middle', fill=SOFT)
finish(o, sys.argv[1], 'p04_cells')

"""Page 16: a sheet of twelve stamps, four across and three down, paper cream with torn-off teeth, on black. The pictures and words are laid on top by the page. Usage: python3 -P art/e16_sheet.py <out>"""
import sys, os, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from flat import *
PX, PY, SW, SH = 76, 88, 72, 84; W, H = PX * 4, PY * 3; o = []
for c in range(4):
    for r in range(3):
        x, y = c * PX + (PX - SW) / 2, r * PY + (PY - SH) / 2
        o.append(shape([(x, y), (x + SW, y), (x + SW, y + SH), (x, y + SH)], CREAM))
        nx, ny = 18, 21
        for i in range(nx + 1): o += [circ(x + i * SW / nx, y, 1.25, INK), circ(x + i * SW / nx, y + SH, 1.25, INK)]
        for i in range(1, ny): o += [circ(x, y + i * SH / ny, 1.25, INK), circ(x + SW, y + i * SH / ny, 1.25, INK)]
save('e16-sheet', W, H, o)

"""Issue 007 page 14: a causa on its plate, drawn for the recipe box after the old recipe (Gorriti's Cocina ecléctica):
potato mashed with oil, vinegar, salt and ají, spread like a cake on lettuce; pickled onion on top, then egg, fish or
prawns, fresh cheese, olives and radishes, with little lettuce hearts planted 'like shrubs in a meadow'.
Colours from the page rule only. No animal shapes: the fish or prawns are plain pieces. 95.33 x 52 mm.
Run: python3 p14_causa.py out.svg"""
import sys, random, math
from common import *
W, H, o = start('95.33x52')
random.seed(14)
cx, ty, by, rx, ry = 47.67, 25.5, 34.5, 20.0, 5.2
# plate and lettuce bed
o.append(f'<ellipse cx="{cx}" cy="{by+3.2}" rx="29" ry="6.2" fill="{GRAVEL}" stroke="{INK}" stroke-width="0.25"/>')
o.append(f'<ellipse cx="{cx}" cy="{by+2.9}" rx="24" ry="4.6" fill="{CRUMB}" stroke="{SOFT}" stroke-width="0.15"/>')
pts = []
for i in range(73):
    a = 2 * math.pi * i / 72
    r = 1 + 0.06 * math.sin(a * 11)
    pts.append((cx + 24.5 * r * math.cos(a), by + 1.6 + 5.4 * r * math.sin(a)))
o.append(f'<polygon points="{P(pts)}" fill="{SAND}" stroke="{SOFT}" stroke-width="0.22"/>')
for k in range(9):
    a = math.pi * (0.1 + 0.8 * k / 8)
    x0, y0 = cx + 23 * math.cos(a), by + 1.6 + 4.9 * math.sin(a)
    o.append(f'<path d="M{cx + 12 * math.cos(a):.2f},{by + 1.6 + 2.6 * math.sin(a):.2f} L{x0:.2f},{y0:.2f}" stroke="{PALE}" stroke-width="0.18" fill="none"/>')
# the potato cake: side wall, onion band, top
o.append(f'<path d="M{cx-rx},{ty} L{cx-rx},{by} A{rx} {ry} 0 0 0 {cx+rx},{by} L{cx+rx},{ty} Z" fill="{CLAY}" stroke="{INK}" stroke-width="0.28"/>')
for _ in range(260):
    x = random.uniform(cx - rx + 0.6, cx + rx - 0.6)
    t = (x - cx) / rx
    ybot = by + ry * math.sqrt(max(0, 1 - t * t)) - 0.5
    ytop = ty + ry * math.sqrt(max(0, 1 - t * t)) + 1.9
    if ybot > ytop:
        o.append(f'<circle cx="{x:.2f}" cy="{random.uniform(ytop, ybot):.2f}" r="0.17" fill="{GRAVEL}"/>')
o.append(f'<path d="M{cx-rx},{ty} A{rx} {ry} 0 0 0 {cx+rx},{ty} L{cx+rx},{ty+1.4} A{rx} {ry} 0 0 1 {cx-rx},{ty+1.4} Z" fill="{PINK}" stroke="{INK}" stroke-width="0.2"/>')
o.append(f'<ellipse cx="{cx}" cy="{ty}" rx="{rx}" ry="{ry}" fill="{PINK}" stroke="{INK}" stroke-width="0.28"/>')
for _ in range(16):   # onion rings
    a = random.uniform(0, 2 * math.pi); r = math.sqrt(random.uniform(0.05, 0.8))
    x, y = cx + rx * r * math.cos(a), ty + ry * r * math.sin(a)
    o.append(f'<ellipse cx="{x:.2f}" cy="{y:.2f}" rx="1.3" ry="0.5" fill="none" stroke="{RED}" stroke-width="0.15" opacity="0.7"/>')
def onTop(u, v): return cx + rx * u, ty + ry * v
# toppings, back to front
for u, v in [(-0.55, -0.35), (0.05, -0.5), (0.5, -0.3)]:        # lettuce hearts, standing up
    x, y = onTop(u, v)
    for dx, h, lean in [(-1.1, 4.2, -0.9), (0, 5.4, 0), (1.1, 4.4, 0.9)]:
        o.append(f'<path d="M{x+dx*0.4:.2f},{y:.2f} C{x+dx-1.2+lean:.2f},{y-h*0.5:.2f} {x+dx-0.6+lean:.2f},{y-h:.2f} {x+dx+lean:.2f},{y-h:.2f} '
                 f'C{x+dx+0.6+lean:.2f},{y-h:.2f} {x+dx+1.2+lean:.2f},{y-h*0.5:.2f} {x+dx*0.4:.2f},{y:.2f} Z" fill="{PALE}" stroke="{SOFT}" stroke-width="0.2"/>')
        o.append(f'<path d="M{x+dx*0.4:.2f},{y:.2f} L{x+dx+lean:.2f},{y-h+0.6:.2f}" stroke="{SOFT}" stroke-width="0.12" fill="none"/>')
for u, v in [(-0.2, -0.05), (0.55, 0.32)]:                         # fish or prawns: plain pieces
    x, y = onTop(u, v)
    o.append(f'<rect x="{x-1.8:.2f}" y="{y-0.7:.2f}" width="3.6" height="1.4" rx="0.7" fill="{CRUMB}" stroke="{SOFT}" stroke-width="0.2"/>')
for u, v in [(0.8, -0.05), (0.12, -0.12)]:                         # cheese
    x, y = onTop(u, v)
    o.append(f'<polygon points="{P([(x-2.2, y+0.5), (x+1.4, y+0.5), (x+2.2, y-0.5), (x-1.4, y-0.5)])}" fill="#fff" stroke="{SOFT}" stroke-width="0.2"/>')
for u, v in [(-0.62, 0.3), (0.0, 0.5), (0.3, -0.62)]:             # egg slices
    x, y = onTop(u, v)
    o.append(f'<ellipse cx="{x:.2f}" cy="{y:.2f}" rx="2.6" ry="1.05" fill="#fff" stroke="{SOFT}" stroke-width="0.2"/>')
    o.append(f'<ellipse cx="{x:.2f}" cy="{y:.2f}" rx="1.25" ry="0.5" fill="{GRAVEL}"/>')
for u, v in [(-0.85, -0.05), (0.72, -0.5), (-0.3, 0.62), (0.38, 0.12)]:   # olives
    x, y = onTop(u, v)
    o.append(f'<ellipse cx="{x:.2f}" cy="{y:.2f}" rx="0.85" ry="0.55" fill="{INK}"/>')
for u, v in [(-0.72, -0.58), (0.45, 0.66)]:                       # radish slices
    x, y = onTop(u, v)
    o.append(f'<ellipse cx="{x:.2f}" cy="{y:.2f}" rx="1.5" ry="0.65" fill="#fff" stroke="{RED}" stroke-width="0.35"/>')
# labels with leaders
def lab(tx, ty_, s, px, py, side):
    o.append(f'<path d="M{tx + (0.8 if side == "L" else -0.8):.2f},{ty_ - 0.8:.2f} L{px:.2f},{py:.2f}" stroke="{INK}" stroke-width="0.14" fill="none"/>')
    o.append(f'<circle cx="{px:.2f}" cy="{py:.2f}" r="0.3" fill="{INK}"/>')
    text(o, tx, ty_, s, 2.45, 'end' if side == 'L' else 'start', italic=True)
x, y = onTop(-0.55, -0.35); lab(23.5, 13.0, 'lettuce hearts', x - 1.1, y - 3.4, 'L')
x, y = onTop(-0.62, 0.3); lab(23.5, 20.0, 'egg', x - 1.9, y + 0.2, 'L')
lab(23.5, 27.0, 'pickled onion', cx - rx + 0.4, ty + 1.0, 'L')
lab(23.5, 34.0, 'mashed potato', cx - rx + 3, ty + 6.5, 'L')
x, y = onTop(0.72, -0.5); lab(72.0, 13.0, 'olives', x + 0.7, y - 0.2, 'R')
x, y = onTop(0.8, -0.05); lab(72.0, 19.5, 'cheese', x + 1.9, y, 'R')
x, y = onTop(0.55, 0.32); lab(72.0, 26.0, 'fish or prawns', x + 1.8, y, 'R')
x, y = onTop(0.45, 0.66); lab(72.0, 32.5, 'radish', x + 1.5, y + 0.2, 'R')
lab(77.5, 42.0, 'lettuce leaves', cx + 23.2, by + 2.6, 'R')
text(o, cx, 49.6, 'Not to scale: the potato layer is about 3 cm thick.', 2.3, 'middle', italic=True, fill=SOFT)
finish(o, sys.argv[1], 'p14_causa')

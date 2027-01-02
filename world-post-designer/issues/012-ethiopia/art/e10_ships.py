"""Page 10: the two ships, seen from straight above, one the other's image turned half round, so that neither comes first; two planks; two boys, red, each exactly half-way. No flags. The chronicle does not describe the ships.
And the mothers' message in Ge'ez, as printed by Pereira 1888, p. 22. Letters: Noto Serif Ethiopic (SIL OFL). Usage: python3 -P art/e10_ships.py <out> <the font, woff2>"""
import sys, os, math, random; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from flat import *
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
RED = '#B5121B'; W, H = 312, 236; rng = random.Random(4)
# one ship: bow to the left, hull 92 mm broad
T, B, C = 17, 107, 62
def bez(p0, p1, p2, p3, n=30): return [tuple((1 - t) ** 3 * a + 3 * (1 - t) ** 2 * t * b + 3 * (1 - t) * t * t * c + t ** 3 * d for a, b, c, d in zip(p0, p1, p2, p3)) for t in [i / n for i in range(n + 1)]]
def hull(m=0):
    t, b, x0, x1 = T + m, B - m, 1 + m * 2.2, 311 - m
    return bez((x0, C), (x0 + 16, t + 17), (x0 + 38, t), (74, t)) + [(276, t)] + bez((276, t), (x1 - 12, t), (x1, t + 17), (x1, C)) + bez((x1, C), (x1, b - 17), (x1 - 12, b), (276, b)) + [(74, b)] + bez((74, b), (x0 + 38, b), (x0 + 16, b - 17), (x0, C))
ship = []
for i in range(15):                                                  # oars on the outer side only
    x = 84 + i * 13.4; ship += [line([(x, T + 2), (x - 5.4, T - 10)], 1, INK), blob([(x - 4.9, T - 9), (x - 4.6, T - 13), (x - 6.6, T - 16.6), (x - 8, T - 15.8), (x - 7, T - 11.6)], INK)]
ship += [shape(hull(), INK), shape(hull(2.6), 'none', CREAM, .55), shape(hull(4.2), 'none', mix(.45), .3)]
bow = [line([(0, C + k * 4.6), (57, C + k * 4.6)], .35, mix(.5)) for k in range(-9, 10)]; ship.append(clip('bow', hull(4.2), [*bow, shape([(55, T), (320, T), (320, B), (55, B)], INK), line([(55, T), (55, B)], .55, CREAM)]))
ship += [line([(3, C), (46, C)], 1.5, CREAM), circ(44, C, 5.4, INK, CREAM, .7), circ(44, C, 3.3, CREAM)]
for r in (0, 4.5, 9): ship.append(clip(f'st{r}', hull(4.2), [line(bez((293 + r, T), (299 + r, C - 15), (299 + r, C + 15), (293 + r, B)), .4, mix(.5))]))
for x in range(84, 276, 24): ship += [circ(x, T + 1.3, .55, CREAM), circ(x, B - 1.3, .55, CREAM)]
half = f'<g transform="rotate(180 {W / 2} {H / 2})">{"".join(ship).replace("id=", "id=").replace("bow", "bow2").replace("st0", "sa0").replace("st4.5", "sa4").replace("st9", "sa9")}</g>'
sea = []
for y in (111, 114.6, 118, 121.4, 125):                              # the narrow water between them
    x = 8 + rng.uniform(0, 20)
    while x < 300:
        L = rng.uniform(9, 24); n = 8; sea.append(curve([(x + L * i / n, y + .55 * math.sin(i * 1.57)) for i in range(n + 1)], .45, mix(.45))); x += L + rng.uniform(8, 26)
def plank(x, up):
    y0, y1 = 101, 135; g = [shape([(x - 7, y0), (x + 7, y0), (x + 7, y1), (x - 7, y1)], CREAM, INK, .7), line([(x - 2.3, y0), (x - 2.3, y1)], .25, INK), line([(x + 2.3, y0), (x + 2.3, y1)], .25, INK)]
    g += [line([(x - 7, y), (x + 7, y)], .5, INK) for y in (y0 + 3, y1 - 3)]
    s = -1 if up else 1; c = H / 2                                   # a boy from above: shoulders, head; and the prints behind him
    g += [f'<ellipse cx="{x}" cy="{c}" rx="5.4" ry="2.7" fill="{RED}"/>', circ(x, c + s * .5, 2.9, RED, CREAM, .45)]
    for k, d_ in enumerate((6.2, 9.4, 12.6)): g.append(f'<ellipse cx="{x + (1.5 if k % 2 else -1.5)}" cy="{c - s * d_}" rx=".8" ry="1.5" fill="{RED}"/>')
    return g
art = [*ship, half, *sea, *plank(133, False), *plank(179, True)]
save('e10-ships', W, H, art)
# the message
f = TTFont(sys.argv[2]); gs, cm = f.getGlyphSet(), f.getBestCmap(); txt = 'ፈንዊ፡ ሊተ፡ ወልድየ፡ እፈኑ፡ ለኪ፡ ወልደኪ።'
assert all(ord(c) in cm or c == ' ' for c in txt); x, runs = 0, []
for c in txt:
    g = cm.get(ord(c)); 
    if c == ' ': x += 150; continue
    runs.append((g, x)); x += gs[g].width + 6
bp = BoundsPen(gs); [gs[g].draw(TransformPen(bp, (1, 0, 0, 1, X, 0))) for g, X in runs]; a, lo, b, hi = bp.bounds; k = 296 / (b - a); p = SVGPathPen(gs, lambda v: f'{v:.2f}'); [gs[g].draw(TransformPen(p, (k, 0, 0, -k, (X - a) * k, hi * k))) for g, X in runs]
save('e10-message', 296, round((hi - lo) * k, 2), [f'<path d="{p.getCommands()}" fill="{RED}"/>'])

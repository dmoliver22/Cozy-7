"""Page 7: the ball court as Sahagún described it, and the balls. Two panels down a tall column.
1. The court (Sahagún, Historia general, Robredo ed. 1938, vol. 2, Libro VIII cap. X, read on the Wellcome OCR): two walls 20-30 feet
   apart and 40-50 feet long, walls and floor plastered white, about a man's height and a half high, a line across the middle, and
   halfway along, in the middle of the walls, two stones like millstones facing each other, each holed wide enough for the ball;
   whoever put the ball through won. Feet are taken as Castilian (0.2786 m): 11-14 m long, 6-8 m apart. Drawn at 45 x 25 ft.
2. The balls: three measured balls from one offering of six at El Manatí (Ortiz Ceballos, Rodríguez & Mora, Arqueología 51, 2016,
   read directly): 30 cm, 22 cm and 15-17 cm across, drawn at one-tenth size; the earliest deposits there are radiocarbon-dated to
   about 1730-1400 BC. Solid, 'macizas' (Sahagún); Weiditz's caption, read on the scan, calls the ball 'auf geblassen', blown up.
python3 court.py out.svg   (SIZE=101.33x264 by default, millimetres)"""
import sys
from common import INK, RED, SOFT, PALE, SAND, CRUMB, start, text, P, finish

W, H, o = start('101.33x264')
LAB = 'Oswald'
PLASTER = '#faf7ef'

def title(y, s, n):
    o.append(f'<rect x="0.3" y="{y:.2f}" width="{W-0.6:.2f}" height="9" fill="{INK}"/>')
    text(o, 4, y + 6.3, n, 3.6, fam=LAB, weight=600, fill=RED)
    text(o, 10, y + 6.3, s, 3.4, fam=LAB, weight=600, ls=0.25, fill='#fff')
def lines(x, y, rows, size=2.9, lead=3.7, **kw):
    for i, r in enumerate(rows):
        text(o, x, y + i * lead, r, size, **kw)
def arrow_v(x, y0, y1, col=RED):
    o.append(f'<line x1="{x:.2f}" y1="{y0:.2f}" x2="{x:.2f}" y2="{y1:.2f}" stroke="{col}" stroke-width="0.35"/>')
    for y, d in ((y0, 1), (y1, -1)):
        o.append(f'<path d="M{x - 1:.2f},{y + d * 1.6:.2f} L{x:.2f},{y:.2f} L{x + 1:.2f},{y + d * 1.6:.2f}" fill="none" stroke="{col}" stroke-width="0.35"/>')
def arrow_h(y, x0, x1, col=RED):
    o.append(f'<line x1="{x0:.2f}" y1="{y:.2f}" x2="{x1:.2f}" y2="{y:.2f}" stroke="{col}" stroke-width="0.35"/>')
    for x, d in ((x0, 1), (x1, -1)):
        o.append(f'<path d="M{x + d * 1.6:.2f},{y - 1:.2f} L{x:.2f},{y:.2f} L{x + d * 1.6:.2f},{y + 1:.2f}" fill="none" stroke="{col}" stroke-width="0.35"/>')

# ------------------------------------------------------------ 1. the court, from above
title(0.3, 'THE COURT, AS SAHAGÚN DESCRIBED IT', '1')
s = 2.0                       # mm per foot
L, Wd = 45 * s, 25 * s        # 90 x 50 mm
cx, top = 40.0, 17.0
x0, x1 = cx - Wd / 2, cx + Wd / 2
wall = 4.0
# the floor, plastered
o.append(f'<rect x="{x0:.2f}" y="{top:.2f}" width="{Wd:.2f}" height="{L:.2f}" fill="{PLASTER}" stroke="none"/>')
# the two walls
for wx in (x0 - wall, x1):
    o.append(f'<rect x="{wx:.2f}" y="{top:.2f}" width="{wall:.2f}" height="{L:.2f}" fill="{SAND}" stroke="{INK}" stroke-width="0.45"/>')
    for k in range(1, 12):    # coursing on the wall tops
        yy = top + k * L / 12
        o.append(f'<line x1="{wx:.2f}" y1="{yy:.2f}" x2="{wx + wall:.2f}" y2="{yy:.2f}" stroke="{PALE}" stroke-width="0.25"/>')
# the line across the middle
mid = top + L / 2
o.append(f'<line x1="{x0:.2f}" y1="{mid:.2f}" x2="{x1:.2f}" y2="{mid:.2f}" stroke="{INK}" stroke-width="0.5" stroke-dasharray="1.6 1.1"/>')
# the two rings, set in the walls facing each other, seen from above as stone discs edge-on
for side in (-1, 1):
    rx = (x0 + 0.9) if side < 0 else (x1 - 0.9)
    o.append(f'<rect x="{rx - 0.9:.2f}" y="{mid - 3.4:.2f}" width="1.8" height="6.8" rx="0.5" fill="{RED}"/>')
# the ball in play
o.append(f'<circle cx="{cx + 6:.2f}" cy="{top + L * 0.3:.2f}" r="1.3" fill="{INK}"/>')
# two players for scale (1.7 m = 6.1 ft), as dots with shadows of reach
for px, py in ((cx - 7, top + L * 0.22), (cx + 8, top + L * 0.74)):
    o.append(f'<circle cx="{px:.2f}" cy="{py:.2f}" r="1.5" fill="{SOFT}"/>')
# dimensions
arrow_v(x1 + wall + 3.5, top, top + L)
lines(x1 + wall + 6, top + L * 0.42, ['40 to 50', 'feet long', '(about 11', 'to 14 m)'], 2.9, 3.6, fam='Newsreader')
arrow_h(top + L + 5, x0, x1)
text(o, cx, top + L + 10.5, '20 to 30 feet apart (about 6 to 8 m)', 2.9, anchor='middle')
# labels
lines(x1 + wall + 6, top + 4, ['Two walls,', 'plastered white,', 'like the floor,', 'a man’s height', 'and a half high.'], 2.9, 3.6)
lines(x1 + wall + 6, mid + 13, ['A stone ring', 'in each wall,', 'facing the other.', 'Put the ball', 'through it and', 'the game is won.'], 2.9, 3.6, fill=RED)
o.append(f'<line x1="{x1 + 0.9:.2f}" y1="{mid + 1:.2f}" x2="{x1 + wall + 5:.2f}" y2="{mid + 10.5:.2f}" stroke="{RED}" stroke-width="0.3"/>')
text(o, x0 + 3.2, mid + 4.0, 'a line across', 2.6, italic=True, fill=SOFT)
text(o, x0 + 3.2, mid + 7.3, 'the middle', 2.6, italic=True, fill=SOFT)
text(o, cx + 6, top + L * 0.3 - 2.6, 'the ball', 2.6, anchor='middle', italic=True)
text(o, cx - 7, top + L * 0.22 + 4.6, 'a player', 2.6, anchor='middle', italic=True, fill=SOFT)
yb = top + L + 17
lines(4, yb, ['No hands: the ball was struck with the hips and backside.',
              'Players wore gloves and a leather belt to take the blows.'], 2.9, 3.8)
lines(4, yb + 10, ['Seen from above. Sahagún gives the size in feet, without',
                  'saying how high the rings were set.'], 2.6, 3.4, italic=True, fill=SOFT)

# ------------------------------------------------------------ 2. the balls
p2 = yb + 22
title(p2, 'THE BALLS', '2')
y = p2 + 16
lines(4, y, ['Three of the six balls in one offering at El Manatí,',
             'drawn at a tenth of their size. The oldest layers',
             'there are about 3,500 years old.'], 2.9, 3.8)
by = y + 2 * 3.8 + 36         # baseline for the balls
balls = [(30, '30 cm'), (22, '22 cm'), (16, '15–17 cm')]
bx = 6.0
for d, lab in balls:
    r = d / 2                 # 1/10 scale: d cm -> d mm
    cxb = bx + r
    o.append(f'<circle cx="{cxb:.2f}" cy="{by - r:.2f}" r="{r:.2f}" fill="{INK}"/>')
    o.append(f'<ellipse cx="{cxb - r * 0.35:.2f}" cy="{by - r * 1.35:.2f}" rx="{r * 0.28:.2f}" ry="{r * 0.18:.2f}" fill="#fff" opacity="0.28"/>')
    text(o, cxb, by + 4.5, lab, 2.9, anchor='middle', fam=LAB, weight=500)
    bx = cxb + r + 7
o.append(f'<line x1="3" y1="{by:.2f}" x2="{W - 3:.2f}" y2="{by:.2f}" stroke="{PALE}" stroke-width="0.3"/>')

# solid, not air
y2 = by + 16
r = 9.0
c1x, c2x = 22.0, 70.0
cy = y2 + r
o.append(f'<circle cx="{c1x:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="{INK}"/>')
o.append(f'<line x1="{c1x - r:.2f}" y1="{cy:.2f}" x2="{c1x + r:.2f}" y2="{cy:.2f}" stroke="#fff" stroke-width="0.3" stroke-dasharray="0.8 0.8"/>')
o.append(f'<circle cx="{c2x:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="#fff" stroke="{INK}" stroke-width="1.1"/>')
o.append(f'<line x1="{c2x - r:.2f}" y1="{cy:.2f}" x2="{c2x + r:.2f}" y2="{cy:.2f}" stroke="{PALE}" stroke-width="0.3" stroke-dasharray="0.8 0.8"/>')
lines(c1x, cy + r + 5, ['What it was:', 'solid rubber,', 'a black gum from a tree'], 2.9, 3.7, anchor='middle')
lines(c2x, cy + r + 5, ['What a German artist', 'who saw it in 1528', 'thought: “blown up”'], 2.9, 3.7, anchor='middle', fill=RED)
text(o, W / 2, cy + 1.2, 'NOT', 3.2, anchor='middle', fam=LAB, weight=600, fill=SOFT, ls=0.3)
end = cy + r + 5 + 2 * 3.7 + 3
print('content ends at', round(end, 1), 'mm')

finish(o, sys.argv[1], 'court')

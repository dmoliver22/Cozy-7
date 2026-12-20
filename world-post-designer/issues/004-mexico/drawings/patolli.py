"""Page 15: a patolli board to play on.

What is recorded: a cross drawn on a mat, beans marked on one side thrown as dice, and stakes of precious things (Sahagún,
Historia general, Book VIII ch. X, read in the 1938 Robredo edition). The 52 squares are the count usually given (Berdan and
Anawalt, via secondary sources). The layout, the route and the marked squares are ours: four arms of two lanes of six squares,
and four squares in the middle; each stone goes once round the whole cross, clockwise.
Run: python3 patolli.py out.svg  (render with render.mjs at 206.67 x 206.67 mm)."""
import sys
from common import start, finish, text, RED, INK, SOFT, PALE, SAND, CRUMB

W, H, o = start('206.67x206.67')
del o[2]
PINK = '#f2d7d3'
M = 2.0
S = (W - 2 * M) / 14                    # one square

def xy(c, r): return M + c * S, M + r * S

# the route, clockwise, starting from player 1's square (the north-west of the middle four)
route = [(6, 6)] + [(6, r) for r in range(5, -1, -1)] + [(7, r) for r in range(0, 6)] + [(7, 6)] \
      + [(c, 6) for c in range(8, 14)] + [(c, 7) for c in range(13, 7, -1)] + [(7, 7)] \
      + [(7, r) for r in range(8, 14)] + [(6, r) for r in range(13, 7, -1)] + [(6, 7)] \
      + [(c, 7) for c in range(5, -1, -1)] + [(c, 6) for c in range(0, 6)]
assert len(route) == 52 and len(set(route)) == 52
ENDS = {(6, 0), (7, 0), (13, 6), (13, 7), (6, 13), (7, 13), (0, 7), (0, 6)}
START1, START2 = (6, 6), (7, 7)

for i, (c, r) in enumerate(route):
    x, y = xy(c, r)
    fill = RED if (c, r) == START1 else INK if (c, r) == START2 else PINK if (c, r) in ENDS else CRUMB
    o.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{S:.2f}" height="{S:.2f}" fill="{fill}" stroke="{INK}" stroke-width="0.45"/>')
    # a chevron pointing to the next square
    nc, nr = route[(i + 1) % 52]
    dx, dy = nc - c, nr - r
    cx, cy = x + S / 2, y + S / 2
    a, b = 1.5, 1.7                       # half-width and depth of the chevron
    tip = (cx + dx * b / 2, cy + dy * b / 2)
    back = (cx - dx * b / 2, cy - dy * b / 2)
    p1 = (back[0] + dy * a, back[1] - dx * a); p2 = (back[0] - dy * a, back[1] + dx * a)
    col = '#fff' if (c, r) in (START1, START2) else SOFT
    if (c, r) not in (START1, START2):
        o.append(f'<polyline points="{p1[0]:.2f},{p1[1]:.2f} {tip[0]:.2f},{tip[1]:.2f} {p2[0]:.2f},{p2[1]:.2f}" fill="none" stroke="{col}" stroke-width="0.5"/>')

# the two starting squares
for (c, r), n in ((START1, '1'), (START2, '2')):
    x, y = xy(c, r)
    text(o, x + S / 2, y + S / 2 + 3.2, n, size=9, anchor='middle', fam='Fraunces', weight=700, fill='#fff')

# the outer edge of the cross, a little heavier
def edge(pts): o.append(f'<polygon points="{" ".join(f"{px:.2f},{py:.2f}" for px, py in pts)}" fill="none" stroke="{INK}" stroke-width="1.0"/>')
L0, L6, L8, L14 = (M + k * S for k in (0, 6, 8, 14))
edge([(L6, L0), (L8, L0), (L8, L6), (L14, L6), (L14, L8), (L8, L8), (L8, L14), (L6, L14), (L6, L8), (L0, L8), (L0, L6), (L6, L6)])

# ---- the four corners
def bean(cx, cy, k=1.0, dot=True):
    o.append(f'<ellipse cx="{cx:.2f}" cy="{cy:.2f}" rx="{3.1 * k:.2f}" ry="{2.1 * k:.2f}" fill="{SAND}" stroke="{INK}" stroke-width="0.4"/>')
    if dot: o.append(f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{0.75 * k:.2f}" fill="{INK}"/>')

PAD = 4.0
cw = 6 * S - 2 * PAD                    # usable width of a corner
# top left: the name
x0, y0 = M + PAD, M + PAD
text(o, x0, y0 + 17, 'Patolli', size=21, fam='Fraunces', weight=800)
o.append(f'<line x1="{x0:.2f}" y1="{y0 + 22:.2f}" x2="{x0 + cw:.2f}" y2="{y0 + 22:.2f}" stroke="{RED}" stroke-width="0.6"/>')
for i, s in enumerate(['The Aztec game of the cross,', 'drawn for two players.', 'Fifty-two squares, five beans,', 'six stones each, and something', 'to win.']):
    text(o, x0, y0 + 30 + i * 5.6, s, size=4.1, italic=True)

# top right: what you need
x0 = M + 8 * S + PAD
text(o, x0, y0 + 5, 'YOU WILL NEED', size=3.6, fam='Oswald', weight=600, ls=0.4)
o.append(f'<line x1="{x0:.2f}" y1="{y0 + 7.2:.2f}" x2="{x0 + cw:.2f}" y2="{y0 + 7.2:.2f}" stroke="{INK}" stroke-width="0.3"/>')
for i in range(5):
    bean(x0 + 4 + i * 8.6, y0 + 14.5, dot=(i < 3))
need = ['Five dried beans, each with a dot', 'painted on one side. Five coins', 'will do: heads count as dots.', '',
        'Six stones each: buttons, coins', 'or beans in two colours.', '', 'Something to bet: ten buttons each.']
for i, s in enumerate(need):
    if s: text(o, x0, y0 + 25 + i * 5.2, s, size=3.9)

# bottom left: the key
x0, y0 = M + PAD, M + 8 * S + PAD
text(o, x0, y0 + 5, 'THE SQUARES', size=3.6, fam='Oswald', weight=600, ls=0.4)
o.append(f'<line x1="{x0:.2f}" y1="{y0 + 7.2:.2f}" x2="{x0 + cw:.2f}" y2="{y0 + 7.2:.2f}" stroke="{INK}" stroke-width="0.3"/>')
keys = [(RED, '#fff', '1', 'Player 1 starts and finishes here.'), (INK, '#fff', '2', 'Player 2 starts and finishes here.'),
        (PINK, None, '', 'Land here exactly: throw again.'), (CRUMB, None, '', 'The arrows show the way round.')]
for i, (f, tc, n, s) in enumerate(keys):
    yy = y0 + 12 + i * 11
    o.append(f'<rect x="{x0:.2f}" y="{yy:.2f}" width="8" height="8" fill="{f}" stroke="{INK}" stroke-width="0.45"/>')
    if n: text(o, x0 + 4, yy + 6.1, n, size=5.6, anchor='middle', fam='Fraunces', weight=700, fill=tc)
    if i == 3:
        o.append(f'<polyline points="{x0 + 3.2:.2f},{yy + 2.5:.2f} {x0 + 5.0:.2f},{yy + 4:.2f} {x0 + 3.2:.2f},{yy + 5.5:.2f}" fill="none" stroke="{SOFT}" stroke-width="0.5"/>')
    text(o, x0 + 11, yy + 5.4, s, size=3.9)

# bottom right: the way round
x0 = M + 8 * S + PAD
text(o, x0, y0 + 5, 'THE WAY ROUND', size=3.6, fam='Oswald', weight=600, ls=0.4)
o.append(f'<line x1="{x0:.2f}" y1="{y0 + 7.2:.2f}" x2="{x0 + cw:.2f}" y2="{y0 + 7.2:.2f}" stroke="{INK}" stroke-width="0.3"/>')
way = ['Every stone goes once round', 'the whole cross, clockwise: out', 'along one side of each arm and', 'back along the other, through',
       'the middle and into the next.', '', 'Back on its starting square, it', 'is home. Take it off the board.']
for i, s in enumerate(way):
    if s: text(o, x0, y0 + 14 + i * 5.2, s, size=3.9)

finish(o, sys.argv[1], 'patolli')

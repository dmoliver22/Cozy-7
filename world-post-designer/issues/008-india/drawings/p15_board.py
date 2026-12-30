"""Issue 008 · page 15: a chaupar (pachisi) board to play on, with the road of one player, the twelve forts, a table of throws
for six coins, and Akbar's long dice.
Sources:
- The board: Ain-i-Akbari, Ain 29, p. 303 (Blochmann 1873, OCR read): two sets of parallel lines crossing at right angles;
  the small central square "left as it is"; "the four rectangles adjoining the sides of the square are each divided into
  twenty-four equal spaces in three rows, each of eight equal spaces". Culin, Chess and Playing-Cards (Report of the U.S.
  National Museum, 1896; published 1898), pp. 852-853, quoting Herklots, Qanoon-e-Islam (London, 1832) (OCR read):
  the same board; pieces start "from the middle row of his own rectangle, beginning at the division next to the large central
  space", go "all around the outside rows of the board ... travelling from right to left (i.e., contrary to the sun) until they
  get back to the central row from which they started"; "the twelve privileged squares (called chik, 'forts'), which are
  marked with a cross". Culin, p. 854: "The position of the 'castles' or squares marked with a cross on the arms is not always
  the same": we use one common pattern (the far end of the middle row, and the fourth square from the far end of each outer row).
- The throws: Herklots via Culin p. 853, six or seven cowries; "The game is generally played with six cowries, making the
  highest throw twenty-five (the six apertures up then counting twelve)"; Culin p. 852, the Burmese pasit with six cowries:
  "No mouths up = 6". Each player "goes on until he throws a two, three, or four, when he loses the lead". Coins for cowries
  are our substitution: heads for mouths up.
- The dice: Ain 29, p. 303: "The players use three dice. Four of the six sides of each dice are greater than the remaining
  two, the four long sides being marked with one, two, five, and six dots respectively." "A throw consisting of a six, a five,
  and a one, is called khám (raw)".
Usage: p15_board.py out.svg (SIZE=WxH in mm)."""
import os, math
from common import *
from typeset import parse, wrap, emit, width

W, H, o = start('154x154')
o[2] = ''
M = 1.0
N = 19
C = (W - 2 * M) / N

def cell(r, c):
    return M + c * C, M + r * C

def centre(r, c):
    x, y = cell(r, c); return x + C / 2, y + C / 2

arm = set()
for k in range(8):
    for j in (8, 9, 10):
        arm |= {(11 + k, j), (7 - k, j)}
        arm |= {(j, 11 + k), (j, 7 - k)}
# the forts: (arm cells in "outward" index k = 0..7 from the centre)
def arm_cell(a, k, side):        # a: 'S','N','E','W'; side: -1 left col/row, 0 middle, +1 right as seen from the centre outwards
    if a == 'S': return (11 + k, 9 - side)
    if a == 'N': return (7 - k, 9 + side)
    if a == 'E': return (9 + side, 11 + k)
    if a == 'W': return (9 - side, 7 - k)
forts = set()
for a in 'SNEW':
    forts |= {arm_cell(a, 7, 0), arm_cell(a, 4, -1), arm_cell(a, 4, 1)}
# squares
for (r, c) in sorted(arm):
    x, y = cell(r, c)
    f = PINK if (r, c) in forts else SAND
    o.append(f'<rect x="{x:.3f}" y="{y:.3f}" width="{C:.3f}" height="{C:.3f}" fill="{f}" stroke="{INK}" stroke-width="0.3"/>')
    if (r, c) in forts:
        d = C * 0.26
        cx, cy = x + C / 2, y + C / 2
        o.append(f'<path d="M{cx - d:.2f},{cy - d:.2f} L{cx + d:.2f},{cy + d:.2f} M{cx + d:.2f},{cy - d:.2f} L{cx - d:.2f},{cy + d:.2f}" stroke="{RED}" stroke-width="0.45"/>')
# home
hx, hy = cell(8, 8)
o.append(f'<rect x="{hx:.3f}" y="{hy:.3f}" width="{3 * C:.3f}" height="{3 * C:.3f}" fill="{CLAY}" stroke="{INK}" stroke-width="0.45"/>')
cx, cy = hx + 1.5 * C, hy + 1.5 * C
for i in range(8):
    a = i * math.pi / 4
    o.append(f'<path d="M{cx:.2f},{cy:.2f} L{cx + 9.6 * math.cos(a):.2f},{cy + 9.6 * math.sin(a):.2f}" stroke="{GRAVEL}" stroke-width="0.35"/>')
o.append(f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="6.2" fill="{CLAY}" stroke="{SOFT}" stroke-width="0.3"/>')
text(o, cx, cy + 1.2, 'HOME', 3.3, 'middle', 'Oswald', 600, INK, ls=0.3)
# the outline of the cross
o.append(f'<rect x="{M:.2f}" y="{M + 8 * C:.2f}" width="{19 * C:.2f}" height="{3 * C:.2f}" fill="none" stroke="{INK}" stroke-width="0.6"/>')
o.append(f'<rect x="{M + 8 * C:.2f}" y="{M:.2f}" width="{3 * C:.2f}" height="{19 * C:.2f}" fill="none" stroke="{INK}" stroke-width="0.6"/>')

# the road of the player who sits at the bottom
road = [arm_cell('S', k, 0) for k in range(8)]
road += [arm_cell('S', k, -1) for k in range(7, -1, -1)]      # bottom arm, the column on the player's right, back towards the centre
for a in 'ENW':
    road += [arm_cell(a, k, 1) for k in range(8)]
    road += [arm_cell(a, 7, 0)]
    road += [arm_cell(a, k, -1) for k in range(7, -1, -1)]
# that loop ends at the inner end of the west arm's lower row; then down the player's left column, across, and up the middle
road = [arm_cell('S', k, 0) for k in range(8)] + [arm_cell('S', k, -1) for k in range(7, -1, -1)]
for a in 'ENW':
    road += [arm_cell(a, k, 1) for k in range(8)] + [arm_cell(a, 7, 0)] + [arm_cell(a, k, -1) for k in range(7, -1, -1)]
road += [arm_cell('S', k, 1) for k in range(8)] + [arm_cell('S', 7, 0)] + [arm_cell('S', k, 0) for k in range(6, -1, -1)]
print('squares on the road, start to the last before home:', len(road))
pts = []
for i, (r, c) in enumerate(road):
    x, y = centre(r, c)
    if c == 9 and r >= 11:            # the middle row of the player's own arm: out on the left of the line, back on the right
        x += -1.4 if i < 8 else 1.4
    pts.append((x, y))
pts.append((cx + 1.4, cy + 7.4))
o.append(f'<polyline points="{P(pts)}" fill="none" stroke="{RED}" stroke-width="0.5" stroke-dasharray="1.6 0.9" opacity="0.9"/>')

def arrow(p0, p1, s=1.5):
    ang = math.atan2(p1[1] - p0[1], p1[0] - p0[0])
    x, y = p1
    a1 = (x - s * math.cos(ang - 0.5), y - s * math.sin(ang - 0.5)); a2 = (x - s * math.cos(ang + 0.5), y - s * math.sin(ang + 0.5))
    o.append(f'<path d="M{a1[0]:.2f},{a1[1]:.2f} L{x:.2f},{y:.2f} L{a2[0]:.2f},{a2[1]:.2f}" fill="none" stroke="{RED}" stroke-width="0.55"/>')
for i in (4, 12, 20, 29, 37, 46, 54, 63, 71, 79, 85):
    if i + 1 < len(pts): arrow(pts[i], pts[i + 1])
arrow(pts[-2], pts[-1])
sx, sy = pts[0]
o.append(f'<circle cx="{sx:.2f}" cy="{sy:.2f}" r="1.5" fill="{RED}"/>')

# ---- the four corners --------------------------------------------------------------------------------------------------
CW = 8 * C - 3.0
def block(x, y, s, size=2.75, lead=3.45, fill=INK):
    for ln in wrap(parse(s), size, CW, CW):
        emit(o, ln, x, y, size, fill=fill); y += lead
    return y

# top left: the throws
x0, y0 = M + 0.5, M + 4.0
text(o, x0, y0, 'THE THROW · SIX COINS', 3.2, 'start', 'Oswald', 600, INK, ls=0.3)
y = block(x0, y0 + 4.6, 'Throw six coins and count the heads. Then move one piece:', 2.75)
rows = [(0, 6, True), (1, 10, True), (2, 2, False), (3, 3, False), (4, 4, False), (5, 25, True), (6, 12, True)]
y += 1.2
for h, mv, again in rows:
    for j in range(6):
        fx = x0 + 2.0 + j * 4.3
        o.append(f'<circle cx="{fx:.2f}" cy="{y - 1.0:.2f}" r="1.75" fill="{CLAY if j < h else "#fff"}" stroke="{SOFT}" stroke-width="0.25"/>')
        if j < h: text(o, fx, y - 0.1, 'H', 2.0, 'middle', 'Oswald', 500, INK)
    text(o, x0 + 31.5, y, f'{mv}', 3.4, 'end', 'Oswald', 600, RED if again else INK)
    text(o, x0 + 33.5, y, 'squares, throw again' if again else 'squares', 2.6, 'start', fill=INK if again else SOFT, italic=not again)
    y += 4.7

# top right: the key
x1 = M + 11 * C + 3.0
text(o, x1, y0, 'THE BOARD', 3.2, 'start', 'Oswald', 600, INK, ls=0.3)
ky = y0 + 5.0
fx, fy = x1, ky - 3.2
o.append(f'<rect x="{fx:.2f}" y="{fy:.2f}" width="4.6" height="4.6" fill="{PINK}" stroke="{INK}" stroke-width="0.3"/>')
o.append(f'<path d="M{fx + 1.1:.2f},{fy + 1.1:.2f} L{fx + 3.5:.2f},{fy + 3.5:.2f} M{fx + 3.5:.2f},{fy + 1.1:.2f} L{fx + 1.1:.2f},{fy + 3.5:.2f}" stroke="{RED}" stroke-width="0.45"/>')
yy = ky
for ln in wrap(parse('A **fort**. Nobody can be knocked off it. Twelve in all.'), 2.75, CW - 7, CW - 7):
    emit(o, ln, x1 + 6.6, yy, 2.75); yy += 3.45
yy += 1.6
o.append(f'<path d="M{x1:.2f},{yy - 1.0:.2f} L{x1 + 4.6:.2f},{yy - 1.0:.2f}" stroke="{RED}" stroke-width="0.5" stroke-dasharray="1.6 0.9"/>')
o.append(f'<circle cx="{x1 + 0.4:.2f}" cy="{yy - 1.0:.2f}" r="1.0" fill="{RED}"/>')
for ln in wrap(parse('The **road** for the player at the bottom, from the red dot to home. Every player’s road turns the same way.'), 2.75, CW - 7, CW - 7):
    emit(o, ln, x1 + 6.6, yy, 2.75); yy += 3.45
yy += 1.6
block(x1, yy, 'Sit at the end of an arm. Your pieces enter at the square next to home, go out down the middle row, round the whole board, and come back up the middle into home.', 2.75)

# bottom left: Akbar's long dice
x2, y2 = M + 0.5, M + 11 * C + 4.5
text(o, x2, y2, 'AKBAR’S DICE', 3.2, 'start', 'Oswald', 600, INK, ls=0.3)
y = block(x2, y2 + 4.6, 'Long dice, numbered 1, 2, 5 and 6 on their four long sides. Three of them were thrown together. Six, five and one was the throw called **khám**, “raw”.', 2.75)
def pips(x, y, n, L=34.0, T=6.2):
    o.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{L}" height="{T}" rx="0.9" fill="#fff" stroke="{INK}" stroke-width="0.35"/>')
    o.append(f'<path d="M{x + L:.2f},{y:.2f} l1.6,-1.2 l0,{T:.2f} l-1.6,1.2" fill="{GRAVEL}" stroke="{INK}" stroke-width="0.3"/>')
    o.append(f'<path d="M{x:.2f},{y:.2f} l1.6,-1.2 l{L:.2f},0" fill="none" stroke="{INK}" stroke-width="0.3"/>')
    spots = {1: [(0.5, 0.5)], 5: [(0.25, 0.25), (0.25, 0.75), (0.5, 0.5), (0.75, 0.25), (0.75, 0.75)],
             6: [(0.2, 0.25), (0.2, 0.75), (0.5, 0.25), (0.5, 0.75), (0.8, 0.25), (0.8, 0.75)]}[n]
    for u, v in spots:
        o.append(f'<circle cx="{x + L * 0.5 + (u - 0.5) * 16:.2f}" cy="{y + v * T:.2f}" r="0.72" fill="{RED if n == 1 else INK}"/>')
dy = y + 1.6
for n in (6, 5, 1):
    pips(x2 + 6, dy, n); dy += 9.0

# bottom right: partners
x3 = M + 11 * C + 3.0
text(o, x3, y2, 'PARTNERS', 3.2, 'start', 'Oswald', 600, INK, ls=0.3)
y = block(x3, y2 + 4.6, 'Four play, two against two: sit opposite your partner. Two can play as well, sitting opposite, with eight pieces each. For pieces use anything small, a different kind for each player: dried peas, lentils, peppercorns, buttons.', 2.75)
y = block(x3, y + 2.0, '“They never play for money.” Herklots, 1832, of the players he knew. Akbar’s court did not: it played for bets.', 2.75, fill=SOFT)
finish(o, os.sys.argv[1], 'p15-board')

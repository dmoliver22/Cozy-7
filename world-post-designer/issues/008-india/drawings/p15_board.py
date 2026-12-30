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

W, H, o = start('206.67x206.67')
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

# ---- the four corners: every rule of play is printed on the board ------------------------------------------------------
# Rules after Herklots (via Culin pp. 852-853), as on the page before the review; the "two together" protection is Akbar's
# court rule (Ain 29, p. 303), folded in here. Text sizes are absolute (mm), so the larger board holds them at 8.8 pt.
TS, LD, HS = 3.1, 3.95, 3.7
CW = 8 * C - 3.5
def block(x, y, s, size=TS, lead=LD, fill=INK, w=None):
    for ln in wrap(parse(s), size, w or CW, w or CW):
        emit(o, ln, x, y, size, fill=fill); y += lead
    return y

def head(x, y, s):
    text(o, x, y, s, HS, 'start', 'Oswald', 600, INK, ls=0.35)
    return y + 5.4

# top left: the throws
x0, y0 = M + 0.8, M + 5.0
y = head(x0, y0, 'THE THROW · SIX COINS')
y = block(x0, y, 'Take turns to throw six coins and count the heads. Then move any one of your pieces by the whole throw:')
rows = [(0, 6, True), (1, 10, True), (2, 2, False), (3, 3, False), (4, 4, False), (5, 25, True), (6, 12, True)]
y += 2.2
for h, mv, again in rows:
    for j in range(6):
        fx = x0 + 2.4 + j * 5.0
        o.append(f'<circle cx="{fx:.2f}" cy="{y - 1.2:.2f}" r="2.05" fill="{CLAY if j < h else "#fff"}" stroke="{SOFT}" stroke-width="0.25"/>')
        if j < h: text(o, fx, y - 0.2, 'H', 2.3, 'middle', 'Oswald', 500, INK)
    text(o, x0 + 37.0, y, f'{mv}', 4.0, 'end', 'Oswald', 600, RED if again else INK)
    text(o, x0 + 39.4, y, 'squares, throw again' if again else 'squares, your turn ends', 3.0, 'start', fill=INK if again else SOFT, italic=not again)
    y += 5.6
y += 0.6
block(x0, y, 'The same throw three times running does not count.', fill=SOFT)

# top right: the key and the road
x1 = M + 11 * C + 3.2
ky = head(x1, y0, 'THE BOARD')
fx, fy = x1, ky - 3.6
o.append(f'<rect x="{fx:.2f}" y="{fy:.2f}" width="5.2" height="5.2" fill="{PINK}" stroke="{INK}" stroke-width="0.3"/>')
o.append(f'<path d="M{fx + 1.2:.2f},{fy + 1.2:.2f} L{fx + 4.0:.2f},{fy + 4.0:.2f} M{fx + 4.0:.2f},{fy + 1.2:.2f} L{fx + 1.2:.2f},{fy + 4.0:.2f}" stroke="{RED}" stroke-width="0.5"/>')
yy = block(x1 + 7.4, ky, 'A **fort**, twelve in all. A piece on a fort is safe: nobody may land on it.', w=CW - 7.4)
yy += 1.8
o.append(f'<path d="M{x1:.2f},{yy - 1.1:.2f} L{x1 + 5.2:.2f},{yy - 1.1:.2f}" stroke="{RED}" stroke-width="0.55" stroke-dasharray="1.8 1.0"/>')
o.append(f'<circle cx="{x1 + 0.5:.2f}" cy="{yy - 1.1:.2f}" r="1.1" fill="{RED}"/>')
yy = block(x1 + 7.4, yy, 'The **road** for the player at the bottom, from the red dot to home. Every road turns the same way.', w=CW - 7.4)
yy += 1.8
yy = block(x1, yy, 'Sit at the end of an arm. A new piece starts on the red dot, the square of your middle row next to home, which counts as the first square of the throw. It goes out down your middle row, round the whole board along the outer rows, and back up your middle row into home.')
yy += 1.8
block(x1, yy, 'To go into home you need the exact number.')

# bottom left: knocking off, and Akbar's long dice
x2, y2 = M + 0.8, M + 11 * C + 5.5
y = head(x2, y2, 'KNOCKING OFF')
y = block(x2, y, 'Land on an opponent’s piece and it goes back to the start. At Akbar’s court a player who kept two of his pieces together could not be knocked off them: play that way if you like.')
y += 2.6
y = head(x2, y, 'AKBAR’S DICE')
y = block(x2, y, 'Long dice, numbered 1, 2, 5 and 6 on their four long sides. Three were thrown together. Six, five and one was the throw called **khám**, “raw”.')
def pips(x, y, n, L=40.0, T=7.0):
    o.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{L}" height="{T}" rx="1.0" fill="#fff" stroke="{INK}" stroke-width="0.35"/>')
    o.append(f'<path d="M{x + L:.2f},{y:.2f} l1.8,-1.4 l0,{T:.2f} l-1.8,1.4" fill="{GRAVEL}" stroke="{INK}" stroke-width="0.3"/>')
    o.append(f'<path d="M{x:.2f},{y:.2f} l1.8,-1.4 l{L:.2f},0" fill="none" stroke="{INK}" stroke-width="0.3"/>')
    spots = {1: [(0.5, 0.5)], 5: [(0.25, 0.25), (0.25, 0.75), (0.5, 0.5), (0.75, 0.25), (0.75, 0.75)],
             6: [(0.2, 0.25), (0.2, 0.75), (0.5, 0.25), (0.5, 0.75), (0.8, 0.25), (0.8, 0.75)]}[n]
    for u, v in spots:
        o.append(f'<circle cx="{x + L * 0.5 + (u - 0.5) * 18:.2f}" cy="{y + v * T:.2f}" r="0.8" fill="{RED if n == 1 else INK}"/>')
dy = y + 1.2
for n in (6, 5, 1):
    pips(x2 + 4, dy, n); dy += 9.6

# bottom right: partners and winning
x3 = M + 11 * C + 3.2
y = head(x3, y2, 'PARTNERS, AND WINNING')
y = block(x3, y, 'Four play, two against two, with four pieces each: sit opposite your partner. Two can play as well, sitting opposite, with eight pieces each. For pieces use anything small, a different kind for each player: dried peas, lentils, peppercorns, buttons.')
y = block(x3, y + 1.8, 'When all your pieces are home, throw for your partner. The first pair with all eight pieces home wins.')
block(x3, y + 1.8, '“They never play for money.” Herklots, 1832, of the players he knew. Akbar’s court did not: it played for bets.', fill=SOFT)
finish(o, os.sys.argv[1], 'p15-board')

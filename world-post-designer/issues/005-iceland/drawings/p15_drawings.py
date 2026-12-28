"""Issue 005 page 15 drawings. Usage: python3 p15_drawings.py board|moves OUT.svg

board: a tablut board to play on, 9 x 9. Sources read this session:
  Linnaeus, Lachesis Lapponica, tr. J. E. Smith (London, 1811), ii. 55-58: "a checkered board, and twenty-five pieces"; the king
  in "the central square or royal castle, called konokis"; "eight Swedes his subjects ... in the eight squares, adjoining to
  the royal castle, marked 2 and 3"; "sixteen Muscovites ... the sixteen embroidered squares ... situated four together in the
  middle of each side of the field".
  H. J. R. Murray, A History of Chess (Oxford, 1913), pp. 445-446: "a board of eighty-one squares"; the King "on the central
  square", the Swedes "upon the shaded squares", the Russians on "the crosscut squares"; his examples (King on d5, Russians on
  c5, d4, d6; King on e5, Swede on f5) put the castle on e5, so the letters run a-i from the left and the numbers 1-9 upward.
  The set-up drawn is the usual reading of Linnaeus's figure: the Swedes two deep on each side of the castle, the Muscovites
  three on the middle of each edge with a fourth in front. Linnaeus's own figure was not seen.

moves: three small diagrams of the laws as Linnaeus gives them (9: a man between two enemies is taken, except the king;
  3-6: the king escapes by a clear road to the edge, and his player calls "raichi"; 10: the king in his castle is taken when
  four enemies hold the four squares round it).
"""
import sys
from common import INK, RED, SOFT, PALE, SAND, CRUMB, start, text, P, finish

CLAY, GRAVEL, PINK = '#e6dcc6', '#d3cbbb', '#f2d7d3'

SWEDES = ['e3', 'e4', 'e6', 'e7', 'c5', 'd5', 'f5', 'g5']
MUSCOVITES = ['d1', 'e1', 'f1', 'e2', 'd9', 'e9', 'f9', 'e8', 'a4', 'a5', 'a6', 'b5', 'i4', 'i5', 'i6', 'h5']


def stitches(o, x, y, c, n=3, colour=RED, sw=0.32):
    """Little cross-stitches over a square: Linnaeus's 'embroidered' squares."""
    step = c / n
    a = step * 0.22
    for i in range(n):
        for j in range(n):
            cx, cy = x + step * (i + 0.5), y + step * (j + 0.5)
            o.append(f'<path d="M{cx-a:.2f},{cy-a:.2f}L{cx+a:.2f},{cy+a:.2f}M{cx-a:.2f},{cy+a:.2f}L{cx+a:.2f},{cy-a:.2f}" '
                     f'stroke="{colour}" stroke-width="{sw}" fill="none"/>')


def castle(o, cx, cy, s, colour=RED, sw=0.5):
    """A small tower with battlements, centred on (cx, cy), s wide."""
    w, h = s, s * 0.9
    x0, y0 = cx - w / 2, cy - h / 2
    m = w / 5
    pts = [(x0, y0 + h), (x0, y0), (x0 + m, y0), (x0 + m, y0 + m * 0.8), (x0 + 2 * m, y0 + m * 0.8), (x0 + 2 * m, y0),
           (x0 + 3 * m, y0), (x0 + 3 * m, y0 + m * 0.8), (x0 + 4 * m, y0 + m * 0.8), (x0 + 4 * m, y0), (x0 + w, y0),
           (x0 + w, y0 + h)]
    o.append(f'<polyline points="{P(pts)}" fill="{CRUMB}" stroke="{colour}" stroke-width="{sw}"/>')
    dw = w * 0.26
    o.append(f'<path d="M{cx-dw/2:.2f},{y0+h:.2f}V{y0+h*0.62:.2f}A{dw/2:.2f},{dw/2:.2f} 0 0 1 {cx+dw/2:.2f},{y0+h*0.62:.2f}V{y0+h:.2f}" '
             f'fill="none" stroke="{colour}" stroke-width="{sw}"/>')


def board(out):
    W, H, o = start('206.67x206.67')
    o.pop()
    M = 11.0                       # margin for the letters, numbers and key
    S = W - 2 * M                  # the board
    c = S / 9
    def sq(name):
        col, row = 'abcdefghi'.index(name[0]), int(name[1:])
        return M + col * c, M + (9 - row) * c

    # the key, above the board
    ky = 6.2
    kx = M
    o.append(f'<rect x="{kx:.2f}" y="{ky-3.2:.2f}" width="4.2" height="4.2" fill="{GRAVEL}" stroke="{INK}" stroke-width="0.25"/>')
    text(o, kx + 5.6, ky + 0.6, 'THE EIGHT SWEDES START HERE', 3.0, fam='Oswald', weight=500, ls=0.25)
    kx2 = M + 62
    o.append(f'<rect x="{kx2:.2f}" y="{ky-3.2:.2f}" width="4.2" height="4.2" fill="{PINK}" stroke="{INK}" stroke-width="0.25"/>')
    stitches(o, kx2, ky - 3.2, 4.2, n=2, sw=0.22)
    text(o, kx2 + 5.6, ky + 0.6, 'THE SIXTEEN MUSCOVITES START HERE', 3.0, fam='Oswald', weight=500, ls=0.25)
    kx3 = M + 131
    castle(o, kx3 + 2.1, ky - 1.1, 4.2, sw=0.35)
    text(o, kx3 + 5.6, ky + 0.6, 'THE KING STARTS ON HIS CASTLE', 3.0, fam='Oswald', weight=500, ls=0.25)

    # the squares
    for col in range(9):
        for row in range(9):
            x, y = M + col * c, M + row * c
            o.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{c:.2f}" height="{c:.2f}" fill="#ffffff"/>')
    for name in SWEDES:
        x, y = sq(name)
        o.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{c:.2f}" height="{c:.2f}" fill="{GRAVEL}"/>')
    for name in MUSCOVITES:
        x, y = sq(name)
        o.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{c:.2f}" height="{c:.2f}" fill="{PINK}"/>')
        stitches(o, x, y, c)
    x, y = sq('e5')
    o.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{c:.2f}" height="{c:.2f}" fill="{CRUMB}"/>')
    castle(o, x + c / 2, y + c / 2 - 1.2, c * 0.5, sw=0.7)
    text(o, x + c / 2, y + c - 2.2, 'THE CASTLE', 2.3, 'middle', fam='Oswald', weight=500, fill=RED, ls=0.3)

    # the lines
    for i in range(10):
        p = M + i * c
        o.append(f'<line x1="{p:.2f}" y1="{M:.2f}" x2="{p:.2f}" y2="{M+S:.2f}" stroke="{INK}" stroke-width="0.35"/>')
        o.append(f'<line x1="{M:.2f}" y1="{p:.2f}" x2="{M+S:.2f}" y2="{p:.2f}" stroke="{INK}" stroke-width="0.35"/>')
    o.append(f'<rect x="{M:.2f}" y="{M:.2f}" width="{S:.2f}" height="{S:.2f}" fill="none" stroke="{INK}" stroke-width="1.1"/>')
    o.append(f'<rect x="{M-1.6:.2f}" y="{M-1.6:.2f}" width="{S+3.2:.2f}" height="{S+3.2:.2f}" fill="none" stroke="{INK}" stroke-width="0.3"/>')

    # letters and numbers
    for i, L in enumerate('abcdefghi'):
        cx = M + (i + 0.5) * c
        text(o, cx, M + S + 7.2, L, 4.2, 'middle', fam='Oswald', weight=500, fill=SOFT)
    for r in range(1, 10):
        cy = M + (9 - r + 0.5) * c + 1.5
        text(o, M - 5.4, cy, str(r), 4.2, 'middle', fam='Oswald', weight=500, fill=SOFT)
        text(o, M + S + 5.4, cy, str(r), 4.2, 'middle', fam='Oswald', weight=500, fill=SOFT)
    finish(o, out, 'board')


def moves(out):
    W, H, o = start('101.33x45')
    o.pop()
    n, c = 5, 5.4                  # five squares a side in each little board
    B = n * c
    gap = (W - 3 * B) / 3
    tops = 2.0

    def mini(x0, y0, shade=None):
        for i in range(n):
            for j in range(n):
                fill = '#ffffff' if (i + j) % 2 == 0 else SAND
                o.append(f'<rect x="{x0+i*c:.2f}" y="{y0+j*c:.2f}" width="{c:.2f}" height="{c:.2f}" fill="{fill}"/>')
        if shade:
            i, j, f = shade
            o.append(f'<rect x="{x0+i*c:.2f}" y="{y0+j*c:.2f}" width="{c:.2f}" height="{c:.2f}" fill="{f}"/>')
        for k in range(n + 1):
            o.append(f'<line x1="{x0+k*c:.2f}" y1="{y0:.2f}" x2="{x0+k*c:.2f}" y2="{y0+B:.2f}" stroke="{PALE}" stroke-width="0.25"/>')
            o.append(f'<line x1="{x0:.2f}" y1="{y0+k*c:.2f}" x2="{x0+B:.2f}" y2="{y0+k*c:.2f}" stroke="{PALE}" stroke-width="0.25"/>')
        o.append(f'<rect x="{x0:.2f}" y="{y0:.2f}" width="{B:.2f}" height="{B:.2f}" fill="none" stroke="{INK}" stroke-width="0.4"/>')

    def ctr(x0, y0, i, j): return x0 + (i + 0.5) * c, y0 + (j + 0.5) * c

    def muscovite(x0, y0, i, j):
        cx, cy = ctr(x0, y0, i, j)
        o.append(f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="1.85" fill="{INK}"/>')

    def swede(x0, y0, i, j, dead=False):
        cx, cy = ctr(x0, y0, i, j)
        o.append(f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="1.85" fill="#ffffff" stroke="{INK}" stroke-width="0.4"/>')
        if dead:
            a = 2.5
            o.append(f'<path d="M{cx-a:.2f},{cy-a:.2f}L{cx+a:.2f},{cy+a:.2f}M{cx-a:.2f},{cy+a:.2f}L{cx+a:.2f},{cy-a:.2f}" stroke="{RED}" stroke-width="0.6"/>')

    def king(x0, y0, i, j):
        cx, cy = ctr(x0, y0, i, j)
        o.append(f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="2.05" fill="#ffffff" stroke="{RED}" stroke-width="0.6"/>')
        pts = [(cx - 1.1, cy + 0.7), (cx - 1.1, cy - 0.6), (cx - 0.55, cy - 0.05), (cx, cy - 0.85), (cx + 0.55, cy - 0.05),
               (cx + 1.1, cy - 0.6), (cx + 1.1, cy + 0.7)]
        o.append(f'<polygon points="{P(pts)}" fill="{RED}"/>')

    def arrow(x1, y1, x2, y2, dash=False):
        d = ' stroke-dasharray="0.9 0.7"' if dash else ''
        o.append(f'<line x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" stroke="{RED}" stroke-width="0.55"{d}/>')
        import math
        a = math.atan2(y2 - y1, x2 - x1)
        L, w = 1.6, 0.9
        p1 = (x2 - L * math.cos(a) + w * math.sin(a), y2 - L * math.sin(a) - w * math.cos(a))
        p2 = (x2 - L * math.cos(a) - w * math.sin(a), y2 - L * math.sin(a) + w * math.cos(a))
        o.append(f'<polygon points="{P([(x2, y2), p1, p2])}" fill="{RED}"/>')

    def caption(x0, line1, line2, line3):
        cx = x0 + B / 2
        text(o, cx, tops + B + 5.6, line1, 3.1, 'middle', fam='Oswald', weight=700, ls=0.3)
        text(o, cx, tops + B + 9.6, line2, 2.45, 'middle', italic=True, fill=SOFT)
        text(o, cx, tops + B + 12.9, line3, 2.45, 'middle', italic=True, fill=SOFT)

    # 1. taken
    x0 = gap / 2
    mini(x0, tops)
    muscovite(x0, tops, 1, 2)
    swede(x0, tops, 2, 2, dead=True)
    sx, sy = ctr(x0, tops, 3, 0); ex, ey = ctr(x0, tops, 3, 2)
    o.append(f'<circle cx="{sx:.2f}" cy="{sy:.2f}" r="1.85" fill="none" stroke="{SOFT}" stroke-width="0.35" stroke-dasharray="0.6 0.5"/>')
    muscovite(x0, tops, 3, 2)
    arrow(sx, sy + 2.2, ex, ey - 2.3)
    caption(x0, 'TAKEN', 'a man caught between two', 'enemies in a line comes off')

    # 2. raichi
    x0 = gap / 2 + B + gap
    mini(x0, tops)
    king(x0, tops, 1, 2)
    muscovite(x0, tops, 1, 0)
    swede(x0, tops, 0, 3)
    muscovite(x0, tops, 3, 4)
    kx, ky = ctr(x0, tops, 1, 2); tx, ty = ctr(x0, tops, 4, 2)
    arrow(kx + 2.4, ky, tx + 1.6, ty, dash=True)
    text(o, x0 + B - 0.8, tops + 3.4 * c + 0.2, '“raichi!”', 2.6, 'end', italic=True, fill=RED)
    caption(x0, 'RAICHI!', 'call it when the king has', 'a clear road to the edge')

    # 3. the king taken
    x0 = gap / 2 + 2 * (B + gap)
    mini(x0, tops, shade=(2, 2, CRUMB))
    kx, ky = ctr(x0, tops, 2, 2)
    castle(o, kx, ky - 0.1, 3.6, sw=0.3)
    king(x0, tops, 2, 2)
    for i, j in [(2, 1), (2, 3), (1, 2), (3, 2)]:
        muscovite(x0, tops, i, j)
    caption(x0, 'THE KING IS TAKEN', 'when enemies hold all four', 'squares round his castle')
    finish(o, out, 'moves')


if __name__ == '__main__':
    {'board': board, 'moves': moves}[sys.argv[1]](sys.argv[2])

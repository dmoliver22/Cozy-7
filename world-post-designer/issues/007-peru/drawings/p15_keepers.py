"""Issue 007 page 15: the puzzle khipus. Two keepers knot the same four counts of llamas and a top cord with the total, in
the style of page 4's reading (Locke 1912: single knots for hundreds and tens, a long knot of n turns for 2-9 in the ones,
a single knot for one there, an empty place for zero; the highest place nearest the main cord). The counts are invented for
the game. First keeper, villages A-D: 132, 47, 205, 28, top 412. Second keeper, cords hung C, A, D, B: 250 (wrong: five ten
knots instead of a long knot of five), 132, 28, 47, top 412. 312 x 100 mm.
Run: python3 p15_keepers.py out.svg"""
import sys
from common import INK, RED, SOFT, PALE, SAND, start, text, finish

R, PITCH = 0.85, 1.9
def single(o, x, y):
    o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{R}" fill="{RED}"/>')
    o.append(f'<path d="M{x-0.5:.2f},{y-0.45:.2f} Q{x+0.15:.2f},{y:.2f} {x+0.5:.2f},{y+0.5:.2f}" stroke="#fff" stroke-width="0.22" fill="none"/>')
def long(o, x, y, n):
    L = 1.0 + 0.82 * n
    o.append(f'<rect x="{x-1.0:.2f}" y="{y:.2f}" width="2.0" height="{L:.2f}" rx="1.0" fill="{RED}"/>')
    for i in range(n):
        yy = y + 0.55 + (L - 1.1) * (i + 0.5) / n
        o.append(f'<line x1="{x-0.75:.2f}" y1="{yy-0.3:.2f}" x2="{x+0.75:.2f}" y2="{yy+0.3:.2f}" stroke="#fff" stroke-width="0.2"/>')
    return L
def cord(o, x, y1, y2, w=0.6):
    o.append(f'<line x1="{x:.2f}" y1="{y1:.2f}" x2="{x:.2f}" y2="{y2:.2f}" stroke="{SOFT}" stroke-width="{w}"/>')
def tassel(o, x, y, up=False):
    s = -1 if up else 1
    for dx in (-0.5, 0, 0.5):
        o.append(f'<line x1="{x:.2f}" y1="{y:.2f}" x2="{x+dx:.2f}" y2="{y+s*2.0:.2f}" stroke="{SOFT}" stroke-width="0.3"/>')
def maincord(o, x1, x2, y):
    o.append(f'<line x1="{x1:.2f}" y1="{y:.2f}" x2="{x2:.2f}" y2="{y:.2f}" stroke="{SOFT}" stroke-width="1.4"/>')
    x = x1 + 0.6
    while x < x2 - 0.6:
        o.append(f'<line x1="{x:.2f}" y1="{y-0.55:.2f}" x2="{x+0.8:.2f}" y2="{y+0.55:.2f}" stroke="{INK}" stroke-width="0.18"/>'); x += 1.2

MAIN = 40.0
HUN, TEN, ONE, END = 43.0, 56.0, 69.0, 84.0      # pendant rows (top of each place)
def digits(v): return v // 100, (v // 10) % 10, v % 10
def pendant(o, x, v):
    cord(o, x, MAIN, END); tassel(o, x, END)
    h, t, u = digits(v)
    for i in range(h): single(o, x, HUN + R + i * PITCH)
    for i in range(t): single(o, x, TEN + R + i * PITCH)
    if u == 1: single(o, x, ONE + R)
    elif u: long(o, x, ONE, u)
def topcord(o, x, v):
    cord(o, x, 9.0, MAIN); tassel(o, x, 9.0, up=True)
    h, t, u = digits(v)
    for i in range(h): single(o, x, MAIN - 2.2 - i * PITCH)            # hundreds nearest the main cord
    for i in range(t): single(o, x, 27.0 - i * PITCH)
    if u == 1: single(o, x, 15.5)
    elif u: long(o, x, 11.5, u)

W, H, o = start('312x100'); del o[2]
def lab(x, y, s, anchor='start', fill=SOFT, size=2.5): text(o, x, y, s, size=size, fam='Oswald', weight=500, fill=fill, ls=0.25, anchor=anchor)
def panel(px, title, cords, total, notes):
    # shaded places: hundreds and ones on the pendants, and on the top cord
    for y1, y2, x1, x2 in ((HUN - 1.0, TEN - 1.6, px + 2, px + 148), (ONE - 1.0, END - 1.5, px + 2, px + 148),
                           (MAIN - 9.6, MAIN - 1.2, px + 10, px + 40), (10.4, 20.5, px + 10, px + 40)):
        o.append(f'<rect x="{x1}" y="{y1}" width="{x2-x1}" height="{y2-y1}" fill="{SAND}"/>')
    text(o, px + 46, 9, title, size=3.6, fam='Oswald', weight=600, fill=RED, ls=0.35)
    tx = px + 16
    maincord(o, px + 8, px + 146, MAIN)
    topcord(o, tx, total)
    for y, s in ((16.5, 'ONES'), (25.5, 'TENS'), (35.5, 'HUNDREDS')): lab(tx + 3.2, y, s)
    lab(tx, 5.0, 'TOP CORD: THE TOTAL', 'start', INK, 2.6)
    for y, s in ((HUN + 5.0, 'HUNDREDS'), (TEN + 5.0, 'TENS'), (ONE + 5.0, 'ONES')): lab(px + 4, y, s)
    for i, (letter, v) in enumerate(cords):
        x = px + 52 + i * 26
        pendant(o, x, v)
        text(o, x, 94.5, letter, size=5.0, fam='Oswald', weight=700, anchor='middle')
    lab(px + 52 - 6, 99.2, 'VILLAGE', 'end', SOFT, 2.4)
    for i, line in enumerate(notes):
        text(o, px + 46, 17.0 + i * 4.2, line, size=3.0, italic=True)
panel(2, 'THE FIRST KEEPER', [('A', 132), ('B', 47), ('C', 205), ('D', 28)], 412,
      ['A single knot counts one in its row. A long knot counts', 'as many ones as it has turns. No knot in a row is a zero.', 'Read down from the main cord: hundreds, tens, ones.'])
o.append(f'<line x1="156" y1="3" x2="156" y2="97" stroke="{PALE}" stroke-width="0.35"/>')
panel(162, 'THE SECOND KEEPER', [('C', 250), ('A', 132), ('D', 28), ('B', 47)], 412,
      ['The same llamas, counted again. This keeper hung', 'the cords in another order. The top cord on each', 'khipu reads upward from the main cord.'])
finish(o, sys.argv[1], 'p15_keepers')

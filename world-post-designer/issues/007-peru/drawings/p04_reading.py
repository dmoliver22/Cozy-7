"""Issue 007 page 4: how to read a khipu cord, and Locke's group b, out by a hundred. Redrawn after L. Leland Locke,
American Anthropologist 14 (1912), plate XXIII (the Huando khipu, AMNH B 8713). Cord d2 (319) and group b (150, 641, 636, 90;
top cord 1,417) read alike on Locke's plate and in his table (research_notes/verify-V2-inca-potato.md, Q3)."""
import sys
from common import INK, RED, SOFT, PALE, SAND, start, text, finish

R, PITCH = 0.85, 1.9
def single(o, x, y, ring=False):
    o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{R}" fill="{RED}"/>')
    if ring:
        o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="0.42" fill="none" stroke="#fff" stroke-width="0.22"/>')
    else:
        o.append(f'<path d="M{x-0.5:.2f},{y-0.45:.2f} Q{x+0.15:.2f},{y:.2f} {x+0.5:.2f},{y+0.5:.2f}" stroke="#fff" stroke-width="0.22" fill="none"/>')
def long(o, x, y, n):
    L = 1.0 + 0.82 * n
    o.append(f'<rect x="{x-1.0:.2f}" y="{y:.2f}" width="2.0" height="{L:.2f}" rx="1.0" fill="{RED}"/>')
    for i in range(n):
        yy = y + 0.55 + (L - 1.1) * (i + 0.5) / n
        o.append(f'<line x1="{x-0.75:.2f}" y1="{yy-0.3:.2f}" x2="{x+0.75:.2f}" y2="{yy+0.3:.2f}" stroke="#fff" stroke-width="0.2"/>')
    return L
def cluster(o, x, y0, n):     # n single knots downward from y0
    for i in range(n): single(o, x, y0 + R + i * PITCH)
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

W, H, o = start('206.67x95')
MAIN = 40.0
HUN, TEN, ONE, END, VAL = 42.4, 56.0, 76.0, 87.0, 92.6
# shaded rows: hundreds and ones, across both panels; the top cord's hundreds too
for y1, y2, x1, x2 in ((HUN - 0.9, TEN - 1.6, 2.5, W - 2.5), (ONE - 1.0, END - 0.6, 2.5, W - 2.5), (26.3, 35.2, 65.5, 110)):
    o.append(f'<rect x="{x1}" y="{y1}" width="{x2-x1}" height="{y2-y1}" fill="{SAND}"/>')
def lab(x, y, s, anchor='start'): text(o, x, y, s, size=2.5, fam='Oswald', weight=500, fill=SOFT, ls=0.25, anchor=anchor)

# ---- panel A: one cord ----
text(o, 4, 8, 'HOW TO READ A CORD', size=3.1, fam='Oswald', weight=600, fill=RED, ls=0.3)
for i, s in enumerate(['Each row of knots is a place, like the', 'columns in a sum. A single knot counts', 'one of its row. A long knot counts as', 'many ones as it has turns. A row with', 'no knot is a zero.']):
    text(o, 4, 13.2 + i * 3.55, s, size=2.75)
for y, s in ((HUN + 2.6, 'HUNDREDS'), (TEN + 2.6, 'TENS'), (ONE + 2.6, 'ONES')): lab(4, y, s)
cx = 38
maincord(o, 26, 52, MAIN); cord(o, cx, MAIN, END); tassel(o, cx, END)
cluster(o, cx, HUN, 3); single(o, cx, TEN + R); L = long(o, cx, ONE, 9)
for y, s in ((HUN + 3.9, '300'), (TEN + 1.6, '10'), (ONE + L / 2 + 1.0, '9')):
    text(o, cx + 3.0, y, s, size=2.8, fam='Oswald', weight=600, fill=RED)
text(o, cx, VAL, '319', size=3.8, fam='Oswald', weight=700, anchor='middle')
o.append(f'<line x1="63" y1="4" x2="63" y2="{H-4}" stroke="{PALE}" stroke-width="0.3"/>')

# ---- panel B: Locke's group b ----
for y, s in ((14.8, 'ONES'), (23.4, 'TENS'), (31.6, 'HUNDREDS'), (37.4, 'THOUSANDS'), (HUN + 2.6, 'HUNDREDS'), (TEN + 2.6, 'TENS'), (ONE + 2.6, 'ONES')): lab(67, y, s)
maincord(o, 90, 204, MAIN)
tx = 98                                    # the top cord rises from the main cord
cord(o, tx, 8.5, MAIN); tassel(o, tx, 8.5, up=True)
single(o, tx, 36.6, ring=True)
for i in range(4): single(o, tx, 33.4 - i * PITCH)
single(o, tx, 22.6); Lt = long(o, tx, 10.6, 7)
for y, s in ((37.4, '1,000'), (31.0, '400'), (23.4, '10'), (14.8, '7')):
    text(o, tx + 2.6, y, s, size=2.5, fam='Oswald', weight=600, fill=RED)
text(o, 116, 8, 'A SUM OUT BY A HUNDRED', size=3.1, fam='Oswald', weight=600, fill=RED, ls=0.3)
text(o, 116, 13.2, 'The top cord holds the total of the four cords below: 1,417.', size=2.75)
text(o, 116, 16.75, 'But the four cords add up to 1,517.', size=2.75, weight=600, fill=RED)
text(o, 116, 20.3, 'On the fourth, Locke found the scrap of an extra cord.', size=2.75)
text(o, 116, 23.85, 'Group b of the Huando khipu, after Locke, 1912.', size=2.5, italic=True, fill=SOFT)

PX = [112, 132, 152, 172]
spec = [(1, 5, 0), (6, 4, 1), (6, 3, 6), (0, 9, 0)]    # hundreds, tens, ones
for x, (h, t, u) in zip(PX, spec):
    end = END if x != 172 else END - 2.5
    cord(o, x, MAIN, end)
    cluster(o, x, HUN, h); cluster(o, x, TEN, t)
    if u == 1: single(o, x, ONE + R)
    elif u > 1: long(o, x, ONE, u)
    if x == 172:   # cord 4 ends in a loop, and carries the scrap of a subsidiary cord
        o.append(f'<path d="M{x:.2f},{end:.2f} q-1.6,2.2 0,3.4 q1.6,-1.2 0,-3.4" fill="none" stroke="{SOFT}" stroke-width="0.5"/>')
        o.append(f'<path d="M{x+0.2:.2f},{MAIN+1.4:.2f} l3.2,3.0 m0,0 l0.5,0.9 m-0.5,-0.9 l0.9,0.3" fill="none" stroke="{SOFT}" stroke-width="0.45"/>')
        text(o, x + 5.0, MAIN + 6.0, 'scrap', size=2.4, italic=True, fill=SOFT)
    else:
        tassel(o, x, end)
vals = ['150', '641', '636', '90']
for i, (x, s) in enumerate(zip(PX, vals)):
    text(o, x, VAL, s, size=3.8, fam='Oswald', weight=700, anchor='middle')
    if i < 3: text(o, x + 10, VAL, '+', size=3.4, fam='Oswald', weight=500, fill=SOFT, anchor='middle')
text(o, 182, VAL, '= 1,517', size=3.8, fam='Oswald', weight=700, fill=RED)
finish(o, sys.argv[1], 'p04_reading')

"""Page 10: how the Urquharts weighed one branch of butterflies, in three steps and a sum.
Source, read directly: F. A. & N. R. Urquhart, J. Lepid. Soc. 30(3): 153-158 (1976), p. 156-157. A small branch 1.5 m long, 2 m from
the ground, weighed down by roosting monarchs; the height of its tip measured; the butterflies removed, so the branch returned to its
unweighted position; a cord tied near the tip to a bag; stones put in the bag until the tip returned to its laden position; the bag of
stones weighed at base, 3,800 g; one monarch 0.61 g (mean of 50 of both sexes); so about 6,230 butterflies on that one branch.
python3 branch.py out.svg   (SIZE=101.33x204 by default, millimetres)"""
import sys, math, random
from common import INK, RED, SOFT, PALE, SAND, CRUMB, start, text, P, finish

W, H, o = start('101.33x204')
LAB = 'Oswald'
random.seed(7)

def title(y, s):
    o.append(f'<rect x="0.3" y="{y:.2f}" width="{W-0.6:.2f}" height="9" fill="{INK}"/>')
    text(o, 4, y + 6.3, s, 3.4, fam=LAB, weight=600, ls=0.25, fill='#fff')
def lines(x, y, rows, size=2.9, lead=3.75, **kw):
    for i, r in enumerate(rows):
        text(o, x, y + i * lead, r, size, **kw)
def num(x, y, n):
    o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="2.6" fill="{RED}"/>')
    text(o, x, y + 1.15, str(n), 3.2, anchor='middle', fam=LAB, weight=600, fill='#fff')

def branch_pts(x0, y0, length, drop, n=24):
    """A branch leaving the trunk at (x0, y0), bending so that its tip is `drop` mm lower (a cantilever curve)."""
    pts = []
    for i in range(n + 1):
        t = i / n
        pts.append((x0 + length * t * (1 - 0.06 * drop / 20 * t), y0 + drop * (3 * t * t - t ** 3) / 2))
    return pts
def draw_branch(pts, width=1.2):
    o.append(f'<polyline points="{P(pts)}" fill="none" stroke="{INK}" stroke-width="{width}"/>')
    # needles: short strokes either side, thinning to the tip
    for i in range(2, len(pts) - 1):
        (xa, ya), (xb, yb) = pts[i - 1], pts[i]
        ang = math.atan2(yb - ya, xb - xa)
        for sgn in (-1, 1):
            a = ang + sgn * 1.05
            L = 2.4 * (1 - i / len(pts) * 0.5)
            o.append(f'<line x1="{xb:.2f}" y1="{yb:.2f}" x2="{xb + L * math.cos(a):.2f}" y2="{yb + L * math.sin(a):.2f}" stroke="{SOFT}" stroke-width="0.25"/>')
def butterfly_closed(x, y, s=1.0, rot=0, fill=RED):
    """A monarch hanging with its wings closed, seen side-on: a rounded wedge."""
    d = f'M0,0 C{0.9*s:.2f},{0.4*s:.2f} {1.3*s:.2f},{1.7*s:.2f} {0.5*s:.2f},{2.6*s:.2f} L{-0.2*s:.2f},{2.0*s:.2f} C{-0.6*s:.2f},{1.2*s:.2f} {-0.5*s:.2f},{0.4*s:.2f} 0,0 Z'
    o.append(f'<path d="{d}" transform="translate({x:.2f},{y:.2f}) rotate({rot:.1f})" fill="{fill}" stroke="{INK}" stroke-width="0.12"/>')
def butterfly_open(x, y, s=1.0, rot=0):
    """A monarch in flight, seen from above: two pairs of wings."""
    d = (f'M0,0 C{-1.6*s:.2f},{-1.6*s:.2f} {-2.6*s:.2f},{-0.4*s:.2f} {-1.4*s:.2f},{0.4*s:.2f} C{-2.0*s:.2f},{1.2*s:.2f} {-1.0*s:.2f},{1.9*s:.2f} 0,{0.6*s:.2f} '
         f'C{1.0*s:.2f},{1.9*s:.2f} {2.0*s:.2f},{1.2*s:.2f} {1.4*s:.2f},{0.4*s:.2f} C{2.6*s:.2f},{-0.4*s:.2f} {1.6*s:.2f},{-1.6*s:.2f} 0,0 Z')
    o.append(f'<path d="{d}" transform="translate({x:.2f},{y:.2f}) rotate({rot:.1f})" fill="{RED}" stroke="{INK}" stroke-width="0.12"/>')
def laden(pts):
    """Clusters hanging under the branch, deepest near the trunk."""
    for i in range(1, len(pts) - 1):
        x, y = pts[i]
        depth = 3 if i < len(pts) * 0.7 else 2
        for k in range(depth):
            for j in range(2):
                butterfly_closed(x + random.uniform(-0.8, 0.8) + j * 0.9, y + 0.6 + k * 1.9 + random.uniform(-0.3, 0.3),
                                 0.85, random.uniform(-25, 25), RED if random.random() > 0.25 else SOFT)
def dashed(x0, x1, y, col=RED):
    o.append(f'<line x1="{x0:.2f}" y1="{y:.2f}" x2="{x1:.2f}" y2="{y:.2f}" stroke="{col}" stroke-width="0.35" stroke-dasharray="1.2 0.9"/>')
def arrow_v(x, y0, y1, col=RED):
    o.append(f'<line x1="{x:.2f}" y1="{y0:.2f}" x2="{x:.2f}" y2="{y1:.2f}" stroke="{col}" stroke-width="0.35"/>')
    for y, d in ((y0, 1), (y1, -1)):
        o.append(f'<path d="M{x - 0.9:.2f},{y + d * 1.5:.2f} L{x:.2f},{y:.2f} L{x + 0.9:.2f},{y + d * 1.5:.2f}" fill="none" stroke="{col}" stroke-width="0.35"/>')

title(0.3, 'HOW TO WEIGH A BRANCH OF BUTTERFLIES')

PANEL = 46.0
TRUNK_X, BR_LEN = 8.5, 44.0            # the branch drawn 44 mm long (1.5 m)
TXT_X = 62.0
steps = [
    ('laden', ['Find a small branch,', '1.5 metres long, bent', 'down by butterflies.', 'Measure how far its', 'tip hangs above the', 'ground.']),
    ('empty', ['Take the butterflies', 'off. The branch', 'springs up.']),
    ('bag',   ['Tie a bag near the', 'tip. Put stones in it', 'until the tip comes', 'back down to the', 'mark. Take the bag', 'home and weigh it.']),
]
DROP_LADEN, DROP_EMPTY = 15.0, 3.0
for n, (kind, words) in enumerate(steps):
    top = 12.5 + n * (PANEL + 1.5)
    ground = top + PANEL - 4.5
    if n:
        o.append(f'<line x1="3" y1="{top - 1.5:.2f}" x2="{W - 3:.2f}" y2="{top - 1.5:.2f}" stroke="{PALE}" stroke-width="0.3"/>')
    # ground and trunk
    o.append(f'<line x1="3" y1="{ground:.2f}" x2="{TXT_X - 4:.2f}" y2="{ground:.2f}" stroke="{INK}" stroke-width="0.5"/>')
    for k in range(9):
        gx = 5 + k * 6.2
        o.append(f'<line x1="{gx:.2f}" y1="{ground:.2f}" x2="{gx - 1.6:.2f}" y2="{ground + 1.6:.2f}" stroke="{PALE}" stroke-width="0.25"/>')
    o.append(f'<rect x="{TRUNK_X - 2.6:.2f}" y="{top + 1:.2f}" width="5.2" height="{ground - top - 1:.2f}" fill="{SAND}" stroke="{INK}" stroke-width="0.45"/>')
    by = top + 6.5
    drop = DROP_EMPTY if kind == 'empty' else DROP_LADEN
    pts = branch_pts(TRUNK_X + 2.6, by, BR_LEN, drop)
    draw_branch(pts)
    tipx, tipy = pts[-1]
    markY = branch_pts(TRUNK_X + 2.6, by, BR_LEN, DROP_LADEN)[-1][1]
    if kind == 'laden':
        laden(pts)
        arrow_v(tipx + 2.2, tipy + 0.3, ground - 0.3)
        text(o, tipx + 3.4, (tipy + ground) / 2 + 1, 'measure', 2.5, fill=RED, italic=True)
    elif kind == 'empty':
        dashed(TRUNK_X + 6, tipx + 3, markY)
        text(o, TRUNK_X + 6, markY - 1.3, 'the mark', 2.5, fill=RED, italic=True)
        for (bx, byy, r) in ((22, top + 15, -20), (31, top + 19, 15), (40, top + 14, -5), (47, top + 23, 25), (27, top + 25, 5), (51, top + 13, -30)):
            butterfly_open(bx, byy, 0.95, r)
    else:
        dashed(TRUNK_X + 6, tipx + 3, markY)
        text(o, TRUNK_X + 6, markY - 1.3, 'the mark', 2.5, fill=RED, italic=True)
        kx, ky = pts[-4]
        bag_top = ground - 13.5
        o.append(f'<line x1="{kx:.2f}" y1="{ky:.2f}" x2="{kx:.2f}" y2="{bag_top:.2f}" stroke="{INK}" stroke-width="0.35"/>')
        # the bag: a sack gathered at the neck, with stones showing at the mouth
        bx = kx
        d = (f'M{bx - 1.2:.2f},{bag_top + 1.2:.2f} C{bx - 6.5:.2f},{bag_top + 4:.2f} {bx - 6.5:.2f},{bag_top + 11.5:.2f} {bx:.2f},{bag_top + 11.5:.2f} '
             f'C{bx + 6.5:.2f},{bag_top + 11.5:.2f} {bx + 6.5:.2f},{bag_top + 4:.2f} {bx + 1.2:.2f},{bag_top + 1.2:.2f} Z')
        o.append(f'<path d="{d}" fill="{CRUMB}" stroke="{INK}" stroke-width="0.45"/>')
        o.append(f'<path d="M{bx - 1.6:.2f},{bag_top + 1.2:.2f} L{bx + 1.6:.2f},{bag_top + 1.2:.2f}" stroke="{INK}" stroke-width="0.6"/>')
        for (sx, sy, r) in ((-2.6, 6.5, 1.5), (0.6, 7.6, 1.7), (2.9, 5.6, 1.2), (-0.9, 4.4, 1.1), (-3.2, 8.9, 1.0), (2.2, 9.2, 1.1)):
            o.append(f'<ellipse cx="{bx + sx:.2f}" cy="{bag_top + sy:.2f}" rx="{r:.2f}" ry="{r * 0.78:.2f}" fill="{PALE}" stroke="{SOFT}" stroke-width="0.2"/>')
        text(o, bx - 7.6, bag_top + 7.5, 'stones', 2.5, anchor='end', fill=RED, italic=True)
    num(TXT_X + 2.2, top + 4.2, n + 1)
    lines(TXT_X + 6.2, top + 5.3, words, 2.9, 3.75)

# ------------------------------------------------------------ the sum
top = 12.5 + 3 * (PANEL + 1.5)
o.append(f'<rect x="3" y="{top - 0.5:.2f}" width="{W - 6:.2f}" height="{H - top - 3:.2f}" fill="{SAND}" stroke="none"/>')
num(7.2, top + 4.2, 4)
rows = [('The bag of stones weighed', '3,800 g', INK), ('One monarch weighs', '0.61 g', INK)]
y = top + 5.3
for lab, val, col in rows:
    text(o, 12, y, lab, 3.0)
    text(o, W - 7, y, val, 3.4, anchor='end', fam=LAB, weight=600, fill=col)
    o.append(f'<line x1="12" y1="{y + 1.6:.2f}" x2="{W - 7:.2f}" y2="{y + 1.6:.2f}" stroke="{PALE}" stroke-width="0.25"/>')
    y += 5.6
text(o, 12, y + 0.4, 'So that one branch was holding about', 3.0)
text(o, 12, y + 11.2, '6,230', 10.5, fam=LAB, weight=600, fill=RED)
text(o, 37.5, y + 11.2, 'butterflies', 5.0, italic=True)
lines(12, y + 18.6, ['There were more than a thousand trees,',
                    'with branches much bigger than this one.'], 2.7, 3.5, italic=True, fill=SOFT)

out = sys.argv[1] if len(sys.argv) > 1 else 'branch.svg'
finish(o, out, 'branch')

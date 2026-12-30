"""Issue 008 · page 5: how a root bridge is made, as Yule described the Ringhot bridge in JASB XIII (1844) p. 613: two great roots,
one over the other; shoots from the upper "bound round, and grown into the lower", so the upper is "a hand-rail and suspending chain",
the lower "a footway"; roots "laced and twisted into a sort of ladder" up the bank; "above eighty feet" long, "about twenty" above the
dry-season water. A diagram, not to scale; no figures or animals. Redrawn after the review with a living tree on each bank, as most of
the bridges Yule saw were made ("grown from the roots of two trees, one on each bank ... bound together in the middle"). Usage: p05_grow.py out.svg (SIZE=WxH in mm)."""
import sys, os
from common import *

W, H, o = start('101.33x80')
o[2] = ''
wl, bank = 60.0, 40.0
mid = W / 2
text(o, 0.3, 4.0, 'HOW A BRIDGE IS GROWN', 3.4, 'start', fam='Oswald', weight=700, fill=RED, ls=0.4)
# banks and water
o.append(f'<path d="M0,{H - 9} L0,{bank} Q9,{bank - 1.4} 18,{bank + 2.5} L26,{wl} L26,{H - 9} L{W-26:.2f},{H - 9} L{W-26:.2f},{wl} L{W-18:.2f},{bank + 2.5} Q{W-9:.2f},{bank - 1.4} {W:.2f},{bank} L{W:.2f},{H - 9} Z" fill="{CLAY}"/>')
o.append(f'<rect x="26" y="{wl}" width="{W-52:.2f}" height="{H - 9 - wl:.2f}" fill="{GRAVEL}"/>')
for i in range(5):
    x = 30 + i * 8.6
    o.append(f'<path d="M{x},{wl + 3 + (i % 2) * 2.6} q 1.6,-0.9 3.2,0 t 3.2,0" fill="none" stroke="{SOFT}" stroke-width="0.3"/>')
# a living tree on each bank: crown, trunk, hanging roots
for side in (1, -1):
    tx = 13.0 if side == 1 else W - 13.0
    for dx, dy, rr in ((-6.5, 2.5, 5.0), (6.2, 2.2, 5.2), (-3.2, -2.2, 5.0), (3.4, -2.4, 4.8), (0, 2.0, 6.2)):
        o.append(f'<circle cx="{tx + dx:.2f}" cy="{15.6 + dy:.2f}" r="{rr}" fill="{GRAVEL}" stroke="{SOFT}" stroke-width="0.35"/>')
    o.append(f'<path d="M{tx - 3.2:.2f},{bank + 0.8} Q{tx - 1.8:.2f},31 {tx - 1.9:.2f},22 L{tx + 1.9:.2f},22 Q{tx + 1.8:.2f},31 {tx + 3.2:.2f},{bank + 0.8} Z" fill="{SOFT}"/>')
    for dx in (-7.2, -4.8, 5.4):
        o.append(f'<path d="M{tx + dx:.2f},21.5 q {side * 0.7:.2f},8 0,{bank - 22:.2f}" fill="none" stroke="{SOFT}" stroke-width="0.35"/>')
def q(a, b, c, t): return (1 - t) ** 2 * a + 2 * (1 - t) * t * b + t * t * c
XA, XB, UP, LO = 15.0, mid + 9, (25.0, 34.5, 31.5), (34.0, 45.5, 42.5)
for m in (lambda x: x, lambda x: W - x):
    for (y0, yc, y1), wd in ((UP, 1.3), (LO, 2.1)):
        o.append(f'<path d="M{m(XA):.2f},{y0} Q{m((XA + XB) / 2):.2f},{yc} {m(XB):.2f},{y1}" fill="none" stroke="{INK}" stroke-width="{wd}" stroke-linecap="round"/>')
    for k in range(1, 6):                  # the shoots, from the upper root into the lower
        t = 0.08 + k * 0.125; x = m(q(XA, (XA + XB) / 2, XB, t))
        o.append(f'<line x1="{x:.2f}" y1="{q(*UP, t) + 0.5:.2f}" x2="{x:.2f}" y2="{q(*LO, t) - 0.9:.2f}" stroke="{RED}" stroke-width="0.55"/>')
for x in (mid - 6, mid - 2, mid + 2, mid + 6):        # tied together where the two trees' roots overlap
    for y in (31.9, 42.9):
        o.append(f'<ellipse cx="{x:.2f}" cy="{y:.2f}" rx="0.8" ry="1.6" fill="none" stroke="{RED}" stroke-width="0.5"/>')
# "a sort of ladder" of laced roots, from the water up the left bank
ax, ay, bx, by = 27.5, wl + 1.0, 18.5, bank + 1.5
nx, ny = 1.9, 0.85
for sg in (1, -1):
    o.append(f'<line x1="{ax + sg*nx:.2f}" y1="{ay + sg*ny:.2f}" x2="{bx + sg*nx:.2f}" y2="{by + sg*ny:.2f}" stroke="{INK}" stroke-width="0.7"/>')
for k in range(1, 7):
    t = k / 7; cx, cy = ax + (bx - ax) * t, ay + (by - ay) * t
    o.append(f'<line x1="{cx - nx:.2f}" y1="{cy - ny:.2f}" x2="{cx + nx:.2f}" y2="{cy + ny:.2f}" stroke="{INK}" stroke-width="0.6"/>')
text(o, mid, 14.0, 'upper roots:', 3.1, 'middle', italic=True); text(o, mid, 18.0, 'the hand-rail', 3.1, 'middle', italic=True)
o.append(f'<line x1="{mid}" y1="19.4" x2="{mid}" y2="29.6" stroke="{SOFT}" stroke-width="0.25"/>')
text(o, mid, 50.4, 'lower roots: the footway', 3.1, 'middle', italic=True)
text(o, 32.0, 56.6, 'a ladder of laced roots', 2.9, 'start', italic=True)
text(o, 0.3, H - 4.4, 'Red: shoots “grown into the lower” root; rings, where the trees are tied.', 2.75, 'start', fill=RED)
text(o, 0.3, H - 0.6, 'After Yule’s description, 1844. Not to scale. Drawing: The World Post', 2.6, 'start', fill=SOFT)
finish(o, sys.argv[1], 'p05_grow')

"""Issue 008 · page 5: how a root bridge is made, as Yule described the Ringhot bridge in JASB XIII (1844) p. 613: two great roots,
one over the other; shoots from the upper "bound round, and grown into the lower", so the upper is "a hand-rail and suspending chain",
the lower "a footway"; roots "laced and twisted into a sort of ladder" up the bank; "above eighty feet" long, "about twenty" above the
dry-season water. A diagram, not to scale; no figures or animals. Redrawn after the review with a living tree on each bank, as most of
the bridges Yule saw were made ("grown from the roots of two trees, one on each bank ... bound together in the middle"). Usage: p05_grow.py out.svg (SIZE=WxH in mm)."""
import sys, os
from common import *

W, H, o = start('101.33x46')
o[2] = ''
if os.environ.get('BG'):
    o[1] = o[1].replace('#fff', os.environ['BG'])
wl = 38.0
bank = 21.0
# banks and water
o.append(f'<path d="M0,{H} L0,{bank} Q8,{bank - 1} 15,{bank + 2} L21,{wl} L{W-21:.2f},{wl} L{W-15:.2f},{bank + 2} Q{W-8:.2f},{bank - 1} {W:.2f},{bank} L{W:.2f},{H} Z" fill="{CLAY}"/>')
o.append(f'<rect x="21" y="{wl}" width="{W-42:.2f}" height="{H-wl:.2f}" fill="{GRAVEL}"/>')
for i in range(3):
    x = 34 + i * 11
    o.append(f'<path d="M{x},{wl + 2.5} q 2,-1 4,0 t 4,0" fill="none" stroke="{SOFT}" stroke-width="0.25"/>')
# a living tree on each bank: crown, trunk, and the roots it sends across
for side in (1, -1):
    tx = 7.5 if side == 1 else W - 7.5
    # crown
    o.append(f'<ellipse cx="{tx:.2f}" cy="5.2" rx="10.5" ry="6.2" fill="{GRAVEL}" stroke="{SOFT}" stroke-width="0.35"/>')
    for k in range(5):
        cx = tx + side * (-6 + k * 3.2); cy = 3.4 + (k % 2) * 3.2
        o.append(f'<ellipse cx="{cx:.2f}" cy="{cy:.2f}" rx="3.2" ry="2.3" fill="none" stroke="{SOFT}" stroke-width="0.25"/>')
    # trunk, flaring into the bank
    o.append(f'<path d="M{tx - 2.2:.2f},{bank + 0.5} Q{tx - 1.4:.2f},14 {tx - 1.5:.2f},8 L{tx + 1.5:.2f},8 Q{tx + 1.4:.2f},14 {tx + 2.2:.2f},{bank + 0.5} Z" fill="{SOFT}"/>')
    # hanging aerial roots
    for dx in (-4.5, 3.8):
        o.append(f'<path d="M{tx + dx:.2f},9.5 q {side * 0.6:.2f},5 0,{bank - 10:.2f}" fill="none" stroke="{SOFT}" stroke-width="0.3"/>')
mid = W / 2
# the upper roots (hand-rail) and lower roots (footway), one from each tree, overlapping in the middle
def root(x0, y0, x1, y1, sag, wdt):
    xc = (x0 + x1) / 2
    o.append(f'<path d="M{x0:.2f},{y0:.2f} Q{xc:.2f},{y1 + sag:.2f} {x1:.2f},{y1:.2f}" fill="none" stroke="{INK}" stroke-width="{wdt}" stroke-linecap="round"/>')
root(9.5, 11.5, mid + 8, 17.6, 2.2, 1.0)
root(W - 9.5, 11.5, mid - 8, 17.6, 2.2, 1.0)
root(10.0, 17.5, mid + 8, 23.6, 2.2, 1.6)
root(W - 10.0, 17.5, mid - 8, 23.6, 2.2, 1.6)
# where the two trees' roots overlap: tied together
for x in (mid - 6, mid - 2, mid + 2, mid + 6):
    for y in (17.7, 23.7):
        o.append(f'<ellipse cx="{x:.2f}" cy="{y:.2f}" rx="0.6" ry="1.1" fill="none" stroke="{RED}" stroke-width="0.35"/>')
# shoots bound from upper into lower
for x in (17, 23, 29, 35, W - 35, W - 29, W - 23, W - 17):
    t = (x - 9.5) / (mid + 8 - 9.5) if x < mid else (W - 9.5 - x) / (W - 9.5 - (mid - 8))
    yu = (1 - t) ** 2 * 11.5 + 2 * (1 - t) * t * (17.6 + 2.2) + t * t * 17.6
    yl = (1 - t) ** 2 * 17.5 + 2 * (1 - t) * t * (23.6 + 2.2) + t * t * 23.6
    o.append(f'<line x1="{x:.2f}" y1="{yu + 0.5:.2f}" x2="{x:.2f}" y2="{yl - 0.7:.2f}" stroke="{RED}" stroke-width="0.35"/>')
# "a sort of ladder" of laced roots up the left bank
for i in range(4):
    y = bank + 1.2 + i * 3.5
    o.append(f'<line x1="{12.6 + i*1.25:.2f}" y1="{y:.2f}" x2="{16.0 + i*1.25:.2f}" y2="{y:.2f}" stroke="{INK}" stroke-width="0.4"/>')
o.append(f'<line x1="12.6" y1="{bank}" x2="16.8" y2="{bank + 13}" stroke="{INK}" stroke-width="0.4"/><line x1="16" y1="{bank}" x2="20.2" y2="{bank + 13}" stroke="{INK}" stroke-width="0.4"/>')
# labels
text(o, mid, 5.0, 'upper roots: the hand-rail', 2.6, 'middle', italic=True)
text(o, mid, 13.6, 'tied in the middle', 2.2, 'middle', fill=RED)
text(o, mid, 29.6, 'lower roots: the footway', 2.6, 'middle', italic=True)
text(o, mid, 34.0, 'red: shoots “bound round, and grown into the lower”', 2.3, 'middle', fill=RED)
text(o, 2.5, 44.4, '“a sort of ladder”', 2.3, 'start', italic=True, fill=SOFT)
text(o, W - 2, 44.4, 'After Yule, 1844. Not to scale', 2.2, 'end', fill=SOFT)
finish(o, sys.argv[1], 'p05_grow')

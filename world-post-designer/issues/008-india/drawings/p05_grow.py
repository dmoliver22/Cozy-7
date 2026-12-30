"""Issue 008 · page 5: how a root bridge is made, as Yule described the Ringhot bridge in JASB XIII (1844) p. 613: two great roots,
one over the other; shoots from the upper "bound round, and grown into the lower", so the upper is "a hand-rail and suspending chain",
the lower "a footway"; roots "laced and twisted into a sort of ladder" up the bank; "above eighty feet" long, "about twenty" above the
dry-season water. A diagram, not to scale; no figures or animals. Usage: p05_grow.py out.svg (SIZE=WxH in mm)."""
import sys, os
from common import *

W, H, o = start('101.33x40')
o[2] = ''
if os.environ.get('BG'):
    o[1] = o[1].replace('#fff', os.environ['BG'])
wl = 33.0
# banks and water
o.append(f'<path d="M0,{H} L0,15 Q8,14 14,17 L20,{wl} L{W-20},{wl} L{W-14},17 Q{W-8},14 {W},15 L{W},{H} Z" fill="{CLAY}"/>')
o.append(f'<rect x="20" y="{wl}" width="{W-40:.2f}" height="{H-wl:.2f}" fill="{GRAVEL}"/>')
for i in range(3):
    x = 25 + i * 11
    o.append(f'<path d="M{x},{wl + 2.5} q 2,-1 4,0 t 4,0" fill="none" stroke="{SOFT}" stroke-width="0.25"/>')
# two trunks
for tx in (7.5, W - 7.5):
    o.append(f'<path d="M{tx - 2.6},15.5 L{tx - 1.6},2 L{tx + 1.6},2 L{tx + 2.6},15.5 Z" fill="{SOFT}"/>')
# upper root (hand-rail) and lower root (footway)
up = f'M9,9 Q{W/2:.2f},16 {W-9:.2f},9'
lo = f'M11,15 Q{W/2:.2f},22 {W-11:.2f},15'
o.append(f'<path d="{up}" fill="none" stroke="{INK}" stroke-width="1.0"/>')
o.append(f'<path d="{lo}" fill="none" stroke="{INK}" stroke-width="1.6"/>')
# shoots bound from upper into lower
def qy(t, y0, yc, y1): return (1 - t) ** 2 * y0 + 2 * (1 - t) * t * yc + t * t * y1
def qx(t, x0, xc, x1): return (1 - t) ** 2 * x0 + 2 * (1 - t) * t * xc + t * t * x1
for i in range(1, 12):
    t = i / 12
    x = qx(t, 9, W / 2, W - 9); y1 = qy(t, 9, 16, 9)
    x2 = qx(t, 11, W / 2, W - 11); y2 = qy(t, 15, 22, 15)
    o.append(f'<line x1="{x:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" stroke="{RED}" stroke-width="0.35"/>')
# ladder of laced roots up the left bank
for i in range(4):
    y = 17 + i * 3.6
    o.append(f'<line x1="{10 + i*1.25:.2f}" y1="{y:.2f}" x2="{13.4 + i*1.25:.2f}" y2="{y:.2f}" stroke="{INK}" stroke-width="0.4"/>')
o.append(f'<line x1="10" y1="16" x2="14.2" y2="28" stroke="{INK}" stroke-width="0.4"/><line x1="13.4" y1="16" x2="17.6" y2="28" stroke="{INK}" stroke-width="0.4"/>')
# labels
text(o, W / 2, 6.2, 'upper root: “a hand-rail and suspending chain”', 2.5, 'middle', italic=True)
text(o, W / 2, 25.5, 'lower root: “a footway”', 2.5, 'middle', italic=True)
text(o, W / 2 + 22, 30.2, 'red: shoots “bound round, and grown into the lower”', 2.3, 'middle', fill=RED)
text(o, 3, 37.8, '“a sort of ladder”', 2.3, 'start', italic=True, fill=SOFT)
text(o, W - 2, 37.8, 'Yule, 1844. Diagram, not to scale', 2.2, 'end', fill=SOFT)
finish(o, sys.argv[1], 'p05_grow')

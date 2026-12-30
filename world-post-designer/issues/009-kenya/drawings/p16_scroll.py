"""Issue 009 page 16: a paper roll, unrolled between its two rods, for the four stories of next month (the oldest dated printed book is a roll like this,
sixteen feet long). Nothing is written on it here. Usage: p16_scroll.py out.svg (SIZE=312x126)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import start, finish, INK, RED, SOFT, PALE, SAND, CRUMB, CLAY, GRAVEL
W, H, o = start('312x126'); del o[2]
t, b = 5, H - 5
o.append(f'<rect x="8" y="{t}" width="{W-16}" height="{b-t}" fill="{CRUMB}"/><path d="M8,{t} H{W-8} M8,{b} H{W-8}" stroke="{INK}" stroke-width="0.5"/>')
o.append(f'<path d="M12,{t+1.6} H{W-12} M12,{b-1.6} H{W-12}" stroke="{PALE}" stroke-width="0.35"/>')
for s, x in ((1, 2.4), (-1, W - 2.4)):                    # the rolled ends, turning in on themselves, and the rods
    a = lambda d: x + s * d
    lo = min(a(0), a(9.6))
    o.append(f'<rect x="{lo}" y="{t-1.2}" width="9.6" height="{b-t+2.4}" rx="1.2" fill="{CLAY}" stroke="{INK}" stroke-width="0.6"/>')
    for d, c in ((1.4, GRAVEL), (2.6, GRAVEL), (7.6, '#fff'), (8.5, GRAVEL)): o.append(f'<line x1="{a(d)}" y1="{t-0.6}" x2="{a(d)}" y2="{b+0.6}" stroke="{c}" stroke-width="0.7"/>')
    for y in (0.6, H - 4.4): o.append(f'<rect x="{min(a(2.6), a(7)):.2f}" y="{y}" width="4.4" height="3.8" rx="1" fill="{RED}" stroke="{INK}" stroke-width="0.5"/>')
finish(o, sys.argv[1], 'scroll')

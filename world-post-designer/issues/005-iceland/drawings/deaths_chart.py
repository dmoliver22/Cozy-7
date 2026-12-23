"""Page 4: deaths in Iceland, year by year, 1782-1787.

Figures: C. E. Wieners & G. Hálfdanarson, Natural Hazards and Earth System Sciences 24 (2024) 2971-2994, Table 1
(CC BY 4.0), from Jónsson & Magnússon 1997. "The average annual mortality in 18th-century Iceland was just over 1500"
(same paper, section 4.1): drawn as the dashed line.
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from common import start, finish, text, INK, RED, SOFT, PALE, SAND

W, H, o = start('48.67x48')
o.pop(2)
data = [(1782, 1231), (1783, 1227), (1784, 5429), (1785, 5649), (1786, 2128), (1787, 920)]
text(o, 0, 3.6, 'DEATHS IN ICELAND,', size=3.0, fam='Oswald', weight=600, ls=0.25)
text(o, 0, 7.4, 'YEAR BY YEAR', size=3.0, fam='Oswald', weight=600, ls=0.25)
x0, x1, yb, yt = 1.0, W - 0.5, H - 5.0, 18.5
vmax = 6000
def y(v): return yb - (yb - yt) * v / vmax
bw = (x1 - x0) / len(data)
for i, (yr, v) in enumerate(data):
    cx = x0 + bw * (i + 0.5); w = bw * 0.62
    col = RED if yr in (1784, 1785) else SOFT
    top = y(v)
    o.append(f'<path d="M {cx - w/2:.2f} {yb:.2f} L {cx - w/2:.2f} {top + 0.6:.2f} Q {cx - w/2:.2f} {top:.2f} {cx - w/2 + 0.6:.2f} {top:.2f} '
             f'L {cx + w/2 - 0.6:.2f} {top:.2f} Q {cx + w/2:.2f} {top:.2f} {cx + w/2:.2f} {top + 0.6:.2f} L {cx + w/2:.2f} {yb:.2f} Z" fill="{col}"/>')
    if v < 1600:
        text(o, cx, top + 3.2, f'{v:,}', size=2.2, anchor='middle', fam='Oswald', weight=400, fill='#ffffff')
    else:
        text(o, cx, top - 1.2, f'{v:,}', size=2.3, anchor='middle', fam='Oswald', weight=600 if col == RED else 400, fill=RED if col == RED else INK)
    text(o, cx, yb + 3.4, str(yr), size=2.3, anchor='middle', fam='Oswald', weight=400, fill=INK)
o.append(f'<line x1="{x0:.2f}" y1="{yb:.2f}" x2="{x1:.2f}" y2="{yb:.2f}" stroke="{INK}" stroke-width="0.3"/>')
yo = y(1500)
o.append(f'<line x1="{x0:.2f}" y1="{yo:.2f}" x2="{x1:.2f}" y2="{yo:.2f}" stroke="{INK}" stroke-width="0.3" stroke-dasharray="0.9 0.7"/>')
o.append(f'<line x1="0.2" y1="11.0" x2="4.2" y2="11.0" stroke="{INK}" stroke-width="0.3" stroke-dasharray="0.9 0.7"/>')
text(o, 5.4, 11.8, 'an ordinary year: about 1,500', size=2.3, italic=True)
finish(o, sys.argv[1] if len(sys.argv) > 1 else 'deaths_chart.svg', 'deaths_chart')

"""Issue 008 · page 5: how deep the rain at Cherrapunji. One column of rain, to scale, with the falls the old books give.
Sources: Yule, JASB XIII (1844) p. 612ff: August 1841, 264 inches; Hooker, Himalayan Journals (1854) ch. XXX: April 1849 to April 1850,
502 inches; Blanford, Climates and Weather of India (1889): average year 474.0 inches (the twelve monthly means add to it exactly),
40.8 inches on 14 June 1876 and 79.0 inches on 12–14 June 1876, Jacobabad "an annual average of 4½ inches". The twelve months from
August 1860 (26,470 mm) are the record usually given (WMO and Guinness, seen via search only): printed as "usually given".
Inches to metres at 0.0254. A man of 5 ft 8 in (1.73 m) for scale. Usage: p05_gauge.py out.svg (SIZE=WxH in mm)."""
import sys
from common import *

W, H, o = start('48.67x393')
o[2] = ''
BASE = H - 14.0
k = 12.8                      # mm of drawing per metre of rain
gx0, gx1 = 8.0, 16.0          # the column of rain
LX = 19.0                     # labels start
text(o, 0.3, 5.0, 'HOW DEEP', 4.6, 'start', fam='Oswald', weight=700, fill=RED, ls=0.4)
text(o, 0.3, 10.2, 'THE RAIN', 4.6, 'start', fam='Oswald', weight=700, fill=RED, ls=0.4)
for i, ln in enumerate(['If the rain at Cherrapunji', 'stayed where it fell, this is', 'how deep it would stand.', 'To scale: 1 cm = 78 cm.']):
    text(o, 0.3, 15.2 + i * 3.4, ln, 2.55, 'start', italic=(i < 3), fill=INK if i < 3 else SOFT)

top = BASE - 26.47 * k
# the record, as a tall pale column
o.append(f'<rect x="{gx0}" y="{top:.2f}" width="{gx1 - gx0}" height="{26.47 * k:.2f}" fill="{CLAY}"/>')
# an average year, darker
o.append(f'<rect x="{gx0}" y="{BASE - 12.04 * k:.2f}" width="{gx1 - gx0}" height="{12.04 * k:.2f}" fill="{GRAVEL}"/>')
# metre ticks on the left edge
for m in range(0, 27):
    y = BASE - m * k
    w = 1.6 if m % 5 == 0 else 0.8
    o.append(f'<line x1="{gx0 - w:.2f}" y1="{y:.2f}" x2="{gx0}" y2="{y:.2f}" stroke="{SOFT}" stroke-width="0.2"/>')
    if m % 5 == 0 and m:
        text(o, gx0 - 2.0, y + 0.9, f'{m} m', 2.3, 'end', fill=SOFT)
# the glass of the gauge
o.append(f'<rect x="{gx0}" y="{top - 2:.2f}" width="{gx1 - gx0}" height="{26.47 * k + 2:.2f}" fill="none" stroke="{INK}" stroke-width="0.35"/>')
o.append(f'<path d="M{gx0 - 3:.2f},{top - 6:.2f} L{gx1 + 3:.2f},{top - 6:.2f} L{gx1:.2f},{top - 2:.2f} L{gx0:.2f},{top - 2:.2f} Z" fill="#fff" stroke="{INK}" stroke-width="0.35"/>')
o.append(f'<line x1="0.5" y1="{BASE}" x2="{W - 0.5}" y2="{BASE}" stroke="{INK}" stroke-width="0.4"/>')

MARKS = [
    (26.47, ['26.5 metres', 'Twelve months from', 'August 1860: the', 'record usually given', 'for anywhere on earth'], RED, 'down'),
    (12.75, ['12.75 metres', 'April 1849 to April', '1850 (Hooker)'], INK, 'up'),
    (12.04, ['12.0 metres', 'an average year at', 'Cherra, as Blanford', 'gave it in 1889'], INK, 'down'),
    (6.71, ['6.7 metres', 'August 1841 alone:', '“twenty-two feet of', 'rain” (Yule)'], INK, 'down'),
    (2.01, ['2.0 metres', 'three days,', '12–14 June 1876'], INK, 'lift'),
    (1.04, ['1.0 metre', 'one day,', '14 June 1876'], INK, 'down'),
]
for v, lines, col, way in MARKS:
    y = BASE - v * k
    o.append(f'<line x1="{gx0}" y1="{y:.2f}" x2="{LX - 0.8:.2f}" y2="{y:.2f}" stroke="{col}" stroke-width="0.35"/>')
    sub = SOFT if col == INK else RED
    if way == 'up':
        ly = y - 1.2 - (len(lines) - 1) * 2.9
        text(o, LX, ly, lines[0], 3.0, 'start', fam='Oswald', weight=600, fill=col)
        for i, ln in enumerate(lines[1:]):
            text(o, LX, ly + 3.3 + i * 2.9, ln, 2.35, 'start', italic=True, fill=sub)
        continue
    ly = y + (1.0 if way == 'down' else -2.0)
    text(o, LX, ly, lines[0], 3.0, 'start', fam='Oswald', weight=600, fill=col)
    for i, ln in enumerate(lines[1:]):
        text(o, LX, ly + 3.4 + i * 2.9, ln, 2.35, 'start', italic=True, fill=sub)
# Jacobabad, for contrast
y = BASE - 0.114 * k
o.append(f'<rect x="{gx0}" y="{y:.2f}" width="{gx1 - gx0}" height="{0.114 * k:.2f}" fill="{INK}"/>')
text(o, 0.3, BASE + 4.2, 'The thin dark line at the foot: a year', 2.45, 'start', italic=True, fill=SOFT)
text(o, 0.3, BASE + 7.2, 'at Jacobabad, 4½ inches (Blanford).', 2.45, 'start', italic=True, fill=SOFT)
text(o, 0.3, BASE + 10.6, 'Drawing: The World Post', 2.2, 'start', fill=SOFT)
# a man, 1.73 m, beside the column
h = 1.73 * k; x = 3.4; hr = h * 0.075
o.append(f'<circle cx="{x}" cy="{BASE - h + hr:.2f}" r="{hr:.2f}" fill="{SOFT}"/>')
o.append(f'<path d="M{x - h*0.11:.2f},{BASE - h*0.80:.2f} L{x + h*0.11:.2f},{BASE - h*0.80:.2f} L{x + h*0.09:.2f},{BASE - h*0.42:.2f} '
         f'L{x + h*0.07:.2f},{BASE:.2f} L{x + h*0.015:.2f},{BASE:.2f} L{x:.2f},{BASE - h*0.40:.2f} L{x - h*0.015:.2f},{BASE:.2f} '
         f'L{x - h*0.07:.2f},{BASE:.2f} L{x - h*0.09:.2f},{BASE - h*0.42:.2f} Z" fill="{SOFT}"/>')
finish(o, sys.argv[1], 'p05_gauge')

"""Issue 006, page 9 (the map, right half): Venice's high water, year by year.
Every tide of 110 cm or more at Punta della Salute from 1872 to 2019, counted by year, from the tide office's
calendar for 2023, Tabella 4a (venice_tides.json; decade totals checked against the calendar's own Figure 6).
The records: 194 cm on 4 November 1966 and 189 cm on 12 November 2019 (Tabella 5, Punta della Salute).
From October 2020 the MOSE gates kept the city below 110 cm (the heading of Tabella 4b), so the series stops at 2019.
Usage: python3 venice_tides.py out.svg"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import INK, RED, SOFT, PALE, GRAVEL, start, text, finish

OUT = sys.argv[1]
D = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'venice_tides.json')))
Y0, C = D['first_year'], D['counts']
assert len(C) == 148 and sum(C) == 324 and sum(C[:1950 - Y0]) == 30
W, H, o = start('172x47')
del o[2]                                           # no frame: the chart sits in a box on the page

L, R, T, B = 9.0, 170.0, 11.0, 42.0                # plot area
step = (R - L) / len(C)
def yv(v): return B - v * (B - T) / 30.0

for v in (10, 20, 30):
    o.append(f'<line x1="{L:.2f}" y1="{yv(v):.2f}" x2="{R:.2f}" y2="{yv(v):.2f}" stroke="{GRAVEL}" stroke-width="0.2"/>')
    text(o, L - 1.2, yv(v) + 0.8, str(v), 2.2, 'end', 'Oswald', 400, SOFT)
text(o, L - 1.2, B + 0.8, '0', 2.2, 'end', 'Oswald', 400, SOFT)

for i, v in enumerate(C):
    yr = Y0 + i
    if not v: continue
    x = L + i * step + step * 0.14
    col = RED if yr in (1966, 2019) else INK
    o.append(f'<rect x="{x:.2f}" y="{yv(v):.2f}" width="{step * 0.72:.2f}" height="{B - yv(v):.2f}" fill="{col}"/>')
o.append(f'<line x1="{L:.2f}" y1="{B:.2f}" x2="{R:.2f}" y2="{B:.2f}" stroke="{INK}" stroke-width="0.3"/>')
for yr in (1880, 1900, 1920, 1940, 1960, 1980, 2000):
    x = L + (yr - Y0 + 0.5) * step
    o.append(f'<line x1="{x:.2f}" y1="{B:.2f}" x2="{x:.2f}" y2="{B + 0.9:.2f}" stroke="{INK}" stroke-width="0.2"/>')
    text(o, x, B + 3.4, str(yr), 2.3, 'middle', 'Oswald', 400, INK)
x19 = L + (2019 - Y0 + 0.5) * step
text(o, x19, B + 3.4, '2019', 2.3, 'end', 'Oswald', 400, INK)

# the two records, on their years' bars
x66 = L + (1966 - Y0 + 0.5) * step
o.append(f'<line x1="{x66:.2f}" y1="{yv(3) - 0.6:.2f}" x2="{x66:.2f}" y2="{yv(17.5):.2f}" stroke="{RED}" stroke-width="0.25"/>')
text(o, x66 - 1.0, yv(16.0), '4 November 1966:', 2.5, 'end', 'Newsreader', 600, INK)
text(o, x66 - 1.0, yv(16.0) + 3.1, 'the highest of all, 194 cm', 2.5, 'end', 'Newsreader', 400, INK)
x08 = L + (2008 - Y0) * step
o.append(f'<line x1="{x08 + 0.8:.2f}" y1="{yv(25.2):.2f}" x2="{x19 - step*0.5:.2f}" y2="{yv(25.2):.2f}" stroke="{RED}" stroke-width="0.25"/>')
text(o, x08, yv(25.2) + 0.8, '2019: 28 tides', 2.5, 'end', 'Newsreader', 600, INK)
text(o, x08, yv(25.2) + 3.9, 'and on 12 November the second highest, 189 cm', 2.5, 'end', 'Newsreader', 400, INK)

text(o, L - 1.2, 2.6, 'TIDES OF 110 CM OR MORE AT VENICE, EACH YEAR FROM 1872 TO 2019', 2.4, 'start', 'Oswald', 500, INK, ls=0.45)
text(o, L - 1.2, 6.4, 'From 1872 to 1949 there were 30 in 78 years; from 1950 to 2019, 294 in 70.', 2.5, 'start', 'Newsreader', 400, SOFT, italic=True)
finish(o, OUT, 'venice_tides')

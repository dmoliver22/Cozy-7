"""Issue 007 page 8: where Peruvians live, census by census, 1940-2017, by INEI's three natural regions.
INEI, Perú: Perfil Sociodemográfico. Informe Nacional (Censos Nacionales 2017), 2018, Cuadro 1.4 (read): people counted
by region at the censuses of 1940, 1961, 1972, 1981, 1993, 2007 and 2017, and the shares of 1940 and 2017.
Run: python3 p08_people.py out.svg  (render at 101.33 x 118)"""
import sys
from common import INK, RED, SOFT, PALE, GRAVEL, start, text, finish, P
W, H, o = start('101.33x118')
del o[2]
YEARS = [1940, 1961, 1972, 1981, 1993, 2007, 2017]
DATA = {'coast': [1759573, 3859443, 6242993, 8462304, 11547743, 14973264, 17037297],
        'mountains': [4033952, 5182093, 5953293, 6746623, 7668359, 8763601, 8268183],
        'forest': [414452, 865210, 1341922, 1796283, 2832254, 3675292, 4076404]}
COL = {'coast': RED, 'mountains': SOFT, 'forest': PALE}
text(o, 0, 4.2, 'WHERE PERUVIANS LIVE', size=3.1, fam='Oswald', weight=600, ls=0.3)
text(o, 0, 9.0, 'People counted at each census, in millions', size=2.6, italic=True, fill=SOFT)
# panel 1: the counts
X0, X1, Y0, Y1 = 7.0, 80.0, 14.0, 60.0          # plot box; y from 18 million (top) to 0
def px(yr): return X0 + (yr - 1940) / 77 * (X1 - X0)
def py(v): return Y1 - v / 18e6 * (Y1 - Y0)
for m in range(0, 19, 3):
    y = py(m * 1e6)
    o.append(f'<line x1="{X0:.2f}" y1="{y:.2f}" x2="{X1:.2f}" y2="{y:.2f}" stroke="{GRAVEL if m else INK}" stroke-width="{0.15 if m else 0.3}"/>')
    text(o, X0 - 1.4, y + 0.8, str(m), size=2.2, fam='Oswald', weight=400, fill=SOFT, anchor='end')
for yr in YEARS:
    x = px(yr)
    o.append(f'<line x1="{x:.2f}" y1="{Y1:.2f}" x2="{x:.2f}" y2="{Y1+1.0:.2f}" stroke="{INK}" stroke-width="0.25"/>')
    text(o, x, Y1 + 4.0, str(yr), size=2.2, fam='Oswald', weight=400, fill=INK, anchor='middle')
# the crossing, between the censuses of 1961 and 1972
xc = px(1969)
o.append(f'<line x1="{xc:.2f}" y1="{py(6.1e6) - 1.5:.2f}" x2="{xc:.2f}" y2="{py(13.2e6):.2f}" stroke="{SOFT}" stroke-width="0.2"/>')
text(o, xc - 1.0, py(14.6e6), 'By 1972 the coast', size=2.3, italic=True, fill=INK, anchor='middle')
text(o, xc - 1.0, py(14.6e6) + 2.9, 'had overtaken', size=2.3, italic=True, fill=INK, anchor='middle')
text(o, xc - 1.0, py(14.6e6) + 5.8, 'the mountains', size=2.3, italic=True, fill=INK, anchor='middle')
for k in ('forest', 'mountains', 'coast'):
    pts = [(px(yr), py(v)) for yr, v in zip(YEARS, DATA[k])]
    o.append(f'<polyline points="{P(pts)}" fill="none" stroke="{COL[k]}" stroke-width="0.7" stroke-linejoin="round" stroke-linecap="round"/>')
    for x, y in pts:
        o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="0.85" fill="{COL[k]}" stroke="#fff" stroke-width="0.35"/>')
# direct labels at the end, with the 2017 count
for k, dy, lab in (('coast', 0.8, 'THE COAST'), ('mountains', 0.8, 'THE MOUNTAINS'), ('forest', 0.8, 'THE FOREST')):
    v = DATA[k][-1]; y = py(v)
    text(o, X1 + 2.0, y + dy - 1.3, lab, size=2.3, fam='Oswald', weight=600, fill=INK, ls=0.2)
    text(o, X1 + 2.0, y + dy + 1.6, f'{v/1e6:.1f} million', size=2.2, italic=True, fill=SOFT)
# the dip
x, y = px(2017), py(DATA['mountains'][-1])
text(o, x - 0.6, py(10.1e6), 'fewer than in 2007', size=2.1, italic=True, fill=SOFT, anchor='end')
# panel 2: the shares
text(o, 0, 74.0, 'Share of all the people counted', size=2.6, italic=True, fill=SOFT)
BX0, BX1 = 12.0, 99.0
ROWS = [('1940', '6.2 million in all', 78.5, (28.3, 65.0, 6.7)), ('2017', '29.4 million in all', 96.0, (58.0, 28.1, 13.9))]
TXT = {RED: '#fff', SOFT: '#fff', PALE: INK}
for year, tot, y, shares in ROWS:
    text(o, 0, y + 5.4, year, size=3.6, fam='Oswald', weight=600)
    text(o, BX0, y + 12.2, tot, size=2.2, italic=True, fill=SOFT)
    x = BX0
    for k, s in zip(('coast', 'mountains', 'forest'), shares):
        w = (BX1 - BX0) * s / 100; c = COL[k]
        o.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{w - 0.5:.2f}" height="8" fill="{c}"/>')
        if w > 11:
            text(o, x + 1.8, y + 5.5, f'{s:.1f}%', size=2.8, fam='Oswald', weight=600, fill=TXT[c])
        else:
            text(o, x + w - 0.5, y - 1.2, f'{s:.1f}%', size=2.5, fam='Oswald', weight=600, fill=INK, anchor='end')
        x += w
# key
kx, ky = 0.0, 116.6
for k, nm, step in (('coast', 'THE COAST', 21.0), ('mountains', 'THE MOUNTAINS', 27.5), ('forest', 'THE FOREST', 0)):
    o.append(f'<rect x="{kx:.2f}" y="{ky - 2.6:.2f}" width="3.2" height="3.2" fill="{COL[k]}"/>')
    text(o, kx + 4.4, ky, nm, size=2.4, fam='Oswald', weight=500, ls=0.3)
    kx += step
finish(o, sys.argv[1], 'p08_people')

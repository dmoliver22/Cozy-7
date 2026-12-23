"""Page 5: Surtsey's area above the sea, 1963-2019: growing during the eruption, shrinking since.

Areas: Þórarinsson 1966, Surtsey Research Progress Report II, Table I (1963-65, in hectares); Óskarsson et al. 2020,
Surtsey Research 14, Table 2 (18 Jul 1967, 16 Jul 1974, 19-21 Jul 2019); surtsey.is (17 May 1965 2.45 km2 per Þórarinsson;
1975 2.0 km2; 2002 1.4 km2); Magnússon et al. 2020 (2018: 1.3 km2). The hard tuff core of about 0.39 km2 "may survive for
centuries" (Óskarsson et al. 2020, after Jakobsson et al. 2000). Silhouettes: surtsey_outlines.json (see surtsey_map.py).
Two panels with different time scales, labelled as such.
"""
import json, os, sys, datetime as dt
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from common import start, finish, text, P, INK, RED, SOFT, PALE, SAND, CRUMB
CLAY = '#e6dcc6'

W, H, o = start('312x73')
o.pop(2)
def d(y, m, day): return dt.date(y, m, day).toordinal()
grow = [(d(1963, 11, 14), 0.0), (d(1963, 11, 16), 0.08), (d(1963, 12, 1), 0.37), (d(1963, 12, 7), 0.60), (d(1964, 1, 31), 0.90),
        (d(1964, 4, 11), 1.33), (d(1964, 8, 25), 1.82), (d(1964, 12, 15), 2.13), (d(1965, 2, 23), 2.34), (d(1965, 5, 17), 2.45),
        (d(1965, 8, 24), 2.45), (d(1967, 7, 18), 2.66)]
shrink = [(d(1967, 7, 18), 2.66), (d(1974, 7, 16), 2.12), (d(1975, 7, 1), 2.0), (d(2002, 7, 1), 1.4), (d(2018, 7, 1), 1.3), (d(2019, 7, 20), 1.25)]

TOP, BOT = 17.0, 66.0
VMAX = 3.0
def vy(v): return BOT - (BOT - TOP) * v / VMAX
# panel A: Nov 1963 - Jul 1967
A0, A1 = 70.0, 150.0
ta0, ta1 = d(1963, 11, 1), d(1967, 9, 1)
def ax(t): return A0 + (A1 - A0) * (t - ta0) / (ta1 - ta0)
# panel B: 1967 - 2019
B0, B1 = 160.0, 308.0
tb0, tb1 = d(1966, 1, 1), d(2021, 1, 1)
def bx(t): return B0 + (B1 - B0) * (t - tb0) / (tb1 - tb0)

# title block, left
text(o, 0, 5.5, 'THE LIFE OF AN ISLAND', size=4.4, fam='Oswald', weight=600, ls=0.4)
for i, s in enumerate(['Surtsey’s area above the sea,', 'in square kilometres. The left', 'panel covers four years, the', 'right one fifty-five.']):
    text(o, 0, 11.5 + i * 3.4, s, size=2.5, italic=True)
# key under it
text(o, 0, 28.5, 'Each dot is a survey.', size=2.5, italic=True, fill=SOFT)

# axes and gridlines
for v in (0, 1, 2, 3):
    y = vy(v)
    for (x0, x1) in ((A0, A1), (B0, B1)):
        o.append(f'<line x1="{x0:.2f}" y1="{y:.2f}" x2="{x1:.2f}" y2="{y:.2f}" stroke="{PALE if v else INK}" stroke-width="{0.2 if v else 0.35}"{"" if v == 0 else " stroke-dasharray=\"0.6 0.6\""}/>')
    text(o, A0 - 1.5, y + 0.8, f'{v}', size=2.2, anchor='end', fam='Oswald', weight=400, fill=SOFT)
    text(o, B0 - 1.5, y + 0.8, f'{v}', size=2.2, anchor='end', fam='Oswald', weight=400, fill=SOFT)
text(o, A0 - 1.5, vy(3) - 3.0, 'km²', size=2.2, anchor='end', fam='Oswald', weight=400, fill=SOFT)

# panel headings
text(o, A0, TOP - 9.5, 'GROWING · 1963–1967', size=2.6, fam='Oswald', weight=600, fill=RED, ls=0.3)
text(o, B0, TOP - 9.5, 'SHRINKING · 1967–2019', size=2.6, fam='Oswald', weight=600, fill=SOFT, ls=0.3)

# x ticks
for y in (1964, 1965, 1966, 1967):
    x = ax(d(y, 1, 1)); o.append(f'<line x1="{x:.2f}" y1="{BOT:.2f}" x2="{x:.2f}" y2="{BOT + 1.2:.2f}" stroke="{INK}" stroke-width="0.25"/>')
    text(o, x, BOT + 4.2, str(y), size=2.2, anchor='middle', fam='Oswald', weight=400)
for y in range(1970, 2021, 10):
    x = bx(d(y, 1, 1)); o.append(f'<line x1="{x:.2f}" y1="{BOT:.2f}" x2="{x:.2f}" y2="{BOT + 1.2:.2f}" stroke="{INK}" stroke-width="0.25"/>')
    text(o, x, BOT + 4.2, str(y), size=2.2, anchor='middle', fam='Oswald', weight=400)

def series(pts, fx, col):
    xy = [(fx(t), vy(v)) for t, v in pts]
    area = [(xy[0][0], BOT)] + xy + [(xy[-1][0], BOT)]
    o.append(f'<polygon points="{P(area)}" fill="{SAND}"/>')
    o.append(f'<polyline points="{P(xy)}" fill="none" stroke="{col}" stroke-width="0.6" stroke-linejoin="round"/>')
    for x, y in xy[1:] if pts[0][1] == 0 else xy:
        o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="0.75" fill="{col}" stroke="#ffffff" stroke-width="0.3"/>')
series(grow, ax, RED)
series(shrink, bx, INK)

# the hard core, panel B
yc = vy(0.39)
o.append(f'<line x1="{B0:.2f}" y1="{yc:.2f}" x2="{B1:.2f}" y2="{yc:.2f}" stroke="{RED}" stroke-width="0.35" stroke-dasharray="1.2 0.8"/>')
text(o, B1, yc - 1.2, 'the hard tuff core, about 0.4 km², may survive for centuries', size=2.2, anchor='end', italic=True, fill=RED)

def note(x, y, lines, anchor='start', fill=INK, dy=3.0):
    for i, s in enumerate(lines):
        o.append(f'<text x="{x:.2f}" y="{y + i * dy:.2f}" text-anchor="{anchor}" font-size="2.2" font-family="Newsreader" font-style="italic" '
                 f'fill="{fill}" stroke="#ffffff" stroke-width="0.6" paint-order="stroke">{s}</text>')
# notes, panel A
x, y = ax(d(1963, 11, 16)), vy(0.08)
note(x + 4.0, vy(0.30), ['15 Nov 1963:', 'an island'])
x, y = ax(d(1964, 4, 11)), vy(1.33)
note(x + 1.8, y + 2.6, ['Apr 1964: lava starts', 'to armour the island'])
x, y = ax(d(1967, 7, 18)), vy(2.66)
note(x - 1.5, y - 7.0, ['5 June 1967:', 'the eruption ends'], anchor='end')

# panel B: silhouettes over 1967, 1974 and 2019
sil = json.load(open(os.path.join(HERE, 'surtsey_outlines.json')))
allp = sil['y1967']['pts']
cx = (min(p[0] for p in allp) + max(p[0] for p in allp)) / 2
cy = (min(p[1] for p in allp) + max(p[1] for p in allp)) / 2
SS = 1 / 185.0  # mm per metre for the silhouettes
for key, t, lab in (('y1967', d(1967, 7, 18), '1967'), ('y1974', d(1974, 7, 16), '1974'), ('y2019', d(2019, 7, 20), '2019')):
    px = bx(t)
    if key == 'y2019': px -= 7.0
    if key == 'y1967': px += 8.0
    if key == 'y1974': px += 6.0
    pts = [(px + (a - cx) * SS, (b - cy) * SS) for a, b in sil[key]['pts']]
    shift = (BOT - 10.0) - max(q[1] for q in pts)
    pts = [(q[0], q[1] + shift) for q in pts]
    o.append(f'<polygon points="{P(pts)}" fill="{CLAY}" stroke="{INK}" stroke-width="0.25"/>')
    top = min(q[1] for q in pts); left = min(q[0] for q in pts)
    if key == 'y2019':
        text(o, left - 1.5, (top + BOT - 10.0) / 2 + 0.8, lab, size=2.1, anchor='end', fam='Oswald', weight=500, fill=SOFT)
    else:
        text(o, px, top - 1.5, lab, size=2.1, anchor='middle', fam='Oswald', weight=500, fill=SOFT)
x, y = bx(d(2002, 7, 1)), vy(1.4)
note(x, y - 6.5, ['2002: about half', 'its greatest size'], anchor='middle')
x, y = bx(d(2019, 7, 20)), vy(1.25)
note(x + 1.5, y - 6.5, ['2019:', '1.25 km²'], anchor='end')
finish(o, sys.argv[1] if len(sys.argv) > 1 else 'surtsey_area.svg', 'surtsey_area')

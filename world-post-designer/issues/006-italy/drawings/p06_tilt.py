"""Page 6: how far the Leaning Tower of Pisa leaned, 1173-2001. One line, drawn for the issue from the numbers in
Burland, Jamiolkowski and Viggiani, Soils and Foundations 43(5), 2003, pp. 63-65 and 76:
slightly north in 1173-78; about 0.2 deg north by 1272; 0.6 deg south in 1278; about 1.6 deg about 90 years later (c.1370);
4.9 deg in 1817 (Cresy and Taylor's plumb line); the catino of 1838 added about half a degree; 5.5 deg in 1990 (5 deg 30');
the works of 1999-2001 took off half a degree, back to its lean just before 1838.
Run: python3 p06_tilt.py out.svg"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from common import INK, RED, SOFT, PALE, SAND, CRUMB, CLAY, GRAVEL, start, text, P, finish

W, H, o = start('206.67x60')
o[1] = f'<rect width="{W}" height="{H}" fill="{SAND}"/>'
frame = o.pop(2)

text(o, 3, 7.6, 'HOW FAR IT LEANED, 1173 TO 2001', 3.4, 'start', 'Oswald', 600, RED, ls=0.35)
text(o, 3, 11.9, 'The tilt of the foundation towards the south, in degrees. Open dots are the engineers’ reckoning from the masonry; '
     'filled dots were measured. Dashed where nobody measured.', 2.3, 'start', italic=True, fill=SOFT)

X0, X1, Y0, Y1 = 14.0, 168.0, 47.5, 17.0      # plot box: years 1150-2010 across, -0.5 to 6 degrees up
def px(yr): return X0 + (yr - 1150) / (2010 - 1150) * (X1 - X0)
def py(d): return Y0 - (d + 0.5) / 6.5 * (Y0 - Y1)

# grid and axes
for d in range(0, 7):
    y = py(d)
    o.append(f'<line x1="{X0:.2f}" y1="{y:.2f}" x2="{X1:.2f}" y2="{y:.2f}" stroke="{PALE if d else INK}" stroke-width="{0.15 if d else 0.3}"/>')
    text(o, X0 - 1.6, y + 0.9, f'{d}°', 2.4, 'end', 'Oswald', 500, INK)
for yr in range(1200, 2001, 100):
    x = px(yr)
    o.append(f'<line x1="{x:.2f}" y1="{Y0:.2f}" x2="{x:.2f}" y2="{Y0 + 1.2:.2f}" stroke="{INK}" stroke-width="0.2"/>')
    text(o, x, Y0 + 6.3, str(yr), 2.3, 'middle', 'Oswald', 500, INK)
o.append(f'<line x1="{X0:.2f}" y1="{Y0:.2f}" x2="{X1:.2f}" y2="{Y0:.2f}" stroke="{INK}" stroke-width="0.25"/>')

# the three building campaigns, as bars along the bottom of the plot
for a, b in ((1173, 1178), (1272, 1278), (1360, 1370)):
    o.append(f'<rect x="{px(a):.2f}" y="{Y0 + 0.5:.2f}" width="{max(px(b) - px(a), 0.9):.2f}" height="1.6" fill="{RED}"/>')
text(o, px(1380), Y0 + 2.2, '◂ the three spells of building', 1.9, 'start', italic=True, fill=INK)

def seg(pts, dash=False, col=INK, w=0.55):
    d = ' stroke-dasharray="1.1 0.9"' if dash else ''
    o.append(f'<polyline points="{P([(px(a), py(b)) for a, b in pts])}" fill="none" stroke="{col}" stroke-width="{w}"{d}/>')
seg([(1173, 0), (1178, -0.06), (1272, -0.2), (1278, 0.6), (1370, 1.6)])
seg([(1370, 1.6), (1817, 4.9), (1837, 5.0)], dash=True)
seg([(1837, 5.0), (1839, 5.5)], col=RED, w=0.7)
seg([(1839, 5.5), (1990, 5.5)], dash=True)
seg([(1990, 5.5), (1999, 5.5)])
seg([(1999, 5.5), (2001.5, 5.0)], col=RED, w=0.7)
def dot(yr, d, filled):
    o.append(f'<circle cx="{px(yr):.2f}" cy="{py(d):.2f}" r="0.9" fill="{INK if filled else SAND}" stroke="{INK}" stroke-width="0.3"/>')
for yr, d in ((1272, -0.2), (1278, 0.6), (1370, 1.6)): dot(yr, d, False)
for yr, d in ((1817, 4.9), (1990, 5.5), (2001.5, 5.0)): dot(yr, d, True)

# notes
def note(x, y, lines, anchor='start', col=INK):
    for i, s in enumerate(lines):
        text(o, x, y + i * 2.75, s, 2.2, anchor, italic=True, fill=col)
note(X0 + 1.2, py(1.0), ['at first it leaned', 'a little north'])
note(px(1370) + 2.0, py(1.6) + 1.9, ['c.1370: about 1.6°'])
note(px(1817) + 1.4, py(4.9) + 3.6, ['1817: 4.9°, the first measurement,', 'made with a plumb line'], 'start')
note(px(1838) - 1.6, py(5.5) - 1.4, ['1838: the catino, about half a degree more'], 'end', RED)
note(px(1990) - 1.4, py(5.5) - 1.4, ['1990: 5½°'], 'end')
text(o, X1 + 2.0, py(5.5) + 0.9, '1999–2001', 2.5, 'start', 'Oswald', 600, RED, ls=0.2)
note(X1 + 2.0, py(5.5) + 3.8, ['half a degree taken off,', 'back to where it stood', 'just before 1838'], 'start', RED)
note(X1 + 2.0, py(5.5) + 14.0, ['In 2003 the engineers', 'wrote that they believed', 'it was now stable.'], 'start')

text(o, W - 2.4, H - 1.7, 'Drawn for The World Post from the figures in Burland, Jamiolkowski and Viggiani, Soils and Foundations, 2003',
     1.8, 'end', italic=True, fill=SOFT)
finish(o, sys.argv[1], 'tilt')

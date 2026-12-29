"""Page 12: the final result of the referendum of 2 June 1946, as the Court of Cassation proclaimed it at 6 p.m. on 18 June 1946
(Gazzetta Ufficiale n. 134, 20 June 1946, p. 1452; page image read, research_notes/verify-G): valid votes for the republic
12,717,923, for the monarchy 10,719,284; null votes 1,498,136. Shares of the valid votes are our arithmetic.
Run: python3 p12_result.py out.svg"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from common import INK, RED, SOFT, PALE, SAND, CRUMB, CLAY, GRAVEL, PINK, start, text, P, finish

W, H, o = start('154x46')
del o[2]
REP, MON, NUL = 12717923, 10719284, 1498136
assert REP + MON == 23437207
r = REP / (REP + MON)
X0, X1 = 0.5, W - 1.2
text(o, X0, 5.0, 'THE RESULT', size=3.0, fam='Oswald', weight=600, ls=0.4)
text(o, X0 + 19.0, 5.0, 'as the Court of Cassation proclaimed it, 18 June 1946, 6 p.m.', size=2.6, italic=True, fill=SOFT)
o.append(f'<line x1="{X0}" y1="7.0" x2="{X1}" y2="7.0" stroke="{INK}" stroke-width="0.5"/>')
text(o, X0, 13.6, 'REPUBLIC', size=3.4, fam='Oswald', weight=600, fill=RED, ls=0.4)
text(o, X1, 13.6, 'MONARCHY', size=3.4, fam='Oswald', weight=600, fill=SOFT, ls=0.4, anchor='end')
text(o, X0, 25.6, '12,717,923', size=11.5, fam='Fraunces', weight=900, fill=RED)
text(o, X1, 25.6, '10,719,284', size=11.5, fam='Fraunces', weight=900, fill=SOFT, anchor='end')
BY, BH = 28.8, 6.4
xm = X0 + (X1 - X0) * r
o.append(f'<rect x="{X0}" y="{BY}" width="{xm - X0 - 0.4:.2f}" height="{BH}" fill="{RED}"/>')
o.append(f'<rect x="{xm + 0.4:.2f}" y="{BY}" width="{X1 - xm - 0.4:.2f}" height="{BH}" fill="{PALE}"/>')
text(o, X0 + 1.6, BY + 4.6, f'{100 * r:.2f} per cent', size=3.0, fam='Oswald', weight=500, fill='#fff', ls=0.2)
text(o, X1 - 1.6, BY + 4.6, f'{100 * (1 - r):.2f} per cent', size=3.0, fam='Oswald', weight=500, fill=INK, ls=0.2, anchor='end')
xh = X0 + (X1 - X0) * 0.5
o.append(f'<line x1="{xh:.2f}" y1="{BY - 1.6}" x2="{xh:.2f}" y2="{BY + BH + 1.6}" stroke="{INK}" stroke-width="0.35" stroke-dasharray="0.7 0.5"/>')
text(o, xh, BY + BH + 4.4, 'half', size=2.4, italic=True, fill=INK, anchor='middle')
text(o, X0, H - 1.6, f'Votes declared void: {NUL:,}. The shares are of the valid votes, which is how the Court counted.', size=2.5, italic=True, fill=SOFT)
finish(o, sys.argv[1], 'p12 result')

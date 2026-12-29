"""Issue 007 page 7: Chávez's flight of 23 September 1910 and the four days after, from Flight, 1 October 1910, pp. 805–806 (page
text read): "started from Brigue at half past one, and eighteen minutes later had successfully passed the highest point of the
Simplon Pass, while after he had been in the air about ten minutes under the hour he was at Domo d'Ossola, thirty-five miles from his
starting point"; "a splendid and awe-inspiring gliding flight to within a short distance of the ground. Then the machine appears to
have capsized"; "fractures of both legs"; "Good progress was made at first, but on Tuesday… passing away during the afternoon".
The mountains are drawn for the eye; no heights are given."""
import sys
from common import INK, RED, SOFT, PALE, SAND, CLAY, GRAVEL, start, text, finish, P
W, H, o = start('101.33x136')
X0, X1 = 8.0, 94.0
def tx(m): return X0 + (X1 - X0) * m / 52.0
text(o, 4.5, 6.5, 'FIFTY MINUTES OVER THE ALPS', size=3.0, fam='Oswald', weight=600, ls=0.3)
text(o, 4.5, 10.4, 'Friday 23 September 1910, from Flight’s report', size=2.6, italic=True, fill=SOFT)
GY = 78.0
ridge = [(0, 70), (2, 69), (5, 62), (8, 52), (10, 47), (12, 40), (14, 36), (16, 37.5), (18, 39.5), (20, 37), (22, 33),
         (24, 37), (27, 43), (29, 41), (32, 49), (35, 55), (38, 60), (41, 66), (44, 70.5), (47, 72), (52, 72.5)]
pts = [(tx(m), y) for m, y in ridge]
o.append(f'<polygon points="{P(pts + [(tx(52), GY), (tx(0), GY)])}" fill="{CLAY}" stroke="{PALE}" stroke-width="0.3"/>')
back = [(0, 66), (4, 56), (7, 44), (10, 38), (13, 31), (15, 28), (17, 33), (19, 35), (21, 29), (24, 26), (27, 33), (30, 36),
        (33, 42), (37, 50), (41, 59), (45, 66), (52, 69)]
bp = [(tx(m), y) for m, y in back]
o.insert(3, f'<polygon points="{P(bp + [(tx(52), GY), (tx(0), GY)])}" fill="{SAND}"/>')
path = [(0, 68.5), (3, 60), (7, 46), (11, 34), (15, 27), (18, 24.5), (22, 25), (27, 29), (32, 36), (37, 44), (42, 52),
        (45, 58), (47.5, 64), (49, 68.0), (49.6, 69.6)]
pp = [(tx(m), y) for m, y in path]
o.append(f'<polyline points="{P(pp)}" fill="none" stroke="{RED}" stroke-width="0.6" stroke-dasharray="1.6,0.9"/>')
cx, cy = tx(50.0), 71.2
o.append(f'<path d="M{cx-1.3:.2f},{cy-1.3:.2f} L{cx+1.3:.2f},{cy+1.3:.2f} M{cx+1.3:.2f},{cy-1.3:.2f} L{cx-1.3:.2f},{cy+1.3:.2f}" stroke="{RED}" stroke-width="0.6"/>')
o.append(f'<line x1="{X0}" y1="{GY}" x2="{X1}" y2="{GY}" stroke="{INK}" stroke-width="0.3"/>')
for m in range(0, 51, 10):
    x = tx(m)
    o.append(f'<line x1="{x:.2f}" y1="{GY}" x2="{x:.2f}" y2="{GY+1.4}" stroke="{INK}" stroke-width="0.3"/>')
    text(o, x, GY + 4.2, str(m), size=2.2, fam='Oswald', weight=500, fill=SOFT, anchor='middle')
text(o, X0, GY + 8.2, 'MINUTES AFTER THE START', size=2.2, fam='Oswald', weight=500, fill=SOFT, ls=0.2)
x18 = tx(18)
o.append(f'<line x1="{x18:.2f}" y1="24.5" x2="{x18:.2f}" y2="18.5" stroke="{INK}" stroke-width="0.25"/>')
o.append(f'<circle cx="{x18:.2f}" cy="24.5" r="0.8" fill="{RED}"/>')
text(o, x18 - 1.0, 16.4, '18 MINUTES: OVER THE TOP OF THE SIMPLON PASS', size=2.3, fam='Oswald', weight=600, ls=0.1)
text(o, tx(0) + 0.5, 74.6, '1.30 P.M.', size=2.3, fam='Oswald', weight=600, ls=0.1)
text(o, tx(0) + 0.5, 61.8, 'BRIG', size=2.3, fam='Oswald', weight=600, ls=0.2, halo=True, hw=0.8)
text(o, tx(0) + 0.5, 64.8, 'Switzerland', size=2.3, italic=True, fill=SOFT, halo=True, hw=0.8)
LX = tx(52)
for k, (t, it) in enumerate([('ABOUT 50 MINUTES:', 0), ('DOMODOSSOLA, ITALY,', 0), ('35 MILES FROM BRIG', 0)]):
    text(o, LX, 24.0 + k * 3.2, t, size=2.3, fam='Oswald', weight=600, anchor='end', ls=0.1)
for k, t in enumerate(['“a splendid and awe-inspiring', 'gliding flight”, then the', 'machine “capsized”']):
    text(o, LX, 36.0 + k * 3.0, t, size=2.4, italic=True, anchor='end')
o.append(f'<line x1="{cx:.2f}" y1="44.5" x2="{cx:.2f}" y2="{cy-2.0:.2f}" stroke="{INK}" stroke-width="0.25"/>')
text(o, 4.5, 90.0, 'The mountains are drawn for the eye, not to scale.', size=2.3, italic=True, fill=SOFT)
# the four days
o.append(f'<line x1="4.5" y1="94" x2="{W-4.5:.2f}" y2="93" stroke="{PALE}" stroke-width="0.3"/>')
text(o, 4.5, 100.0, 'THEN FOUR DAYS', size=3.0, fam='Oswald', weight=600, ls=0.3)
days = ['FRI 23', 'SAT 24', 'SUN 25', 'MON 26', 'TUE 27']
BW, GAP, BX0, BY = 17.2, 1.6, 4.5, 104.0
for k, d in enumerate(days):
    x = BX0 + k * (BW + GAP)
    fill = RED if k in (0, 4) else CLAY
    o.append(f'<rect x="{x:.2f}" y="{BY}" width="{BW}" height="8" fill="{fill}"/>')
    text(o, x + BW / 2, BY + 5.3, d, size=2.5, fam='Oswald', weight=600, anchor='middle', fill='#fff' if k in (0, 4) else INK, ls=0.2)
text(o, BX0, BY + 13.0, 'The crash.', size=2.45)
text(o, BX0, BY + 16.0, 'Both legs', size=2.45)
text(o, BX0, BY + 19.0, 'broken.', size=2.45)
mx = BX0 + 2 * (BW + GAP) + BW / 2
text(o, mx, BY + 13.0, '“Good progress was made at first”', size=2.45, italic=True, anchor='middle')
xr = BX0 + 4 * (BW + GAP) + BW
text(o, xr, BY + 13.0, 'He dies in', size=2.45, anchor='end')
text(o, xr, BY + 16.0, 'the afternoon.', size=2.45, anchor='end')
text(o, 4.5, H - 4.5, 'SEPTEMBER 1910', size=2.2, fam='Oswald', weight=500, fill=SOFT, ls=0.3)
finish(o, sys.argv[1], 'p07_flight')

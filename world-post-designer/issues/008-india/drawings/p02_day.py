"""Issue 008 · page 2: the day in two cities, as a time rule. Delhi on the left of the rule, Calcutta on the right.
Delhi: Campbell-Johnson, Mission with Mountbatten (1951), diary for 15 August, pp. 158–161 (8.30 a.m. swearing-in; the children in the
afternoon; Princes Park in the evening); CAD V p. 13 (the Assembly at ten). Calcutta: CWMG 89, chronology pp. 527–8 and items 55–61
(the letter dictated while spinning; the 2 p.m. visitors, N. K. Bose's diary p. 266; the evening prayer meeting at Rash Bagan Maidan)."""
import sys
from common import *

W, H, o = start('44x131')
o[2] = ''
mid = 22.0
text(o, mid - 1.5, 5.2, 'DELHI', 3.0, 'end', fam='Oswald', weight=700, fill=INK, ls=0.4)
text(o, mid + 1.5, 5.2, 'CALCUTTA', 3.0, 'start', fam='Oswald', weight=700, fill=RED, ls=0.4)
top, bot = 9.0, 130.5
o.append(f'<line x1="{mid}" y1="{top}" x2="{mid}" y2="{bot}" stroke="{INK}" stroke-width="0.5"/>')
# (y, label, delhi lines, calcutta lines)
ROWS = [
    (13.5, 'MORNING', [], []),
    (20, '8.30', ['Mountbatten', 'sworn in as', 'Governor-', 'General'], []),
    (25.5, 'ALL DAY', [], ['Gandhi fasts,', 'spins and', 'prays']),
    (41, '10.00', ['The Assembly', 'meets again;', 'a gun, and the', 'flag goes up'], []),
    (61, 'AFTERNOON', [], []),
    (67.5, '', ['Sweets for', '5,000 school-', 'children'], []),
    (72.5, '2.00', [], ['To visitors:', '“a sorry', 'affair”']),
    (88.5, 'EVENING', [], []),
    (95, '', ['Princes Park:', 'some 300,000', 'people, and', 'a rainbow'], []),
    (99.5, 'LATER', [], ['A prayer', 'meeting of', 'both faiths']),
    (115.5, 'NEXT DAY', [], []),
    (121.5, '', ['Flag at the', 'Red Fort'], []),
    (125.5, '', [], ['“Disturbance', 'within”']),
]
for y, lab, dl, cl in ROWS:
    if lab and not dl and not cl:
        o.append(f'<rect x="{mid - 9}" y="{y - 3.4}" width="18" height="4.6" fill="#fff"/>')
        text(o, mid, y, lab, 2.5, 'middle', fam='Oswald', weight=600, fill=SOFT, ls=0.5)
        continue
    col = INK if dl else RED
    o.append(f'<circle cx="{mid}" cy="{y - 0.9}" r="1.2" fill="{col}"/>')
    yy = y
    if lab:
        text(o, mid - 2.6 if dl else mid + 2.6, yy, lab, 2.6, 'end' if dl else 'start', fam='Oswald', weight=700, fill=col)
        yy += 3.6
    for ln in (dl or cl):
        text(o, mid - 2.6 if dl else mid + 2.6, yy, ln, 2.55, 'end' if dl else 'start', fill=INK)
        yy += 3.15
finish(o, sys.argv[1], 'p02_day')

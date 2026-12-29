"""Page 12: June 1946 as a calendar page, with the days that made the republic.
Dates: the vote, 2 June (decree of 16 March 1946 n. 99, Gazzetta Ufficiale n. 69); the first count at 6 p.m. on 10 June and the
government's communiqué at 2:35 a.m. on 11 June making 11 June "a holiday in every respect" (US chargé Key's telegram 2878 of
11 June 1946, FRUS 1946 vol. V doc. 603); the final result at 6 p.m. on 18 June, the decrees of 19 June and the Gazzetta's new
name on 20 June (Gazzetta Ufficiale n. 134, 20 June 1946); women's vote: decree of 1 February 1945 n. 23 (Gazzetta Ufficiale n. 22, 20 February 1945), and no
national vote was held between it and 2 June 1946; De Nicola elected on 28 June and in office on 1 July (FRUS doc. 604);
Victor Emmanuel III's abdication on 9 May (FRUS doc. 603, note). Weekdays computed (1 June 1946 was a Saturday).
Run: python3 p12_june.py out.svg"""
import sys, os, datetime
sys.path.insert(0, os.path.dirname(__file__))
from common import INK, RED, SOFT, PALE, SAND, CRUMB, CLAY, GRAVEL, PINK, start, text, P, finish

W, H, o = start('155.33x121')
del o[2]
assert datetime.date(1946, 6, 1).weekday() == 5 and datetime.date(1946, 6, 11).strftime('%A') == 'Tuesday'
X0, Y0, CW, CH = 0.5, 17.0, (W - 1.0) / 7, (H - 17.0 - 11.0) / 5
text(o, X0, 7.2, 'JUNE 1946', size=5.0, fam='Oswald', weight=600, ls=0.4)
text(o, X0 + 31.5, 7.2, 'GIUGNO', size=5.0, fam='Oswald', weight=300, fill=SOFT, ls=0.4)
text(o, W - 0.5, 7.2, 'Sixteen days from the vote to the final result', size=2.7, anchor='end', italic=True, fill=SOFT)
o.append(f'<line x1="{X0}" y1="10.2" x2="{W - 0.5}" y2="10.2" stroke="{INK}" stroke-width="0.6"/>')
for i, d in enumerate(['MON', 'TUE', 'WED', 'THU', 'FRI', 'SAT', 'SUN']):
    text(o, X0 + i * CW + 1.2, 14.6, d, size=2.4, fam='Oswald', weight=500, fill=RED if d == 'SUN' else SOFT, ls=0.3)
NOTES = {
    2: ['Italy votes, and', 'women vote too:', 'a national first'],
    10: ['6 p.m.: the', 'first count is', 'read out'],
    11: ['2.35 a.m.: a', 'holiday “in', 'every respect”'],
    18: ['6 p.m.: the', 'final result'],
    19: ['Decree no. 1', 'sets out the', 'new flag'],
    20: ['The Gazette', 'now says “of', 'the Republic”'],
    28: ['De Nicola is', 'elected interim', 'head of state'],
}
for day in range(1, 31):
    wd = datetime.date(1946, 6, day).weekday()
    row = (day + 5 - 1) // 7                    # 1 June sits in the first row, on Saturday
    x, y = X0 + wd * CW, Y0 + row * CH
    o.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{CW:.2f}" height="{CH}" fill="{CRUMB if wd == 6 else "#fff"}" stroke="{GRAVEL}" stroke-width="0.25"/>')
    if day == 2:
        o.append(f'<circle cx="{x + 3.6:.2f}" cy="{y + 3.7:.2f}" r="2.9" fill="{RED}"/>')
        text(o, x + 3.6, y + 5.0, '2', size=3.6, anchor='middle', fam='Oswald', weight=600, fill='#fff')
    elif day in NOTES:
        o.append(f'<circle cx="{x + 3.6:.2f}" cy="{y + 3.7:.2f}" r="2.9" fill="none" stroke="{RED}" stroke-width="0.45"/>')
        text(o, x + 3.6, y + 5.0, str(day), size=3.4, anchor='middle', fam='Oswald', weight=600, fill=RED)
    else:
        text(o, x + 3.6, y + 5.0, str(day), size=3.2, anchor='middle', fam='Oswald', weight=400, fill=RED if wd == 6 else SOFT)
    for j, s in enumerate(NOTES.get(day, [])):
        text(o, x + 1.2, y + 10.0 + j * 2.75, s, size=2.4, italic=True)
# an empty first week
for wd in range(5):
    x, y = X0 + wd * CW, Y0
    o.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{CW:.2f}" height="{CH}" fill="{SAND}" stroke="{GRAVEL}" stroke-width="0.25"/>')
yb = Y0 + 5 * CH + 4.8
text(o, X0, yb, 'BEFORE', size=2.4, fam='Oswald', weight=600, fill=RED, ls=0.3)
text(o, X0 + 12.5, yb, '9 May: King Victor Emmanuel III abdicates, and his son becomes King Umberto II.', size=2.6)
text(o, X0, yb + 4.2, 'AFTER', size=2.4, fam='Oswald', weight=600, fill=RED, ls=0.3)
text(o, X0 + 12.5, yb + 4.2, '1 July: Enrico De Nicola takes over as the republic’s provisional head of state.', size=2.6)
finish(o, sys.argv[1], 'p12 june')

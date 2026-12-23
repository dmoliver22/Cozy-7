"""Page 1: The first night, 23 January 1973, hour by hour, down the right-hand column of the front.

A dark band down the left edge is the night; it ends at sunrise. Every time and fact is from
research_notes/verify-heimaey.md section 2 (heimaslod.is: the main article, the annal, the boat register
"1973 Allir í bátana", the police officer's and islanders' accounts). Sunrise was calculated for Heimaey
(NOAA solar algorithm); Iceland kept UTC all year from 1968.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import start, finish, text, INK, RED, SOFT, PALE, SAND, CRUMB

W, H, o = start('101.33x206')
o.pop(2)
CW = 0.47                                         # average Newsreader character width, in ems
def wrap(s, size, width):
    words, lines, cur = s.split(), [], ''
    for w in words:
        t = (cur + ' ' + w).strip()
        if len(t) * CW * size > width and cur: lines.append(cur); cur = w
        else: cur = t
    return lines + [cur]

o.append(f'<rect x="0" y="0" width="{W}" height="{H}" fill="{CRUMB}"/>')
o.append(f'<rect x="0.15" y="0.15" width="{W - 0.3}" height="{H - 0.3}" fill="none" stroke="{INK}" stroke-width="0.3"/>')
# header
text(o, 5, 9.2, 'THE FIRST NIGHT', size=5.2, fam='Oswald', weight=600, ls=0.9)
text(o, 5, 14.6, 'Tuesday 23 January 1973, hour by hour', size=3.0, italic=True, fill=SOFT)
o.append(f'<line x1="5" y1="17.6" x2="{W - 5}" y2="17.6" stroke="{INK}" stroke-width="0.35"/>')

entries = [
    ('1:40', 'a.m.', 'The strongest earthquake of the night, about 3 on the Richter scale.'),
    ('1:55', 'a.m.', 'A woman rings the police to report a fire in the east of the town. It is the ground itself, split open beside the farm of Kirkjubær.'),
    ('then', '', 'Sirens wail from the police station and the fire station. Firemen drive the streets with loudhailers; neighbours knock on doors.'),
    ('2:30', 'a.m., about', 'The first boat leaves with people. A storm the day before has kept the whole fleet in harbour.'),
    ('3 to 6', 'a.m.', 'Most of the 58 boats and ships pull out. The fullest, Gjafar, carries 375 people.'),
    ('before', 'dawn', 'The national radio urges everyone to the boats.'),
    ('by air', '', 'About 300 people, most of them old or sick, are flown out, some by helicopter.'),
    ('morning', '', 'The first boats come in to Þorlákshöfn on the mainland. All but two or three hundred people have left the island; most of those who stay are men.'),
    ('10:22', 'a.m.', 'Sunrise.'),
    ('2:00', 'p.m., about', 'Hrönn, her engine dead, is towed into Þorlákshöfn: probably the last boat with people.'),
]
TX, TW, BX = 30.0, W - 30.0 - 5.0, 7.5            # text column, its width, the night band's x
size, lead = 3.05, 4.05
y = 25.5; sunrise_y = None; marks = []
for t, ampm, s in entries:
    lines = wrap(s, size, TW)
    if t == '10:22': sunrise_y = y - 4.2
    marks.append(y)
    big = t[0].isdigit()
    text(o, 26.5, y, t, size=4.6 if big else 3.5, anchor='end', fam='Oswald', weight=600, fill=RED, ls=0.1)
    if ampm: text(o, 26.5, y + 3.7, ampm, size=2.4, anchor='end', fam='Oswald', fill=RED, ls=0.3)
    for i, line in enumerate(lines):
        text(o, TX, y + i * lead, line, size=size)
    y += max(len(lines) * lead, 7.4 if ampm else 4.2) + 4.0
end_y = y - 2.0
# the night band: dark until sunrise, then day
o.append(f'<defs><linearGradient id="dawn" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{INK}"/><stop offset="1" stop-color="{SAND}"/></linearGradient></defs>')
o.append(f'<rect x="{BX - 2.2}" y="20.5" width="4.4" height="{sunrise_y - 20.5 - 6:.2f}" fill="{INK}"/>')
o.append(f'<rect x="{BX - 2.2}" y="{sunrise_y - 6.5:.2f}" width="4.4" height="6.6" fill="url(#dawn)"/>')
o.append(f'<rect x="{BX - 2.2}" y="{sunrise_y:.2f}" width="4.4" height="{end_y - sunrise_y:.2f}" fill="{SAND}" stroke="{PALE}" stroke-width="0.2"/>')
for m in marks:
    o.append(f'<line x1="{BX + 2.6}" y1="{m - 1.3:.2f}" x2="{BX + 5.2}" y2="{m - 1.3:.2f}" stroke="{INK}" stroke-width="0.3"/>')
text(o, BX, 19.6, 'NIGHT', size=1.9, anchor='middle', fam='Oswald', weight=600, fill=SOFT, ls=0.4)
text(o, BX, end_y + 3.2, 'DAY', size=1.9, anchor='middle', fam='Oswald', weight=600, fill=SOFT, ls=0.4)
# the register, and the source line
fy = end_y + 6.5
o.append(f'<line x1="5" y1="{fy:.2f}" x2="{W - 5}" y2="{fy:.2f}" stroke="{INK}" stroke-width="0.35"/>')
for i, line in enumerate(wrap('The islanders’ own register of that night lists 5,049 people, fifty of them not yet born.', 3.5, W - 10)):
    text(o, 5, fy + 5.4 + i * 4.6, line, size=3.5, italic=True)
src = 'TIMES: HEIMASLOD.IS, THE VESTMANNAEYJAR ENCYCLOPAEDIA, AND ITS BOAT REGISTER. SUNRISE CALCULATED. DRAWING: THE WORLD POST'
for i, line in enumerate(wrap(src, 1.95 * 1.32, W - 10)):
    text(o, 5, H - 6.2 + i * 2.6, line, size=1.95, fam='Oswald', fill=SOFT, ls=0.2)
print('content ends at', round(fy + 5.4 + 9.2, 1), 'of', H)
finish(o, sys.argv[1], 'first_night')

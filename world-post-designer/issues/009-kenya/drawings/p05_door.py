"""Issue 009 page 5: a door frame with a boy's height pencilled on it, birthday by birthday, and the boy from the lake on the same scale.
Heights: the median for boys, WHO growth reference, 2007, table sft-hfa-boys-perc-5-19years [read 30 Dec 2026]: 5 years 1 month 110.3, 6:0 116.0, 7:0 121.7,
8:0 127.3, 9:0 132.6 cm. The boy, eight or nine and 1.6 m tall: Smithsonian Human Origins. Everything to one scale. Usage: p05_door.py out.svg (SIZE=56x138)."""
import os, sys, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import start, finish, text, INK, RED, SOFT, PALE, SAND, CRUMB, CLAY, GRAVEL
W, H, o = start('56x138'); del o[2]
o[1] = f'<rect width="{W}" height="{H}" fill="{SAND}"/>'
FL = H - 4.0; k = (FL - 11.0) / 160.0                       # mm per centimetre: 1.6 metres stands 11 mm under the top
Y = lambda cm: FL - cm * k; q = random.Random(9)
post = 15.0; x0 = 3.0                                       # the post, its moulding, and the dark of the doorway beside it
o.append(f'<rect x="0" y="0" width="{x0}" height="{FL}" fill="{INK}"/><rect x="{x0}" y="0" width="{post}" height="{FL}" fill="#fff" stroke="{INK}" stroke-width="0.35"/>')
for dx in (1.6, 2.5, post - 2.0): o.append(f'<line x1="{x0+dx}" y1="0" x2="{x0+dx}" y2="{FL}" stroke="{PALE}" stroke-width="0.3"/>')
o.append(f'<rect x="{x0-0.4}" y="{FL-13}" width="{post+0.8}" height="13" fill="#fff" stroke="{INK}" stroke-width="0.35"/><rect x="0" y="{FL}" width="{W}" height="{H-FL}" fill="{GRAVEL}"/><line x1="0" y1="{FL}" x2="{W}" y2="{FL}" stroke="{INK}" stroke-width="0.5"/>')
for age, cm in ((6, 116.0), (7, 121.7), (8, 127.3), (9, 132.6)):
    y = Y(cm); a, b = y + q.uniform(-0.25, 0.25), y + q.uniform(-0.25, 0.25)
    o.append(f'<path d="M{x0+4},{a:.2f} L{x0+post+2.5},{b:.2f}" stroke="{INK}" stroke-width="{0.75 if age==9 else 0.45}" fill="none"/>')
    text(o, x0 + post + 4.2, y + 1.2, f'aged {age}', 3.7, 'start', 'Newsreader', 600 if age == 9 else 400, INK, True)
text(o, x0 + post + 4.2, Y(116.0) + 9.0, 'An average', 3.7, 'start', 'Newsreader', 400, INK); text(o, x0 + post + 4.2, Y(116.0) + 13.7, 'boy of today,', 3.7, 'start', 'Newsreader', 400, INK); text(o, x0 + post + 4.2, Y(116.0) + 18.4, 'marked on his', 3.7, 'start', 'Newsreader', 400, INK); text(o, x0 + post + 4.2, Y(116.0) + 23.1, 'birthdays', 3.7, 'start', 'Newsreader', 400, INK)
y = Y(160.0); o.append(f'<path d="M{x0+2.6},{y} H{W-2}" stroke="{RED}" stroke-width="1.5" fill="none"/>')
for i, t in enumerate(('The boy from the', 'lake, at eight or', 'nine: 1.6 metres')): text(o, x0 + post + 4.2, y + 5.4 + 4.5 * i, t, 3.6, 'start', 'Newsreader', 700, RED)
finish(o, sys.argv[1], 'door'); print('mm per metre', round(k * 100, 1))

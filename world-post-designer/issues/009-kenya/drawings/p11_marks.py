"""Issue 009 page 11: one mark for each of the 1,015 people hanged in Kenya for Emergency offences up to 31 March 1956, by the
offence. Source: the Colonial Office's written table, House of Commons Debates, 4 June 1956, vol. 553, cols 712-4 [read again
at source, 30 Dec 2026]: 1,071 executions in all, 56 of them "Non-Mau Mau"; of the other 1,015: "Murder" 297; "Unlawful
Possession of Firearms" 337, "of Ammunition and Explosives" 95; "Consorting with Terrorists" 222; "Administering Unlawful Oaths"
54; "Furthering Terrorism" 8; "Demanding Supplies for Terrorists" 2. The sums agree. The labels keep the table's own words.
Murder in black; every other offence in red. Usage: p11_marks.py out.svg (SIZE=302x47)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import start, finish, text, INK, RED, SOFT, PALE
W, H, o = start('302x47'); del o[2]
o.append(f'<rect x="-1" y="-1" width="{W+2}" height="{H+2}" fill="#f3eee2"/>')   # the folder it lies in
G = [(297, INK, 'for murder'), (337, RED, 'for “unlawful possession of firearms”'), (222, RED, 'for “consorting with terrorists”'), (95, RED, 'for ammunition'), (54, RED, 'for giving'), (10, RED, 'other')]
SUB = ['', '', '', 'and explosives', 'oaths', '']
R = 10; cols = [-(-n // R) for n, *_ in G]; gap = 6.0
p = (W - gap * (len(G) - 1)) / sum(cols); y0 = 15.2; py = (H - y0) / R
x = 0
for (n, c, s), cl, s2 in zip(G, cols, SUB):
    for i in range(n):
        cx = x + (i // R + 0.5) * p; cy = y0 + (i % R + 0.5) * py
        o.append(f'<line x1="{cx:.2f}" y1="{cy-1.25:.2f}" x2="{cx:.2f}" y2="{cy+1.25:.2f}" stroke="{c}" stroke-width="0.95" stroke-linecap="butt"/>')
    last = n == 10; a = 'end' if last else 'start'; tx = x + cl * p if last else x + 0.8
    text(o, tx, 6.4, str(n), 7.4, a, 'Oswald', 600, c)
    if s2: text(o, tx, 10.0, s, 3.0, a, 'Newsreader', 400, INK, True); text(o, tx, 13.2, s2, 3.0, a, 'Newsreader', 400, INK, True)
    else: text(o, tx, 10.6, s, 3.0, a, 'Newsreader', 400, INK, True)
    x += cl * p + gap
print('sum', sum(n for n, *_ in G)); finish(o, sys.argv[1], 'marks')

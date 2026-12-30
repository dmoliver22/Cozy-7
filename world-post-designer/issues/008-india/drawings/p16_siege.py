"""Issue 008 · page 16: the siege of Mombasa's fort, 1696-98, as a calendar of months.
Sources: J. H. Patterson, The Man-Eaters of Tsavo (London, 1907), pp. 8-9: "From March 15, 1696 ... the town was besieged for
thirty-three consecutive months by a large fleet of Arab dhows, which completely surrounded the island ... the little garrison
held out valiantly in Jesus Fort ... until December 12, 1698 ... only two days later a large Portuguese fleet appeared off the
harbour". C. Guillain, Documents sur l'histoire ... de l'Afrique orientale, I (Paris, 1856), pp. 521-522: the imam of Oman,
Sif ben Soultan, took the citadel on Thursday 14 December 1698. So the fall is drawn in mid-December, as both allow.
Usage: p16_siege.py out.svg (SIZE=WxH in mm)."""
import os
from common import *

W, H, o = start('82x50')
o[2] = ''
text(o, 0.8, 4.4, 'THIRTY-THREE MONTHS', 3.4, 'start', 'Oswald', 600, INK, ls=0.35)
text(o, W - 0.8, 4.4, 'THE FORT AT MOMBASA, 1696–98', 2.2, 'end', 'Oswald', 500, SOFT, ls=0.25)

S, STEP, X0, Y0, RS = 5.2, 5.75, 11.0, 11.6, 6.1
months = 'JFMAMJJASOND'
for i, m in enumerate(months):
    text(o, X0 + i * STEP + S / 2, Y0 - 1.2, m, 2.1, 'middle', 'Oswald', 500, SOFT)
for r, year in enumerate((1696, 1697, 1698)):
    y = Y0 + r * RS
    text(o, X0 - 1.6, y + S / 2 + 0.85, str(year), 2.5, 'end', 'Oswald', 500, INK, ls=0.15)
    for i in range(12):
        x = X0 + i * STEP
        k = (year, i)
        if year == 1696 and i < 2:
            o.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{S}" height="{S}" fill="#fff" stroke="{PALE}" stroke-width="0.25" stroke-dasharray="0.6 0.5"/>')
        elif k == (1696, 2):     # from the 15th
            o.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{S}" height="{S}" fill="#fff" stroke="{INK}" stroke-width="0.25"/>')
            o.append(f'<rect x="{x + S / 2:.2f}" y="{y:.2f}" width="{S / 2:.2f}" height="{S}" fill="{CLAY}"/>')
            o.append(f'<line x1="{x + S / 2:.2f}" y1="{y:.2f}" x2="{x + S / 2:.2f}" y2="{y + S:.2f}" stroke="{RED}" stroke-width="0.5"/>')
            text(o, x + S / 4, y + S / 2 + 1.0, '1', 2.6, 'middle', 'Oswald', 600, RED)
            o.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{S}" height="{S}" fill="none" stroke="{INK}" stroke-width="0.25"/>')
        elif k == (1698, 11):    # the fall, about the 12th to 14th; the fleet two days later
            f = 13 / 31
            o.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{S}" height="{S}" fill="#fff"/>')
            o.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{S * f:.2f}" height="{S}" fill="{RED}"/>')
            text(o, x + S * (f + 1) / 2, y + S / 2 + 1.0, '2', 2.6, 'middle', 'Oswald', 600, RED)
            o.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{S}" height="{S}" fill="none" stroke="{INK}" stroke-width="0.25"/>')
        else:
            o.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{S}" height="{S}" fill="{CLAY}" stroke="{INK}" stroke-width="0.25"/>')

ty = Y0 + 3 * RS + 3.4
def note(y, n, head, rest):
    o.append(f'<circle cx="2.6" cy="{y - 0.85:.2f}" r="1.65" fill="{RED}"/>')
    text(o, 2.6, y, n, 2.3, 'middle', 'Oswald', 600, '#fff')
    o.append(f'<text x="5.6" y="{y:.2f}" font-size="2.45" font-family="Newsreader" fill="{INK}"><tspan font-weight="700">{head}</tspan> {rest[0]}</text>')
    if len(rest) > 1:
        text(o, 5.6, y + 3.1, rest[1], 2.45)
note(ty, '1', '15 March 1696.', ['A fleet from Oman closes round the island, and', 'the little garrison falls back into the fort.'])
note(ty + 7.4, '2', 'December 1698.', ['The last defenders fall. Two days later, a', 'Portuguese fleet appears off the harbour.'])
text(o, W - 1.2, H - 1.8, 'Each square is a month; shaded while the siege lasted', 2.0, 'end', 'Newsreader', 400, SOFT, italic=True)
o.append(f'<rect x="0.15" y="0.15" width="{W - 0.3:.2f}" height="{H - 0.3:.2f}" fill="none" stroke="{INK}" stroke-width="0.3"/>')
finish(o, os.sys.argv[1], 'p16-siege')

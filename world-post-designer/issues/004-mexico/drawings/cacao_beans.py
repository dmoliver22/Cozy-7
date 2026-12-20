"""Page 14: what a cacao bean bought in Tlaxcala in 1545, one red bean for each bean in the price list.
Prices from the 1545 Tlaxcala list as given by Cornell University Library's exhibit "Chocolate: Food of the Gods"
(a good turkey hen 100 beans, a turkey egg 3, a fully ripe avocado 1, a large tomato 1).
Run: python3 cacao_beans.py out.svg  (render with render.mjs at 93.33 x 31 mm)."""
import sys
from common import start, finish, text, RED, INK, SOFT, PALE

W, H, o = start('93.33x31')
del o[2]                                    # no frame: the drawing sits inside a ruled box on the page

PITCH = 2.32
def bean(cx, cy):
    o.append(f'<ellipse cx="{cx:.2f}" cy="{cy:.2f}" rx="0.98" ry="0.70" fill="{RED}"/>')
    o.append(f'<path d="M{cx - 0.62:.2f},{cy + 0.05:.2f} Q{cx:.2f},{cy - 0.22:.2f} {cx + 0.62:.2f},{cy + 0.05:.2f}" '
             f'fill="none" stroke="#fff" stroke-width="0.16"/>')

text(o, 0, 2.6, 'WHAT A CACAO BEAN BOUGHT · TLAXCALA, 1545', size=2.75, fam='Oswald', weight=600, ls=0.32)
o.append(f'<line x1="0" y1="4.3" x2="{W:.2f}" y2="4.3" stroke="{INK}" stroke-width="0.25"/>')

# a good turkey hen: a hundred beans
GX, GY = 1.0, 7.2
for r in range(10):
    for c in range(10):
        bean(GX + c * PITCH, GY + r * PITCH)
LX = GX + 10 * PITCH + 1.6
text(o, LX, GY + 1.0, 'A GOOD', size=2.55, fam='Oswald', weight=500, ls=0.25)
text(o, LX, GY + 4.0, 'TURKEY HEN', size=2.55, fam='Oswald', weight=500, ls=0.25)
text(o, LX, GY + 7.4, '100 beans', size=2.5, italic=True, fill=SOFT)

o.append(f'<line x1="51.5" y1="6.2" x2="51.5" y2="{H - 0.6:.2f}" stroke="{PALE}" stroke-width="0.25"/>')

# the small things: a bean or three
rows = [('A TURKEY EGG', '3 beans', 3), ('A FULLY RIPE AVOCADO', '1 bean', 1), ('A LARGE TOMATO', '1 bean', 1)]
RX, RY = 55.0, 9.0
for i, (label, count, n) in enumerate(rows):
    y = RY + i * 7.6
    for k in range(n):
        bean(RX + k * PITCH, y)
    text(o, RX + 3 * PITCH + 1.4, y + 0.9, label, size=2.55, fam='Oswald', weight=500, ls=0.25)
    text(o, RX + 3 * PITCH + 1.4, y + 4.0, count, size=2.5, italic=True, fill=SOFT)

finish(o, sys.argv[1], 'cacao_beans')

"""Issue 008 · page 14: what a labourer's pay for one day bought, in the 1590s and in 2026, as pairs of bars.
Then: Ain-i-Akbari, vol. I, tr. H. Blochmann (Calcutta, 1873), page images seen. Prices, p. 62-63 (Ain 27), dams a man: onions 6,
wheat 12, coarse wheat flour 15, Mung dal 18, Sat'hi rice 20 (the cheapest of its eleven rices), oil 80, white sugar 128. Wage, p. 225
(Ain 87): "A labourer employed for the day, 2 d." A man is taken as 25 kg: forty sers of about 609 g are 24.4 kg (our reckoning,
research_notes/F B3), and William Hawkins in 1610, quoted in Hobson-Jobson under MAUND, has "every maune is five and fiftie pound
weight", 24.9 kg.
Now: all-India average retail prices, rupees a kilo, 29 December 2026 (fcainfoweb.nic.in): onion 41.72, wheat 32.91, atta 38.23, moong
dal 115.52, rice 48.31, mustard oil (packed) 224.63, sugar 60.64. Wage: Delhi minimum, unskilled, 710 rupees a day from 1 April 2025.
Usage: p14_dayspay.py out.svg (SIZE=WxH in mm)."""
import sys
from common import *
W, H, o = start('95.33x79')
o[1] = o[1].replace('#fff', SAND); o[2] = ''
MAN, PAY0, PAY1 = 25.0, 2.0, 710.0
ROWS = [('Onions', 6, 41.72), ('Wheat', 12, 32.91), ('Wheat flour', 15, 38.23), ('Mung dal', 18, 115.52), ('Rice', 20, 48.31),
        ('Oil', 80, 224.63), ('White sugar', 128, 60.64)]
X0, K = 35.0, 2.28                       # where the bars start; mm to a kilo
o.append(f'<rect x="{X0}" y="0.4" width="3" height="3" fill="{INK}"/>')
text(o, X0 + 4.2, 3.0, 'the 1590s: 2 dáms', 2.9)
o.append(f'<rect x="{X0 + 31}" y="0.4" width="3" height="3" fill="{RED}"/>')
text(o, X0 + 35.2, 3.0, 'now: ₹710', 2.9)
y0, step, bh = 7.2, 10.35, 3.7
for i, (nm, d, r) in enumerate(ROWS):
    y = y0 + i * step
    then, now = PAY0 / d * MAN, PAY1 / r
    print(f'{nm:12s} then {then:5.2f} kg   now {now:5.2f} kg   x{now / then:4.1f}', file=sys.stderr)
    text(o, 0, y + 3.3, nm, 3.7, weight=600)
    text(o, 0, y + 6.9, f'{d} dáms a man · ₹{r:.0f} a kilo', 2.45, italic=True, fill=SOFT)
    for k, (v, c) in enumerate(((then, INK), (now, RED))):
        yy = y + k * (bh + 0.35)
        o.append(f'<rect x="{X0}" y="{yy:.2f}" width="{v * K:.2f}" height="{bh}" fill="{c}"/>')
        text(o, X0 + v * K + 1.2, yy + bh - 0.75, f'{v:.1f} kg', 3.0, fam='Oswald', weight=500, fill=c)
o.append(f'<line x1="{X0}" y1="{y0 - 1.2}" x2="{X0}" y2="{y0 + 7 * step - 1.6:.2f}" stroke="{INK}" stroke-width="0.3"/>')
finish(o, sys.argv[1], 'p14_dayspay')

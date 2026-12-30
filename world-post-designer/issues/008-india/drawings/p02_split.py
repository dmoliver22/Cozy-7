"""Issue 008 · page 2: how Radcliffe's two awards split the Punjab and Bengal, by area and by people.
V. P. Menon, The Transfer of Power in India (1957), read at source (OCR, ledger A, story 3 §1): West Bengal received "thirty-six percent
of the area and thirty-five percent of the population" of Bengal; East Punjab "about thirty-eight percent of the area and forty-five
percent of the population" of the Punjab. The rest went to Pakistan."""
import sys
from common import *

W, H, o = start('101.33x68')
o[2] = ''
text(o, 0.5, 5, 'HOW THE LINE CUT TWO PROVINCES', 3.0, 'start', fam='Oswald', weight=700, fill=RED, ls=0.4)
text(o, 0.5, 9.6, 'Share that went to India, of each province’s land and people', 2.8, 'start', italic=True, fill=SOFT)
x0, bw = 22.0, 77.0
ROWS = [('PUNJAB', [('land', 38), ('people', 45)]), ('BENGAL', [('land', 36), ('people', 35)])]
y = 17.0
for name, bars in ROWS:
    text(o, 0.5, y + 2.2, name, 3.0, 'start', fam='Oswald', weight=700, fill=INK, ls=0.4)
    for lab, pct in bars:
        o.append(f'<rect x="{x0}" y="{y}" width="{bw * pct / 100:.2f}" height="6" fill="{INK}"/>')
        o.append(f'<rect x="{x0 + bw * pct / 100 + 0.5:.2f}" y="{y}" width="{bw * (100 - pct) / 100 - 0.5:.2f}" height="6" fill="{GRAVEL}"/>')
        text(o, x0 - 1.5, y + 4.3, lab, 2.7, 'end', fill=SOFT, italic=True)
        text(o, x0 + 1.5, y + 4.35, f'{pct}%', 3.0, 'start', fam='Oswald', weight=600, fill='#fff')
        text(o, x0 + bw - 1.5, y + 4.35, f'{100 - pct}%', 3.0, 'end', fam='Oswald', weight=600, fill=INK)
        y += 8.0
    y += 4.0
o.append(f'<rect x="{x0}" y="{y}" width="4" height="3" fill="{INK}"/>')
text(o, x0 + 5.5, y + 2.7, 'to India', 2.7, 'start', fill=INK)
o.append(f'<rect x="{x0 + 24}" y="{y}" width="4" height="3" fill="{GRAVEL}"/>')
text(o, x0 + 29.5, y + 2.7, 'to Pakistan', 2.7, 'start', fill=INK)
text(o, 0.5, y + 9.0, 'Figures as given by V. P. Menon, 1957. Punjab figures are “about”.', 2.5, 'start', italic=True, fill=SOFT)
print('ends', y + 9, file=sys.stderr)
finish(o, sys.argv[1], 'p02_split')

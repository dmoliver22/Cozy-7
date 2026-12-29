"""Issue 007 page 5: the Apurimac bridge as three men reported it, drawn to one scale. Squier, Peru (1877), p. 548: "from fastening
to fastening, 148 feet long, and at its lowest part 118 feet above the river. Mr. Markham, who crossed it in 1855, estimated the length
at 90 feet and the height at 300 feet. Lieutenant Gibbon, who crossed it in 1857, estimated the length 324 feet and the height 150 feet."
Garcilaso's "about two hundred paces" is left out: paces, and by hearsay."""
import sys
from common import INK, RED, SOFT, PALE, SAND, start, text, finish
W, H, o = start('101.33x74')
K = 0.18                       # mm per foot
RIVER = 68.0
CX = 38.0
def ft(v): return v * K
# river and ground
o.append(f'<rect x="2" y="{RIVER}" width="{W-4}" height="{H-RIVER-2}" fill="{SAND}"/>')
for i in range(5):
    y = RIVER + 1.2 + i * 0.9
    o.append(f'<path d="M{6+i*3:.1f},{y:.2f} q4,-0.6 8,0 t8,0 t8,0 t8,0 t8,0 t8,0 t8,0 t8,0 t8,0" fill="none" stroke="{PALE}" stroke-width="0.25"/>')
o.append(f'<line x1="2" y1="{RIVER}" x2="{W-2}" y2="{RIVER}" stroke="{SOFT}" stroke-width="0.4"/>')
spec = [('MR MARKHAM, 1855', 'estimated', 90, 300, SOFT, 0.55),
        ('LIEUTENANT GIBBON, 1857', 'estimated', 324, 150, SOFT, 0.55),
        ('SQUIER, WITH A TAPE', 'measured', 148, 118, RED, 0.9)]
for name, how, L, Hh, col, sw in spec:
    y = RIVER - ft(Hh); x1, x2 = CX - ft(L) / 2, CX + ft(L) / 2
    sag = 2.2 if col == RED else 1.6
    # posts down to the river, dashed for estimates
    dash = '' if col == RED else ' stroke-dasharray="0.8 0.8"'
    for x in (x1, x2):
        o.append(f'<line x1="{x:.2f}" y1="{y:.2f}" x2="{x:.2f}" y2="{RIVER:.2f}" stroke="{col}" stroke-width="0.3"{dash}/>')
    o.append(f'<path d="M{x1:.2f},{y:.2f} Q{CX:.2f},{y+2*sag:.2f} {x2:.2f},{y:.2f}" fill="none" stroke="{col}" stroke-width="{sw}"/>')
    lx = x2 + 1.2
    text(o, lx, y + 0.9, name, size=2.4, fam='Oswald', weight=600, fill=col, ls=0.2, halo=True, hw=0.9)
    text(o, lx, y + 3.9, f'{L} ft long, {Hh} ft up', size=2.45, fill=INK if col == RED else SOFT, italic=(col != RED), halo=True, hw=0.9)
text(o, 4, 7.0, 'THE APURÍMAC BRIDGE, TO ONE SCALE', size=3.0, fam='Oswald', weight=600, fill=INK, ls=0.3)
text(o, 4, 11.0, 'Three men, three bridges. Grey: estimated. Red: measured.', size=2.6, italic=True, fill=SOFT)
# scale bar: 100 ft
sx, sy = W - 4 - 100 * K, RIVER - 4
o.append(f'<line x1="{sx}" y1="{sy}" x2="{sx+ft(100):.2f}" y2="{sy}" stroke="{INK}" stroke-width="0.35"/>')
for x in (sx, sx + ft(100)):
    o.append(f'<line x1="{x:.2f}" y1="{sy-0.9}" x2="{x:.2f}" y2="{sy+0.9}" stroke="{INK}" stroke-width="0.35"/>')
text(o, sx, sy - 1.6, '100 FEET', size=2.2, fam='Oswald', weight=500, fill=INK, ls=0.2)
text(o, W - 4, RIVER + 4.2, 'THE RIVER', size=2.2, fam='Oswald', weight=500, fill=SOFT, ls=0.3, anchor='end')
finish(o, sys.argv[1], 'p05_bridges')

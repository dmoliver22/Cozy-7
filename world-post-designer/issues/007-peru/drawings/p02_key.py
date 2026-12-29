"""Issue 007 page 2: the numbered key strip under Bingham's 1912 cave photograph (Eaton 1916, fig. 13).
Marker x-positions are fractions of the photograph's width, read off the photograph: Fuentes, Richarte, Álvarez, Eaton, Jiménez."""
import sys
from common import INK, RED, start, text, finish
W, H, o = start('206.67x8')
del o[2]  # no border: the strip sits flush under the photograph
XS = [0.17, 0.47, 0.645, 0.775, 0.83]
o.append(f'<line x1="0" y1="0.25" x2="{W}" y2="0.25" stroke="{INK}" stroke-width="0.25"/>')
for i, f in enumerate(XS, 1):
    x = f * W
    o.append(f'<line x1="{x:.2f}" y1="0.25" x2="{x:.2f}" y2="2.0" stroke="{INK}" stroke-width="0.3"/>')
    o.append(f'<circle cx="{x:.2f}" cy="4.3" r="2.35" fill="{RED}"/>')
    text(o, x, 5.45, str(i), size=3.3, anchor='middle', fam='Oswald', weight=600, fill='#fff')
finish(o, sys.argv[1], 'p02_key')

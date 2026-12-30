"""Issue 009 page 6: the Lewis Glacier's area as three squares to one scale: 603, 351 and 242 thousand square metres in 1899, 1963 and 1987
(Hastenrath and Kruss, 1992, Table 1 [read]). Usage: p06_ice.py out.svg (SIZE=101.33x47)."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import start, finish, text, INK, RED, SOFT, PALE, SAND, CRUMB, CLAY, GRAVEL
W, H, o = start('101.33x47'); del o[2]
o.append(f'<rect x="-1" y="-1" width="{W+2}" height="{H+2}" fill="{INK}"/>')
k = 34.0 / math.sqrt(603); x = 4.0; base = 39.5
for yr, a, ha in (('1899', 603, '60'), ('1963', 351, '35'), ('1987', 242, '24')):
    s = k * math.sqrt(a); o.append(f'<rect x="{x:.2f}" y="{base-s:.2f}" width="{s:.2f}" height="{s:.2f}" fill="#fff"/>')
    text(o, x + s / 2, base - s / 2 + 1.6, ha, 9.5, 'middle', 'Oswald', 700, INK); text(o, x + s / 2, base - s / 2 + 6.2, 'hectares', 3.3, 'middle', 'Newsreader', 400, INK, True)
    text(o, x + s / 2, base + 5.0, yr, 3.6, 'middle', 'Oswald', 600, '#fff', ls=0.3); x += s + 5.2
print(round(x, 1)); finish(o, sys.argv[1], 'ice')

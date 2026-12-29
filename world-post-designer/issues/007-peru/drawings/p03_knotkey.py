"""Issue 007 page 3: the knot key, the numbers one to nine as the Incas tied them in the ones place (Locke 1912):
a single knot for one, a long knot of two to nine turns for two to nine."""
import sys, os
from common import INK, RED, SOFT, start, text, finish
sys.path.insert(0, os.path.dirname(__file__))
from p03_cords import knot  # noqa: E402  (the same knot as on the page's cords)
W, H, o = start('84x17'); del o[2]
o[0] = o[0].replace('<svg ', '<svg preserveAspectRatio="none" ')
for n in range(1, 10):
    x = 4.5 + (n - 1) * 9.4
    o.append(f'<line x1="{x:.2f}" y1="0.5" x2="{x:.2f}" y2="11.2" stroke="{SOFT}" stroke-width="0.55"/>')
    knot(o, x, 1.6, n)
    text(o, x, 15.6, str(n), size=3.6, anchor='middle', fam='Oswald', weight=600, fill=INK)
finish(o, sys.argv[1], 'p03_knotkey')

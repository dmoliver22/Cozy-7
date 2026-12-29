"""Issue 007 page 5: how far apart the runners' huts stood, by three writers, over the same three leagues of road.
Garcilaso (1609), VI.VII: "at every quarter of a league". Cieza (1553), ch. XLII: "Every half-league". Acosta (1590), VI.17:
"at every topu, which was a league and a halfe one from an other"."""
import sys
from common import INK, RED, SOFT, PALE, start, text, finish
W, H, o = start('101.33x52')
X0, X1 = 5.0, 96.33
LEAGUE = (X1 - X0) / 3
def hut(x, y, col):
    o.append(f'<path d="M{x-1.5:.2f},{y:.2f} v-2.0 l1.5,-1.4 l1.5,1.4 v2.0 z" fill="{col}"/>')
    o.append(f'<rect x="{x-0.4:.2f}" y="{y-1.3:.2f}" width="0.8" height="1.3" fill="#fff"/>')
text(o, X0, 6.5, 'HOW FAR APART WERE THE HUTS?', size=3.0, fam='Oswald', weight=600, ls=0.3)
text(o, X0, 10.4, 'Three writers, the same three leagues of road', size=2.6, italic=True, fill=SOFT)
rows = [('GARCILASO, 1609', 'every quarter of a league', 0.25, 18.5),
        ('CIEZA, 1553', 'every half-league', 0.5, 28.5),
        ('ACOSTA, 1590', 'every league and a half', 1.5, 38.5)]
for name, words, step, y in rows:
    o.append(f'<line x1="{X0}" y1="{y:.2f}" x2="{X1}" y2="{y:.2f}" stroke="{SOFT}" stroke-width="0.7"/>')
    n = int(round(3 / step))
    for i in range(n + 1):
        hut(X0 + i * step * LEAGUE, y, RED)
    text(o, X0, y + 3.6, name, size=2.4, fam='Oswald', weight=600, fill=INK, ls=0.2)
    text(o, X0 + 23, y + 3.6, words, size=2.5, italic=True, fill=SOFT)
for i in range(4):
    x = X0 + i * LEAGUE
    o.append(f'<line x1="{x:.2f}" y1="{H-7.0}" x2="{x:.2f}" y2="{H-8.8}" stroke="{INK}" stroke-width="0.3"/>')
o.append(f'<line x1="{X0}" y1="{H-7.0}" x2="{X1}" y2="{H-7.0}" stroke="{INK}" stroke-width="0.3"/>')
for i in range(3):
    text(o, X0 + (i + 0.5) * LEAGUE, H - 3.2, '1 LEAGUE', size=2.0, fam='Oswald', weight=500, fill=SOFT, ls=0.3, anchor='middle')
finish(o, sys.argv[1], 'p05_huts')

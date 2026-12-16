"""Page 12: pages 36 and 37 of Fama, y obras posthumas (Madrid, 1700; Library of Congress, no known restrictions), side by side,
with red numbered discs and brackets marking three passages of the Reply, and the Aristotle sentence underlined.
The scans are embedded untouched, cropped clear of the glass rod that holds the book open. Positions were measured on 900 px tall
views of the two crops (p36.jpg 2005 x 3207 px, p37.jpg 2026 x 3048 px), which sit beside the SVG.
Run: python3 reply_spread.py out.svg  (render with render.mjs at 206.67 x 155.57 mm)."""
import sys
from common import start, text, finish, RED

W, H, o = start('206.67x155.57')
o[2] = ''  # no frame line: the pages have their own edges
k = H / 900            # mm per measuring-view px
GUT = W - H * (2005 / 3207) - H * (2026 / 3048)   # the white gutter between the pages
W36 = H * 2005 / 3207
X37 = W36 + GUT
o.append(f'<image href="p36.jpg" x="0" y="0" width="{W36:.3f}" height="{H}" preserveAspectRatio="none"/>')
o.append(f'<image href="p37.jpg" x="{X37:.3f}" y="0" width="{W - X37:.3f}" height="{H}" preserveAspectRatio="none"/>')

R = 3.1
def disc(x, y, n):
    o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{R + 0.55:.2f}" fill="#fff"/>')
    o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{R}" fill="{RED}"/>')
    text(o, x, y + 1.55, str(n), 4.4, 'middle', 'Oswald', 600, '#fff')
def bracket(x, y0, y1, toward=1):
    t = 1.3 * toward
    o.append(f'<polyline points="{x + t:.2f},{y0:.2f} {x:.2f},{y0:.2f} {x:.2f},{y1:.2f} {x + t:.2f},{y1:.2f}" fill="none" stroke="#fff" stroke-width="1.3"/>')
    o.append(f'<polyline points="{x + t:.2f},{y0:.2f} {x:.2f},{y0:.2f} {x:.2f},{y1:.2f} {x + t:.2f},{y1:.2f}" fill="none" stroke="{RED}" stroke-width="0.55"/>')
def underline(x0, x1, y):
    o.append(f'<line x1="{x0:.2f}" y1="{y:.2f}" x2="{x1:.2f}" y2="{y:.2f}" stroke="{RED}" stroke-width="0.5"/>')

# 1 · the long room: page 36, lines 1-9 (view y 52-292)
disc(6.6, 67 * k, 1)
bracket(11.6, 52 * k, 292 * k)
# 2 · the spinning top: page 36, from "Estaban en" (view y 478) to "remitiendo el impulso" (view y 821)
disc(6.6, 489 * k, 2)
bracket(11.6, 478 * k, 821 * k)
# 3 · the kitchen: page 37, from "Pues què os pudiera contar" (view y 355) to "huviera escrito" (view y 820), in the gutter
x3 = X37 + 1.1
disc(X37 - 3.4, 368 * k, 3)
bracket(x3, 378 * k, 820 * k)
# the sentence: "Si Aristoteles huviera guisado, mucho mas hu- / viera escrito."
underline(X37 + 97 * k, X37 + 500 * k, 790.5 * k)
underline(X37 + 17 * k, X37 + 126.5 * k, 819.5 * k)

finish(o, sys.argv[1], 'reply_spread')

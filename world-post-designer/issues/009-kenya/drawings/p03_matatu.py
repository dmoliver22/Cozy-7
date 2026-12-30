"""Issue 009 page 3: the back of a matatu, the painted Nairobi minibus, as the page that carries nine strange but true stories.
A type, not a portrait of any one vehicle; no maker's badge, no real number plate, no real sticker copied. The stories are set
by the page over the cream panels drawn here; p03.mjs uses the same numbers (PANELS).
Usage: p03_matatu.py out.svg (SIZE=312x427)."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import start, finish, text, P, INK, RED, SOFT, PALE, SAND, CRUMB, CLAY, GRAVEL, PINK
W, H, o = start('312x427'); del o[2]
J = json.load(open(os.path.dirname(os.path.abspath(__file__)) + '/p03_panels.json'))
def rr(x, y, w, h, r, fill, stroke=None, sw=0.5): o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}"' + (f' stroke="{stroke}" stroke-width="{sw}"' if stroke else '') + '/>')
# the road and the wheels
o.append(f'<rect x="0" y="419.5" width="{W}" height="1.2" fill="{INK}"/>')
for i in range(8): o.append(f'<rect x="{6 + i*40}" y="423.4" width="20" height="1.6" fill="{PALE}"/>')
for x in (22, 246): rr(x, 380, 44, 40, 5, INK); [o.append(f'<line x1="{x+3}" y1="{404+k*3.4:.1f}" x2="{x+41}" y2="{404+k*3.4:.1f}" stroke="{SOFT}" stroke-width="0.5"/>') for k in range(4)]
# roof rack
for x in (40, 96, 156, 216, 272): o.append(f'<rect x="{x-1}" y="3" width="2" height="12" fill="{INK}"/>')
rr(30, 2, 252, 2.4, 1.2, INK)
# the body
o.append(f'<path d="M26,12 H286 Q302,12 305,30 L311,150 Q312,160 312,175 V376 Q312,388 300,388 H12 Q0,388 0,376 V175 Q0,160 1,150 L7,30 Q10,12 26,12 Z" fill="{RED}"/>')
o.append(f'<path d="M28,15 H284 Q299,15 302,31 L303.2,56" fill="none" stroke="{PINK}" stroke-width="0.6" stroke-opacity="0.7"/>')
# the route board above the window
rr(76, 16.6, 160, 12.4, 1.6, INK); text(o, 156, 25.4, J['board'], 7.0, 'middle', 'Oswald', 700, CRUMB, ls=1.5)
for x in (62, 250): o.append(f'<circle cx="{x}" cy="22.8" r="3.2" fill="{PINK}" stroke="{INK}" stroke-width="0.7"/>')
# painted stripes, waist high
o.append(f'<path d="M0.3,164 H311.7 V170 H0.1 Z" fill="{CRUMB}"/><path d="M0.1,171.4 H311.9 V173 H0.1 Z" fill="{INK}"/>')
o.append(f'<path d="' + ' '.join(f'M{i*7.8:.1f},170 l3.9,-6 l3.9,6 Z' for i in range(40)) + f'" fill="{INK}"/>')
# the window: a black rubber seal, two panes
wx, wy, ww, wh = J['window']; rr(wx - 3, wy - 3, ww + 6, wh + 6, 8, INK)
for x, y, w, h, *_ in J['panes']: rr(x, y, w, h, 5, CRUMB)
# the doors: a seam down the middle, hinges, a handle
o.append(f'<line x1="156" y1="173" x2="156" y2="384" stroke="{INK}" stroke-width="0.9"/>')
for y in (182, 372):
    for x in (0.4, 304.6): rr(x, y, 7, 3.2, 1, INK)
# the stickers
for x, y, w, h, *_ in J['stickers']:
    rr(x + 0.9, y + 0.9, w, h, 2.4, INK); rr(x, y, w, h, 2.4, CRUMB)
# lamps at the corners
for x in (2.2, 302.8):
    for k, (y, c) in enumerate(((286, PINK), (300, CRUMB), (314, PINK))): rr(x, y, 7, 12, 1.6, c, INK, 0.7)
# bumper and plate
rr(-2, 376, 316, 13, 4, INK); rr(4, 379.4, 304, 1.2, 0.6, SOFT)
rr(116, 374.4, 80, 16.4, 1.4, CRUMB, INK, 1.0); text(o, 156, 387.2, J['plate'], 13, 'middle', 'Oswald', 700, INK, ls=1.6)
for x in (120, 192): o.append(f'<circle cx="{x}" cy="382.6" r="0.9" fill="{INK}"/>')
text(o, 60, 385.6, J['left'], 4.0, 'middle', 'Oswald', 500, CRUMB, ls=0.8); text(o, 252, 385.6, J['right'], 4.0, 'middle', 'Oswald', 500, CRUMB, ls=0.8)
# the exhaust
rr(208, 390, 14, 4.4, 2, SOFT); o.append(f'<circle cx="221" cy="392.2" r="1.6" fill="{INK}"/>')
if os.environ.get('TITLE'): pass
finish(o, sys.argv[1], 'matatu')

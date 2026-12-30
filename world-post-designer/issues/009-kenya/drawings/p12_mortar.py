"""Issue 009 page 12: a wooden mortar and two pestles, and a spill of rice in the husk: a drawing of the common coastal kind, not
of any one object. Usage: p12_mortar.py out.svg (SIZE=93.33x40)."""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import start, finish, INK, RED, SOFT, PALE, SAND, CRUMB, CLAY, GRAVEL
W, H, o = start('93.33x40'); del o[2]
o.append(f'<rect x="-1" y="-1" width="{W+2}" height="{H+2}" fill="{SAND}"/>')
r = random.Random(4); G = H - 3.0; cx = 30
o.append(f'<line x1="2" y1="{G}" x2="{W-2}" y2="{G}" stroke="{INK}" stroke-width="0.5"/>')
def pestle(x0, y0, x1, y1):
    a = math.atan2(y1 - y0, x1 - x0); L = math.hypot(x1 - x0, y1 - y0)
    o.append(f'<g transform="translate({x0} {y0}) rotate({math.degrees(a):.2f})"><path d="M0,-1.5 Q{L*0.3:.1f},-1.0 {L*0.5:.1f},-0.95 T{L:.1f},-1.7 Q{L+1.6:.1f},0 {L:.1f},1.7 Q{L*0.7:.1f},1.0 {L*0.5:.1f},0.95 T0,1.5 Q-1.4,0 0,-1.5 Z" fill="{INK}"/></g>')
pestle(cx - 3, 13, 14, 1.8); pestle(cx + 3, 13, 48, 1.4)
o.append(f'<path d="M{cx-12},11 Q{cx-13},23 {cx-6},27.5 L{cx-7.5},30 L{cx-9.5},{G} H{cx+9.5} L{cx+7.5},30 L{cx+6},27.5 Q{cx+13},23 {cx+12},11 Z" fill="{INK}"/>')
o.append(f'<ellipse cx="{cx}" cy="11" rx="12" ry="2.6" fill="{INK}" stroke="{SAND}" stroke-width="0.6"/><ellipse cx="{cx}" cy="11.3" rx="9.6" ry="1.7" fill="{CRUMB}"/>')
for y, k in ((15.5, 11.9), (17.0, 11.6)): o.append(f'<path d="M{cx-k},{y} Q{cx},{y+3.4} {cx+k},{y}" fill="none" stroke="{SAND}" stroke-width="0.4"/>')
def grain(x, y, a, c): o.append(f'<ellipse cx="{x:.2f}" cy="{y:.2f}" rx="1.15" ry="0.46" transform="rotate({a:.0f} {x:.2f} {y:.2f})" fill="{c}" stroke="{INK}" stroke-width="0.16"/>')
for _ in range(40):
    a, q = r.uniform(0, 6.28), math.sqrt(r.random()); grain(cx + 8.6 * q * math.cos(a), 11.2 + 1.2 * q * math.sin(a), r.uniform(-40, 40), '#fff')
for _ in range(330):                                       # the heap on the ground
    x = r.gauss(68, 8.5); h = 11 * math.exp(-((x - 68) / 9) ** 2)
    if 47 < x < 90: grain(x, G - 0.5 - r.random() * h, r.uniform(-50, 50), r.choice((CLAY, CRUMB, CRUMB, GRAVEL)))
finish(o, sys.argv[1], 'mortar')
